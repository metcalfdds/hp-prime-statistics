#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r78.py -- round 78 (9 Dec 2026): LorenzLab in the READMEs and in CLAUDE.md, and Lessons Learned v7zzzn (rules
145 to 147), by exact, counted replacements; every file is written at the end, so a failed replacement writes nothing.

    git mv docs/lessons-learned_v7zzzm.md docs/lessons-learned_v7zzzn.md
    python3 verify/round78/make_docs_r78.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
WRITES = {}


def rd(p): return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()
def wr(p, s): WRITES[p] = s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n: sys.exit('make_docs_r78: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:100]))
    return s.replace(a, b)


out = rd('verify/verify_LorenzLab_beta_ver01_output.txt').strip().split('\n')[-1]
assert out.startswith('43 checks, 0 failed'), out
assert rd('verify/round78/read_tour_output.txt').strip().endswith('11 checks, 0 failed')
assert 'OK       1000' in rd('verify/round78/monkey_LorenzLab_beta_ver01.txt')
STATUS = 'Checked and toured on the Virtual Calculator (round 78); not yet on a G1 or a G2. Change note: `docs/changes/LorenzLab_beta_ver01_CHANGES.md`.'
WHAT = ('**The Lorenz attractor**: three short rules, with no chance in them, move a point, and its path draws two wings. A twin path that starts '
        '0.001 away goes to the other wing after about 10 units of time, which is the butterfly effect. A second page plots the gap between the twins '
        'against time on a scale of powers of 10. A cloud of 20 points that start together spreads over both wings, which is why a forecast is given as '
        'a chance. A tap on the picture starts the paths at the place touched, and with rho = 14 the paths settle and the gap shrinks. One PPL statement '
        'moves all 20 paths, because the Prime does arithmetic on lists element by element. Help page 5 tells how the picture is drawn.')

# ------------------------------------------------------------------------------------------------ Lessons Learned v7zzzn
LL = 'docs/lessons-learned_v7zzzn.md'
s = rd(LL)
s = rep(s, '*Roger Metcalf & Claude · v7zzzm · 9 December 2026, afternoon, round 77: ChaosLab beta ver01, and three rules from writing it (v7zzzl · ',
        '*Roger Metcalf & Claude · v7zzzn · 9 December 2026, afternoon, round 78: LorenzLab beta ver01, arithmetic on lists, and what a chaotic path can '
        'check (v7zzzm · 9 December 2026, afternoon, round 77: ChaosLab beta ver01, and three rules from writing it (v7zzzl · ', 'LL head')
s = rep(s, 'v3 rewritten 28 September 2026))))))))))*', 'v3 rewritten 28 September 2026)))))))))))*', 'LL head end')
s = rep(s, '\n**What changed in v7zzzm** (9 Dec 2026, afternoon; round 77, `verify/round77/README.md`).',
        '\n**What changed in v7zzzn** (9 Dec 2026, afternoon; round 78, `verify/round78/README.md`). LorenzLab beta ver01, the Lorenz attractor, is the '
        'sixth showcase program. No program of the main set changed. Three rules came out of writing it.\n\n'
        '- **Arithmetic on lists is element by element, so one statement can move many things** (§3; §14 rule 145). On the Virtual Calculator, '
        '`diagnostics/ListMath_beta1.txt` gave {1,2,3} + {10,20,30} as {11,22,33}, {1,2,3} * {10,20,30} as {10,40,90}, 28 - {1,2,3} as {27,26,25}, a '
        'minus sign in front of a list as every sign changed, and `MAX` of a list as its largest number (`verify/round78/vc_listmath.png`). LorenzLab '
        'keeps x, y and z as lists with one number for each path, and its step is 24 statements for 1 path or for 20. `tools/prime_facts_v1.py`, fact 16, '
        'makes the harness do +, -, *, / and ^ between two lists of one length and between a list and a number, and refuse two lists of different '
        'lengths. The harness does not model a minus sign in front of a list, so a program writes `0 - L`, or keeps the sign in a number.\n'
        '- **A chaotic path checks the arithmetic to a known number of digits, and no further** (§11; §16; §14 rule 146). In LorenzLab a difference '
        'grows about 10 times in every 2.5 units of time. The harness (16 digits) and a model of 12 digits in Python\'s decimal module are a pixel apart '
        'at a median of 21 units of time. On the Virtual Calculator the red rings stood where the model of 12 digits has the paths at t = 10 and at '
        't = 20, to the pixel, which shows agreement to about 1 part in 1,000,000,000 over 2,000 steps. At t = 44.2 the calculator\'s paths were '
        'somewhere else on the wings than the model\'s, whichever way the model rounds a half (`verify/round78/read_tour.py`, R4). So the reader of the '
        'captures compares early, says how many digits the comparison shows, and does not call the later difference a fault. The help page gives the '
        'time from the count, "about 20 units of time", where the first draft said 30.\n'
        '- **A returned line has no "=" where the box can break it** (§14 rule 147). "LorenzLab: one path, t = 0.0; see ZX_VALS" broke after "t =" in the '
        'model of the Program Catalog\'s box, a line that ends with a sign. The line now reads "at time 0.0". The rule against a line that ends with '
        '"<" or ">" (round 38) holds for "=" too, and `returned_lines()` in the verify script found it before a calculator showed it.\n'
        '- **From LorenzLab\'s checks.** The Virtual Calculator ran Go through 34 units of time in well under a second, so a tour sends its stopping '
        'key at once, and a tour says nothing about the speed on a G1. A job of 1,000 steps, +10, got a look for a key or a finger after each unit of '
        'time. The numbers under a plot need a clear row above the footer: `text_overlap_v1` found them 1 pixel from it.\n\n'
        '**What changed in v7zzzm** (9 Dec 2026, afternoon; round 77, `verify/round77/README.md`).', 'LL what changed')
s = rep(s, '\n\n## 15 · Current fleet\n',
        '\n145. **Keep many like things as lists and move them with one statement** (v7zzzn). +, -, *, / and ^ work element by element between two '
        'lists of one length and between a list and a number, and `MAX` of a list gives its largest number. A step that is written for lists costs '
        'the same count of statements for 1 path as for 20. Write `0 - L` for a list with every sign changed, because the harness does not model a '
        'minus sign in front of a list.\n'
        '146. **Compare a chaotic path with a model early, and say how many digits the comparison shows** (v7zzzn). When a difference grows 10 times in '
        'every 2.5 units of time, agreement to a pixel at t = 20 shows agreement to about 9 digits, and by t = 45 the calculator and any model have '
        'parted. That is no fault. Count the time at which two kinds of arithmetic part before a help page states it.\n'
        '147. **No "=" in a returned line where the box can break the line** (v7zzzn): write "at time 10.0", not "t = 10.0", and set every returned '
        'line with `returned_lines()`.\n\n## 15 · Current fleet\n', 'LL rules')
wr(LL, s)
for p, n in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    wr(p, rep(rd(p), 'lessons-learned_v7zzzm.md', 'lessons-learned_v7zzzn.md', p + ' link', n))

# ------------------------------------------------------------------------------------------------ extras/showcase/README.md, extras/README.md
p = 'extras/showcase/README.md'
s = rd(p)
s = rep(s, 'bloodstain patterns, from forensic science, is the first of three more, the chaos game is the second, and the Lorenz attractor is to follow.',
        'bloodstain patterns, from forensic science, is the first of three more, the chaos game is the second, and the Lorenz attractor is the third.', p + ' intro')
s = rep(s, 'Change note: `docs/changes/ChaosLab_beta_ver01_CHANGES.md`. |\n',
        'Change note: `docs/changes/ChaosLab_beta_ver01_CHANGES.md`. |\n| `LorenzLab_beta_ver01.txt` | ' + WHAT + ' | ' + STATUS + ' |\n', p + ' row')
wr(p, s)
p = 'extras/README.md'
s = rd(p)
s = rep(s, 'and a fifth, the chaos game.', 'and a fifth, the chaos game, and a sixth, the Lorenz attractor.', p + ' count')
s = rep(s, 'beside its chance. See its own README. |',
        'beside its chance. **LorenzLab** (beta ver01) draws the Lorenz attractor: twin paths that start 0.001 apart go to different wings, a page plots '
        'the gap between them against time, and a cloud of 20 points spreads over both wings. See its own README. |', p + ' row')
wr(p, s)

# ------------------------------------------------------------------------------------------------ the front README
p = 'README.md'
s = rd(p)
s = rep(s, 'All five have been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2**.',
        'LorenzLab (beta ver01, 9 December 2026) draws the Lorenz attractor: three rules with no chance in them move a point, a twin that starts 0.001 '
        'away goes to the other wing, a second page plots the gap between the twins, and a cloud of 20 points spreads over both wings, which is why a '
        'forecast is given as a chance. All six have been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2**.', p + ' showcase')
wr(p, s)

# ------------------------------------------------------------------------------------------------ CLAUDE.md
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'The Lorenz attractor is to follow. **A showcase program\'s verify script',
        'LorenzLab beta ver01, the Lorenz attractor (round 78, 9 Dec 2026), is the sixth and the last of the three: twin paths that start 0.001 apart, a '
        'page of the gap between them, and a cloud of 20 points; x, y and z are lists, and one statement moves every path (`tools/prime_facts_v1.py`, '
        'fact 16: arithmetic on lists is element by element). **A showcase program\'s verify script', p + ' showcase')
