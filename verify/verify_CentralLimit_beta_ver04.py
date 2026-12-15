#!/usr/bin/env python3
"""verify_CentralLimit_beta_ver04.py -- checks CentralLimit beta ver04 (14 Dec 2026, round 86).

Round 85's random use found that a very small or very large number typed into a population's form stops the app
(beta ver03 and beta ver02 alike): beta ver04 gives the app the fleet's limits (round 10), refuses a D1 that it cannot
draw, and makes room for long numbers in three places.

  B  the build: verify/round86/make_centrallimit_ver04.py, run on beta ver03 (from git), gives this file byte for byte.
  T  the text: no pragma line; the code lines that left and came are exactly the ones listed; the header; no new
     "chance" or "share"; every new help line fits its form (316 px at font 3) and every new message box its five lines.
  H  the harness: each form refuses each kind of number outside its range with its own sentence, and the population
     does not change; the ends of each range are taken; Cancel on each form changes nothing; a D1 that the app cannot
     draw is refused with its sentence, at the dashboard's start and from the shape menu, and one at the ends of what
     it can draw is taken; the axis labels, the box that a held bar opens and the square-root law page at the ends of
     the ranges.
  P  the paths that did not change: with the book's own populations, every page, box and STARTVIEW call is beta
     ver03's, and so are START() and Plot().
  D  the sweep (verify/round86/clt_sweep.py) at the ends of the ranges, read with the glyph widths measured on the
     Virtual Calculator: no text over another, off the screen, past the edge of its box or across the law page's
     y-axis, and no run that stops.
  M  the monkey: 300 random runs, 200 with odd lists in D1 and D2, and directed runs on the menu's two plots, every
     one ending OK.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source and a compiled block.
Run from the repository's root or from verify/.   python3 verify/verify_CentralLimit_beta_ver04.py [RUNS=300]
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
import zipfile

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(REPO, 'verify', 'round81'))
from ppl_run_v3e import Harness, ACCEPT, CANCEL  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import msgbox_fit_v1  # noqa: E402
from fit import width  # noqa: E402

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
NAME, OLDNAME = 'CentralLimit_beta_ver04', 'CentralLimit_beta_ver03'
NEW = os.path.join('programs', NAME + '.txt')
SRC = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''),
          flush=True)
    if ok:
        NPASS[0] += 1
    else:
        FAIL.append(name)


def old_text():
    """beta ver03, from the newest commit that holds it"""
    rel = 'programs/%s.txt' % OLDNAME
    commits = subprocess.run(['git', 'log', '--format=%H', '--', rel], capture_output=True, text=True).stdout.split()
    for c in commits + [c + '^' for c in commits]:
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], capture_output=True)
        if r.returncode == 0:
            return r.stdout.decode('utf-8')
    return None


OLD = old_text()
print('=== CentralLimit beta ver04 against beta ver03 (from git: %s)' % ('found' if OLD else 'NOT FOUND'))
if not OLD:
    check('beta ver03 found in git', False)
    sys.exit(1)
TMP = tempfile.mkdtemp()
OLDP = os.path.join(TMP, OLDNAME + '.txt')
io.open(OLDP, 'w', encoding='utf-8', newline='\n').write(OLD)

# ---------------------------------------------------------------- B. the build
b = tempfile.mkdtemp()
os.makedirs(os.path.join(b, 'programs'))
io.open(os.path.join(b, 'programs', OLDNAME + '.txt'), 'w', encoding='utf-8', newline='\n').write(OLD)
r = subprocess.run([sys.executable, os.path.join(REPO, 'verify', 'round86', 'make_centrallimit_ver04.py')],
                   cwd=b, capture_output=True, text=True)
built = os.path.join(b, 'programs', NAME + '.txt')
check('B  the build script, run on beta ver03, gives programs/%s.txt byte for byte (%s)' % (NAME, r.stdout.strip()),
      r.returncode == 0 and os.path.exists(built) and open(built, 'rb').read() == open(NEW, 'rb').read(),
      r.stderr[-300:])
shutil.rmtree(b, ignore_errors=True)

# ---------------------------------------------------------------- T. the text
check('T1 the file has no "#pragma" line, as beta ver03',
      not any(l.strip().startswith('#pragma') for l in SRC.split('\n')) and SRC.startswith('\n//'))


def code(line):
    s = line.strip()
    return s != '' and not s.startswith('//')


import difflib  # noqa: E402
ol, nl = OLD.split('\n'), SRC.split('\n')
rem, add = [], []
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, ol, nl, autojunk=False).get_opcodes():
    if op in ('replace', 'delete'):
        rem += ol[a0:a1]
    if op in ('replace', 'insert'):
        add += nl[b0:b1]
rem_code = sorted(l.strip() for l in rem if code(l))
add_code = sorted(l.strip() for l in add if code(l))
WANT_REM = sorted(l.strip() for l in '''  LOCAL rcN;
  LOCAL tdH, tdCol, tdTop, tdHt, tdBox;
  IF cltTipX > 160 THEN tdX := cltTipX - 162; END;
  tdX := MAX(4, MIN(166, tdX));
  RECT_P(G1, tdX, tdBox, tdX + 150, tdBox + 40, #FF4500h, #FFF0DCh);
    TEXTOUT_P(cltCm(dsStr), G1, MAX(0, MIN(319 - 6*SIZE(dsStr), dsX0 - 3*SIZE(dsStr))), cB2+4, 1, #5A5A5Ah);
      {"Smallest possible value", "Largest possible value", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpB > cpA THEN cpOk := 1; ELSE MSGBOX("Highest must be larger than lowest."); END;
      {"Center of the bell", "Spread; must be positive", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpB > 0 THEN cpOk := 1; ELSE MSGBOX("σ must be positive."); END;
      {"Average value; must be positive", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpA > 0 THEN cpOk := 1; ELSE MSGBOX("The mean must be positive."); END;
      {"Probability of success per try, between 0 and 1", "How many members, 20 to 3,000"}) == 1 THEN
      IF cpA > 0 AND cpA < 1 THEN cpOk := 1; ELSE MSGBOX("p must be between 0 and 1."); END;
      {"Center of the left hump (each hump has SD 1)", "Center of the right hump", "How many members, 20 to 3,000"}) == 1 THEN
      cpOk := 1;'''.split('\n'))
check('T2 the code lines that left are the five forms\' help lines and checks, the axis label\'s line, the box\'s '
      'place and size, and two LOCAL lines that grew, and nothing else (%d lines)' % len(rem_code),
      rem_code == WANT_REM, ([l for l in rem_code if l not in WANT_REM], [l for l in WANT_REM if l not in rem_code]))
i0 = nl.index('cltDataMsg()')
i1 = [k for k in range(i0, len(nl)) if nl[k] == 'END;'][0]
routine = [l.strip() for l in nl[i0:i1 + 1] if code(l)]
WANT_ADD_OTHER = '''LOCAL rcN, rcM;
rcM := cltDataMsg();
IF DIM(rcM) > 0 THEN MSGBOX(rcM); cltPop := 0; RETURN 0; END;
LOCAL tdH, tdCol, tdTop, tdHt, tdBox, tdBw;
tdBw := MAX(150, 8 + 6*SIZE(tdS1));
IF cltTipX > 160 THEN tdX := cltTipX - 12 - tdBw; END;
tdX := MAX(4, MIN(316 - tdBw, tdX));
RECT_P(G1, tdX, tdBox, tdX + tdBw, tdBox + 40, #FF4500h, #FFF0DCh);
dsXs := -10;                                    // beta ver04: where the last label drawn ends
dsX1 := MAX(0, MIN(319 - 6*SIZE(dsStr), dsX0 - 3*SIZE(dsStr)));
IF dsX1 >= dsXs + 4 THEN
TEXTOUT_P(cltCm(dsStr), G1, dsX1, cB2+4, 1, #5A5A5Ah);
dsXs := dsX1 + 6*SIZE(dsStr);
END;
LOCAL cpM;
RETURN 0;
END;
cpM := cltDataMsg();
IF DIM(cpM) > 0 THEN
MSGBOX(cpM);
IF cltPop > 0 THEN cltMade := 0; D2 := {}; END;
cltPop := 0;
{"Smallest possible value, -10,000 to 10,000", "Largest possible value, -10,000 to 10,000", "How many members, 20 to 3,000"}) == 1 THEN
CASE
IF cpA < -10000 OR cpA > 10000 THEN MSGBOX("Lowest must be from -10,000 to 10,000, so the population did not change."); END;
IF cpB < -10000 OR cpB > 10000 THEN MSGBOX("Highest must be from -10,000 to 10,000, so the population did not change."); END;
IF cpB - cpA < 0.01 THEN MSGBOX("Highest must be at least 0.01 larger than lowest, so the population did not change."); END;
DEFAULT cpOk := 1;
END;
{"Center of the bell, -10,000 to 10,000", "Spread, from 0.01 to 1,000", "How many members, 20 to 3,000"}) == 1 THEN
CASE
IF cpA < -10000 OR cpA > 10000 THEN MSGBOX("μ must be from -10,000 to 10,000, so the population did not change."); END;
IF cpB < 0.01 OR cpB > 1000 THEN MSGBOX("σ must be from 0.01 to 1,000, so the population did not change."); END;
DEFAULT cpOk := 1;
END;
{"Average value, from 0.01 to 1,000", "How many members, 20 to 3,000"}) == 1 THEN
IF cpA >= 0.01 AND cpA <= 1000 THEN cpOk := 1; ELSE MSGBOX("The mean must be from 0.01 to 1,000, so the population did not change."); END;
{"Probability of success per try, 0.001 to 0.999", "How many members, 20 to 3,000"}) == 1 THEN
IF cpA >= 0.001 AND cpA <= 0.999 THEN cpOk := 1; ELSE MSGBOX("p must be from 0.001 to 0.999, so the population did not change."); END;
{"Center of hump 1 (SD 1), -10,000 to 10,000", "Center of hump 2 (SD 1), -10,000 to 10,000", "How many members, 20 to 3,000"}) == 1 THEN
CASE
IF cpA < -10000 OR cpA > 10000 THEN MSGBOX("Hump 1 must be from -10,000 to 10,000, so the population did not change."); END;
IF cpB < -10000 OR cpB > 10000 THEN MSGBOX("Hump 2 must be from -10,000 to 10,000, so the population did not change."); END;
DEFAULT cpOk := 1;
END;
lwStr := cltCm(STRING(FLOOR(lwYm/lwStp + 0.001)*lwStp, 2, lwDec));
lwL := MAX(34, 6*SIZE(lwStr) + 4);'''.split('\n')
want_add = sorted(routine + WANT_ADD_OTHER)
check('T3 the code lines that came are the new routine cltDataMsg (%d lines), its two calls, the forms\' new help '
      'lines and checks, the axis labels\' test, the box\'s width, the law page\'s margin, and nothing else'
      % len(routine), add_code == want_add,
      ([l for l in add_code if l not in want_add], [l for l in want_add if l not in add_code]))
check('T4 the header names beta ver04 and has its entry; both ways of installing name CentralLimit_beta_ver04',
      '// CENTRALLIMIT - beta ver04' in SRC and '// beta ver04 (14 Dec 2026): Round 86:' in SRC
      and 'name the copy  CentralLimit_beta_ver04 ,' in SRC and '//   CentralLimit_beta_ver04.hpappdir (in the app' in SRC)


def quoted(lines):
    return re.findall(r'"([^"\n]*)"', '\n'.join(l for l in lines if code(l)))


def cs(lines):
    return sorted(x for x in quoted(lines) if re.search(r'\bchances?\b|\bshares?\b', x, re.I))


check('T5 no new text on the screen says "chance" or "share" (round 81\'s rule)', cs(nl) == cs(ol), (cs(nl), cs(ol)))
HELPS = re.findall(r'\{("[^"]*"(?:, "[^"]*")*)\}\) == 1 THEN', SRC)
helps = [x for grp in HELPS for x in re.findall(r'"([^"]*)"', grp)]
wide = [(x, width(x, 3)) for x in helps if width(x, 3) > 316]
check('T6 every help line of the six forms fits the form: at most 316 px at the glyph widths of font 3 (%d lines, the '
      'widest %d px)' % (len(helps), max(width(x, 3) for x in helps)), len(helps) == 14 and not wide, (len(helps), wide))
new_boxes = [x for x in quoted(add) if 'population did not change' in x or x.startswith(('D1 holds', 'The numbers in D1'))]
long_boxes = [(x, len(msgbox_fit_v1.box_lines(x))) for x in new_boxes if len(msgbox_fit_v1.box_lines(x)) > 5]
check('T7 each of the %d new refusal sentences takes five lines of its message box at most (the widest takes %d)'
      % (len(new_boxes), max(len(msgbox_fit_v1.box_lines(x)) for x in new_boxes)),
      len(new_boxes) == 11 and not long_boxes, long_boxes)

# ---------------------------------------------------------------- H. the harness


def harness(prog=NEW, data=None):
    return Harness(prog, idle_key=4, home_minus=True, app_data=data)


def boxes(h):
    return [m.text for m in h.msgboxes]


FORMS = {1: ('cpA', 'cpB'), 2: ('cpA', 'cpB'), 3: ('cpA',), 4: ('cpA',), 5: ('cpA', 'cpB')}
GOOD = {1: {'cpA': 0, 'cpB': 10}, 2: {'cpA': 50, 'cpB': 10}, 3: {'cpA': 5}, 4: {'cpA': 0.3}, 5: {'cpA': 2, 'cpB': 8}}
REFUSE = [
    (1, {'cpA': -10000.5}, 'Lowest must be from -10,000 to 10,000'),
    (1, {'cpA': -10001, 'cpB': 0}, 'Lowest must be from -10,000 to 10,000'),
    (1, {'cpB': 10000.5}, 'Highest must be from -10,000 to 10,000'),
    (1, {'cpA': 0, 'cpB': 1E300}, 'Highest must be from -10,000 to 10,000'),
    (1, {'cpA': 5, 'cpB': 5.005}, 'Highest must be at least 0.01 larger than lowest'),
    (1, {'cpA': 5, 'cpB': 5}, 'Highest must be at least 0.01 larger than lowest'),
    (1, {'cpA': 5, 'cpB': 4}, 'Highest must be at least 0.01 larger than lowest'),
    (2, {'cpA': 10001}, 'μ must be from -10,000 to 10,000'),
    (2, {'cpA': -1E300}, 'μ must be from -10,000 to 10,000'),
    (2, {'cpB': 0.0099}, 'σ must be from 0.01 to 1,000'),
    (2, {'cpB': 1000.5}, 'σ must be from 0.01 to 1,000'),
    (2, {'cpB': 0}, 'σ must be from 0.01 to 1,000'),
    (2, {'cpB': -3}, 'σ must be from 0.01 to 1,000'),
    (2, {'cpB': 1E-300}, 'σ must be from 0.01 to 1,000'),
    (3, {'cpA': 1E-300}, 'The mean must be from 0.01 to 1,000'),
    (3, {'cpA': 1E300}, 'The mean must be from 0.01 to 1,000'),
    (3, {'cpA': 0.0099}, 'The mean must be from 0.01 to 1,000'),
    (3, {'cpA': 1000.1}, 'The mean must be from 0.01 to 1,000'),
    (3, {'cpA': 0}, 'The mean must be from 0.01 to 1,000'),
    (4, {'cpA': 0.0009}, 'p must be from 0.001 to 0.999'),
    (4, {'cpA': 0.9991}, 'p must be from 0.001 to 0.999'),
    (4, {'cpA': 0}, 'p must be from 0.001 to 0.999'),
    (4, {'cpA': 1}, 'p must be from 0.001 to 0.999'),
    (4, {'cpA': 1E-300}, 'p must be from 0.001 to 0.999'),
    (5, {'cpA': 10000.5}, 'Hump 1 must be from -10,000 to 10,000'),
    (5, {'cpA': -1E300}, 'Hump 1 must be from -10,000 to 10,000'),
    (5, {'cpB': -10000.5}, 'Hump 2 must be from -10,000 to 10,000'),
]
bad = []
for shape, vals, msg in REFUSE:
    form = dict(GOOD[shape])
    form.update(vals)
    h = harness()
    h.choose(shape).answer(form)
    h.call('cltVDash')                             # no population yet: the form, refused, and the app goes back
    bx = boxes(h)
    if not (len(bx) == 1 and bx[0].startswith(msg) and bx[0].endswith('so the population did not change.')
            and h.globals_['cltPop'] == 0 and h.error is None):
        bad.append((shape, vals, bx, h.globals_['cltPop'], h.error))
check('H1 each form refuses each kind of number outside its range with the sentence of the rule broken, and no '
      'population is made (%d forms filled in)' % len(REFUSE), not bad, bad)

# H2: with a population on show, a refused form leaves it as it was: D1, the shape and the dashboard
h = harness()
h.choose(2).answer(GOOD[2])                       # a normal population
h.press('Enter').choose(4)                        # New population ...
h.choose(3).answer({'cpA': 1E-300})               # ... exponential, mean 1E-300: refused
h.press('Esc')
h.call('cltVDash')
d1_after = list(h.globals_['D1'])
h2 = harness()
h2.choose(2).answer(GOOD[2])
h2.press('Esc')
h2.call('cltVDash')
check('H2 with a normal population on show, an exponential mean of 1E-300 is refused, and the population, D1 and the '
      'dashboard stay as they were', h.error is None and h.globals_['cltPop'] == 2 and d1_after == list(h2.globals_['D1'])
      and boxes(h) == ['The mean must be from 0.01 to 1,000, so the population did not change.']
      and h.pages[-1].lines() == h2.pages[-1].lines(), (h.error, boxes(h), h.globals_['cltPop']))

# H3: the ends of each range are taken
ENDS = [(1, {'cpA': -10000, 'cpB': 10000}), (1, {'cpA': 0, 'cpB': 0.01}), (1, {'cpA': 9999.99, 'cpB': 10000}),
        (2, {'cpA': -10000, 'cpB': 0.01}), (2, {'cpA': 10000, 'cpB': 1000}), (3, {'cpA': 0.01}), (3, {'cpA': 1000}),
        (4, {'cpA': 0.001}), (4, {'cpA': 0.999}), (5, {'cpA': -10000, 'cpB': 10000}), (5, {'cpA': 10000, 'cpB': 10000})]
bad = []
for shape, vals in ENDS:
    form = dict(GOOD[shape])
    form.update(vals)
    h = harness()
    h.choose(shape).answer(form)
    h.press('Esc')
    h.call('cltVDash')
    if boxes(h) or h.globals_['cltPop'] != shape or h.error is not None:
        bad.append((shape, vals, boxes(h), h.error))
check('H3 the ends of every range are taken: a population is made, with no box (%d forms)' % len(ENDS), not bad, bad)

# H4: Cancel on each form: nothing is made, no box, no error
bad = []
for shape in (1, 2, 3, 4, 5):
    h = harness()
    h.choose(shape).answer(CANCEL)
    h.call('cltVDash')
    if boxes(h) or h.globals_['cltPop'] != 0 or h.error is not None:
        bad.append((shape, boxes(h), h.error))
check('H4 Cancel on each of the five forms makes nothing and says nothing', not bad, bad)

# H5: D1 that the app cannot draw, at the dashboard's start: the box, no population, and the shape menu next
MSG_BIG = 'D1 holds a number outside the range -100,000 to 100,000, which the app cannot draw. Divide every number in ' \
          'D1 by 1,000 (a larger unit), and try again.'
MSG_CLOSE = 'The numbers in D1 are too close together for the app to draw: their SD is under 0.001. Multiply every ' \
            'number in D1 by 1,000 (a smaller unit), and try again.'
DATA_BAD = [([1.0, 2.0, 100000.5], MSG_BIG), ([-100001.0, 5.0], MSG_BIG), ([1E300, 1.0, 2.0], MSG_BIG),
            ([-1E300, 1E300], MSG_BIG), ([5.0, 5.0001, 5.0002], MSG_CLOSE), ([0.0, 0.0, 0.0, 0.0015], MSG_CLOSE),
            ([1E-300, 2E-300, 3E-300], MSG_CLOSE)]
bad = []
for data, msg in DATA_BAD:
    h = harness(data={'D1': data})
    h.choose(0)                                   # the shape menu that follows: Esc
    h.call('cltVDash')
    if boxes(h) != [msg] or h.globals_['cltPop'] != 0 or h.error is not None or \
            not any('Population shape' in c.title for c in h.chooses):
        bad.append((data[:3], boxes(h), h.globals_['cltPop'], h.error))
check('H5 a D1 that the app cannot draw is refused when the dashboard starts, with the sentence of the rule broken; '
      'there is no population, and the shape menu comes next (%d lists, numbers up to 1E300 among them)'
      % len(DATA_BAD), not bad, bad)

# H6: the same from the shape menu, "My own data, already in D1", while a population and its means are on show
h = harness()
h.choose(1).answer(GOOD[1])                       # a uniform population
h.press('Enter').choose(1)                        # samples: means in D2
h.call('cltVDash')
made_before = h.globals_['cltMade']
h.globals_['D1'] = [1.0, 2.0, 3.0, 250000.0]      # the student changes D1 (as in the Num view)
h.choose(6)
r6 = h.call('cltChoosePop')
check('H6 "My own data, already in D1" with a number of 250,000 in D1: the box, no population, and the old means '
      'gone with the old population (D2 empty)', r6 == 0 and boxes(h)[-1] == MSG_BIG and h.globals_['cltPop'] == 0
      and h.globals_['cltMade'] == 0 and list(h.globals_['D2']) == [] and made_before > 0 and h.error is None,
      (r6, boxes(h)[-1:], h.globals_['cltPop'], made_before))

# H7: a D1 at the ends of what the app can draw is taken, and every page is drawn
DATA_OK = [[-100000.0, 100000.0] * 10, [100000 - 0.0042 + 0.00012 * (k % 35) for k in range(210)],
           [5.0] * 20, [1E-300] * 5, [34.0, 36.0, 41.0, 29.0, 62.0, 58.0, 8.0, 11.0, 15.0, 37.0, 39.0, 66.0]]
bad = []
for data in DATA_OK:
    h = harness(data={'D1': data})
    h.press('Enter').choose(2, 10)                # n = 100
    h.press('Enter').choose(8)                    # the square-root law page
    h.press('Esc')
    h.call('cltVDash')
    if boxes(h) or h.globals_['cltPop'] != 6 or h.error is not None:
        bad.append((data[:2], boxes(h), h.error))
check('H7 a D1 at the ends of what the app can draw is taken (-100,000 and 100,000; an SD just above 0.001 near '
      '100,000; all equal; all equal to 1E-300; twelve ages), and the dashboard, samples of 100 and the law page are drawn', not bad, bad)


def axis_labels(h):
    """the labels of the dashboard's last drawing of its shared axis: (x, text)"""
    out, page = [], []
    for c, a in h.log:
        if c == 'DIMGROB_P':
            page = []
        if c == 'TEXTOUT_P' and len(a) > 4 and float(a[3]) == 170.0 and int(a[4]) == 1:
            page.append((float(a[2]), str(a[0])))
        if c == 'BLIT_P' and page:
            out = page
    return out


