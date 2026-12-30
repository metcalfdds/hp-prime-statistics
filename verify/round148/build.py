#!/usr/bin/env python3
"""build.py [--dry] [--quiet] [Name ...]: round 148. Every line of a program's screens that tells a student what to press, tap, drag or type says
it in a whole sentence: it begins with what to do, names the thing as a student sees it (the left and right arrow keys, the Menu button), and
says what happens. Roger, 29 December 2026, of the Tippett plot: "this is too cryptic ... you need to fix ALL the ... screens so it is
CLEAR what to do".

Each program is built from the version that main held when the round began (taken from git at BASE).
words_*.py has the lines that one program has (what the code said, what it says now, and how often it stands there when that is not once: the
build stops when the count is another one). rules.py has the lines that many programs share. extra_*.py has the few places where code changed
with the words (a button to tap where there was none), each with its reason.

Each new text is measured before the file is written (verify/round11/glyph_widths_vc.json, the letter widths measured on the Virtual
Calculator): it must fit the width that the program gives it and end before the screen's right edge. A text that the program puts together from
numbers is measured with 24 pixels for each number and is looked at again on the pages themselves (screens.py).

The new file takes the next version number and replaces the old one; the note at its head says what changed. --dry writes nothing."""
import glob, importlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'round133'))
import first, fr, rules
BASE = '7b773119'; DAY = '29 Dec 2026'                                       # main after pull request 192
W = {}; X = {}
for f in sorted(glob.glob(os.path.join(HERE, "words_*.py"))):
    for k, v in importlib.import_module(os.path.basename(f)[:-3]).W.items(): W.setdefault(k, []).extend(v)
for f in sorted(glob.glob(os.path.join(HERE, 'extra_*.py'))): X.update(importlib.import_module(os.path.basename(f)[:-3]).X)
DYN = 24
ROOM = {'CipherLab%d_Claude' % i: 308 for i in range(1, 6)}                   # their Help lines start at pixel 6 and may run to 314; elsewhere 296
MSG = re.compile(r'ctS :=|text pages')                        # texts that the program wraps by itself, on a line that does not say so


def git(*a): return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, check=True).stdout.decode('utf-8')


TREE = [p for d in ('programs/', 'candidates/', 'extras/showcase/', 'extras/games/', 'extras/sudoku/', 'extras/retro/', 'math-theory-claude/', 'cipherlab/')
        for p in git('ls-tree', '--name-only', BASE, d).split()]
OLD = {re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(p)): p for p in TREE if re.search(r'^\w+_beta_ver\d\d\.txt$', os.path.basename(p))}
MAIN = [n for n, p in OLD.items() if p.startswith('programs/')]              # the main set; the others are bonuses, showcase programs and labs
OLD.update({re.sub(r'\.txt$', '', os.path.basename(p)): p for p in TREE if re.search(r'Lab\d?_Claude\.txt$', p)})   # the labs keep one file name


def cut(l):
    "a line of code as (code, comment): a // inside quotation marks is not a comment"
    q = False
    for i, c in enumerate(l):
        if c == '"': q = not q
        elif not q and l.startswith('//', i): return l[:i], l[i:]
    return l, ''


def args(s, k):
    "the arguments of the call whose opening bracket stands at k, and the place after its closing one (None when it runs on)"
    out = []; d = 0; q = False; a = k + 1
    for i in range(k, len(s)):
        c = s[i]
        if c == '"': q = not q
        elif q: continue
        elif c in '({[': d += 1
        elif c in ')}]':
            d -= 1
            if d == 0: out.append(s[a:i]); return out, i + 1
        elif c == ',' and d == 1: out.append(s[a:i]); a = i + 1
    out.append(s[a:]); return out, None


GLYPH = re.compile(r'^(CHAR\(|\w*(LR|UD|ARL|ARR|Mn|Min|Dg|RS|TM|Al|AlS|H0|GE|LE|XB|TH|TM|dM)$)')


