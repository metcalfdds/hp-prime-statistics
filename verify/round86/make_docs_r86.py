#!/usr/bin/env python3
"""make_docs_r86.py : the documents of round 86 (14 December 2026): CentralLimit beta ver04, starter pack v40, the
Prime Loader v3g and Lessons Learned v7zzzt.  Every replacement is exact and counted.  Run once, from the repository's
root, after make_centrallimit_ver04.py, the pack's two passes, make_v3g.py and the verify script.
"""
import os
import subprocess


def sub(path, a, b, n=1):
    s = open(path, encoding='utf-8').read()
    assert s.count(a) == n, (path, a[:70], s.count(a))
    open(path, 'w', encoding='utf-8').write(s.replace(a, b))


OLD, NEW = 'v7zzzs', 'v7zzzt'
src, dst = 'docs/lessons-learned_%s.md' % OLD, 'docs/lessons-learned_%s.md' % NEW
assert os.path.exists(src) and not os.path.exists(dst)
subprocess.run(['git', 'mv', src, dst], check=True)

# ---------------------------------------------------------------- Lessons Learned v7zzzt
sub(dst, "*Roger Metcalf & Claude · v7zzzs · 14 December 2026, round 85: an app without its pragma line, and a program that "
    "draws over the Prime's own Plot view (",
    "*Roger Metcalf & Claude · v7zzzt · 14 December 2026, evening, round 86: an app that the harness could not run, "
    "brought up to the fleet's rules (v7zzzs · 14 December 2026, round 85: an app without its pragma line, and a program "
    "that draws over the Prime's own Plot view (")
BLOCK = '''**What changed in v7zzzt** (14 Dec 2026, evening; round 86, `verify/round86/README.md`). CentralLimit beta ver04, and what its making taught.

- **A program that the harness could not run missed the rounds that the harness ran** (§4; §14 rule 162). Round 4 (1 Nov 2026) typed every number field `{name,[0]}`, and round 10 (5 Nov 2026) gave every form the fleet's limits; CentralLimit, an app, was out of the harness's reach then and got neither. When the harness could run it, its first 300 random runs (round 85) found that a typed exponential mean of 1E-300 stopped it with "Invalid input": the dashboard worked out the decimals of its axis labels from the step between them, about 1E-300, and asked `STRING` for 300 decimals, where the Prime takes at most 12. A mean of 1E300 has a square beyond the Prime's range. Beta ver02 and beta ver03 both did so. Beta ver04 has round 10's limits: a center from −10,000 to 10,000; σ and the exponential mean from 0.01 to 1,000; Highest at least 0.01 larger than Lowest; p from 0.001 to 0.999.
- **The student's own data in D1 are refused, with a sentence that says what to do, when the app cannot draw them** (§4). A number outside −100,000 to 100,000 ("Divide every number in D1 by 1,000 (a larger unit)"), or numbers that are not all the same and have an SD under 0.001 ("Multiply every number in D1 by 1,000 (a smaller unit)"). The app's own populations stay well inside the first range (a normal one with μ = 10,000 and σ = 1,000 reaches about 15,000), so the app takes them back after it is reopened; beyond 100,000 the square-root law page's table has no room for σ.
- **A page is measured at the ends of its ranges with the glyph widths measured on the Virtual Calculator** (§6; §14 rule 163). A sweep of every form at the ends of the new ranges, and of D1 at the ends of what the app takes (`verify/round86/clt_sweep.py`), read each screen with GlyphProbe's widths (`verify/round11/glyph_widths_vc.json`), where `text_overlap_v1`'s estimate, 6.5 px a character, had flagged lines of ordinary screens that fit. It found three places where beta ver03's long numbers did not fit: the dashboard's axis labels touched one another at μ = −10,000 and σ = 0.01 ("−10,000.002" beside "−10,000.001"); the first line of the box that a held bar opens ran past the box's 150 px, and off the screen when the box stood on the right; and a label of the square-root law page's y-axis reached the axis. Beta ver04 leaves out an axis label that would touch the one before it, makes the box as wide as its first line needs and keeps it on the screen, and moves the law page's y-axis right when its top label needs the room. With the book's own populations every page, box and STARTVIEW call is beta ver03's.
- **The SD of numbers near 1E-300 comes out as 0** (§11; §14 rule 164). Their squares are below the smallest number that the calculator holds (1E-499 on the Prime; about 1E-308 in the harness's floats). The first build of beta ver04 took D1 = {1E-300, 2E-300, 3E-300} for "all the same", and the dashboard asked `STRING` for 301 decimals. The test of "all the same" now reads the smallest and the largest number.
- **The simplest way to put the app on a calculator is the folder, not the paste** (§16). Roger, 14 Dec 2026, 16:25: "And we need a very simple way to load this app, students won't do anything too hard". On the Virtual Calculator the Prime Loader's one button puts the app in place with the programs, as the starter pack does, and it then starts on its opening page with nothing to Check (the tours of rounds 85 and 86). For a G1 or a G2, the Prime Loader's way 2 already tells the student to drag the folder `CentralLimit_beta_verNN.hpappdir` onto the calculator's name in the Connectivity Kit, with no copy of Statistics 1Var, no paste and no Check. hp-prime-kit's notes, measured on its own G2, call a drag from the file manager onto the calculator in the Kit "the way" for a file, and give the same drag for an app's folder; an app of 409,575 characters went to its G2 by the Kit's own Send. Nobody has yet tried CentralLimit's folder that way on a real calculator, so the README gives that way first and the steps by hand after it, and Roger was asked to try the drag once on his G2.

'''
sub(dst, "**What changed in v7zzzs** (14 Dec 2026; round 85,", BLOCK + "**What changed in v7zzzs** (14 Dec 2026; round 85,")
s = open(dst, encoding='utf-8').read()
i = s.index('\n161. **A program that calls STARTVIEW and goes on')
j = s.index('\n', i + 1)
R = ('\n162. **When a program first comes within the harness\'s reach, give it the rounds that it missed** (v7zzzt; '
     'CentralLimit beta ver04): the monkey with and without odd lists, the typed fields, the limits on what a student '
     'types, and a sweep of every form at the ends of its ranges. The app had missed rounds 4 and 10, and a typed '
     '1E-300 stopped it.'
     '\n163. **Measure a page at the ends of its ranges with the glyph widths measured on the Virtual Calculator** '
     '(v7zzzt; CentralLimit beta ver04): a label that grows with the data is left out when it would touch its '
     'neighbor, a box grows with its longest line, and a margin moves with its widest label; the per-character '
     'estimate of `text_overlap_v1` is a first look, not the measure.'
     '\n164. **Test "all the same" with the smallest and the largest number, not with the SD** (v7zzzt; CentralLimit '
     'beta ver04): the SD of numbers near 1E-300 is 0, because their squares are below the calculator\'s smallest '
     'number.')
