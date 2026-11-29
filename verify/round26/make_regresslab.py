#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_regresslab.py -- round 26 (29 Nov 2026): builds candidates/RegressLab_beta_ver01.txt from its three template
parts (verify/round26/RegressLab_template_part1..3.txt), the fleet's small helpers (taken word for word from
candidates/BayesLab_beta_ver01.txt and renamed from by... to rg...), and the three examples' data, which are written
here from their sources and never typed (CLAUDE.md: a table a program needs is written by its build script):
  1 Galileo's ramp      verify/round26/galileo_drake1978.csv (Drake 1978, through Dickey and Arnold 1995)
  2 stack loss          statsmodels.datasets.stackloss (Brownlee 1965; public domain)
  3 state crime 2009    statsmodels.datasets.statecrime (Statistical Abstract and ACS 2009; public domain); the
                        column 'white' is not used, and the spaces at the end of three states' names there
                        ('Kansas ', 'Kentucky ', 'Montana ') are taken off.

    python3 verify/round26/make_regresslab.py
"""
import io, os, re, sys, csv, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT = os.environ.get('REGRESSLAB_OUT') or os.path.join(ROOT, 'candidates', 'RegressLab_beta_ver01.txt')   # REGRESSLAB_OUT: the verify script's S10 builds a copy elsewhere
SRC_BY = io.open(os.path.join(ROOT, 'candidates', 'BayesLab_beta_ver01.txt'), encoding='utf-8').read()
HELPERS = ['byCm', 'byF', 'byT', 'byP', 'byCl', 'byNW', 'byNice', 'byDrain', 'byAfter', 'byWaitAny', 'byPE',
           'byPage', 'byLn', 'byPgEnd']


def routine(name):
    """the routine's head line to its closing END; at the start of a line, with the comment lines just above it"""
    lines = SRC_BY.split('\n')
    i = next(k for k, l in enumerate(lines) if re.match(r'%s\(' % name, l))
    j = next(k for k in range(i + 1, len(lines)) if lines[k] == 'END;')
    a = i
    while a > 0 and lines[a - 1].startswith('//'): a -= 1
    return '\n'.join(lines[a:j + 1])


def rename(text):
    return re.sub(r'\bby([A-Z][A-Za-z0-9]*)', r'rg\1', text)


def nums(vals, per=10, indent='    '):
    vs = ['%.10g' % v for v in vals]
    rows = [', '.join(vs[k:k + per]) for k in range(0, len(vs), per)]
    return ('{' + (',\n' + indent + ' ').join(rows) + '}')


def strs(vals, per=4, indent='    '):
    vs = ['"%s"' % v for v in vals]
    rows = [', '.join(vs[k:k + per]) for k in range(0, len(vs), per)]
    return ('{' + (',\n' + indent + ' ').join(rows) + '}')


def exdata():
    import statsmodels.datasets as SD
    rows = [r for r in csv.reader(l for l in io.open(os.path.join(HERE, 'galileo_drake1978.csv'), encoding='utf-8') if not l.startswith('#'))]
    gal = [(float(a), float(b)) for a, b in rows[1:]]
    sl = SD.stackloss.load_pandas().data
    sc = SD.statecrime.load_pandas().data
    out = []
    out.append('''  IF lxI == 1 THEN
    // Galileo's ramp: a ball released at height H on a ramp set above
    // the floor, and the horizontal distance D that it travelled, both
    // in punti, Galileo's own unit.  Drake, Galileo at Work (1978),
    // as published by Dickey and Arnold (1995), Journal of Statistics
    // Education.  The cubic earns its place; the quartic does not.
    rgMode := 1; rgDeg := 1; rgK := 1;
    rgY := %s;
    lxA := %s;
    rgNm := {"height"}; rgYN := "distance"; rgLab := {}; lxIn := {1};
    rgSrc := "Galileo's ramp (Drake 1978), in punti:  n = %d";
  END;''' % (nums([d for h, d in gal]), nums([h for h, d in gal]), len(gal)))
    out.append('''  IF lxI == 2 THEN
    // Stack loss: 21 days of a plant that oxidises ammonia to nitric
    // acid.  y is 10 times the percentage of the ammonia that escapes
    // unabsorbed; air is the rate of operation (air flow), water the
    // cooling water's temperature and acid the acid's concentration.
    // Brownlee, Statistical Theory and Methodology in Science and
    // Engineering, 2nd edition (1965); public domain.
    rgMode := 2; rgDeg := 1; rgK := 3;
    rgY := %s;
    lxA := %s;
    lxB := %s;
    lxC := %s;
    rgNm := {"air", "water", "acid"}; rgYN := "stack loss"; rgLab := {}; lxIn := {1, 1, 1};
    rgSrc := "Stack loss (Brownlee 1965):  n = %d days";
  END;''' % (nums(sl.STACKLOSS), nums(sl.AIRFLOW), nums(sl.WATERTEMP), nums(sl.ACIDCONC), len(sl)))
    out.append('''  IF lxI == 3 THEN
    // Violent crime in the 50 states and the District of Columbia,
    // 2009: violent crimes per 100,000 people (murder, forcible rape,
    // robbery and aggravated assault; Illinois and Minnesota without
    // forcible rape), from the Statistical Abstract of the United
    // States.  poverty: the percentage below the poverty line; single:
    // the percentage of family households headed by a single parent
    // (the 2009 American Community Survey); urban: the percentage living
    // in urbanized areas (2010 Census); hs_grad: the percentage with a
    // high school education or more.  Public domain.  The model starts
    // with poverty alone.
    rgMode := 2; rgDeg := 1; rgK := 4;
    rgY := %s;
    lxA := %s;
    lxB := %s;
    lxC := %s;
    lxD := %s;
    rgNm := {"poverty", "single", "urban", "hs_grad"}; rgYN := "violent"; lxIn := {1, 0, 0, 0};
    rgLab := %s;
    rgSrc := "Violent crimes per 100,000, by state, 2009:  n = %d";
  END;''' % (nums(sc.violent), nums(sc.poverty), nums(sc.single), nums(sc.urban), nums(sc.hs_grad), strs([s.strip() for s in sc.index]), len(sc)))
    return '\n'.join(out)


s = ''.join(io.open(os.path.join(HERE, 'RegressLab_template_part%d.txt' % k), encoding='utf-8').read() for k in (1, 2, 3))
for h in HELPERS:
    tag = '@@%s@@' % h
    if s.count(tag) != 1: sys.exit('BUILD STOPPED: %s appears %d times' % (tag, s.count(tag)))
    s = s.replace(tag, rename(routine(h)))
if s.count('@@EXDATA@@') != 1: sys.exit('BUILD STOPPED: @@EXDATA@@')
s = s.replace('@@EXDATA@@', exdata())
left = re.findall(r'@@\w+@@', s)
if left: sys.exit('BUILD STOPPED: placeholders left: %s' % left)
if re.search(r'\bby[A-Z]', s): sys.exit('BUILD STOPPED: a by... name is left: %s' % re.findall(r'\bby[A-Z]\w*', s)[:5])
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(s)
print('wrote %s: %d lines' % (os.path.relpath(OUT, ROOT), len(s.split('\n'))))