def parts(e):
    "an expression cut at the + signs that join texts"
    out = []; d = 0; q = False; a = 0
    for i, c in enumerate(e):
        if c == '"': q = not q
        elif q: continue
        elif c in '({[': d += 1
        elif c in ')}]': d -= 1
        elif c == '+' and d == 0: out.append(e[a:i]); a = i + 1
    return [p.strip() for p in out + [e[a:]] if p.strip()]


def width(e, font):
    "(pixels of the widest text an expression can give, how many of its parts are numbers or texts of the program's own)"
    w = 0; dyn = 0
    for p in parts(e):
        while p.startswith('(') and args(p, 0)[1] == len(p): p = p[1:-1].strip()
        if re.fullmatch(r'"[^"]*"', p): w += fr.tw(p[1:-1], font); continue
        m = re.match(r'IFTE\(', p)
        if m and args(p, 4)[1] == len(p) and len(args(p, 4)[0]) == 3:
            x, y = [width(z, font) for z in args(p, 4)[0][1:]]; x = max(x, y); w += x[0]; dyn += x[1]; continue
        if len(parts(p)) > 1: x = width(p, font); w += x[0]; dyn += x[1]; continue
        if GLYPH.match(p): w += 9; continue
        if re.search(r'\((hgI|hkP|hpI \+ 1|hpN|shPg|shNp|evP|evNp|swN|tbG|tbN)\b', p): w += 12; dyn += 1; continue     # a page number
        w += DYN; dyn += 1
    return w, dyn


def helpers(L):
    "the routines that hand a text on to TEXTOUT_P: name -> (which argument, x, font, width) with x and width as numbers or as an argument's place"
    H = {}
    for n, (a, b, ps, _) in fr.routines(L).items():
        P = [p.strip() for p in ps.split(',')] if ps else []
        for l in L[a:b]:
            c = cut(l)[0]
            for m in re.finditer(r'TEXTOUT_P\(', c):
                A, _e = args(c, m.end() - 1); A = [x.strip() for x in A]
                o = 0 if len(A) > 1 and re.match(r'G\d$', A[1]) else -1                     # the graphic may be left out: TEXTOUT_P(text, x, y, font, ...)
                if len(A) >= 5 and A[0] in P and A[4 + o].isdigit():
                    x = A[2 + o]; r = A[6 + o] if len(A) > 6 + o else None
                    H.setdefault(n, []).append((P.index(A[0]), int(x) if x.isdigit() else (P.index(x) if x in P else None), x.isdigit(), int(A[4 + o]), int(r) if r and r.isdigit() else None))
    return H


def measure(name, L, changed, H):
    out = []; bad = []; was = set(re.findall(r'"([^"]*)"', git('show', BASE + ':' + OLD[name])))
    for i in changed:
        c = cut(L[i])[0]; hit = False
        for m in re.finditer(r'\b([A-Za-z_]\w*)\(', c):
            n = m[1]; A, _e = args(c, m.end() - 1); A = [x.strip() for x in A]
            if '"' not in A[0] and n == 'TEXTOUT_P': continue
            off = 0 if len(A) > 1 and re.match(r'G\d$', A[1]) else -1
            if n == 'TEXTOUT_P' and len(A) >= 5 and A[4 + off].isdigit():
                x = A[2 + off]; f = int(A[4 + off]) if A[4 + off].isdigit() else 1
                r = A[6 + off] if len(A) > 6 + off else None; w, d = width(A[0], f); hit = True
                lim = [int(r)] if r and r.isdigit() else []
                if x.isdigit(): lim.append(318 - int(x))
                out.append((A[0], f, x, w, min(lim) if lim else None, d))
                if lim and w > min(lim): bad.append((i + 1, round(w), min(lim), A[0]))
            elif n in H:
                for k, x, isnum, f, r in H[n]:
                    if k < len(A) and '"' in A[k]:
                        px = x if isnum else (int(A[x]) if x is not None and A[x].isdigit() else None); w, d = width(A[k], f); hit = True
                        lim = [r] if r else []
                        if px is not None: lim.append(316 - px)
                        out.append((A[k], f, px, w, min(lim) if lim else None, d))
                        if lim and w > min(lim): bad.append((i + 1, round(w), min(lim), A[k]))
        if not hit:
            for t in re.findall(r'"([^"]*)"', c):
                if t in was: continue
                w = fr.tw(t, 1); out.append((t, 1, None, w, None, 0)); rm = ROOM.get(name, 296)
                if w > rm and 'MSGBOX' not in c and '_Para(' not in c and '_Msg(' not in c and not re.search(r'(Wr|Msg|Para|TL|CONCAT)\(', c) and not MSG.search(c): bad.append((i + 1, round(w), rm, t))
    return out, bad