# H8: the axis at mu = -10,000, sigma = 0.01: labels apart; at the book's normal population, beta ver03's labels
h = harness()
h.choose(2).answer({'cpA': -10000, 'cpB': 0.01, 'cpN': 500})
h.press('Enter').choose(2, 10)
h.call('cltVDash')
labs = axis_labels(h)
apart = all(labs[i][0] + width(labs[i][1], 1) < labs[i + 1][0] for i in range(len(labs) - 1))
check('H8 at mu = -10,000 and sigma = 0.01, the axis labels left on the dashboard do not touch (%s)'
      % ', '.join(t for _, t in labs), len(labs) >= 3 and apart, labs)
same = []
for prog in (NEW, OLDP):
    h = harness(prog)
    h.choose(2).answer(GOOD[2])
    h.press('Enter').choose(2, 10)
    h.call('cltVDash')
    same.append(axis_labels(h))
check('H9 at the book\'s normal population (mu = 50, sigma = 10) the axis labels are beta ver03\'s, text for text and '
      'place for place', same[0] == same[1] and len(same[0]) >= 3, same)


def tip_box(prog, form_shape, form, tip, x):
    h = harness(prog)
    h.choose(form_shape).answer(form)
    h.press('Enter').choose(2, 10)
    h.call('cltVDash')
    g = h.globals_
    c = list(g['cltPCnt'] if tip == 1 else g['cltMCnt'])
    g['cltTip'] = float(tip)
    g['cltTipB'] = float(c.index(max(c)) + 1)
    g['cltTipX'] = float(x)
    n0 = len(h.log)
    h.call('cltDash', 0)
    # the box: 40 px high, its top 13 px below a panel's top (y 29 or 109); the Menu button has the same fill
    rects = [r for r in (tuple(float(v) for v in a[1:5]) for c, a in h.log[n0:] if c == 'RECT_P' and len(a) > 6
                         and int(a[6]) == 0xFFF0DC) if r[3] - r[1] == 40 and r[1] in (29.0, 109.0)]
    texts = [(float(a[2]), str(a[0])) for c, a in h.log[n0:] if c == 'TEXTOUT_P' and rects
             and float(a[2]) == rects[-1][0] + 4 and rects[-1][1] <= float(a[3]) <= rects[-1][3]]
    return rects[-1] if rects else None, texts


