#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""msgbox_static.py -- round 29: every message box of every program, read from its source and set at its widest, as
DescribeLab's verify script does for its own (D11), so that a box the monkey never reached is still seen.

A box is MSGBOX(expr) or a call of a program's own routine that hands its one parameter to MSGBOX (AgreeLab's ag_Msg).
Its text is put together from the expression's pieces, each at its widest: a quoted string as it stands; CHAR(n) as that
glyph; STRING(...) and any other routine's result as a number of 12 digits with a sign and a power of ten (WIDE,
-1.23456789012E-300, 146 pixels of the box's font); a variable as the widest of the texts the program assigns it (each assignment
set the same way, three levels deep), or WIDE when it is given none that this can read.  The text is then set by
tools/msgbox_fit_v1.py.  A box that needs more than five lines at its widest is listed with its file and line: it is
a box to look at, not yet a fault, since a variable taken as WIDE may never hold so long a text.  Round 29's verify
script (T12) takes each box this lists, and sets it again with the widest values its program allows.

    python3 verify/round29/msgbox_static.py [FILES...]          (all of programs/, the bonus and candidates/ by default)
"""
import glob, io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('REPO') or os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import msgbox_fit_v1 as MF  # noqa: E402
WIDE = '−1.23456789012E-300'    # 146 pixels of the box's font: a number of 12 digits in scientific form, wider than most a box is given
NAMEW = 'D9'


def px_safe(s):
    return sum(MF._G.get(str(ord(c)), [0, 0, 12])[2] for c in s)


def lines_safe(t):
    try:
        return MF.box_lines(t)
    except KeyError:
        return MF.box_lines(''.join(c if str(ord(c)) in MF._G else 'W' for c in t))


def split_top(e):
    out, cur, dep, q = [], '', 0, False
    for c in e:
        if c == '"': q = not q
        if not q and c in '([{': dep += 1
        if not q and c in ')]}': dep -= 1
        if not q and dep == 0 and c == '+':
            out.append(cur.strip()); cur = ''; continue
        cur += c
    return out + [cur.strip()]


def split_args(e):
    out, cur, dep, q = [], '', 0, False
    for c in e:
        if c == '"': q = not q
        if not q and c in '([{': dep += 1
        if not q and c in ')]}': dep -= 1
        if not q and dep == 0 and c == ',':
            out.append(cur.strip()); cur = ''; continue
        cur += c
    return out + [cur.strip()]


def strip_comments(src):
    out = []
    for line in src.split('\n'):
        q, i, cut = False, 0, None
        while i < len(line):
            if line[i] == '"': q = not q
            if not q and line[i:i + 2] == '//': cut = i; break
            i += 1
        out.append(line if cut is None else line[:cut])
    return '\n'.join(out)


class Prog:
    def __init__(self, path):
        self.path = path
        self.raw = io.open(path, encoding='utf-8').read()
        self.src = strip_comments(self.raw)
        self.assign = {}
        for m in re.finditer(r'\b([A-Za-z_]\w*)\s*:=\s*(.*?);', self.src):
            self.assign.setdefault(m.group(1), []).append(m.group(2))
        # the texts each routine returns (the expressions of its RETURN statements that hold a quoted string)
        self.returns = {}
        for m in re.finditer(r'^([A-Za-z_]\w*)\(([^)]*)\)\s*\n\s*BEGIN(.*?)\nEND;', self.src, re.S | re.M):
            rs = re.findall(r'RETURN\s+(.*?);', m.group(3), re.S)
            if any('"' in e or 'CHAR(' in e for e in rs): self.returns[m.group(1)] = rs    # a routine that returns text
        # routines that hand their one parameter to MSGBOX
        self.wrappers = set()
        for m in re.finditer(r'^([A-Za-z_]\w*)\(\s*([A-Za-z_]\w*)\s*\)\s*\n\s*BEGIN(.*?)\nEND;', self.src, re.S | re.M):
            if re.search(r'MSGBOX\(\s*' + re.escape(m.group(2)) + r'\s*\)', m.group(3)):
                self.wrappers.add(m.group(1))

    def widest(self, expr, depth=0):
        """the alternatives of the text expr can make, each at its widest (a list of strings)"""
        alts = ['']
        for tok in split_top(expr):
            opts = self.token(tok, depth)
            # keep the list short: the widest few
            alts = sorted({a + o for a in alts for o in opts}, key=px_safe, reverse=True)[:6]
        return alts

    def token(self, tok, depth):
        tok = tok.strip()
        if not tok: return ['']
        if tok.startswith('"') and tok.endswith('"') and tok.count('"') == 2: return [tok[1:-1]]
        m = re.fullmatch(r'CHAR\((\d+)\)', tok)
        if m: return [chr(int(m.group(1)))]
        if tok.startswith('(') and tok.endswith(')'): return self.widest(tok[1:-1], depth)
        m = re.fullmatch(r'([A-Za-z_]\w*)\((.*)\)', tok, re.S)
        if m:
            name, inner = m.group(1), m.group(2)
            if name == 'STRING': return [WIDE]
            args = split_args(inner)
            if args and ('"' in args[0] or 'CHAR(' in args[0]) and depth < 4:
                return self.widest(args[0], depth + 1)          # a routine that takes a text (the comma routine) and gives it back
            if name in self.returns and depth < 3:
                return [t for e in self.returns[name] for t in self.widest(e, depth + 1)] or [WIDE]
            return [WIDE]
        if re.fullmatch(r'[A-Za-z_]\w*', tok):
            if depth < 3 and tok in self.assign:
                out = []
                for e in self.assign[tok]:
                    if '"' in e or 'CHAR(' in e: out += self.widest(e, depth + 1)
                    else: out.append(WIDE)
                return out or [WIDE]
            return [WIDE]
        if re.fullmatch(r'[-+0-9.Ee]+', tok): return [tok]
        return [WIDE]

    def sites(self):
        names = ['MSGBOX'] + sorted(self.wrappers)
        for m in re.finditer(r'\b(' + '|'.join(map(re.escape, names)) + r')\((.*?)\);', self.src, re.S):
            arg = m.group(2)
            if m.group(1) == 'MSGBOX' and re.fullmatch(r'[A-Za-z_]\w*', arg.strip()) and any(
                    re.search(r'^' + re.escape(w) + r'\(\s*' + re.escape(arg.strip()) + r'\s*\)', self.src, re.M) for w in self.wrappers):
                continue          # the wrapper's own MSGBOX(param): its callers are the sites
            line = self.src.count('\n', 0, m.start()) + 1
            yield m.group(1), line, arg


def main():
    files = sys.argv[1:] or (sorted(glob.glob(os.path.join(ROOT, 'programs', '*.txt')))
                             + sorted(glob.glob(os.path.join(ROOT, 'extras', 'sudoku', 'Sudoku_beta_ver*.txt')))
                             + sorted(glob.glob(os.path.join(ROOT, 'candidates', '*.txt'))))
    total, flagged = 0, []
    for f in files:
        P = Prog(f)
        n = 0
        for name, line, arg in P.sites():
            n += 1
            alts = P.widest(arg)
            worst = max(alts, key=lambda t: len(lines_safe(t)))
            ls = lines_safe(worst)
            if len(ls) > MF.LINES:
                flagged.append((os.path.basename(f), line, name, len(ls), worst))
        total += n
        print('%-34s %4d boxes (%s), %d over five lines at their widest' % (
            os.path.basename(f), n, ', '.join(['MSGBOX'] + sorted(P.wrappers)), sum(1 for x in flagged if x[0] == os.path.basename(f))), flush=True)
    print('\n%d boxes in %d files; %d need more than five lines at their widest' % (total, len(files), len(flagged)))
    for f, line, name, n, t in flagged:
        print('\n%s line %d, %s: %d lines at its widest' % (f, line, name, n))
        print('      ' + t[:300])


if __name__ == '__main__':
    main()
