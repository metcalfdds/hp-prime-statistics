#!/usr/bin/env python3
"""verify_TTestLab_beta_ver02.py -- checks TTestLab beta ver02 (20 Dec 2026, round 99, the usability check): Esc in
the second menu, "Which test?", in the flowchart, in a data form or in the tails menus comes back to the main menu; in
beta ver01 it ended the program.  The program's arithmetic and dialog checks are its earlier scripts'
(verify_TTestLab_beta1c.py and those after it), which ran on code that this version does not touch.  TTestLabG beta
ver02, the general version, is built from this file (tools/make_tlg1_v8.py); its own script checks the same keys.

  B  the build: verify/round99/make_ttestlab_ver02.py, run on beta ver01 (git), gives this file byte for byte; and
     tools/make_tlg1_v8.py, run on this file, gives programs/TTestLabG_beta_ver02.txt byte for byte.
  1  Esc goes back one step: each of the five ways out of "Choose the test" comes back to the main menu in beta ver02,
     and ended the program in beta ver01; Esc in the main menu ends both, with the same line.
  2  the same tests: every example and three tests typed in give the same screens, boxes and line in both versions.
  3  nothing else changed: the routines that differ (TTESTLAB only), the code lines that differ, and the header.
  4  the words: no glyph is new; no screen says "chance" or "share".
  5  the monkey: 300 random runs of beta ver02 all end OK.
  6  the files' checks: the gate's record, case_scan_v3, fleet_names_v2, screen_text_v1.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source.
Run from the repository's root or from verify/.   python3 verify/verify_TTestLab_beta_ver02.py [RUNS=300]
(On Windows: python -X utf8.)
"""
import io, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round99'))
from r99_common import *  # noqa: E402,F401,F403
from r99_common import check, from_git, routines, code_diff, screen_strings, screens, files_checks, checked_file, \
    finish, Harness, ACCEPT, CANCEL  # noqa: E402

NAME, OLDNAME, RND = 'TTestLab_beta_ver02', 'TTestLab_beta_ver01', 'round99'
NEW = os.path.join('programs', NAME + '.txt')
SN = io.open(NEW, encoding='utf-8').read()
TMP = tempfile.mkdtemp(prefix='r99_')
OLD = os.path.join(TMP, OLDNAME + '.txt')
SO = from_git('programs/%s.txt' % OLDNAME)
io.open(OLD, 'w', encoding='utf-8', newline='').write(SO)
MAIN = 'TTestLab: tests in 5 steps'

print('=== B. the build')
r = subprocess.run([sys.executable, os.path.join('verify', RND, 'make_ttestlab_ver02.py'), '--check'],
                   capture_output=True, text=True)
check('verify/round99/make_ttestlab_ver02.py, run on beta ver01, gives %s byte for byte' % NEW, r.returncode == 0,
      r.stdout + r.stderr)
GOUT = tempfile.mkdtemp(prefix='r99g_')
r = subprocess.run([sys.executable, os.path.join('tools', 'make_tlg1_v8.py'), NEW, GOUT], capture_output=True, text=True)
gen = os.path.join(GOUT, 'TTestLabG_beta_ver02.txt')
same = r.returncode == 0 and os.path.exists(gen) and io.open(gen, encoding='utf-8').read().replace('\r\n', '\n') == \
    io.open(os.path.join('programs', 'TTestLabG_beta_ver02.txt'), encoding='utf-8').read().replace('\r\n', '\n')
check('tools/make_tlg1_v8.py, run on this file, gives programs/TTestLabG_beta_ver02.txt byte for byte (%s)' % r.stdout.strip(),
      same, r.stdout + r.stderr)


def run(path, choices, answers=()):
    h = Harness(path, idle_key=4, home_minus=True, cas='fail')
    h.choose(*choices)
    h.answer(*answers)
    try:
        res, err = h.execute('TTESTLAB()'), None
    except Exception as e:
        res, err = None, '%s: %s' % (type(e).__name__, str(e)[:200])
    return h, [c.title for c in h.chooses], res, err


print('=== 1. Esc goes back one step')
WAYS = [('Esc in "Which test?"', [1, 0, 0], (), 'Which test?'),
        ('Esc in the flowchart (two means)', [1, 1, 0], (), 'Which test?'),
        ('Esc in the one-sample menu "The sample"', [1, 2, 0, 0], (), 'The sample'),
        ('Esc in the one-sample form', [1, 2, 1, 0], (CANCEL,), 'The sample'),
        ('Esc in "Tails" (one proportion)', [1, 3, 0, 0], (ACCEPT,), 'Tails'),
        ('Esc in the alpha menu (two proportions)', [1, 4, 1, 0, 0], (ACCEPT,), 'α (two-tailed)')]