bad = []
for shape, form in ((1, GOOD[1]), (2, GOOD[2]), (3, GOOD[3]), (4, GOOD[4]), (5, GOOD[5])):
    for tip in (1, 2):
        for x in (40, 280):
            a, b_ = tip_box(NEW, shape, form, tip, x), tip_box(OLDP, shape, form, tip, x)
            if a != b_ or a[0] is None or len(a[1]) != 3 or a[0][2] - a[0][0] != 150:
                bad.append((shape, tip, x, a, b_))
check('H10 with the book\'s five populations, the box that a held bar opens is beta ver03\'s: 150 px wide, in the '
      'same place, with the same three lines (20 boxes)', not bad, bad)
bad = []
for shape, form in ((2, {'cpA': -10000, 'cpB': 0.01, 'cpN': 500}), (1, {'cpA': -10000, 'cpB': -9999.99, 'cpN': 500}),
                    (2, {'cpA': 10000, 'cpB': 1000, 'cpN': 3000})):
    for tip in (1, 2):
        for x in (40, 280):
            rect, texts = tip_box(NEW, shape, form, tip, x)
            if rect is None or rect[0] < 4 or rect[2] > 316 or any(tx + width(t, 1) > rect[2] - 2 for tx, t in texts) \
                    or len(texts) != 3:
                bad.append((shape, form, tip, x, rect, texts))
