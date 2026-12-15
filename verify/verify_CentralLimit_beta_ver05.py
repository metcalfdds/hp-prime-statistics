#!/usr/bin/env python3
"""verify_CentralLimit_beta_ver05.py -- checks CentralLimit beta ver05 (15 Dec 2026, round 88).

Roger, 15 Dec 2026, 09:18: an app dragged onto his G1 or G2 by the Connectivity Kit "starts on the Symb page again",
and "we need a simple way to load this app because students just won't do this".  Asked how to go on, he chose "Make it
an ordinary program".  Beta ver05 is one: it loads like the other 63 and runs from the Program Catalog.

  B  the build: verify/round88/make_centrallimit_ver05.py, run on beta ver04 (from git), gives this file byte for byte.
  T  the text: the "#pragma mode" line first, as in every other program; no START, Plot, RESET, VIEW, STARTVIEW or plot
     setting of the Statistics 1Var app is left; D2 is never named, and D1 only read, by cltDataMsg and item 6 of the
     shape menu; the code lines that left and came are exactly the ones listed; the header; no new "chance" or
     "share"; every new message box fits its five lines, every new line of the opening page and the help its room,
     and the line returned to the Program Catalog its box of five lines at its widest.
  H  the harness: CentralLimit() runs the opening page, the shape menu and the dashboard; each form's refusals and
     limits are beta ver04's, and a refused or cancelled form still leads to the dashboard; the student's D1 and D2
     are never written; "My own data, already in D1" copies a D1 it can draw and leaves the population on show when it
     refuses one; CLT_POP and CLT_MEANS hold the population and the means on the way out; the second run keeps the
     population; the two full-screen plots: their buttons, keys and box, their axes, and their bars against the counts.
  P  the paths that did not change: with the book's five populations every page of the dashboard, the square-root law
     page and every box are beta ver04's, page for page (beta ver04 run from its View menu's CLT dashboard).
  D  the sweep (verify/round88/clt_sweep88.py) at the ends of the ranges, with the two full-screen plots, read with the
     glyph widths measured on the Virtual Calculator: no text over another, off the screen, past its box or across a
     y-axis, and no run that stops.
  M  the monkey: 300 random runs from CentralLimit() and 200 with odd lists in D1 and D2, every one ending OK, with no
     Home variable changed (the program writes none now), and directed runs on the menu's two plots.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source and a compiled block.
Run from the repository's root or from verify/.   python3 verify/verify_CentralLimit_beta_ver05.py [RUNS=300]
"""
import difflib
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
from ppl_run_v3e import Harness, ACCEPT, CANCEL  # noqa: E402,F401
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import msgbox_fit_v1  # noqa: E402
from fit import width  # noqa: E402

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
NAME, OLDNAME = 'CentralLimit_beta_ver05', 'CentralLimit_beta_ver04'
NEW = os.path.join('programs', NAME + '.txt')
SRC = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]
XB = chr(57344)


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''),
          flush=True)
    if ok:
        NPASS[0] += 1
    else:
        FAIL.append(name)


def old_text():
    """beta ver04, from the newest commit that holds it"""
    rel = 'programs/%s.txt' % OLDNAME
    commits = subprocess.run(['git', 'log', '--format=%H', '--', rel], capture_output=True, text=True).stdout.split()
    for c in ['HEAD'] + commits + [c + '^' for c in commits]:
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], capture_output=True)
        if r.returncode == 0:
            return r.stdout.decode('utf-8')
    return None


OLD = old_text()
print('=== CentralLimit beta ver05 against beta ver04 (from git: %s)' % ('found' if OLD else 'NOT FOUND'))
if not OLD:
    check('beta ver04 found in git', False)
    sys.exit(1)
TMP = tempfile.mkdtemp()
OLDP = os.path.join(TMP, OLDNAME + '.txt')
io.open(OLDP, 'w', encoding='utf-8', newline='\n').write(OLD)

# ---------------------------------------------------------------- B. the build
b = tempfile.mkdtemp()
os.makedirs(os.path.join(b, 'programs'))
io.open(os.path.join(b, 'programs', OLDNAME + '.txt'), 'w', encoding='utf-8', newline='\n').write(OLD)
r = subprocess.run([sys.executable, os.path.join(REPO, 'verify', 'round88', 'make_centrallimit_ver05.py')],
                   cwd=b, capture_output=True, text=True)
built = os.path.join(b, 'programs', NAME + '.txt')
check('B  the build script, run on beta ver04, gives programs/%s.txt byte for byte (%s)' % (NAME, r.stdout.strip()),
      r.returncode == 0 and os.path.exists(built) and open(built, 'rb').read() == open(NEW, 'rb').read(),
      r.stderr[-300:])
shutil.rmtree(b, ignore_errors=True)

# ---------------------------------------------------------------- T. the text


def code(line):
    s = line.strip()
    return s != '' and not s.startswith('//')


def code_only(text):
    """each code line with its strings emptied and its comment cut off"""
    return [re.sub(r'"[^"\n]*"', '""', ln).split('//')[0] for ln in text.split('\n') if code(ln)]


check('T1 the first line is the "#pragma mode" line, as in every other program of the book',
      SRC.split('\n')[0] == '#pragma mode( separator(.,;) integer(h32) )' and OLD.startswith('\n//'))