s = rep(s, 'its records and a README; round 77\'s (9 Dec 2026, afternoon: ChaosLab beta ver01,',
        'its records and a README; round 78\'s (9 Dec 2026, afternoon: LorenzLab beta ver01, the Lorenz attractor, a sixth showcase program, written by '
        '`verify/round78/make_lorenzlab.py` from a template after `diagnostics/ListMath_beta1.txt` showed on the Virtual Calculator that arithmetic on '
        'lists is element by element, its verify script, whose replica in Python takes the same steps number for number, its Virtual Calculator tour '
        'by `verify/round78/vc_tour.py`, whose captures `verify/round78/read_tour.py` reads against a model of the calculator\'s 12 digits, which the '
        'calculator matches to the pixel at t = 20 and has left by t = 44, and Lessons Learned v7zzzn with rules 145 to 147) is the newest, round 77\'s '
        '(9 Dec 2026, afternoon: ChaosLab beta ver01,', p + ' round list')
s = rep(s, 'and Lessons Learned v7zzzm with rules 142 to 144) is the newest, round 76\'s', 'and Lessons Learned v7zzzm with rules 142 to 144) the one before it, round 76\'s', p + ' round 77 no longer newest')
wr(p, s)

# ------------------------------------------------------------------------------------------------ verify/README.md
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**ChaosLab, the fifth showcase program** (9 December 2026, round 77;',
        '**LorenzLab, the sixth showcase program** (9 December 2026, round 78; `extras/showcase/`; `verify/round78/`, whose README is the round\'s account): '
        '`verify_LorenzLab_beta_ver01.py` and its saved output, 43 checks, 0 failures, the checked file included (S the source, with the build script\'s own '
        'check; A 30,000 steps against a replica in Python, number for number, the step against SciPy\'s `solve_ivp`, and each number of the help pages '
        'by counting over 1,000 pairs of twins and 200 clouds, with a model of the calculator\'s 12 digits; B whole runs with every key, tap, menu item '
        'and refusal; T the work of the longest jobs; D the layout). The monkey test: 1,000 runs, 1,000 OK. The Check and the tour are '
        '`round78/vc_record_r78.txt`, with 46 captures in `round78/vc_lorenzlab/`, which `round78/read_tour.py` reads against the model of 12 digits: 11 '
        'checks, 0 failed. The five other showcase scripts were run again, and their saved outputs are this round\'s.\n\n'
        '**ChaosLab, the fifth showcase program** (9 December 2026, round 77;', p)
wr(p, s)

for _p, _s in WRITES.items():
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r78: wrote %d documents' % len(WRITES))