check('H11 at the ends of the ranges the box is as wide as its first line needs, stays on the screen, and holds its '
      'three lines (12 boxes)', not bad, bad)


def law_axis(prog, shape, form):
    """the x of the law page's y-axis and the labels to its left: [(x, text)]"""
    h = harness(prog)
    h.choose(shape).answer(form)
    h.press('Enter').choose(2, 10)
    h.press('Enter').choose(8)
    h.press('Esc')
    h.call('cltVDash')
    axis, labs, page = None, [], []
    for c, a in h.log:
        if c == 'DIMGROB_P':
            page = []
        if c == 'TEXTOUT_P' and len(a) > 4:
            page.append((float(a[2]), float(a[3]), str(a[0])))
        if c == 'LINE_P' and float(a[2]) == 30 and float(a[4]) == 176 and float(a[1]) == float(a[3]):
            axis = float(a[1])
            labs = [(x, t) for x, y, t in page if 20 <= y <= 176 and x < axis]
    return axis, labs


bad = []
for shape, form in ((1, GOOD[1]), (2, GOOD[2]), (3, GOOD[3]), (4, GOOD[4]), (5, GOOD[5])):
    a, b_ = law_axis(NEW, shape, form), law_axis(OLDP, shape, form)
    if a != b_ or a[0] != 34:
        bad.append((shape, a, b_))