s = s[:j] + R + s[j:]
open(dst, 'w', encoding='utf-8').write(s)
sub(dst, "**Round 85, 14 December 2026 (v7zzzs): CentralLimit beta ver03**",
    "**Round 86, 14 December 2026, evening (v7zzzt): CentralLimit beta ver04** (`verify/round86/README.md`; starter pack "
    "v40, the Prime Loader v3g): round 10's limits on its five population forms; a D1 that it cannot draw refused with a "
    "sentence; room for long numbers on the dashboard's axis, in the box that a held bar opens and on the square-root "
    "law page.\n\n"
    "**Round 85, 14 December 2026 (v7zzzs): CentralLimit beta ver03**")

# ---------------------------------------------------------------- the links to it
sub('README.md', 'docs/lessons-learned_v7zzzs.md', 'docs/lessons-learned_v7zzzt.md', 3)
sub('docs/README.md', '`lessons-learned_v7zzzs.md`', '`lessons-learned_v7zzzt.md`')
sub('START_HERE.md', 'docs/lessons-learned_v7zzzs.md', 'docs/lessons-learned_v7zzzt.md', 2)
sub('CLAUDE.md', 'then `docs/lessons-learned_v7zzzs.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzzt.md` (or the newest letter)')

# ---------------------------------------------------------------- CLAUDE.md
C = 'CLAUDE.md'
sub(C, "and Lessons Learned v7zzzs with rules 160 and 161) is the newest, round 84's",
    "and Lessons Learned v7zzzs with rules 160 and 161) the one before it, round 84's")
