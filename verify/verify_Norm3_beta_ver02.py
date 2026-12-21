#!/usr/bin/env python3
"""verify_Norm3_beta_ver02.py -- checks Norm3 beta ver02 (20 Dec 2026, round 99, the usability check): three zeros, the
Program Catalog's form for Norm3's three numbers as it starts (Run there), now draw the standard normal, N(0, 1), with
x0 = 1; in beta ver01 they gave "sigma must be > 0".  The program's arithmetic and drawing checks are its earlier
scripts' (verify_Norm3_v2.4.py and those after it), which ran on code that this version does not touch.

  B  the build: verify/round99/make_norm3_ver02.py, run on beta ver01 (git), gives this file byte for byte.
  1  three zeros: Norm3(0,0,0) in beta ver02 draws what Norm3(0,1,1) draws, screen for screen, with the same line;
     beta ver01 gave "sigma must be > 0" and drew nothing.
  2  everything else the same: twelve other calls, among them every refusal, give the same screens and line in both.
  3  nothing else changed: the routines that differ (Norm3 only), the code lines that differ (one statement), the header.
  4  the words: every string on a screen was in beta ver01.
  5  the monkey: 300 random runs of beta ver02 from Norm3(0,0,0) all end OK.
  6  the files' checks: the gate's record, case_scan_v3, fleet_names_v2, screen_text_v1.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source.
Run from the repository's root or from verify/.   python3 verify/verify_Norm3_beta_ver02.py [RUNS=300]
(On Windows: python -X utf8.)
"""
import io, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round99'))
from r99_common import check, from_git, routines, code_diff, screen_strings, screens, files_checks, checked_file, \
    finish, Harness  # noqa: E402

NAME, OLDNAME, RND = 'Norm3_beta_ver02', 'Norm3_beta_ver01', 'round99'
NEW = os.path.join('programs', NAME + '.txt')
SN = io.open(NEW, encoding='utf-8').read()
TMP = tempfile.mkdtemp(prefix='r99_')
OLD = os.path.join(TMP, OLDNAME + '.txt')
SO = from_git('programs/%s.txt' % OLDNAME)
io.open(OLD, 'w', encoding='utf-8', newline='').write(SO)

print('=== B. the build')
r = subprocess.run([sys.executable, os.path.join('verify', RND, 'make_norm3_ver02.py'), '--check'],
                   capture_output=True, text=True)
check('verify/round99/make_norm3_ver02.py, run on beta ver01, gives %s byte for byte' % NEW, r.returncode == 0,
      r.stdout + r.stderr)


def run(path, call, keys=()):
    h = Harness(path, idle_key=4, home_minus=True, cas='fail')
    for k in keys:
        h.press(k)
    try:
        res, err = h.execute(call), None
    except Exception as e:
        res, err = None, '%s: %s' % (type(e).__name__, str(e)[:200])
    return h, res, err


print('=== 1. three zeros')
hz, rz, ez = run(NEW, 'Norm3(0,0,0)')
h1, r1, e1 = run(NEW, 'Norm3(0,1,1)')
check('beta ver02: Norm3(0,0,0) draws what Norm3(0,1,1) draws, %d screens, and returns the same line (%r)'
      % (len(hz.screens), rz), ez is None and e1 is None and rz == r1 and screens(hz) == screens(h1) and len(hz.screens) >= 2,
      (rz, r1, ez, e1))
check('   its first screen is the standard normal at x0 = 1 (%s)' % list(hz.screens[0].lines()[:2] if hz.screens else []),
      bool(hz.screens) and hz.screens[0].lines()[:2] == ['Normal  μ = 0.000, σ = 1.000',
                                                          'x₀ = 1.00, z = 1.00, pdf = 0.2420 (a height)'])
ho, ro, eo = run(OLD, 'Norm3(0,0,0)')
check('beta ver01: Norm3(0,0,0) gave %r and drew nothing' % ro, eo is None and ro == 'σ must be > 0' and not ho.screens)
hk, rk, ek = run(NEW, 'Norm3(0,0,0)', keys=[8, 2, 50, 30])
h2, r2, e2 = run(NEW, 'Norm3(0,1,1)', keys=[8, 2, 50, 30])
check('   and the keys work on it as on Norm3(0,1,1): the same %d screens after four keys' % len(hk.screens),
      ek is None and e2 is None and rk == r2 and screens(hk) == screens(h2))

print('=== 2. everything else the same')
CALLS = ['Norm3(0,1,1)', 'Norm3(100,15,115)', 'Norm3(-3,0.5,-2.2)', 'Norm3(0,1,0)', 'Norm3(1,0,0)', 'Norm3(0,0,1)',
         'Norm3(5,0,1)', 'Norm3(0,-1,1)', 'Norm3(1E60,1,1)', 'Norm3(0,1E11,1)', 'Norm3(1,1E-12,1)', 'Norm3({1,2},1,1)']
for c in CALLS:
    hn, rn, en = run(NEW, c)
    ho, ro, eo = run(OLD, c)
    check('%s: the same %d screens and line in both (%r)' % (c, len(hn.screens), rn),
          en == eo and rn == ro and screens(hn) == screens(ho), (rn, ro, en, eo))

print('=== 3. nothing else changed')
SNn, SOn = SN.replace('\r\n', '\n'), SO.replace('\r\n', '\n')
rn_, ro_ = routines(SNn), routines(SOn)
diff_r = sorted(k for k in set(rn_) | set(ro_) if rn_.get(k) != ro_.get(k))
check('the routines that differ from beta ver01: %s (want Norm3 only); %d routines' % (diff_r, len(rn_)),
      diff_r == ['Norm3'] and set(rn_) == set(ro_) and len(rn_) > 8)
cm = code_diff(SOn, SNn)
check('the one code line that changed is the new statement before the check of σ (%s)' % cm,
      cm == ['+  IF mu == 0 AND sd == 0 AND n3X0 == 0 THEN sd := 1; n3X0 := 1; END;'], cm)
check('the header names beta ver02 and has its note',
      '// NORM3 - beta ver02\n' in SNn and '// beta ver02 (20 Dec 2026): Round 99: RUN FROM THE PROGRAM CATALOG.' in SNn
      and '// NORM3 - beta ver01' not in SNn)

print('=== 4. the words')
check('every string on a screen was in beta ver01', set(screen_strings(SNn)) <= set(screen_strings(SOn)),
      sorted(set(screen_strings(SNn)) - set(screen_strings(SOn))))

files_checks(NAME, NEW, OLD, TMP, RND, 'Norm3(0,0,0)')
checked_file(NAME, SN, RND)
finish()