CODE = code_only(SRC)
GONE = [r'\bSTARTVIEW\b', r'\bcltPlSn\b', r'\bcltPlot\b', r'\bcltBuiltin\b', r'^VIEW\b', r'^START\(\)',
        r'^RESET\(\)', r'^Plot\(\)', r'\bH[12]\b', r'\bHwidth\b', r'\bHm(in|ax)\b', r'\bCHECK\(', r'\bUNCHECK\(',
        r'\b[XY](min|max|tick)\b']
left = [(g, l) for g in GONE for l in CODE if re.search(g, l.strip())]
TOK = r'(?<![A-Za-z0-9_])D%d(?![A-Za-z0-9_])'
d1 = [l.strip() for l in CODE if re.search(TOK % 1, l)]
i0 = SRC.split('\n').index('cltDataMsg()')
dm = [l.strip() for l in code_only('\n'.join(SRC.split('\n')[i0:i0 + 25])) if re.search(TOK % 1, l)]
check('T2 no START, Plot, RESET, VIEW entry, STARTVIEW or plot setting of the Statistics 1Var app is left; D2 is '
      'never named in the code; D1 is named on 8 lines, only to be read: 6 of cltDataMsg, and the size and the copy '
      'of item 6 of the shape menu',
      not left and not [l for l in CODE if re.search(TOK % 2, l)] and len(d1) == 8 and len(dm) == 6
      and 'IFERR cpD := SIZE(D1); THEN cpD := 0; END;' in d1 and 'cltD1 := D1;' in d1
      and not [l for l in d1 if re.search(r'(?<![A-Za-z0-9_])D1\s*(\(\s*\w+\s*\))?\s*:=', l)], (left, d1))


def routines(text):
    """{name: [code lines]} of each routine: from its first line (name(args), EXPORT name(), VIEW ...) to its END;"""
    out, cur = {}, None
    for ln in text.split('\n'):
        m = re.match(r'^(?:EXPORT |VIEW "[^"]*", )?([A-Za-z][A-Za-z0-9_]*)\([^)]*\)\s*$', ln)
        if m and cur is None:
            cur = m.group(1)
            out[cur] = []
        if cur is not None and code(ln):
            out[cur].append(ln.strip())
        if cur is not None and ln == 'END;':
            cur = None
    return out


ol, nl = OLD.split('\n'), SRC.split('\n')
rem, add = [], []
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, ol, nl, autojunk=False).get_opcodes():
    if op in ('replace', 'delete'):
        rem += [l.strip() for l in ol[a0:a1] if code(l)]
    if op in ('replace', 'insert'):
        add += [l.strip() for l in nl[b0:b1] if code(l)]
RO, RN = routines(OLD), routines(SRC)
GONE_R = ['cltBuiltin', 'START', 'Plot', 'RESET', 'cltVDash', 'cltVPop', 'cltVSamp', 'cltVPlotP', 'cltVPlotM',
          'cltVLaw', 'cltVExact', 'cltVMgf', 'cltVHelp']
NEW_R = ['cltBx', 'cltBig', 'cltSummary']
check('T3 the routines that left are cltBuiltin, START, Plot, RESET and the nine VIEW entries; the ones that came are '
      'cltBx, cltBig and cltSummary; CentralLimit is still the one EXPORT routine',
      sorted(set(RO) - set(RN)) == sorted(GONE_R) and sorted(set(RN) - set(RO)) == sorted(NEW_R)
      and re.findall(r'^EXPORT (\w+)\(', SRC, re.M) == ['CentralLimit'], (sorted(set(RO) - set(RN)), sorted(set(RN) - set(RO))))