sub(C, "round 85's (14 Dec 2026: CentralLimit beta ver03, built from beta ver02",
    "round 86's (14 Dec 2026, evening: CentralLimit beta ver04, built from beta ver03 by "
    "`verify/round86/make_centrallimit_ver04.py`: round 10's limits on its five population forms, which the app had "
    "missed because the harness could not run it then, after round 85's random runs found that a typed 1E-300 stopped "
    "it with \"Invalid input\"; a D1 that it cannot draw refused with a sentence; room for long numbers on three of its "
    "pages, found by `verify/round86/clt_sweep.py`, which reads each screen at the ends of the ranges with the glyph "
    "widths measured on the Virtual Calculator; its verify script, `verify/verify_CentralLimit_beta_ver04.py`, a Check "
    "and a tour on the Virtual Calculator, starter pack v40, the Prime Loader v3g by `verify/round86/make_v3g.py`, and "
    "Lessons Learned v7zzzt with rules 162 to 164) is the newest, "
    "round 85's (14 Dec 2026: CentralLimit beta ver03, built from beta ver02")
sub(C, "(`python3 tools/make_starter_pack_v9.py v40 --kit $HPKIT`)", "(`python3 tools/make_starter_pack_v9.py v41 --kit $HPKIT`)")
sub(C, "(`BONUS` in `prime-loader/build_loader_v3f.py`)", "(`BONUS` in `prime-loader/build_loader_v3g.py`)")
sub(C, "**The Prime Loader** (`prime-loader/`, v3f since 14 Dec 2026, which is v3e's page built from starter pack v39, whose "
    "CentralLimit is beta ver03 (round 85); v3e, of 13 Dec 2026,",
    "**The Prime Loader** (`prime-loader/`, v3g since 14 Dec 2026, evening, which is v3f's page built from starter pack "
    "v40, whose CentralLimit is beta ver04 (round 86); v3f, of 14 Dec 2026, was v3e's page built from starter pack v39, "
    "whose CentralLimit is beta ver03 (round 85); v3e, of 13 Dec 2026,")
sub(C, "The build makes the groups (`build_loader_v3f.py`:", "The build makes the groups (`build_loader_v3g.py`:")
sub(C, "Its test (`tests/test_loader_v3f.js`, about twenty-five minutes)", "Its test (`tests/test_loader_v3g.js`, about twenty-five minutes)")
sub(C, "**One file, one name**: `PrimeLoader_v3f.html`,", "**One file, one name**: `PrimeLoader_v3g.html`,")
sub(C, "Find the fields with `tools/caps_probe_v1.py`.",
    "Find the fields with `tools/caps_probe_v1.py`. CentralLimit, the app, which the harness could not run in rounds 4 "
    "and 10, got the limits in round 86 (beta ver04), and its student's own data in D1 are refused, with a sentence, "
    "outside -100,000 to 100,000 or with an SD under 0.001 (Lessons Learned v7zzzt rules 162 to 164).")