check('H12 with the book\'s five populations, the square-root law page\'s y-axis stands at x = 34 with beta ver03\'s '
      'labels', not bad, bad)
bad = []
for shape, form in ((5, {'cpA': -10000, 'cpB': 10000, 'cpN': 500}), (2, {'cpA': 0, 'cpB': 0.01, 'cpN': 20}),
                    (1, {'cpA': 0, 'cpB': 0.01, 'cpN': 500})):
    axis, labs = law_axis(NEW, shape, form)
    if axis is None or not labs or any(x + width(t, 1) > axis - 1 for x, t in labs) or any(x < 0 for x, _ in labs):
        bad.append((shape, form, axis, labs))
check('H13 at the ends of the ranges every label of the law page\'s y-axis ends before the axis, which moves right '
      'when a label needs it', not bad, bad)

# ---------------------------------------------------------------- P. the paths that did not change


def sv(h):
    return [tuple(int(x) for x in a) for c, a in h.log if c == 'STARTVIEW']


def run_both(call, script):
    out = []
    for prog in (OLDP, NEW):
        h = harness(prog)
        script(h)
        try:
            h.call(call)
        except Exception:  # noqa: BLE001
            pass
        out.append(([pg.lines() for pg in h.pages], boxes(h), sv(h), str(h.error)))
    return out