WANT_REM_OTHER = '''LOCAL cltK := 1, cltReps := 200, cltOver := 1, cltPlot := 1;
LOCAL cltPlSn := 0;
psN := SIZE(D1);
FOR psJ FROM 1 TO psN DO psS := psS + D1(psJ); END;
FOR psJ FROM 1 TO psN DO psQ := psQ + (D1(psJ) - cltMu)^2; END;
cltMin := cltLMin(D1);                // beta 2: a loop, not MIN(D1)
cltMax := cltLMax(D1);
cltPCnt := cltCount(D1, cltPLo, cltPW, cltPNb);
D1 := MAKELIST(0, K, 1, cltNpop, 1);
D1(mpI) := cltDraw1();
RETURN "D1 holds a number outside the range -100,000 to 100,000, which the app cannot draw. Divide every number in D1 by 1,000 (a larger unit), and try again.";
RETURN "The numbers in D1 are too close together for the app to draw: their SD is under 0.001. Multiply every number in D1 by 1,000 (a smaller unit), and try again.";
FOR msI FROM 1 TO cltMade DO msS := msS + D2(msI); END;
msQ := msQ + (D2(msI) - cltMM)^2;
msD := ABS(D2(msI) - cltMu);
D2 := MAKELIST(0, K, 1, cltReps, 1);
smT := smT + D1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
D2(smR) := smM;
cltMeanStats();                 // final numbers, computed carefully from D2
cltPlot := 2;                   // the Plot key now shows the means
LOCAL osC, osSk, osY0, osY1, osF, osH;
IFERR osC := SIZE(D2); THEN osC := -1; END;
IF cltMade == 0 OR osC <> cltMade THEN
D2 := {};
osV := D1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
D2 := CONCAT(D2, {osM});
cltPlot := 2;
MSGBOX("Put at least two numbers in column D1 first (Num view).");
IF cltPop > 0 THEN cltMade := 0; D2 := {}; END;
cltPop := 0;
cltMade := 0; D2 := {};
cltMade := 0; D2 := {};        // old sample means belong to the old population
cltPlot := 1;
RECT_P(G0, 0, 218, 319, 239, #FFFFFFh, #FFFFFFh);   // over the Prime's own bottom row
RECT_P(G0, pbX0, 220, pbX1, 239, pbE, pbF);
TEXTOUT_P(pbL, G0, pbX0 + IP((50 - 6*SIZE(pbL))/2), 224, 1, pbE);
TEXTOUT_P("Esc = back", G0, 160, 224, 1, #1E90FFh);
cltPlot := pgW;
IF cltBuiltin() == 0 THEN RETURN 1; END;     // no population: it said so
cltPlSn := 1;                                // the Prime's Plot view is now the app's view
cltPgBtns(pgW);
TEXTOUT_P("Build a population of any shape (D1).", G1, 14, 40, 2, #000000h);
TEXTOUT_P("and keep each sample's MEAN (in D2).", G1, 14, 72, 2, #000000h);
TEXTOUT_P("View menu: dashboard and settings.", G1, 14, 150, 2, #008000h);
TEXTOUT_P("Plot key: the app's own histogram.", G1, 14, 166, 2, #008000h);
TEXTOUT_P("Esc (or Menu, Leave) leaves the dashboard.", G1, 8, 206, 1, #000000h);
"Plot population (built-in)", "Plot sample means (built-in)",
IF cltPlSn THEN cltPlSn := 0; STARTVIEW(2, 1); END;'''.split('\n')
WANT_ADD_OTHER = '''#pragma mode( separator(.,;) integer(h32) )
EXPORT CLT_POP, CLT_MEANS;
LOCAL cltK := 1, cltReps := 200, cltOver := 1;
LOCAL cltD1 := {}, cltD2 := {}, cltDenEx := {};
cltDenEx := dcEx;                        // beta ver05: for cltBig
psN := SIZE(cltD1);
FOR psJ FROM 1 TO psN DO psS := psS + cltD1(psJ); END;
FOR psJ FROM 1 TO psN DO psQ := psQ + (cltD1(psJ) - cltMu)^2; END;
cltMin := cltLMin(cltD1);             // beta 2: a loop, not MIN(D1)
cltMax := cltLMax(cltD1);
cltPCnt := cltCount(cltD1, cltPLo, cltPW, cltPNb);
cltD1 := MAKELIST(0, K, 1, cltNpop, 1);
cltD1(mpI) := cltDraw1();
RETURN "D1 holds a number outside the range -100,000 to 100,000, which CentralLimit cannot draw. Divide every number in D1 by 1,000 (a larger unit), and try again.";
RETURN "The numbers in D1 are too close together for CentralLimit to draw: their SD is under 0.001. Multiply every number in D1 by 1,000 (a smaller unit), and try again.";
FOR msI FROM 1 TO cltMade DO msS := msS + cltD2(msI); END;
msQ := msQ + (cltD2(msI) - cltMM)^2;
msD := ABS(cltD2(msI) - cltMu);
cltD2 := MAKELIST(0, K, 1, cltReps, 1);
smT := smT + cltD1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
cltD2(smR) := smM;
cltMeanStats();                 // final numbers, computed carefully from cltD2
LOCAL osSk, osY0, osY1, osF, osH;
IF cltMade == 0 OR SIZE(cltD2) <> cltMade THEN
cltD2 := {};
osV := cltD1(MIN(cltNpop, 1 + IP(RANDOM*cltNpop)));
cltD2 := CONCAT(cltD2, {osM});
MSGBOX("Put at least two numbers in the list D1 first: in the Statistics 1Var app's Num view, or with DataLoad.");
cltD1 := D1;                  // beta ver05: a copy, which a later change to D1 does not touch
cltMade := 0; cltD2 := {};
cltMade := 0; cltD2 := {};     // old sample means belong to the old population
RECT_P(G1, pbX0, 220, pbX1, 239, pbE, pbF);
TEXTOUT_P(pbL, G1, pbX0 + IP((50 - 6*SIZE(pbL))/2), 224, 1, pbE);
TEXTOUT_P("Esc = back", G1, 160, 224, 1, #1E90FFh);
IF cltBig(pgW) == 0 THEN RETURN 1; END;      // no population: it said so
TEXTOUT_P("Build a population of any shape.", G1, 14, 40, 2, #000000h);
TEXTOUT_P("and keep each sample's MEAN.", G1, 14, 72, 2, #000000h);
TEXTOUT_P("Dashboard: Menu (or Enter) for settings,", G1, 14, 150, 2, #008000h);
TEXTOUT_P("plots and Help; Esc to leave the program.", G1, 14, 166, 2, #008000h);
TEXTOUT_P("Esc (or Menu, Leave) leaves CentralLimit.", G1, 8, 206, 1, #000000h);
"Plot population", "Plot sample means",'''.split('\n')
# Counted as multisets of code lines, so that where the diff happens to align a line does not matter.  The two
# routines that were written again, cltRecover and CentralLimit, count whole on both sides.
from collections import Counter  # noqa: E402
REWRITTEN = ['cltRecover', 'CentralLimit']
exp_rem = Counter([l for k in GONE_R + REWRITTEN for l in RO[k]] + WANT_REM_OTHER)
exp_add = Counter([l for k in NEW_R + REWRITTEN for l in RN[k]] + WANT_ADD_OTHER)
old_c = Counter(l.strip() for l in ol if code(l))
new_c = Counter(l.strip() for l in nl if code(l))
got_rem, got_add = old_c - new_c, new_c - old_c
check('T4 the code lines that left are those of the routines that left, of the old cltRecover and CentralLimit, and %d '
      'others; the ones that came are those of the new routines, of the new cltRecover and CentralLimit, and %d others; '
      'all are listed in this script, and nothing else changed (%d lines left, %d came)'
      % (len(WANT_REM_OTHER), len(WANT_ADD_OTHER), sum(got_rem.values()), sum(got_add.values())),
      got_rem == exp_rem - exp_add and got_add == exp_add - exp_rem,
      (list((got_rem - (exp_rem - exp_add)).elements())[:6], list(((exp_rem - exp_add) - got_rem).elements())[:6],
       list((got_add - (exp_add - exp_rem)).elements())[:6], list(((exp_add - exp_rem) - got_add).elements())[:6]))
