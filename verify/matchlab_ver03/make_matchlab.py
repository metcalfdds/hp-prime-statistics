#!/usr/bin/env python3
"""make_matchlab.py -- writes candidates/MatchLab_beta_ver03.txt from MatchLab_template.txt.

1. The helpers for commas, text widths, keys and pages are PhotoGramLab's, word for word, with the prefix hj changed to mk.
2. The Help pages and the quiz come from words.py, wrapped at the glyph widths measured on the Virtual Calculator
   (verify/round11).  It stops when a page runs past its last line or a quote takes more than three.
3. The signs for minus, times, divided by and the quotation marks in quoted text become the program's variables, so the
   file is ASCII.

    python3 verify/matchlab_ver03/make_matchlab.py            writes the program
    python3 verify/matchlab_ver03/make_matchlab.py --check    says whether the file is what this script writes"""
import io, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from words import HELP, QUIZ
OUT = os.path.join(REPO, 'candidates', 'MatchLab_beta_ver03.txt')
if not os.path.exists(OUT) and os.path.exists(OUT.replace('candidates', 'programs')): OUT = OUT.replace('candidates', 'programs')
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
WIDTH, FIRST, LAST, STEP = 292, 28, 206, 13
VARS = {'\u2212': 'mkMn', '\u00d7': 'mkTi', '\u00f7': 'mkDv', '\u201c': 'mkQu', '\u201d': 'mkQu'}


def px(t, font=1): return sum(GW.get(str(ord('"' if c in '\u201c\u201d' else c)), [6, 7, 8])[font - 1] for c in t)


def wrap(p, width=WIDTH, font=1):
    out, line = [], ''
    p = re.sub(r'(?<![ .][A-Z])(?<! v)(?<! pp)([.?])(\u201d?) (?=[\u201cA-Z0-9])', r'\1\2  ', ' ' + p)[1:] if font == 1 else p     # two spaces after a sentence, one after an initial, "v." and "pp."
    p = re.sub(r'^(\d\.)  ', r'\1 ', p)
    for w in p.split(' '):
        t = (line + ' ' + w) if line else w
        if px(t.rstrip(), font) > width: out.append(line.rstrip()); line = w
        else: line = t
    return out + [line.rstrip()]


def help_code():
    n = len(HELP); c = ['// Help page hgI; returns the key that ended it.', 'mkHlpPg(hgI)', 'BEGIN', '  LOCAL hgT;', '  hgT := "MatchLab help " + mkF(hgI, 0) + "/%d: ";' % n]
    for i, (title, paras) in enumerate(HELP, 1):
        c += ['  IF hgI == %d THEN' % i, '    mkPage(hgT + "%s", mkBLUE, %s);' % (title, 'mkLBLU' if i == 1 else 'mkWHT')]
        y = FIRST; lines = [wrap(p) for _, p in paras]; k = sum(map(len, lines)); gaps = len(paras) - 1
        gap = min(6, (LAST - FIRST - STEP * (k - 1)) // max(1, gaps))
        if gap < 4: sys.exit('help page %d, "%s": %d lines do not fit (gap %d)' % (i, title, k, gap))
        for (col, _), par in zip(paras, lines):
            for t in par: c.append('    mkLn("%s", %d, mk%s);' % (t, y, col)); y += STEP
            y += gap
        c.append('  END;')
    c += ['  IF hgI == %d THEN RETURN mkPgEnd("%d/%d  Tap or press Right to exit. Left goes back."); END;' % (n, n, n), '  RETURN mkPgEnd(mkF(hgI, 0) + "/%d  Tap or press Right for next. Left goes back. Esc exits.");' % n, 'END;', '',
          '// The help from page hpS on; the left arrow goes a page back, Esc leaves.', 'mkHelp(hpS)', 'BEGIN', '  LOCAL hpI, hpK;', '  mkAfter();', '  hpI := hpS;', '  WHILE hpI >= 1 AND hpI <= %d DO' % n,
          '    hpK := mkHlpPg(hpI);', '    IF hpK == 4 THEN RETURN 0; END;', '    IF hpK == 7 THEN hpI := MAX(1, hpI - 1); ELSE hpI := hpI + 1; END;', '  END;', '  RETURN 0;', 'END;']
    return '\n'.join(c)


def quiz_code():
    c = ['// The quotes in lines, who is right (1 valid, 2 the prosecutor\'s fallacy,', '// 3 the defender\'s fallacy), and why.', 'mkQSet()', 'BEGIN', '  mkQT := {};']
    for g, q, w in QUIZ:
        ls = wrap('\u201c' + q + '\u201d', 296, 2)
        if len(ls) > 3: sys.exit('the quote takes %d lines: %s' % (len(ls), q))
        c.append('  mkQT := CONCAT(mkQT, {{%s}});' % ', '.join('"%s"' % l for l in ls))
    c += ['  mkQG := {%s};' % ', '.join(str(g) for g, _, _ in QUIZ), '  mkQW := {};'] + ['  mkQW := CONCAT(mkQW, {"%s"});' % w for _, _, w in QUIZ] + ['END;']
    return '\n'.join(c)


def signs(line):
    """the signs in quoted text as the program's variables; a comment keeps to ASCII"""
    def one(m):
        parts = re.split('([%s])' % ''.join(VARS), m.group(0)[1:-1])
        return ' + '.join(VARS[p] if p in VARS else '"%s"' % p for p in parts if p) or '""'
    return re.sub(r'"[^"]*"', one, line) if any(c in line for c in VARS) else line


def build():
    t = io.open(os.path.join(HERE, 'MatchLab_template.txt'), encoding='utf-8').read()
    h = io.open(os.path.join(HERE, 'helpers_PhotoGramLab_beta_ver02.txt'), encoding='utf-8').read().strip('\n').replace('hj', 'mk')
    for k, v in (('@@HELPERS\n', h + '\n'), ('@@HELP\n', help_code() + '\n'), ('@@QUIZ\n', quiz_code() + '\n')):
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
