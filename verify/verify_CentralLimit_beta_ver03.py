#!/usr/bin/env python3
"""verify_CentralLimit_beta_ver03.py -- checks CentralLimit beta ver03 (14 Dec 2026, round 85).

Roger, 14 Dec 2026: "that first line pragma needs to go!!!!!"; "CentralLimit is an app, and it kept going to Symb view
when started, I took out that first line and now it starts on the right Splash screen"; "In Central Limit I notice on
the plots there's not a way to go back...we need a soft key to exit the plot or go back"; "I mean the plots the app
does from its own menu--can't get out of them".

  B  the build: verify/round85/make_centrallimit_ver03.py, run on beta ver02 (from git), gives this file byte for byte.
  T  the text: the pragma line is gone and every other program of programs/ keeps it; beside the header's comments,
     the code differs from beta ver02 only in the two new routines, the menu's two lines, one file-level variable and
     the line that draws the Numeric view when the dashboard is left.
  H  the harness: the menu's two plots call STARTVIEW(1, 1) and then draw Pop, Means, Back and "Esc = back" on G0;
     Means is grey until there are means; Pop and Means (taps and Left / Right) switch; Back, Esc and a tap on Back
     return to the dashboard, which goes on; the dashboard, left after a plot, calls STARTVIEW(2, 1) once, and not
     when no plot was shown; with no population the plot says so and the dashboard goes on.
  P  the paths that did not change: START() and Plot() give beta ver02's screens, boxes and STARTVIEW calls.
  M  the monkey: random use of the dashboard (cltVDash()) ends OK in every run, and directed runs that start on each
     plot of the menu end OK and stood on the page.  Each run gets 120 s: the harness draws a sample of 100 members
     2,000 times slowly (one directed run took 29.3 s, and 30 s had been the limit).
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source and a compiled block.
Run from verify/ or the repository's root.   python3 verify_CentralLimit_beta_ver03.py [RUNS=300]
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
from ppl_run_v3e import Harness, KEY, ACCEPT  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
NAME, OLDNAME = 'CentralLimit_beta_ver03', 'CentralLimit_beta_ver02'
NEW = os.path.join('programs', NAME + '.txt')
SRC = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:700]) if (detail != '' and not ok) else ''))
    if ok:
        NPASS[0] += 1
    else:
        FAIL.append(name)


def old_text():
    """beta ver02, from the newest commit that holds it"""
    rel = 'programs/%s.txt' % OLDNAME
    commits = subprocess.run(['git', 'log', '--format=%H', '--', rel], capture_output=True, text=True).stdout.split()
    for c in commits + [c + '^' for c in commits]:
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], capture_output=True)
        if r.returncode == 0:
            return r.stdout.decode('utf-8')
    return None


OLD = old_text()
print('=== CentralLimit beta ver03 against beta ver02 (from git: %s)' % ('found' if OLD else 'NOT FOUND'))
if not OLD:
    check('beta ver02 found in git', False)
    sys.exit(1)

# ---------------------------------------------------------------- B. the build
tmp = tempfile.mkdtemp()
os.makedirs(os.path.join(tmp, 'programs'))
io.open(os.path.join(tmp, 'programs', OLDNAME + '.txt'), 'w', encoding='utf-8', newline='\n').write(OLD)
r = subprocess.run([sys.executable, os.path.join(REPO, 'verify', 'round85', 'make_centrallimit_ver03.py')],
                   cwd=tmp, capture_output=True, text=True)
built = os.path.join(tmp, 'programs', NAME + '.txt')
check('B  the build script, run on beta ver02, gives programs/%s.txt byte for byte (%s)' % (NAME, r.stdout.strip()),
      r.returncode == 0 and os.path.exists(built) and open(built, 'rb').read() == open(NEW, 'rb').read(),
      r.stderr[-300:])
shutil.rmtree(tmp, ignore_errors=True)

# ---------------------------------------------------------------- T. the text
PRAGMA = '#pragma mode( separator(.,;) integer(h32) )'
check('T1 the file has no "#pragma" line', not any(l.strip().startswith('#pragma') for l in SRC.split('\n')))
others = [f for f in sorted(os.listdir('programs')) if f.endswith('.txt') and not f.startswith('CentralLimit_')]
without = [f for f in others if not io.open(os.path.join('programs', f), encoding='utf-8').readline().replace(' ', '')
           .startswith('#pragmamode(separator(.,;)integer(h32))')]
check('T2 each of the other %d programs of programs/ still begins with the pragma line' % len(others),
      len(others) == 63 and not without, without)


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
rem_code = [l for l in rem if code(l)]
add_code = [l for l in add if code(l)]
OLD_IN = [l for l in ol if 'IF INPUT({cpA, ' in l or 'IF INPUT({arR}, ' in l]
NEW_IN = [l for l in nl if 'IF INPUT({{cpA,[0]}' in l or 'IF INPUT({{arR,[0]}}, ' in l]
TYPED = [o.replace('{cpA, cpB, cpN}', '{{cpA,[0]}, {cpB,[0]}, {cpN,[0]}}').replace('{cpA, cpN}', '{{cpA,[0]}, {cpN,[0]}}')
         .replace('{arR}', '{{arR,[0]}}') for o in OLD_IN]
check('T3a the six forms\' fields are typed {name,[0]} (a number only), and each form is otherwise the same line',
      len(OLD_IN) == 6 and TYPED == NEW_IN, (OLD_IN, NEW_IN))
WANT_REM = [PRAGMA] + OLD_IN + ['  IF mnI == 6 THEN cltPlot := 1; cltBuiltin(); RETURN 0; END;',
                                '  IF mnI == 7 THEN cltPlot := 2; cltBuiltin(); RETURN 0; END;']
check('T3 the code lines that left are the pragma line, the six forms\' first lines and the menu\'s two old plot '
      'lines, and nothing else', rem_code == WANT_REM, rem_code)
i0 = nl.index('cltPgBtns(pbW)')
i1 = [k for k in range(nl.index('cltPlotPg(pgW)'), len(nl)) if nl[k] == 'END;'][0]
block = [l for l in nl[i0:i1 + 1] if code(l)]
extra = ['LOCAL cltPlSn := 0;', '  IF mnI == 6 THEN cltPlotPg(1); END;', '  IF mnI == 7 THEN cltPlotPg(2); END;',
         '  IF cltPlSn THEN cltPlSn := 0; STARTVIEW(2, 1); END;'] + NEW_IN
check('T4 the code lines that came are the two new routines (%d lines), the menu\'s two new lines, the file-level '
      'variable cltPlSn, the line that draws the Numeric view and the six typed forms, and nothing else' % len(block),
      sorted(add_code) == sorted(block + extra), [l for l in add_code if l not in block + extra])
check('T5 the header names beta ver03 and has its entry; the install step names the copy CentralLimit_beta_ver03',
      '// CENTRALLIMIT - beta ver03' in SRC and '// beta ver03 (14 Dec 2026): Round 85:' in SRC
      and 'name the copy  CentralLimit_beta_ver03 ,' in SRC and 'Base App: Statistics 1Var' in SRC)
def cs(lines):
    q = re.findall(r'"([^"\n]*)"', '\n'.join(l for l in lines if code(l)))
    return sorted(x for x in q if re.search(r'\bchances?\b|\bshares?\b', x, re.I))


check('T6 no new text on the screen says "chance" or "share" (round 81\'s rule; the verb kept by round 81 stays)',
      cs(nl) == cs(ol), (cs(nl), cs(ol)))

# ---------------------------------------------------------------- H. the harness


def harness():
    h = Harness(NEW, idle_key=4, home_minus=True)
    return h


def sv(h):
    """the STARTVIEW calls of the run, in order"""
    return [tuple(int(x) for x in a) for c, a in h.log if c == 'STARTVIEW']


def g0_texts_after_last_plot(h):
    """the texts drawn on G0 after the last STARTVIEW(1, 1)"""
    k = max([i for i, (c, a) in enumerate(h.log) if c == 'STARTVIEW' and int(a[0]) == 1] or [-1])
    out = []
    for c, a in h.log[k + 1:]:
        if c == 'TEXTOUT_P' and len(a) > 1 and getattr(a[1], 'name', '') == 'G0':
            out.append(a[0])
    return out


def g0_rects_after_last_plot(h):
    k = max([i for i, (c, a) in enumerate(h.log) if c == 'STARTVIEW' and int(a[0]) == 1] or [-1])
    out = []
    for c, a in h.log[k + 1:]:
        if c == 'RECT_P' and len(a) > 1 and getattr(a[0], 'name', '') == 'G0':
            out.append(tuple(int(x) for x in a[1:]))
    return out


def new_pop(h, shape=1):
    """cltVDash with no population asks for one first: a shape, and its form as it stands"""
    h.choose(shape).answer(ACCEPT)


# H1: no population yet: menu 6 says so (beta ver02's box) and the dashboard goes on
h = harness()
h.press('Enter').choose(6)
h.press('Esc')
h.call('cltDashLoop')                            # the dashboard itself, with no population
boxes = [m.text for m in h.msgboxes]
check('H1 with no population, the menu\'s Plot population says "Choose a population first (View menu)." and the '
      'dashboard goes on; no STARTVIEW', any('Choose a population first' in b for b in boxes) and sv(h) == []
      and h.error is None and sum(1 for p in h.pages if p.has('No population yet')) >= 2,
      (boxes, sv(h), h.error))

# H2: a population, then Plot population: the Prime's plot, the buttons, Means grey, a tap on Means does nothing,
#     a tap on Back returns; Esc leaves the dashboard, and the Numeric view is drawn once
h = harness()
new_pop(h, 1)
h.press('Enter').choose(6)
h.tap(80, 229, lift=True)                        # Means: no means yet
h.tap(293, 229, lift=True)                       # Back
h.press('Esc')                                   # leave the dashboard
h.call('cltVDash')
s = sv(h)
txt = g0_texts_after_last_plot(h)
rects = g0_rects_after_last_plot(h)
check('H2 Plot population: STARTVIEW(1, 1), then Pop, Means, Back and "Esc = back" drawn on G0', (1, 1) in s
      and all(t in txt for t in ('Pop', 'Means', 'Back', 'Esc = back')), (s, txt))
pop_btn = [r for r in rects if r[:4] == (1, 220, 51, 239)]
mean_btn = [r for r in rects if r[:4] == (54, 220, 104, 239)]
check('H3 on the population, Pop is tinted (#EBF2FF) and Means is grey (#A0A0A0) while there are no means',
      pop_btn and pop_btn[-1][5] == 0xEBF2FF and mean_btn and mean_btn[-1][4] == 0xA0A0A0, (pop_btn, mean_btn))
check('H4 the tap on the grey Means changed nothing: the population was drawn twice, and never the means',
      s.count((1, 1)) == 2 and all(getattr(h, 'error', None) is None for _ in [0]), s)
check('H5 Back returned to the dashboard, which went on, and leaving it drew the Numeric view once: STARTVIEW(2, 1)',
      s[-1] == (2, 1) and s.count((2, 1)) == 1 and h.error is None
      and any(p.has('Esc = quit') for p in h.pages), (s, h.error))

# H6: samples, then Plot sample means; taps on Pop and Means, Left and Right, then Esc; leave
h = harness()
new_pop(h, 3)
h.press('Enter').choose(1)                       # Draw new samples
h.press('Enter').choose(7)                       # Plot sample means
h.tap(26, 229, lift=True)                        # Pop
h.tap(80, 229, lift=True)                        # Means
h.press('Left', 'Right', 'Esc')                  # population, means, back to the dashboard
h.press('Esc')                                   # leave the dashboard
h.call('cltVDash')
s = sv(h)
plots = [c for c in s if c == (1, 1)]
check('H6 Plot sample means with means: five plots (means, Pop, Means, Left, Right), then Esc back to the '
      'dashboard, then the Numeric view once', len(plots) == 5 and s[-1] == (2, 1) and s.count((2, 1)) == 1
      and h.error is None, (s, h.error))
# which histogram each plot showed: CHECK(1) or CHECK(2) just before each STARTVIEW(1, 1)
shown = []
last = None
for c, a in h.log:
    if c == 'CHECK':
        last = int(a[0])
    if c == 'STARTVIEW' and int(a[0]) == 1:
        shown.append(last)
check('H7 the histograms shown were means, population, means, population, means (CHECK(2) / CHECK(1))',
      shown == [2, 1, 2, 1, 2], shown)
rects = g0_rects_after_last_plot(h)
mean_btn = [r for r in rects if r[:4] == (54, 220, 104, 239)]
check('H8 on the means, Means is tinted (#FAEBFA) and magenta (#C800C8)', mean_btn and mean_btn[-1][4] == 0xC800C8
      and mean_btn[-1][5] == 0xFAEBFA, mean_btn)

# H9: no plot: the dashboard left with Esc draws no Numeric view (as beta ver02)
h = harness()
new_pop(h, 2)
h.press('Esc')
h.call('cltVDash')
check('H9 the dashboard left without a plot calls no STARTVIEW, as beta ver02', sv(h) == [] and h.error is None, sv(h))

# H10: a tap on the plot above the buttons does nothing; Menu's Leave after a plot draws the Numeric view
h = harness()
new_pop(h, 1)
h.press('Enter').choose(6)
h.tap(160, 100, lift=True)                       # on the histogram: nothing
h.press('Esc')                                   # back
h.press('Enter').choose(12)                      # Leave
h.call('cltVDash')
s = sv(h)
check('H10 a tap on the histogram changes nothing (the page is drawn again, the same); the menu\'s Leave after a '
      'plot draws the Numeric view once', s == [(1, 1), (1, 1), (2, 1)] and h.error is None, (s, h.error))

# ---------------------------------------------------------------- P. the paths that did not change


def run_old_new(call, keys):
    out = []
    for txt in (OLD, SRC):
        p = os.path.join(tempfile.mkdtemp(), 'x.txt')
        io.open(p, 'w', encoding='utf-8').write(txt)
        h = Harness(p, idle_key=4, home_minus=True)
        for k in keys:
            h.press(k)
        h.call(call)
        out.append(([pg.lines() for pg in h.pages], [m.text for m in h.msgboxes], sv(h), h.error))
    return out


for call, keys in (('START', ['Enter']), ('Plot', [])):
    a, b = run_old_new(call, keys)
    check('P  %s(): the same pages, boxes and STARTVIEW calls as beta ver02' % call, a == b, (a[2:], b[2:]))

# ---------------------------------------------------------------- M. the monkey
mk = os.path.join('verify', 'round85', 'mk')
os.makedirs(mk, exist_ok=True)
r = subprocess.run([sys.executable, 'tools/monkey_v1b.py', NEW, 'cltVDash()', '--runs', str(RUNS), '--writes', 'D',
                    '--seconds', '120'],
                   capture_output=True, text=True)
tail = r.stdout.strip().split('\n')[-12:]
io.open(os.path.join(mk, 'monkey_cltVDash.txt'), 'w', encoding='utf-8').write(r.stdout + r.stderr)
tally = dict((a, int(b)) for a, b in re.findall(r'^  ([A-Z]+) +(\d+)$', r.stdout, re.M))
check('M1 the monkey, %d runs from cltVDash() (the app writes D1 and D2: --writes D): every run ends OK (%s)'
      % (RUNS, tally), tally == {'OK': RUNS}, '\n'.join(tail))
for which, pick, rx in ((6, 'Plot population', 'Esc = back'), (7, 'Plot sample means', 'Esc = back')):
    out = os.path.join(mk, 'directed_%d.jsonl' % which)
    if os.path.exists(out):
        os.remove(out)
    lead = "[('key', 'Enter'), ('choose', 4), ('choose', 3), ('input', 'ACCEPT'), ('key', 'Enter'), ('choose', 1), " \
           "('key', 'Enter'), ('choose', %d)]" % which
    r = subprocess.run([sys.executable, 'tools/monkey_directed_v1.py', NEW, 'cltVDash()', str(850 + which), '0',
                        str(max(40, RUNS // 5)), out, '--lead', lead, '--reach', rx, '--writes', 'D',
                        '--seconds', '120'],
                       capture_output=True, text=True)
    rows = [json.loads(l) for l in io.open(out, encoding='utf-8')] if os.path.exists(out) else []
    verd = {}
    for row in rows:
        verd[row['verdict']] = verd.get(row['verdict'], 0) + 1
    reached = sum(1 for row in rows if row.get('reached', 0) > 0)
    check('M%d directed runs that start on the menu\'s %s: every run ends OK and stood on the page (%s; %d of %d '
          'reached)' % (which - 4, pick, verd, reached, len(rows)),
          rows and verd.get('OK', 0) == len(rows) and reached == len(rows), r.stdout[-400:] + r.stderr[-300:])

# ---------------------------------------------------------------- K. the checked file
z = os.path.join('verify', 'round85', 'checked', NAME + '_checked.zip')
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

print('\n%d PASS, %d FAIL' % (NPASS[0], len(FAIL)))
sys.exit(1 if FAIL else 0)