QUOTE = ('"I have the Central Limit app running on Virtual Calculator and it seems to run ok.  But\n//   when I open the '
         'connectivity kit and just drag a copy of the app over to the G1 or G2, the app starts on the Symb\n//   page '
         'again,....then if I go back on Connectivity Kit, if I delete Central Limit and then go to the Program tab\n//   '
         'and paste the program in again, then it seems to work ok....anyway, we need a simple way to load this app\n//   '
         'because students just won\'t do this--"')
check('T5 the header names beta ver05, its entry quotes Roger\'s words of 15 Dec 2026, 09:18, exactly, and the '
      'install block names the program as the Program Catalog shows it',
      '// CENTRALLIMIT - beta ver05' in SRC and '// beta ver05 (15 Dec 2026): Round 88:' in SRC and QUOTE in SRC
      and 'move the highlight to CentralLimit_beta_ver05' in SRC and 'THIS IS AN APP' not in SRC)


def quoted(lines):
    return re.findall(r'"([^"\n]*)"', '\n'.join(l for l in lines if code(l)))


def cs(lines):
    return sorted(x for x in quoted(lines) if re.search(r'\bchances?\b|\bshares?\b', x, re.I))


check('T6 no new text on the screen says "chance" or "share" (round 81\'s rule)', cs(nl) == cs(ol), (cs(nl), cs(ol)))
BOXES = [x for x in quoted(add) if x.startswith(('D1 holds', 'The numbers in D1', 'Put at least two', 'Choose a population'))]
long_boxes = [(x, len(msgbox_fit_v1.box_lines(x))) for x in BOXES if len(msgbox_fit_v1.box_lines(x)) > 5]
check('T7 each of the %d new message boxes takes five lines at most (the widest takes %d)'
      % (len(BOXES), max(len(msgbox_fit_v1.box_lines(x)) for x in BOXES)), len(BOXES) == 4 and not long_boxes,
      long_boxes)
WELCOME = ['Build a population of any shape.', "and keep each sample's MEAN.", 'Dashboard: Menu (or Enter) for settings,',
           'plots and Help; Esc to leave the program.']
wide = [(t, width(t, 2)) for t in WELCOME if 14 + width(t, 2) > 312]
help2 = width('Esc (or Menu, Leave) leaves CentralLimit.', 1)
check('T8 the opening page\'s four new lines end inside its box (x 14 to 312 at font 2; the widest is %d px), and help '
      'page 2\'s new line fits its row (%d px from x 8, of 312)' % (max(width(t, 2) for t in WELCOME), help2),
      not wide and 8 + help2 <= 312, wide)
RET = [('Population in CLT_POP (Exponential, N = 3,000); 2,000 means of n = 100 in CLT_MEANS'),
       ('Population in CLT_POP (Data in D1, N = 10,000); 2,000 means of n = 100 in CLT_MEANS'),
       ('Population in CLT_POP (Exponential, N = 3,000); 1 mean of n = 100 in CLT_MEANS'),
       ('Population in CLT_POP (Data in D1, N = 10,000); no sample means yet'),
       ('No population was chosen.')]
rl = [(t, len(msgbox_fit_v1.returned_lines(NAME, t))) for t in RET]
check('T9 the line that CentralLimit returns, set as the Program Catalog sets it (its name with the label, then the '
      'line in quotation marks, at 180 px), takes five lines at most at its widest (%s)' % ', '.join(str(n) for _, n in rl),
      all(n <= 5 for _, n in rl), rl)

# ---------------------------------------------------------------- H. the harness


def harness(prog=NEW, data=None):
    return Harness(prog, idle_key=4, home_minus=True, app_data=data)


def boxes(h):
    return [m.text for m in h.msgboxes]


def run(script=None, data=None, prog=NEW):
    """CentralLimit() as a student runs it: a key on the opening page, then the script's answers and keys"""
    h = harness(prog, data)
    h.press('Enter')
    if script:
        script(h)
    try:
        ret = h.call('CentralLimit')
    except Exception:  # noqa: BLE001
        ret = None
    return h, ret