def reword(name, L):
    "L with the new words; the numbers of the changed lines"
    ch = set(); miss = []
    for e in W.get(name, []):
        old, new, n = (e + (1,))[:3]; c = 0
        for i, l in enumerate(L):
            a, b = cut(l)
            if old in a: c += a.count(old); L[i] = a.replace(old, new) + b; ch.add(i)
        if c != n: miss.append((old, 'found %d, expected %d' % (c, n)))
    for i, l in enumerate(L):
        if i in ch and i: pass
        a, b = cut(l); o = a
        for p, n in rules.CODE: a = p.sub(n, a)
        a = re.sub(r'"([^"]*)"', lambda m: '"' + (rules.text(m[1]) or m[1]) + '"', a)
        if a != o: L[i] = a + b; ch.add(i)
    for old, new in X.get(name, []):                                         # code that changed with the words
        s = '\n'.join(L); c = s.count(old)
        if c != 1: miss.append((old[:80], 'code found %d' % c)); continue
        k = s[:s.index(old)].count('\n'); L[:] = s.replace(old, new).split('\n'); d = new.count('\n') - old.count('\n')
        ch = {j if j < k else j + d for j in ch if not k <= j <= k + old.count('\n')} | set(range(k, k + new.count('\n') + 1))
    c2, b2 = forms(name, L); ch |= c2; miss += [('help line of a form', x) for x in b2]
    n0 = len(L); o1, m1 = opening(name, L); miss += m1                       # the first activity of the opening page
    if o1: a = min(o1); d = len(L) - n0; e = max(o1) - d; ch = {j if j < a else j + d for j in ch if not a <= j <= e} | o1
    return ch, miss


def lines(t, w, font=2):
    "a text broken at its spaces into lines of at most w pixels"
    out = []; cur = ''
    for x in t.split(' '):
        c = (cur + ' ' + x) if cur else x
        if cur and fr.tw(c, font) > w: out.append(cur); cur = x
        else: cur = c
    return out + [cur]


FT = re.compile(r'^(\s*TEXTOUT_P\()"([^"]*)"(,\s*(?:G1,\s*)?)(\d+)(,\s*)(\d+)(,\s*)([12])(,.*\);)\s*$')