# ---------------------------------------------------------------- README.md
RD = 'README.md'
sub(RD, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip')
t = open(RD, encoding='utf-8').read()
i = t.index('> ⚠️ **CentralLimit: read this before installing it.**')
j = t.index('> *Found the hard way on 27 October 2026', i)
assert t[i:j].count('CentralLimit_beta_ver03') == 6                     # the install steps only; the notes link of beta ver03 stays
t = t[:i] + t[i:j].replace('CentralLimit_beta_ver03', 'CentralLimit_beta_ver04') + t[j:]
open(RD, 'w', encoding='utf-8').write(t)
sub(RD, '(line 1990 of beta ver03)', '(line 2091 of beta ver04)')
sub(RD, '> CentralLimit is an **app** (a copy of Statistics 1Var with its own program), not an ordinary program. Install it '
    'this way, in this order:\n',
    '> CentralLimit is an **app** (a copy of Statistics 1Var with its own program), not an ordinary program.\n'
    '>\n'
    '> **The simplest way** (Roger, 14 December 2026: "we need a very simple way to load this app, students won\'t do '
    'anything too hard"). On the Virtual Calculator, the [Prime Loader](prime-loader/README.md)\'s button **Load onto the '
    'Virtual Calculator** puts the app in place with the programs, and the app then starts on its opening page, with '
    'nothing to Check. On a G1 or a G2, the app is one folder, `CentralLimit_beta_ver04.hpappdir`, which is in the zip '
    'that the Prime Loader\'s **Download the programs** saves and in the starter pack\'s folder "Copy these into Prime": '
    'with the calculator plugged in, open the Connectivity Kit, drag the whole folder onto the calculator\'s name, and '
    'then on the calculator press **Apps**, move the highlight to CentralLimit_beta_ver04 with the arrow keys, and tap '
    '**Start**. There is no copy of Statistics 1Var to make, nothing to paste and nothing to Check, because the folder is '
    'the app. This drag has not yet been tried with CentralLimit on a real calculator (14 December 2026); if the Kit '
    'will not take the folder, use the steps below.\n'
    '>\n'
    '> **By hand**, install it this way, in this order:\n')
sub(RD, '**CentralLimit** (beta ver03, 14 December 2026: no pragma line,',
    '**CentralLimit** (beta ver04, 14 December 2026, evening: the book\'s usual limits on what a student types into its '
    'forms, where a very small or very large number stopped the app, as it did in beta ver02 and beta ver03, a D1 that it '
    'cannot draw refused with a sentence, and room for long numbers on three of its pages ([round 86]'
    '(verify/round86/README.md); [notes](docs/changes/CentralLimit_beta_ver04_CHANGES.md)); beta ver03, 14 December '
    '2026: no pragma line,')

# ---------------------------------------------------------------- prime-loader/README.md
PL = 'prime-loader/README.md'
sub(PL, '| `PrimeLoader_v3f.html` |', '| `PrimeLoader_v3g.html` |')
sub(PL, '| `loader_template_v3f.html` |', '| `loader_template_v3g.html` |')
sub(PL, '| `build_loader_v3f.py` | `python3 build_loader_v3f.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip',
    '| `build_loader_v3g.py` | `python3 build_loader_v3g.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip')
sub(PL, '| `tests/test_loader_v3f.js` | The Chromium test: `node tests/test_loader_v3f.js PrimeLoader_v3f.html '
    '../starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip`',
    '| `tests/test_loader_v3g.js` | The Chromium test: `node tests/test_loader_v3g.js PrimeLoader_v3g.html '
    '../starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip`')
sub(PL, '### What v3f changes (14 December 2026): CentralLimit beta ver03\n',
    '### What v3g changes (14 December 2026, evening): CentralLimit beta ver04\n\n'
    'v3g is v3f\'s page built from starter pack v40, whose CentralLimit is beta ver04 (round 86, '
    '`verify/round86/README.md`): the book\'s usual limits on what a student types into its population forms, a D1 that '
    'it cannot draw refused with a sentence, and room for long numbers on three of its pages. Every other file of the '
    'pack is v39\'s, byte for byte (`verify/round86/pack_compare_output.txt`). CentralLimit gains one older name, '
    'CentralLimit_beta_ver03, which the Virtual Calculator\'s route moves into the backup. CentralLimit, the app, does '
    'not travel by the cable, so the cable\'s counts and the Samples are v3f\'s. The page\'s way 2 already tells a '
    'student with a G1 or a G2 to drag the app\'s folder onto the calculator\'s name in the Connectivity Kit, which is the '
    'simplest way to put the app on a real calculator (Roger, 14 December 2026: "we need a very simple way to load this '
    'app"); that step has still not been tried on a real calculator, and the page says so.\n\n'
    '### What v3f changes (14 December 2026): CentralLimit beta ver03\n')

# ---------------------------------------------------------------- verify/README.md
VR = 'verify/README.md'
sub(VR, "**CentralLimit beta ver03** (14 December 2026, round 85;",
    "**CentralLimit beta ver04** (14 December 2026, evening, round 86; `verify/round86/`, whose README is the round's "
    "account): round 10's limits on its five population forms; a D1 that it cannot draw refused with a sentence; room "
    "for long numbers on the dashboard's axis, in the box that a held bar opens and on the square-root law page. "
    "`verify_CentralLimit_beta_ver04.py` and its saved output: the build, the text (the changed code lines, the help "
    "lines' widths, the message boxes' lines), the harness's refusals and the ends of every range, a D1 refused and "
    "taken, the pages at the ends of the ranges, the book's populations as beta ver03, the sweep "
    "(`round86/clt_sweep.py`), the monkey with and without odd lists, directed runs on the menu's two plots, and the "
    "checked file.\n\n"
    "**CentralLimit beta ver03** (14 December 2026, round 85;")
print('done')