FORMS = {1: ('cpA', 'cpB'), 2: ('cpA', 'cpB'), 3: ('cpA',), 4: ('cpA',), 5: ('cpA', 'cpB')}
GOOD = {1: {'cpA': 0, 'cpB': 10}, 2: {'cpA': 50, 'cpB': 10}, 3: {'cpA': 5}, 4: {'cpA': 0.3}, 5: {'cpA': 2, 'cpB': 8}}
REFUSE = [
    (1, {'cpA': -10000.5}, 'Lowest must be from -10,000 to 10,000'),
    (1, {'cpB': 10000.5}, 'Highest must be from -10,000 to 10,000'),
    (1, {'cpA': 5, 'cpB': 5.005}, 'Highest must be at least 0.01 larger than lowest'),
    (2, {'cpA': -1E300}, 'μ must be from -10,000 to 10,000'),
    (2, {'cpB': 0.0099}, 'σ must be from 0.01 to 1,000'),
    (2, {'cpB': 1E-300}, 'σ must be from 0.01 to 1,000'),
    (3, {'cpA': 1E-300}, 'The mean must be from 0.01 to 1,000'),
    (3, {'cpA': 1000.1}, 'The mean must be from 0.01 to 1,000'),
    (4, {'cpA': 0}, 'p must be from 0.001 to 0.999'),
    (4, {'cpA': 0.9991}, 'p must be from 0.001 to 0.999'),
    (5, {'cpA': 10000.5}, 'Hump 1 must be from -10,000 to 10,000'),
    (5, {'cpB': -10000.5}, 'Hump 2 must be from -10,000 to 10,000'),
]
bad = []
for shape, vals, msg in REFUSE:
    form = dict(GOOD[shape])
    form.update(vals)
    h, ret = run(lambda h: h.choose(shape).answer(form))
    dash = [p for p in h.pages if any('No population yet.' in str(x) for x in p.lines())]
    if not (boxes(h) == [msg + ', so the population did not change.'] and h.globals_['cltPop'] == 0 and h.error is None
            and dash and ret == 'No population was chosen.'):
        bad.append((shape, vals, boxes(h), ret, h.error))
check('H1 at the start, each form refuses a number outside its range with the sentence of the rule broken (beta '
      'ver04\'s), makes no population, and goes on to the dashboard, which says "No population yet."; Esc there ends '
      'the program with "No population was chosen." (%d forms)' % len(REFUSE), not bad, bad)
ENDS = [(1, {'cpA': -10000, 'cpB': 10000}), (1, {'cpA': 0, 'cpB': 0.01}), (2, {'cpA': -10000, 'cpB': 0.01}),
        (2, {'cpA': 10000, 'cpB': 1000}), (3, {'cpA': 0.01}), (3, {'cpA': 1000}), (4, {'cpA': 0.001}),
        (4, {'cpA': 0.999}), (5, {'cpA': -10000, 'cpB': 10000})]
bad = []
for shape, vals in ENDS:
    form = dict(GOOD[shape])
    form.update(vals)
    h, ret = run(lambda h: h.choose(shape).answer(form))
    if boxes(h) or h.globals_['cltPop'] != shape or h.error is not None or not str(ret).startswith('Population in CLT_POP'):
        bad.append((shape, vals, boxes(h), ret, h.error))
check('H2 the ends of every range are taken: a population is made, with no box (%d forms)' % len(ENDS), not bad, bad)
bad = []
for shape in (1, 2, 3, 4, 5):
    h, ret = run(lambda h: h.choose(shape).answer(CANCEL))
    if boxes(h) or h.globals_['cltPop'] != 0 or h.error is not None or ret != 'No population was chosen.':
        bad.append((shape, boxes(h), ret, h.error))
h, ret = run(lambda h: h.choose(0))
check('H3 Cancel on each of the five forms, and Esc on the shape menu, make nothing and say nothing: the dashboard, '
      'then "No population was chosen."', not bad and not boxes(h) and ret == 'No population was chosen.'
      and h.error is None, (bad, boxes(h), ret))

# H4: the student's D1 and D2 are never written, through a whole session
D1S, D2S = [3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0, 6.0], [2.0, 7.0, 1.0, 8.0]


def session(shape):
    def s(h):
        h.choose(shape).answer(GOOD[shape])
        for k in (1, 2, 4, 10):
            h.press('Enter').choose(2, k)             # n = 1, 4, 16, 100
        h.press('Enter').choose(8)                    # the law page
        h.press('Esc')
        h.press('Enter').choose(6)                    # Plot population, then Means, then Back
        h.tap(80, 229, lift=True)
        h.tap(293, 229, lift=True)
        h.press('Enter').choose(7)                    # Plot sample means, Left, Right, Esc
        h.press('Left', 'Right', 'Esc')
        h.press('Up', 'Down')                         # one sample watched, one at once
        h.press('Enter').choose(4, 3).answer(GOOD[3])  # New population: exponential
    return s


bad = []
for shape in (1, 2, 3, 4, 5):
    h, ret = run(session(shape), data={'D1': list(D1S), 'D2': list(D2S)})
    g = h.globals_
    if list(g['D1']) != D1S or list(g['D2']) != D2S or h.error is not None:
        bad.append((shape, list(g['D1'])[:4], list(g['D2'])[:4], h.error))
check('H4 with the student\'s own numbers in D1 and D2, a whole session (each of the book\'s five populations, n = 1, '
      '4, 16 and 100, the law page, both plots with their buttons and keys, one sample watched and one at once, a new '
      'population) leaves D1 and D2 as they were', not bad, bad)