def opening(name, L):
    """the first activity on the opening page, set anew from first.py. Three kinds of page: lines of TEXTOUT_P after the mark of round 133, a list
    in a call of the program's FrNote, and (in words_k.py, not here) a text that the program wraps itself. Gives the lines that are new."""
    P = first.F.get(name)
    if not P: return set(), []
    k = [i for i, l in enumerate(L) if 'the first activity, in ChatGPT' in l]
    if not k and name in first.AT: k = [i - 1 for i, l in enumerate(L) if FT.match(l) and first.AT[name] in l][:1]       # no mark: found by its words
    if k and FT.match(L[k[0] + 1]):
        a = k[0] + 1; b = a
        while FT.match(L[b]): b += 1
        # the page's other lines may follow at once: the activity is the run in the color and font of its first line
        m0 = FT.match(L[a]); g = lambda m: (m[4], m[8], m[9])
        b = a
        while FT.match(L[b]) and g(FT.match(L[b])) == g(m0): b += 1
        x, y, font = int(m0[4]), int(m0[6]), int(m0[8]); r = re.search(r',\s*(\d+)\);$', m0[9]); w = min(int(r[1]) if r and int(r[1]) > 100 else 318 - x, 298 if font == 2 else 310)
        st, gap = (16, 5) if font == 2 else (12, 0); out = []
        for q in P:
            for t in lines(q, w, font): out.append(m0[1] + '"' + t + '"' + m0[3] + m0[4] + m0[5] + str(y) + m0[7] + m0[8] + m0[9]); y += st
            y += gap
        nx = [int(FT.match(l)[6]) for l in L[b:b + 12] if FT.match(l)]
        last = y - gap - st + (16 if font == 2 else 12)
        L[a:b] = out
        return set(range(a, a + len(out))), ([(name, 'the first activity ends at row %d, and the next text begins at %d' % (last, min(z for z in nx if z > int(m0[6]))))] if nx and [z for z in nx if z > int(m0[6])] and last > 3 + min(z for z in nx if z > int(m0[6])) else [])
    k = [i for i, l in enumerate(L) if 'FrNote("' in l and 'try this first", {' in l]
    assert len(k) == 1, (name, 'no first activity found')
    a = k[0]; b = a
    while '}, "Press any key' not in L[b]: b += 1
    s = '\n'.join(L[a:b + 1]); i = s.index('{'); j = s.index('}, "Press any key'); ts = re.findall(r'"([^"]*)"', s[i:j]); tail = ts[ts.index(''):] if '' in ts else []
    out = []
    for q in P: out += ([''] if out else []) + lines(q, 292)                      # an empty line between two paragraphs
    out += tail; n = s[:i + 1] + (',\n    '.join('"' + t + '"' for t in out)) + s[j:]
    N = n.split('\n'); L[a:b + 1] = N
    return set(range(a, a + len(N))), [(name, 'a first page of %d lines' % len(out))] if len(out) > 9 else []


RANGE = [(re.compile(r'^(-?[\d,.]+ to )'), r'From \1'), (re.compile(r'^0 < p < 1$'), 'Between 0 and 1'), (re.compile(r'^0 ≤ x ≤ 1$'), 'From 0 to 1'), (re.compile(r'^x_m to '), 'From x_m to ')]


def forms(name, L):
    """the help lines of the forms (the fourth part of an INPUT): a range by itself becomes "From 0 to 10", because the student types a number
    there. Gives the numbers of the changed lines, and the lines that are too wide (the calculator writes them in font 3 on 320 dots)."""
    code = [cut(l)[0] for l in L]; s = '\n'.join(c + ' ' * (len(l) - len(c)) for c, l in zip(code, L)); full = list('\n'.join(L)); ed = []; bad = []
    for m in re.finditer(r'\bINPUT\(', s):
        A, e = args(s, m.end() - 1)
        if len(A) < 4: continue
        k = m.end() + sum(len(x) + 1 for x in A[:3])
        for q in re.finditer(r'"([^"]*)"', A[3]):
            t = q[1]
            before = re.sub(r'\s+$', '', A[3][:q.start()]); minus = re.search(r'([{,])\s*(\w+Mn \+)$', before)
            if minus and RANGE[0][0].search(t): ed.append((k + minus.start(2), k + minus.start(2), '"From " + ')); continue        # a minus sign that is a name: the word goes before it
            if before.endswith('+'): continue                             # the middle of a line
            for r, n in RANGE: t = r.sub(n, t)
            if fr.tw(t, 3) > 314: bad.append((s[:k + q.start()].count("\n") + 1, round(fr.tw(t, 3)), 314, t))
            if t != q[1]: ed.append((k + q.start(1), k + q.end(1), t))
    ch = {s[:a].count('\n') for a, b, t in ed}
    for a, b, t in sorted(ed, reverse=True): full[a:b] = list(t)
    if ed: L[:] = ''.join(full).split('\n')
    return ch, bad


def wrap_note(t, head):
    out = []; cur = head
    for w in t.split():
        if len(cur) + 1 + len(w) > 118 and cur.strip('/ '): out.append(cur); cur = '//   ' + w
        else: cur = (cur + ' ' + w) if cur.strip() else cur + w
    out.append(cur); return out


