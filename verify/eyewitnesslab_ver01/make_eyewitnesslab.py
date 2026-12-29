#!/usr/bin/env python3
"""make_eyewitnesslab.py -- writes candidates/EyewitnessLab_beta_ver01.txt from EyewitnessLab_template.txt.

1. The helpers for commas, text widths, keys and pages are PhotoGramLab's, word for word, with the prefix hj changed to ey.
   Eleven small routines (wrapped text, percents, steps, boxes) are MatchLab's, with mk changed to ey.
2. The counts of the three studies come from studies.json, so none is typed into the program by hand.
3. The Help pages and the quiz come from words.py, wrapped at the glyph widths measured on the Virtual Calculator
   (verify/round11).  It stops when a page runs past its last line or a quote takes more than three.  @LR1, @LR2 and @LR3 in
   the words are the likelihood ratios of the 2025 study's sure and not sure witnesses and the 2012 study's sure ones.
4. The signs for minus, times, divided by and the quotation marks in quoted text become the program's variables, so the
   file is ASCII.

    python3 verify/eyewitnesslab_ver01/make_eyewitnesslab.py            writes the program
    python3 verify/eyewitnesslab_ver01/make_eyewitnesslab.py --check    says whether the file is what this script writes"""
import io, json, math, os, re, sys
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from words import HELP, QUIZ
OUT = os.path.join(REPO, 'candidates', 'EyewitnessLab_beta_ver01.txt')
if not os.path.exists(OUT) and os.path.exists(OUT.replace('candidates', 'programs')): OUT = OUT.replace('candidates', 'programs')
if os.path.exists(os.path.join(HERE, os.path.basename(OUT))): OUT = os.path.join(HERE, os.path.basename(OUT))  # since ver02 took its place in candidates/
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
ST = json.load(open(os.path.join(HERE, 'studies.json')))['studies']
WIDTH, FIRST, LAST, STEP = 292, 28, 206, 13
VARS = {'\u2212': 'eyMn', '\u00d7': 'eyTi', '\u00f7': 'eyDv', '\u201c': 'eyQu', '\u201d': 'eyQu'}
FROM_MATCHLAB = 'Fx Rd Wr Od Pr Pc Man Step Next Bar Card'.split()


def sig(v, n):
    "an exact fraction kept to n significant digits, halves up"
    v = Fr(v); e = 0
    while v >= Fr(10) ** (e + 1): e += 1
    while v < Fr(10) ** e: e -= 1
    q = Fr(10) ** (n - 1 - e); return Fr(math.floor(v * q + Fr(1, 2))) / q
def lr(study, group):
    s = ST[study]; h = sig(Fr(100 * s['right'][group], s['with']), 4); f = sig(Fr(100 * s['wrong'][group], s['divide'] * s['without']), 4)
    return sig(h / f, 3)
WORDS = {'@LR1': '%g' % float(lr(0, 0)), '@LR2': '%g' % float(lr(0, 2)), '@LR3': '%g' % float(lr(2, 0))}
def fill(t):
    for k, v in WORDS.items(): t = t.replace(k, v)
    return t


def px(t, font=1): return sum(GW.get(str(ord('"' if c in '\u201c\u201d' else c)), [6, 7, 8])[font - 1] for c in t)


def wrap(p, width=WIDTH, font=1):
    out, line = [], ''
    p = re.sub(r'(?<![ .][A-Z])(?<! v)(?<! art)(?<! sec)([.?])(\u201d?) (?=[\u201cA-Z0-9])', r'\1\2  ', ' ' + p)[1:] if font == 1 else p     # two spaces after a sentence
    p = re.sub(r'^(\d\.)  ', r'\1 ', p)
    for w in p.split(' '):
        t = (line + ' ' + w) if line else w
        if px(t.rstrip(), font) > width: out.append(line.rstrip()); line = w
        else: line = t
    return out + [line.rstrip()]