# H5: "My own data, already in D1": a D1 that cannot be drawn is refused, and the population on show stays
MSG_BIG = 'D1 holds a number outside the range -100,000 to 100,000, which CentralLimit cannot draw. Divide every ' \
          'number in D1 by 1,000 (a larger unit), and try again.'
MSG_CLOSE = 'The numbers in D1 are too close together for CentralLimit to draw: their SD is under 0.001. Multiply ' \
            'every number in D1 by 1,000 (a smaller unit), and try again.'
MSG_FEW = 'Put at least two numbers in the list D1 first: in the Statistics 1Var app\'s Num view, or with DataLoad.'
DATA_BAD = [([1.0, 2.0, 100000.5], MSG_BIG), ([-1E300, 1E300], MSG_BIG), ([5.0, 5.0001, 5.0002], MSG_CLOSE),
            ([1E-300, 2E-300, 3E-300], MSG_CLOSE), ([7.0], MSG_FEW), ([], MSG_FEW)]
bad = []
for data, msg in DATA_BAD:
    def s(h):
        h.choose(2).answer(GOOD[2])                   # a normal population
        h.press('Enter').choose(1)                    # samples
        h.press('Enter').choose(4, 6)                 # New population, My own data, already in D1: refused
    h, ret = run(s, data={'D1': list(data)})
    h2, ret2 = run(lambda h: (h.choose(2).answer(GOOD[2]), h.press('Enter').choose(1)), data={'D1': list(data)})
    g, g2 = h.globals_, h2.globals_
    if boxes(h) != [msg] or g['cltPop'] != 2 or list(g['cltD1']) != list(g2['cltD1']) or g['cltMade'] != g2['cltMade'] \
            or list(g['D1']) != list(data) or h.error is not None or ret != ret2:
        bad.append((data[:3], boxes(h), g['cltPop'], g['cltMade'], ret))
check('H5 "My own data, already in D1" with a D1 that CentralLimit cannot draw, or with fewer than two numbers, gives '
      'the box of the rule broken and leaves the population on show, its means and D1 as they were (%d lists)'
      % len(DATA_BAD), not bad, bad)

# H6: a D1 that can be drawn is copied: a later change to D1 does not touch the population
AGES = [34.0, 36.0, 41.0, 29.0, 62.0, 58.0, 8.0, 11.0, 15.0, 37.0, 39.0, 66.0]
h = harness(data={'D1': list(AGES)})
h.press('Enter').choose(6)
h.press('Esc')
r1 = h.call('CentralLimit')
pop1 = list(h.globals_['cltD1'])
h.globals_['D1'] = [1.0, 2.0]                          # the student changes D1 afterwards
h.reset_records()
h.press('Enter')
h.press('Enter').choose(2, 2)                          # the second run: n = 4, samples from the population
h.press('Esc')
r2 = h.call('CentralLimit')
g = h.globals_
check('H6 "My own data, already in D1" copies twelve ages: "Data in D1, N = 12"; the second run, after D1 was changed '
      'to two numbers, opens the dashboard with the same twelve ages (no shape menu) and samples them (%s)' % r2,
      pop1 == AGES and list(g['cltD1']) == AGES and g['cltPop'] == 6 and h.chooses[0].title == 'Central Limit'
      and g['cltMade'] > 0 and r1.startswith('Population in CLT_POP (Data in D1, N = 12)')
      and 'means of n = 4 in CLT_MEANS' in r2 and h.error is None, (r1, r2, [c.title for c in h.chooses]))

# H7: CLT_POP and CLT_MEANS on the way out, and the line returned
h, ret = run(lambda h: (h.choose(3).answer({'cpA': 5, 'cpN': 432}), h.press('Enter').choose(2, 5)))
g = h.globals_
ok7 = list(g['CLT_POP']) == list(g['cltD1']) and list(g['CLT_MEANS']) == list(g['cltD2']) and len(g['CLT_POP']) == 432 \
    and len(g['CLT_MEANS']) == g['cltMade'] > 0
h0, ret0 = run(lambda h: h.choose(0))
check('H7 on the way out CLT_POP holds the population (432 members) and CLT_MEANS the sample means (%d), and the '
      'returned line names them ("%s"); with no population both are empty lists and the line is "%s"'
      % (g['cltMade'], ret, ret0), ok7 and ret == 'Population in CLT_POP (Exponential, N = 432); %d means of n = 25 in '
      'CLT_MEANS' % g['cltMade'] and list(h0.globals_['CLT_POP']) == [] and list(h0.globals_['CLT_MEANS']) == []
      and ret0 == 'No population was chosen.', (ret, ret0))
h, ret1 = run(lambda h: (h.choose(2).answer(GOOD[2]), h.press('Down')))
check('H8 a pile of one mean (the +1 key at once) returns "1 mean of n = 1" ("%s"), and a population with no means '
      'returns "no sample means yet"' % ret1, ret1 == 'Population in CLT_POP (Normal, N = 500); 1 mean of n = 1 in CLT_MEANS'
      and run(lambda h: h.choose(2).answer(GOOD[2]))[1] == 'Population in CLT_POP (Normal, N = 500); no sample means yet',
      ret1)


def big_pages(h):
    """the full-screen plots that were shown: (which, the page's lines)"""
    out = []
    for p in h.pages:
        ls = [str(x) for x in p.lines()]
        if ls and ls[0] in ('The population', 'The sample means'):
            out.append((1 if ls[0] == 'The population' else 2, ls))
    return out