NOTE = ('EVERY INSTRUCTION ON THE SCREEN IS A WHOLE SENTENCE.  Roger, 29 Dec 2026, of the Tippett plot: "this is too cryptic ... you need '
        'to fix ALL the ... screens so it is CLEAR what to do".  A line that tells a student what to press, tap, drag or type now begins '
        'with what to do, names the arrow keys, the Enter and Esc keys and the buttons as a student sees them, and says what happens.  %s'
        'No calculation and no key changed.')


def bump_lab(name, L):
    "a lab keeps its file name: the version stands in its head and on its first page"
    k = [i for i, l in enumerate(L) if l.startswith('// Version ')][0]; m = re.match(r'// Version (\d)\.(\d+), ', L[k])
    o = m[1] + '.' + m[2]; nw = '%s.%02d' % (m[1], int(m[2]) + 1); assert len(m[2]) == 2, (name, L[k])
    L[k:k] = wrap_note(NOTE % (X.get(name + ':note', '')), '// Version %s, %s, Roger D. Metcalf and Claude, round 148:' % (nw, DAY)); c = 0
    for i, l in enumerate(L):
        code, com = cut(l)
        if 'ersion %s, December 2026' % o in code: L[i] = code.replace('ersion %s, ' % o, 'ersion %s, ' % nw) + com; c += 1
    assert c == 1, (name, 'version on the page', c)
    return nw, c


def bump(name, path, L):
    if path.endswith('_Claude.txt'): return bump_lab(name, L)
    m = re.search(r'_beta_ver(\d\d)\.txt$', path); old = int(m[1]); o = 'beta ver%02d' % old; nw = 'beta ver%02d' % (old + 1)
    k = [i for i, l in enumerate(L) if l.startswith('// %s (' % o)]; assert len(k) == 1, (name, 'head', k)
    L[k[0]:k[0]] = wrap_note(NOTE % (X.get(name + ':note', '')), '// %s (%s): Round 148:' % (nw, DAY))
    for i, l in enumerate(L[:45]):
        m = re.match(r'^(// [A-Z0-9 ]+ - )beta ver\d\d(\s+\(\d\d \w+ \d{4}\))?(.*)$', l)
        if m: L[i] = m[1] + nw + ('  (%s)' % DAY if m[2] else '') + m[3]; break
    c = 0
    for i, l in enumerate(L):
        if l.lstrip().startswith('//') or re.match(r'\s*# ', l): continue
        code, com = cut(l)
        if o in code: L[i] = code.replace(o, nw) + com; c += 1
    return old + 1, c


def build(name, dry):
    path = OLD[name]; raw = git('show', BASE + ':' + path); nl = '\r\n' if '\r\n' in raw else '\n'; L = raw.replace('\r\n', '\n').split('\n')
    H = helpers(L); ch, miss = reword(name, L); texts, bad = measure(name, L, sorted(ch), H); v, shown = bump(name, path, L)
    out = path if path.endswith('_Claude.txt') else '%s/%s_beta_ver%02d.txt' % (os.path.dirname(path), name, v)
    if not dry and not miss and not bad:
        for f in glob.glob(os.path.join(REPO, os.path.dirname(path), name + '_beta_ver??.txt')): os.remove(f)
        open(os.path.join(REPO, out), 'w', encoding='utf-8', newline='').write('\n'.join(L).replace('\n', nl))
    return dict(old=path, file=out, lines=len(ch), version_shown_in_code=shown, miss=miss, bad=bad, texts=texts)


if __name__ == '__main__':
    dry = '--dry' in sys.argv; names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(OLD); fail = 0; tot = 0
    for n in names:
        r = build(n, dry); tot += r['lines']
        if '--quiet' not in sys.argv or r['miss'] or r['bad']: print('%-14s %3d lines' % (n, r['lines']))
        for m in r['miss']: print('   MISS', m); fail += 1
        for b in r['bad']: print('   WIDE line %d: %d px, room %d: %s' % b); fail += 1
    print('%d programs, %d lines changed, %d to mend' % (len(names), tot, fail)); sys.exit(1 if fail else 0)