def book(shape):
    def s(h):
        h.choose(shape).answer(GOOD[shape])
        for k in (1, 2, 4, 10):
            h.press('Enter').choose(2, k)             # n = 1, 4, 16, 100
        h.press('Enter').choose(8)                    # the law page
        h.press('Esc')
        h.press('Enter').choose(6)                    # Plot population, then Means, then Back
        h.tap(80, 229, lift=True)
        h.tap(293, 229, lift=True)
        h.press('Up', 'Down')                         # one sample watched, one at once
    return s


diff = []
for shape in (1, 2, 3, 4, 5):
    a, b_ = run_both('cltVDash', book(shape))
    if a != b_:
        diff.append((shape, [i for i in range(min(len(a[0]), len(b_[0]))) if a[0][i] != b_[0][i]][:3], a[1:], b_[1:]))
check('P1 with each of the book\'s five populations (n = 1, 4, 16 and 100, the law page, the menu\'s plot with Means '
      'and Back, one sample watched and one at once), every page, box and STARTVIEW call is beta ver03\'s', not diff,
      diff)
for call, keys in (('START', ['Enter']), ('Plot', [])):
    def s(h, keys=keys):
        for k in keys:
            h.press(k)
    a, b_ = run_both(call, s)
    check('P2 %s(): the same pages, boxes and STARTVIEW calls as beta ver03' % call, a == b_, (a[1:], b_[1:]))