for label, ch, ans, last in WAYS:
    hn, tn, rn, en = run(NEW, ch, ans)
    ho, to, ro, eo = run(OLD, ch[:-1], ans)
    check('%s: beta ver02 comes back to the main menu, and Esc there ends it (%s, %r)' % (label, tn, rn),
          en is None and tn[-1] == MAIN and tn[-2] == last and tn.count(MAIN) == 2 and rn == 'TTestLab: cancelled',
          (tn, rn, en))
    check('   beta ver01 ended the program there (%s, %r)' % (to, ro),
          eo is None and to[-1] == last and to.count(MAIN) == 1 and ro == 'TTestLab: cancelled', (to, ro, eo))
hn, tn, rn, en = run(NEW, [0])
ho, to, ro, eo = run(OLD, [0])
check('Esc in the main menu ends both versions with the same line (%r)' % rn,
      en is None and eo is None and rn == ro == 'TTestLab: cancelled' and tn == to == [MAIN])
hn, tn, rn, en = run(NEW, [6, 0])
check('Help still comes back to the main menu (%s)' % tn, en is None and tn == [MAIN, MAIN] and len(hn.pages) >= 2)

print('=== 2. the same tests')
SAME = [('example 1, age at arrest', [2], ()), ('example 2, matched jails', [3], ()),
        ('example 3, drug use by sex', [4], ()),
        ('examples 4-6: sleep, grand juries, re-arrest', [5, 1], ()), ('', [5, 2], ()), ('', [5, 3], ()),
        ('one proportion, the form as it stands', [1, 3, 1, 3], (ACCEPT,)),
        ('two proportions, one-tailed', [1, 4, 2, 2], (ACCEPT,)),
        ('one sample t, typed', [1, 2, 1, 1, 3], (ACCEPT,))]
for label, ch, ans in SAME:
    hn, tn, rn, en = run(NEW, ch, ans)
    ho, to, ro, eo = run(OLD, ch, ans)
    check('%s: the same menus, screens, boxes and line (%r)' % (label or ch, rn),
          en is None and eo is None and rn == ro and tn == to and screens(hn) == screens(ho) and
          [m.text for m in hn.dialogs if hasattr(m, 'text')] == [m.text for m in ho.dialogs if hasattr(m, 'text')]
          and len(hn.screens) > 0, (rn, ro, en, eo))

print('=== 3. nothing else changed')
SNn, SOn = SN.replace('\r\n', '\n'), SO.replace('\r\n', '\n')
rn_, ro_ = routines(SNn), routines(SOn)
diff_r = sorted(k for k in set(rn_) | set(ro_) if rn_.get(k) != ro_.get(k))
check('the routines that differ from beta ver01: %s (want TTESTLAB only); %d routines' % (diff_r, len(rn_)),
      diff_r == ['TTESTLAB'] and set(rn_) == set(ro_) and len(rn_) > 40)
cm = code_diff(SOn, SNn)
gone = sorted(x[1:].strip() for x in cm if x[0] == '-')
came = sorted(x[1:].strip() for x in cm if x[0] == '+')
check('the code lines gone are the old loop end and the three early returns after the main menu, %d lines' % len(gone),
      len(gone) == 10 and 'UNTIL ms <> 6 AND (ms <> 5 OR mx > 0);' in gone and
      sum(1 for x in gone if 'RETURN "TTestLab: cancelled"' in x) == 3, gone)
check('Esc on the main menu still ends the program: its one return is kept',
      SNn.count('IF ms == 0 THEN RETURN "TTestLab: cancelled"; END;') == 1)
check('the code lines new are the loop that asks inside the menu, %d lines' % len(came),
      'UNTIL ms == 0 OR (ms >= 2 AND ms <= 4) OR (ms == 5 AND mx > 0) OR mgo == 1;' in came and
      'IF tt_AskTails() > 0 THEN mgo := 1; END;' in came and 'LOCAL ms, mt, mx, mgo;' in came and
      not [x for x in came if '"' in x and 'cancelled' not in x and 'tests in 5 steps' not in x], came)
check('the header names beta ver02 and has its note',
      '// TTESTLAB - beta ver02\n' in SNn and
      '// beta ver02 (20 Dec 2026): Round 99: ESC GOES BACK ONE STEP.' in SNn and '// TTESTLAB - beta ver01' not in SNn)

print('=== 4. the words')
ss = screen_strings(SNn)
check('every string on a screen was in beta ver01', set(ss) <= set(screen_strings(SOn)), sorted(set(ss) - set(screen_strings(SOn))))

files_checks(NAME, NEW, OLD, TMP, RND, 'TTESTLAB()')
checked_file(NAME, SN, RND)
finish()