# H9: the buttons and keys of the plots: Pop, Means, Back, Left, Right, Esc
h, ret = run(lambda h: (h.choose(2).answer(GOOD[2]), h.press('Enter').choose(2, 5), h.press('Enter').choose(6),
                        h.tap(80, 229, lift=True), h.tap(27, 229, lift=True), h.press('Right', 'Left', 'Esc'),
                        h.press('Enter').choose(7), h.tap(293, 229, lift=True)))
seq = [w for w, _ in big_pages(h)]
check('H9 the plots\' buttons and keys: item 6 shows the population, Means the means, Pop the population, Right the '
      'means, Left the population, Esc the dashboard; item 7 shows the means, and Back the dashboard (%s)' % seq,
      seq == [1, 2, 1, 2, 1, 2] and h.error is None and not boxes(h), (seq, boxes(h)))
h, ret = run(lambda h: (h.choose(2).answer(GOOD[2]), h.press('Enter').choose(7), h.tap(80, 229, lift=True),
                        h.press('Esc')))
check('H10 with no sample means yet, item 7 shows the population, and Means does nothing there',
      [w for w, _ in big_pages(h)] == [1, 1] and h.error is None, [w for w, _ in big_pages(h)])
h, ret = run(lambda h: (h.choose(0), h.press('Enter').choose(6), h.press('Enter').choose(7)))
check('H11 with no population, items 6 and 7 each give one box, "Choose a population first: press Enter, and then '
      'choose New population.", and the dashboard stays', boxes(h) == ['Choose a population first: press Enter, and '
      'then choose New population.'] * 2 and not big_pages(h) and h.error is None, boxes(h))


def plot_geometry(h):
    """for each full-screen plot drawn: its y-axis x, the labels left of it, the bars, the counts, the texts"""
    out, page = [], []
    for c, a in h.log:
        if c == 'DIMGROB_P':
            page = []
        page.append((c, a))
        if c == 'BLIT_P' and any(cc == 'TEXTOUT_P' and str(aa[0]) in ('The population', 'The sample means')
                                 for cc, aa in page):
            out.append(page)
            page = []
    return out


bad = []
for shape in (1, 2, 3, 4, 5):
    h, ret = run(lambda h: (h.choose(shape).answer(GOOD[shape]), h.press('Enter').choose(2, 5),
                            h.press('Enter').choose(6), h.tap(80, 229, lift=True), h.press('Esc')))
    g = h.globals_
    for pg in plot_geometry(h):
        which = 1 if any(c == 'TEXTOUT_P' and str(a[0]) == 'The population' for c, a in pg) else 2
        axis = [float(a[1]) for c, a in pg if c == 'LINE_P' and float(a[1]) == float(a[3]) and float(a[2]) == 30
                and float(a[4]) == 172]
        labs = [(float(a[2]), str(a[0])) for c, a in pg if c == 'TEXTOUT_P' and axis and float(a[2]) < axis[0]
                and 25 <= float(a[3]) <= 172]
        bars = [tuple(float(v) for v in a[1:5]) for c, a in pg if c == 'RECT_P' and len(a) > 6 and float(a[4]) == 172]
        cnt = [v for v in (g['cltPCnt'] if which == 1 else g['cltMCnt']) if v > 0]
        top = max(1, g['cltPTop']) if which == 1 else None
        hts = [172 - y0 for (x0, y0, x1, y1) in bars]
        okh = True
        if which == 1:
            okh = all(abs(hh - max(1, int(c / top * 130 + 0.5))) < 1e-9 for hh, c in zip(hts, cnt))
        if not axis or not labs or any(x + width(t, 1) > axis[0] - 1 for x, t in labs) or len(bars) != len(cnt) \
                or min(y0 for (_x, y0, _x1, _y) in bars) < 42 or not okh:
            bad.append((shape, which, axis, labs[:3], len(bars), len(cnt), okh))
check('H12 each full-screen plot (the book\'s five populations, both plots): a y-axis at x 30 or more, every count '
      'label ending before it, one bar for each bar of counts that is not 0, no bar above y 42 (the legend\'s row), and '
      'the population\'s bars as tall as their counts on the scale (130 px for the top count)', not bad, bad)

# ---------------------------------------------------------------- P. the paths that did not change


def book(shape, ver05):
    def s(h):
        if ver05:
            h.press('Enter')                          # the opening page of beta ver05
        h.choose(shape).answer(GOOD[shape])
        for k in (1, 2, 4, 10):
            h.press('Enter').choose(2, k)             # n = 1, 4, 16, 100
        h.press('Enter').choose(8)                    # the law page
        h.press('Esc')
        h.press('Up', 'Down')                         # one sample watched, one at once
        h.press('Enter').choose(5)                    # curves off, and on again
        h.press('Enter').choose(5)
        h.press('Enter').choose(3).answer({'arR': 50})  # 50 samples
        h.press('Enter').choose(4, 0)                 # New population, then Esc on the shape menu
    return s