# ---------------------------------------------------------------- D. the sweep at the ends of the ranges
sweep_out = os.path.join('verify', 'round86', 'clt_sweep_output.json')
r = subprocess.run([sys.executable, os.path.join('verify', 'round86', 'clt_sweep.py'), NEW, OLDP, '--json', sweep_out],
                   capture_output=True, text=True)
io.open(os.path.join('verify', 'round86', 'clt_sweep_output.txt'), 'w', encoding='utf-8').write(
    r.stdout.replace(OLDP, 'beta ver03 (from git)') + r.stderr)
res = json.load(io.open(sweep_out, encoding='utf-8')) if os.path.exists(sweep_out) else {}
newf = dict((k, v['findings']) for k, v in res.get('new', {}).items())
oldf = dict((k, v['findings']) for k, v in res.get('old', {}).items())
# The law page's "100", under the end of its x-axis, and its "n", beside that end, share 2 or 3 px of their ink boxes on
# every population, in beta ver03 as here (the boxes are 10 px high; the glyphs are shorter): a layout of beta 2 that
# this round leaves alone, because the book's screens of the law page show it.
KNOWN = ['O', '100', 'n', 'cltLaw']
found = [(k, f) for k, v in newf.items() for f in v if list(f) != KNOWN]
known_new = [k for k, v in newf.items() if KNOWN in [list(f) for f in v]]
known_not_old = [k for k in known_new if KNOWN not in [list(f) for f in oldf.get(k, [])]]
check('D1 the sweep, %d populations at the ends of the ranges (typed and in D1): beta ver04 draws every page with no '
      'text over another, off the screen, past its box or across the law page\'s y-axis, and no run stops, but for '
      'the law page\'s "100" beside its "n" (%d populations), which beta ver03 has with each of them'
      % (len(newf), len(known_new)), len(newf) >= 50 and not found and not known_not_old, (found[:12], known_not_old))
