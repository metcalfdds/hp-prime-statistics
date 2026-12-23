"""pk.py -- exact, counted replacements on a program (round 129).

The old version comes from the folder named in the environment variable OLD, or, when OLD is not set, from commit 44681d2 of
this repository (main on 22 December 2026, after pull request 135)."""
import re, os, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
class Prg:
    def __init__(s, name, old, base='44681d2', d='programs', repo=REPO):
        s.name = name; s.old = old; s.d = d; f = '%s_beta_ver%02d.txt' % (name, old)
        if os.environ.get('OLD'): b = open(os.path.join(os.environ['OLD'], f), 'rb').read()
        else: b = subprocess.run(['git', '-C', repo, 'show', '%s:%s/%s' % (base, d, f)], capture_output=True, check=True).stdout
        s.t = b.decode('utf-8'); s.nl = '\r\n' if '\r\n' in s.t else '\n'; s.t = s.t.replace('\r\n', '\n')
    def r(s, a, b, n=1):
        c = s.t.count(a)
        if c != n: sys.exit('%s: %d found, %d wanted: %s' % (s.name, c, n, a[:110]))
        s.t = s.t.replace(a, b)
    def head(s, text):
        "the change note in front of the newest one"
        a = '\n// beta ver%02d (' % s.old
        if s.t.count(a) != 1: sys.exit('%s: head %d' % (s.name, s.t.count(a)))
        s.t = s.t.replace(a, '\n' + text.rstrip('\n') + a)
    def save(s):
        "the version in the header comment, wherever it stands in the first lines"
        h, k = re.subn(r'(?m)^(// [A-Z0-9 ]+ - beta ver)\d\d', lambda m: m[1] + '%02d' % (s.old + 1), s.t[:2500], count=1)
        if k != 1: sys.exit(s.name + ': no version in the header')
        s.t = h + s.t[2500:]; f = '%s_beta_ver%02d.txt' % (s.name, s.old + 1)
        open(os.path.join(REPO, s.d, f), 'w', encoding='utf-8', newline='').write(s.t.replace('\n', s.nl)); print(f, len(s.t.split('\n')), 'lines')

def credit_page(px, app, cases, black='#000000h', gray=None, mag=None, blue=None, grn=None, orng=None, lorn=None, foot=None, wait=None, res='the results', first='any key or tap = '):
    """The PPL text of the routine <px>HPPg(hpI), the page of HP's example hpI: the book, the answer that HP printed, what the
    program works out now, and what there is to see.  cases: a list of (title, [book lines], [HP's answer, 1 or 2 lines],
    [PPL expressions of the program's lines], [note lines]).  Text in single quotes becomes a PPL string; a line that begins with
    = is a PPL expression."""
    f = lambda v: v[1:] if v.startswith('=') else '"' + v + '"'
    c = lambda n, d: n or px + d
    o = ['%sHPPg(hpI)' % px, 'BEGIN', '  LOCAL hpT, hpB, hpA, hpN, hpR, hpJ;', '  LOCAL hpY, hpW;', '  hpT := ""; hpB := {}; hpA := {}; hpN := {}; hpR := {};', '  hpW := "The data and the printed answer are Hewlett-Packard\'s.";']
    for i, k in enumerate(cases):
        t, b, a, r, n = k[:5]; o.append('  IF hpI == %d THEN' % (i + 1)); o.append('    hpT := %s;' % f(t))
        for v, z in (('hpB', b), ('hpA', a), ('hpR', r), ('hpN', n)): o.append('    %s := {%s};' % (v, (',\n      ' if v != 'hpA' else ', ').join(f(q) for q in z)))
        if len(k) > 5: o.append('    hpW := %s;' % f(k[5]))
        o.append('  END;')
    L = lambda v, col: '  FOR hpJ FROM 1 TO SIZE(%s) DO TEXTOUT_P(%s(hpJ), G1, 12, hpY, 1, %s, 298); hpY := hpY + 13; END;' % (v, v, col)
    o += ['  DIMGROB_P(G1, 320, 240, #FFFFFFh);', '  RECT_P(G1, 4, 4, 315, 235, %s, %s);' % (c(orng, 'ORNG'), c(lorn, 'LORN')), '  TEXTOUT_P("HP\'s example: " + hpT, G1, 12, 8, 2, %s, 296);' % c(blue, 'BLUE'), '  hpY := 28;', L('hpB', black), '  hpY := hpY + 4;',
          '  TEXTOUT_P("HP printed:", G1, 12, hpY, 1, %s, 298); hpY := hpY + 13;' % c(gray, 'GRAY'), L('hpA', c(mag, 'MAG')), '  hpY := hpY + 4;', '  TEXTOUT_P("%s works out:", G1, 12, hpY, 1, %s, 298); hpY := hpY + 13;' % (app, c(gray, 'GRAY')), L('hpR', c(blue, 'BLUE')), '  hpY := hpY + 4;', L('hpN', c(grn, 'GRN')),
          '  TEXTOUT_P(hpW, G1, 12, 204, 1, %s, 298);' % c(gray, 'GRAY'), '  TEXTOUT_P("%s%s", G1, 12, 220, 1, %s, 298);' % (first, res, c(foot, 'FOOT')), '  BLIT_P(G0, 0, 0, G1);', '  %s();' % c(wait, 'WaitAny'), 'END;']
    return '\n'.join(o) + '\n'