def help_code():
    n = len(HELP); c = ['// Help page hgI; returns the key that ended it.', 'eyHlpPg(hgI)', 'BEGIN', '  LOCAL hgT;', '  hgT := "EyewitnessLab help " + eyF(hgI, 0) + "/%d: ";' % n]
    for i, (title, paras) in enumerate(HELP, 1):
        c += ['  IF hgI == %d THEN' % i, '    eyPage(hgT + "%s", eyBLUE, %s);' % (title, 'eyLBLU' if i == 1 else 'eyWHT')]
        y = FIRST; lines = [wrap(fill(p)) for _, p in paras]; k = sum(map(len, lines)); gaps = len(paras) - 1
        gap = min(6, (LAST - FIRST - STEP * (k - 1)) // max(1, gaps))
        if gap < 4: sys.exit('help page %d, "%s": %d lines do not fit (gap %d)' % (i, title, k, gap))
        for (col, _), par in zip(paras, lines):
            for t in par: c.append('    eyLn("%s", %d, ey%s);' % (t, y, col)); y += STEP
            y += gap
        c.append('  END;')
    c += ['  IF hgI == %d THEN RETURN eyPgEnd("%d/%d  Tap or press Right to exit. Left goes back."); END;' % (n, n, n), '  RETURN eyPgEnd(eyF(hgI, 0) + "/%d  Tap or press Right for next. Left goes back. Esc exits.");' % n, 'END;', '',
          '// The help from page hpS on; the left arrow goes a page back, Esc leaves.', 'eyHelp(hpS)', 'BEGIN', '  LOCAL hpI, hpK;', '  eyAfter();', '  hpI := hpS;', '  WHILE hpI >= 1 AND hpI <= %d DO' % n,
          '    hpK := eyHlpPg(hpI);', '    IF hpK == 4 THEN RETURN 0; END;', '    IF hpK == 7 THEN hpI := MAX(1, hpI - 1); ELSE hpI := hpI + 1; END;', '  END;', '  RETURN 0;', 'END;']
    return '\n'.join(c)


def quiz_code():
    c = ['// The quotes in lines, what each does (1 fair, 2 too much weight, 3 too', '// little), and why.', 'eyQSet()', 'BEGIN', '  eyQT := {};']
    for g, q, w in QUIZ:
        ls = wrap('\u201c' + q + '\u201d', 296, 2)
        if len(ls) > 3: sys.exit('the quote takes %d lines: %s' % (len(ls), q))
        c.append('  eyQT := CONCAT(eyQT, {{%s}});' % ', '.join('"%s"' % l for l in ls))
    c += ['  eyQG := {%s};' % ', '.join(str(g) for g, _, _ in QUIZ), '  eyQY := {};'] + ['  eyQY := CONCAT(eyQY, {"%s"});' % fill(w) for _, _, w in QUIZ] + ['END;']
    return '\n'.join(c)


def studies_code():
    c = ['// The counts of study suI (verify/eyewitnesslab_ver01/studies.json).', 'eyStudy(suI)', 'BEGIN', '  eyS := suI;']
    for i, s in enumerate(ST, 1):
        c += ['  IF suI == %d THEN' % i, '    // ' + s['name'], '    eyR := {%s}; eyX := {%s};' % (', '.join(map(str, s['right'])), ', '.join(map(str, s['wrong']))), '    eyN := %d; eyO := %d; eyM := %d;' % (s['with'], s['without'], s['divide']), '  END;']
    return '\n'.join(c + ['END;'])


def matchlab_code():
    t = io.open(os.path.join(REPO, 'verify', 'matchlab_ver01', 'MatchLab_template.txt'), encoding='utf-8').read(); out = []
    for n in FROM_MATCHLAB:
        m = re.search(r'((?:^//[^\n]*\n)*)^mk%s\(.*?^END;' % n, t, re.S | re.M); out.append(m.group(0).replace('mk', 'ey'))
    c = '\n\n'.join(out)
    for a, b in (('that the defendant left the sample', 'that the suspect is the right person'), ('pcW = 1 for the defendant, 0 for anyone else', 'pcW = 1 for the right person, 0 for anyone else')):
        if a not in c: sys.exit('not in MatchLab: ' + a)
        c = c.replace(a, b)
    return c


def signs(line):
    """the signs in quoted text as the program's variables; a comment keeps to ASCII"""
    def one(m):
        parts = re.split('([%s])' % ''.join(VARS), m.group(0)[1:-1])
        return ' + '.join(VARS[p] if p in VARS else '"%s"' % p for p in parts if p) or '""'
    return re.sub(r'"[^"]*"', one, line) if any(c in line for c in VARS) else line


def build():
    t = io.open(os.path.join(HERE, 'EyewitnessLab_template.txt'), encoding='utf-8').read()
    h = io.open(os.path.join(HERE, 'helpers_PhotoGramLab_beta_ver02.txt'), encoding='utf-8').read().strip('\n').replace('hj', 'ey')
    sl = lambda k: '{' + ',\n    '.join('"%s"' % s[k] for s in ST) + '}'
    for k, v in (('@@HELPERS\n', h + '\n'), ('@@MATCHLAB\n', matchlab_code() + '\n'), ('@@STUDIES\n', studies_code() + '\n'), ('@@HELP\n', help_code() + '\n'), ('@@QUIZ\n', quiz_code() + '\n'), ('@@CONDITIONS', sl('conditions')), ('@@NAMES', sl('name'))):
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