diff = []
for shape in (1, 2, 3, 4, 5):
    out = []
    for prog, call, v5 in ((OLDP, 'cltVDash', False), (NEW, 'CentralLimit', True)):
        h = harness(prog)
        book(shape, v5)(h)
        try:
            h.call(call)
        except Exception:  # noqa: BLE001
            pass
        pages = [[str(x) for x in pg.lines()] for pg in h.pages]
        if v5:
            pages = [p for p in pages if not (p and p[0] == 'Central Limit Theorem' and len(p) > 1
                                              and p[1].startswith('Teaching aid'))]
        out.append((pages, boxes(h), str(h.error)))
    if out[0] != out[1]:
        a, b_ = out
        diff.append((shape, len(a[0]), len(b_[0]), [i for i in range(min(len(a[0]), len(b_[0]))) if a[0][i] != b_[0][i]][:3],
                     a[1:], b_[1:]))
check('P1 with each of the book\'s five populations (n = 1, 4, 16 and 100, the law page, one sample watched and one at '
      'once, the curves off and on, 50 samples, a new population left with Esc), every page of the dashboard and the '
      'law page, and every box, is beta ver04\'s, page for page (beta ver05\'s opening page aside)', not diff, diff)

# ---------------------------------------------------------------- D. the sweep at the ends of the ranges
sweep_out = os.path.join('verify', 'round88', 'clt_sweep88_output.json')
r = subprocess.run([sys.executable, os.path.join('verify', 'round88', 'clt_sweep88.py'), NEW, OLDP, '--json', sweep_out],
                   capture_output=True, text=True)
io.open(os.path.join('verify', 'round88', 'clt_sweep88_output.txt'), 'w', encoding='utf-8').write(
    r.stdout.replace(OLDP, 'beta ver04 (from git)') + r.stderr)
res = json.load(io.open(sweep_out, encoding='utf-8')) if os.path.exists(sweep_out) else {}
newf = dict((k, v['findings']) for k, v in res.get('new', {}).items())
oldf = dict((k, v['findings']) for k, v in res.get('old', {}).items())
# The law page's "100", under the end of its x-axis, and its "n", beside that end, share 2 or 3 px of their ink boxes
# on every population (round 86 left this layout of beta 2 alone, because the book's screens of the law page show it).
KNOWN = ['O', '100', 'n', 'cltLaw']
found = [(k, f) for k, v in newf.items() for f in v if list(f) != KNOWN]
known_not_old = [k for k, v in newf.items() if KNOWN in [list(f) for f in v] and KNOWN not in [list(f) for f in oldf.get(k, [])]]
check('D1 the sweep, %d populations at the ends of the ranges (typed and in D1), each with the two full-screen plots: '
      'beta ver05 draws every page with no text over another, off the screen, past its box or across a y-axis, and no '
      'run stops, but for the law page\'s "100" beside its "n", which beta ver04 has with each of them'
      % len(newf), len(newf) >= 50 and not found and not known_not_old, (found[:12], known_not_old))
newboxes = [(k, v['boxes']) for k, v in res.get('new', {}).items() if v['boxes']]
check('D2 none of those populations, all inside the ranges, is refused', not newboxes, newboxes)

# ---------------------------------------------------------------- M. the monkey
mk = os.path.join('verify', 'round88', 'mk')
os.makedirs(mk, exist_ok=True)
for tag, extra, n in (('M1', [], RUNS), ('M2', ['--lists', '--seed', '3'], max(100, (RUNS * 2) // 3))):
    r = subprocess.run([sys.executable, 'tools/monkey_v1b.py', NEW, 'CentralLimit()', '--runs', str(n),
                        '--seconds', '120'] + extra, capture_output=True, text=True)
    io.open(os.path.join(mk, 'monkey_CentralLimit%s.txt' % ('_lists' if extra else '')), 'w', encoding='utf-8').write(
        r.stdout + r.stderr)
    tally = dict((a, int(b_)) for a, b_ in re.findall(r'^  ([A-Z]+) +(\d+)$', r.stdout, re.M))
    check('%s the monkey, %d runs from CentralLimit()%s, with no Home variable named as one the program may change: '
          'every run ends OK (%s)' % (tag, n, ' with odd lists in D1 and D2 (--lists)' if extra else '', tally),
          tally == {'OK': n}, '\n'.join(r.stdout.strip().split('\n')[-8:]))
for which, pick in ((6, 'Plot population'), (7, 'Plot sample means')):
    out = os.path.join(mk, 'directed_%d.jsonl' % which)
    if os.path.exists(out):
        os.remove(out)
    lead = "[('key', 'Enter'), ('choose', 3), ('input', 'ACCEPT'), ('key', 'Enter'), ('choose', 1), " \
           "('key', 'Enter'), ('choose', %d)]" % which
    r = subprocess.run([sys.executable, 'tools/monkey_directed_v1.py', NEW, 'CentralLimit()', str(880 + which), '0',
                        str(max(40, RUNS // 5)), out, '--lead', lead, '--reach', 'Esc = back',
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
z = os.path.join('verify', 'round88', 'checked', NAME + '_checked.zip')
if os.path.exists(z):
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as P  # noqa: E402
    with zipfile.ZipFile(z) as zz:
        data = zz.read(NAME + '.hpprgm')
    text, _, start, end = P.read(data)
    check('K  the checked file holds this source and a compiled block (%s)' % z,
          P.normalize_source(text).rstrip() == P.normalize_source(SRC).rstrip() and P.has_compiled_block(data, start))
else:
    print('INFO K  no checked file yet (%s): the Virtual Calculator\'s Check comes after this script' % z)

shutil.rmtree(TMP, ignore_errors=True)
print('\n%d PASS, %d FAIL' % (NPASS[0], len(FAIL)))
sys.exit(1 if FAIL else 0)