oldn = sum(1 for v in oldf.values() for f in v if list(f) != KNOWN)
check('D2 beta ver03, with the same populations, had %d other findings, in %d of them' %
      (oldn, sum(1 for v in oldf.values() if [f for f in v if list(f) != KNOWN])), len(oldf) == len(newf) and oldn > 0)
newboxes = [(k, v['boxes']) for k, v in res.get('new', {}).items() if v['boxes']]
check('D3 none of those populations, all inside the ranges, is refused', not newboxes, newboxes)

# ---------------------------------------------------------------- M. the monkey
mk = os.path.join('verify', 'round86', 'mk')
os.makedirs(mk, exist_ok=True)
for tag, extra, n in (('M1', [], RUNS), ('M2', ['--lists', '--seed', '3'], max(100, (RUNS * 2) // 3))):
    r = subprocess.run([sys.executable, 'tools/monkey_v1b.py', NEW, 'cltVDash()', '--runs', str(n), '--writes', 'D',
                        '--seconds', '120'] + extra, capture_output=True, text=True)
    io.open(os.path.join(mk, 'monkey_cltVDash%s.txt' % ('_lists' if extra else '')), 'w', encoding='utf-8').write(
        r.stdout + r.stderr)
    tally = dict((a, int(b_)) for a, b_ in re.findall(r'^  ([A-Z]+) +(\d+)$', r.stdout, re.M))
    check('%s the monkey, %d runs from cltVDash()%s: every run ends OK (%s)'
          % (tag, n, ' with odd lists in D1 and D2 (--lists)' if extra else '', tally), tally == {'OK': n},
          '\n'.join(r.stdout.strip().split('\n')[-8:]))
for which, pick in ((6, 'Plot population'), (7, 'Plot sample means')):
    out = os.path.join(mk, 'directed_%d.jsonl' % which)
    if os.path.exists(out):
        os.remove(out)
    lead = "[('key', 'Enter'), ('choose', 4), ('choose', 3), ('input', 'ACCEPT'), ('key', 'Enter'), ('choose', 1), " \
           "('key', 'Enter'), ('choose', %d)]" % which
    r = subprocess.run([sys.executable, 'tools/monkey_directed_v1.py', NEW, 'cltVDash()', str(860 + which), '0',
                        str(max(40, RUNS // 5)), out, '--lead', lead, '--reach', 'Esc = back', '--writes', 'D',
                        '--seconds', '120'], capture_output=True, text=True)
    rows = [json.loads(l) for l in io.open(out, encoding='utf-8')] if os.path.exists(out) else []
    verd = {}
    for row in rows:
        verd[row['verdict']] = verd.get(row['verdict'], 0) + 1
    reached = sum(1 for row in rows if row.get('reached', 0) > 0)
    check('M%d directed runs that start on the menu\'s %s: every run ends OK and stood on the page (%s; %d of %d '
          'reached)' % (which - 3, pick, verd, reached, len(rows)),
          rows and verd.get('OK', 0) == len(rows) and reached == len(rows), r.stdout[-400:] + r.stderr[-300:])

# ---------------------------------------------------------------- K. the checked file
z = os.path.join('verify', 'round86', 'checked', NAME + '_checked.zip')
if os.path.exists(z):
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as P  # noqa: E402
    with zipfile.ZipFile(z) as zz:
        data = zz.read('%s.hpappdir/%s.hpappprgm' % (NAME, NAME))
    text, _, start, end = P.read(data)
    check('K  the checked file holds this source and a compiled block (%s)' % z,
          P.normalize_source(text).rstrip() == P.normalize_source(SRC).rstrip() and P.has_compiled_block(data, start))
else:
    print('INFO K  no checked file yet (%s): the Virtual Calculator\'s Check comes after this script' % z)

shutil.rmtree(TMP, ignore_errors=True)
print('\n%d PASS, %d FAIL' % (NPASS[0], len(FAIL)))
sys.exit(1 if FAIL else 0)
