#!/usr/bin/env python3
"""make_bloodlab.py -- writes candidates/BloodLab_beta_ver02.txt from BloodLab_template.txt.

1. The helpers for commas, text widths, keys, pages, averages and random numbers are PhotoGramLab's, word for word, with the
   prefix hj changed to wb.
2. The Help pages come from help_text.py, wrapped at the glyph widths measured on the Virtual Calculator (verify/round11).
   It stops when a page runs past its last line.
3. The signs for minus, plus-minus, times and degree in quoted text become the program's variables, so the file is ASCII.

    python3 verify/bloodlab_ver02/make_bloodlab.py            writes the program
    python3 verify/bloodlab_ver02/make_bloodlab.py --check    says whether the file is what this script writes"""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from help_text import HELP
OUT = os.path.join(REPO, 'candidates', 'BloodLab_beta_ver02.txt')
if os.path.exists(os.path.join(HERE, os.path.basename(OUT))): OUT = os.path.join(HERE, os.path.basename(OUT))  # since ver03 took its place in candidates/
if not os.path.exists(OUT) and os.path.exists(OUT.replace('candidates', 'programs')): OUT = OUT.replace('candidates', 'programs')
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
WIDTH, FIRST, LAST, STEP, GAP = 292, 28, 206, 13, 4
VARS = {'\u2212': 'wbMn', '\u00b1': 'wbPm', '\u00d7': 'wbTi', '\u00b0': 'wbDg'}


def px(t, font=1): return sum(GW.get(str(ord(c)), [6, 7, 8])[font - 1] for c in t)


def helpers():
    s = io.open(os.path.join(HERE, 'helpers_PhotoGramLab_beta_ver02.txt'), encoding='utf-8').read()
    return [p.strip('\n').replace('hj', 'wb') for p in s.split('\n@@@\n')]


def wrap(p):
    out, line = [], ''
    p = re.sub(r'(?<![ .][A-Z])([.?]) ', r'\1  ', ' ' + p)[1:]            # two spaces after a sentence, one after an initial
    p = re.sub(r'(?<=[ ,\0][A-Z]\.) (?=[A-Z])', '\0', p.replace(', ', ', '))        # initials stay on one line
    for w in p.split(' '):
        w = w.replace('\0', ' ')
        t = (line + ' ' + w) if line else w
        if px(t.rstrip()) > WIDTH: out.append(line.rstrip()); line = w
        else: line = t
    return out + [line.rstrip()]


def help_code():
    n = len(HELP); c = ['// Help page hgI; returns the key that ended it.', 'wbHlpPg(hgI)', 'BEGIN', '  LOCAL hgT;', '  hgT := "BloodLab help " + wbF(hgI, 0) + "/%d: ";' % n]
    for i, (title, paras) in enumerate(HELP, 1):
        c += ['  IF hgI == %d THEN' % i, '    wbPage(hgT + "%s", wbBLUE, %s);' % (title, 'wbLBLU' if i == 1 else 'wbWHT')]
        y, ls = FIRST, []
        gaps = len(paras) - 1; lines = [wrap(p) for _, p in paras]; k = sum(map(len, lines))
        gap = min(6, (LAST - FIRST - STEP * (k - 1)) // max(1, gaps)) if gaps else 0
        if gap < 4: sys.exit('help page %d, "%s": %d lines do not fit (gap %d)' % (i, title, k, gap))
        for (col, _), par in zip(paras, lines):
            for t in par: c.append('    wbLn("%s", %d, wb%s);' % (t.replace('"', "'"), y, col)); y += STEP
            y += gap
        c.append('  END;')
    c += ['  IF hgI == %d THEN RETURN wbPgEnd("%d/%d  Tap or press Right to exit. Left goes back."); END;' % (n, n, n), '  RETURN wbPgEnd(wbF(hgI, 0) + "/%d  Tap or press Right for next. Left goes back. Esc exits.");' % n, 'END;', '',
          '// The help from page hpS on; the left arrow goes a page back, Esc leaves.', 'wbHelp(hpS)', 'BEGIN', '  LOCAL hpI, hpK;', '  wbAfter();', '  hpI := hpS;', '  WHILE hpI >= 1 AND hpI <= %d DO' % n,
          '    hpK := wbHlpPg(hpI);', '    IF hpK == 4 THEN RETURN 0; END;', '    IF hpK == 7 THEN hpI := MAX(1, hpI - 1); ELSE hpI := hpI + 1; END;', '  END;', '  RETURN 0;', 'END;']
    return '\n'.join(c)


def signs(line):
    """the four signs in quoted text as the program's variables; a comment keeps to ASCII"""
    def one(m):
        parts = re.split('([%s])' % ''.join(VARS), m.group(0)[1:-1])
        return ' + '.join(VARS[p] if p in VARS else '"%s"' % p for p in parts if p) or '""'
    return re.sub(r'"[^"]*"', one, line) if any(c in line for c in VARS) else line


def build():
    t = io.open(os.path.join(HERE, 'BloodLab_template.txt'), encoding='utf-8').read(); h = helpers()
    for k, v in (('@@HELPERS1', h[0]), ('@@HELPERS2', h[1]), ('@@HELPERS3', h[2]), ('@@HELP\n', help_code() + '\n')):
        if t.count(k) != 1: sys.exit('%s stands %d times' % (k, t.count(k)))
        t = t.replace(k, v)
    t = '\n'.join(signs(l) for l in t.split('\n'))
    bad = [(i, l) for i, l in enumerate(t.split('\n'), 1) if any(ord(c) > 126 for c in l)]
    if bad: sys.exit('not ASCII: %s' % bad[:3])
    return t


if __name__ == '__main__':
    t = build()
    if '--check' in sys.argv:
        ok = io.open(OUT, encoding='utf-8').read() == t; print('the file is what the script writes' if ok else 'THE FILE DIFFERS'); sys.exit(not ok)
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(t); print('wrote', os.path.relpath(OUT, REPO), len(t), 'characters,', t.count('\n'), 'lines')
