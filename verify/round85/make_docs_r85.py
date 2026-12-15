#!/usr/bin/env python3
"""make_docs_r85.py : the documents of round 85 (14 December 2026): CentralLimit beta ver03, starter pack v39, the
Prime Loader v3f and Lessons Learned v7zzzs.  Every replacement is exact and counted.  Run once, from the repository's
root, after make_centrallimit_ver03.py, the pack's two passes and make_v3f.py.
"""
import os
import subprocess


def sub(path, a, b, n=1):
    s = open(path, encoding='utf-8').read()
    assert s.count(a) == n, (path, a[:70], s.count(a))
    open(path, 'w', encoding='utf-8').write(s.replace(a, b))


OLD, NEW = 'v7zzzr', 'v7zzzs'
src, dst = 'docs/lessons-learned_%s.md' % OLD, 'docs/lessons-learned_%s.md' % NEW
assert os.path.exists(src) and not os.path.exists(dst)
subprocess.run(['git', 'mv', src, dst], check=True)

# ---------------------------------------------------------------- Lessons Learned v7zzzs
sub(dst, "*Roger Metcalf & Claude · v7zzzr · 14 December 2026, round 84: an app's program in a copy of the wrong app (",
    "*Roger Metcalf & Claude · v7zzzs · 14 December 2026, round 85: an app without its pragma line, and a program that "
    "draws over the Prime's own Plot view (v7zzzr · 14 December 2026, round 84: an app's program in a copy of the wrong app (")
BLOCK = '''**What changed in v7zzzs** (14 Dec 2026; round 85, `verify/round85/README.md`). CentralLimit beta ver03, and what its making taught.

- **An app's program has no pragma line** (§16; §14 rule 160). Roger, 14 Dec 2026, tested by Roger: "that first line pragma needs to go!!!!!", and "CentralLimit is an app, and it kept going to Symb view when started, I took out that first line and now it starts on the right Splash screen". He had pasted the text into the Connectivity Kit's app editor (the Program tab of the app's copy of Statistics 1Var). On the cloud Virtual Calculator, where the text was written into the app's folder as a file, the line made no difference: with it and without it the app opened on its Numeric view until the program was Checked, Check said "No errors in the program", and then Start showed the opening page. So the line's harm was seen only by the Kit's route, and why is not known. CentralLimit beta ver03 has no pragma line; every other program of `programs/` keeps it, because each is an ordinary program and starts correctly with it.
- **STARTVIEW(1, 1) in a running program draws the Plot view and the program goes on** (§6; §16; the cloud Virtual Calculator, 14 Dec 2026). CentralLimit's menu now calls it and then draws its own buttons on G0, over the Prime's bottom row, and waits for keys and taps with GETKEY and MOUSE as on any page of its own: the picture stays, the buttons work, and the Prime's own Menu, Trace and Zoom do nothing until the program ends. But the Plot view stays the app's view: when the program ended later, the calculator was in the Plot view with a picture of the dashboard still on the screen, and a tap at the bottom brought the Plot view's own soft keys (Zoom, Trace, Go To, Defn, Menu) over that picture. CentralLimit therefore draws the Numeric view, STARTVIEW(2, 1), when its dashboard is left after such a plot (§14 rule 161).
- **Esc in the Prime's own Plot view goes to Home, and a View-menu page goes back to the view the View key was pressed from** (§16). From the Plot view that the menu's "Plot population (built-in)" opened, Esc went to Home (that is why Roger could not get back to the dashboard); and a page opened from the View menu while Home was in front ("Square-root law") went back to Home at its key.
- **A monkey run of CentralLimit gets 120 seconds** (§14 rule 15). The PC harness draws a sample of 100 members 2,000 times slowly: a directed run that ended OK in 29.3 s had been called FREEZE at the 30-second limit.
- **The monkey found a form of CentralLimit that took a list** (§4). Round 4 (1 Nov 2026) typed every number field of 14 programs `{name,[0]}`; CentralLimit was out of the harness's reach then and kept six forms with plain fields. Its directed runs typed a list into "Samples:", and `IP` of the list stopped the harness ("IP given a list is not covered"). Beta ver03 types the fields.

'''
sub(dst, "**What changed in v7zzzr** (14 Dec 2026; round 84,", BLOCK + "**What changed in v7zzzr** (14 Dec 2026; round 84,")
s = open(dst, encoding='utf-8').read()
i = s.index('\n159. **Before an app')
j = s.index('\n', i + 1)
R = ('\n160. **An app\'s program has no pragma line** (v7zzzs; CentralLimit beta ver03): pasted into the Connectivity Kit\'s '
     'app editor with the line first, Roger\'s app started on the Symbolic view, and without it on its own opening page. '
     'Every ordinary program keeps the line.'
     '\n161. **A program that calls STARTVIEW and goes on leaves that view as the app\'s view; draw the view the calculator '
     'should keep before the program ends** (v7zzzs; CentralLimit beta ver03): after its plot page, leaving the dashboard '
     'showed the Prime\'s Plot view under a picture of the dashboard, so the dashboard ends with STARTVIEW(2, 1).')
s = s[:j] + R + s[j:]
open(dst, 'w', encoding='utf-8').write(s)
sub(dst, "**Round 81, 13 December 2026 (v7zzzp): 48 programs of the main set have the next version,",
    "**Round 85, 14 December 2026 (v7zzzs): CentralLimit beta ver03** (`verify/round85/README.md`; starter pack v39, the "
    "Prime Loader v3f): no pragma line; the dashboard menu's two plots carry Pop, Means and Back buttons; the six forms "
    "take numbers only.\n\n"
    "**Round 81, 13 December 2026 (v7zzzp): 48 programs of the main set have the next version,")

# ---------------------------------------------------------------- the links to it
sub('README.md', 'docs/lessons-learned_v7zzzr.md', 'docs/lessons-learned_v7zzzs.md', 3)
sub('docs/README.md', '`lessons-learned_v7zzzr.md`', '`lessons-learned_v7zzzs.md`')
sub('START_HERE.md', 'docs/lessons-learned_v7zzzr.md', 'docs/lessons-learned_v7zzzs.md', 2)
sub('CLAUDE.md', 'then `docs/lessons-learned_v7zzzr.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzzs.md` (or the newest letter)')

# ---------------------------------------------------------------- CLAUDE.md
C = 'CLAUDE.md'
sub(C, "Lessons Learned v7zzzr with rule 159) is the newest, round 83's",
    "Lessons Learned v7zzzr with rule 159) the one before it, round 83's")
sub(C, "round 84's (14 Dec 2026: no program changed;",
    "round 85's (14 Dec 2026: CentralLimit beta ver03, built from beta ver02 by `verify/round85/make_centrallimit_ver03.py`: "
    "no pragma line, because with it the app that Roger pasted in by the Connectivity Kit started on the Symbolic view and "
    "without it on its opening page; the dashboard menu's two plots show the Prime's own histogram with Pop, Means and Back "
    "buttons, after \"we need a soft key to exit the plot or go back\"; the six forms take numbers only; its verify script, "
    "`verify/verify_CentralLimit_beta_ver03.py`, a Check and a tour on the Virtual Calculator, starter pack v39, the Prime "
    "Loader v3f by `verify/round85/make_v3f.py`, and Lessons Learned v7zzzs with rules 160 and 161) is the newest, "
    "round 84's (14 Dec 2026: no program changed;")
sub(C, "Every program's first line is `#pragma mode( separator(.,;) integer(h32) )`.",
    "Every program's first line is `#pragma mode( separator(.,;) integer(h32) )`, but for CentralLimit, the app: since its "
    "beta ver03 (round 85) its program has no pragma line, because with the line first the app that Roger pasted in by "
    "the Connectivity Kit started on the Symbolic view, and without it on its own opening page (Roger, 14 Dec 2026: "
    "\"that first line pragma needs to go!!!!!\"; Lessons Learned v7zzzs rule 160).")
sub(C, "(`python3 tools/make_starter_pack_v9.py v39 --kit $HPKIT`)", "(`python3 tools/make_starter_pack_v9.py v40 --kit $HPKIT`)")
sub(C, "(`BONUS` in `prime-loader/build_loader_v3e.py`)", "(`BONUS` in `prime-loader/build_loader_v3f.py`)")
sub(C, "**The Prime Loader** (`prime-loader/`, v3e since 13 Dec 2026, which is v3d's page built from starter pack v38,",
    "**The Prime Loader** (`prime-loader/`, v3f since 14 Dec 2026, which is v3e's page built from starter pack v39, whose "
    "CentralLimit is beta ver03 (round 85); v3e, of 13 Dec 2026, was v3d's page built from starter pack v38,")
sub(C, "The build makes the groups (`build_loader_v3e.py`:", "The build makes the groups (`build_loader_v3f.py`:")
sub(C, "Its test (`tests/test_loader_v3e.js`, about twenty-five minutes)", "Its test (`tests/test_loader_v3f.js`, about twenty-five minutes)")
sub(C, "**One file, one name**: `PrimeLoader_v3e.html`,", "**One file, one name**: `PrimeLoader_v3f.html`,")

# ---------------------------------------------------------------- README.md
RD = 'README.md'
sub(RD, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip')
t = open(RD, encoding='utf-8').read()
i = t.index('> ⚠️ **CentralLimit: read this before installing it.**')
j = t.index('> *Found the hard way on 27 October 2026', i)
assert t[i:j].count('CentralLimit_beta_ver02') == 6                     # the install steps only; the notes link of beta ver02 stays
t = t[:i] + t[i:j].replace('CentralLimit_beta_ver02', 'CentralLimit_beta_ver03') + t[j:]
open(RD, 'w', encoding='utf-8').write(t)
sub(RD, 'paste the whole of `programs/CentralLimit_beta_ver03.txt` → save.',
    'paste the whole of `programs/CentralLimit_beta_ver03.txt` → save. The file has no `#pragma` line on purpose: '
    'with that line first, the app that Roger pasted in this way started on the Symbolic view, and without it on its '
    'own opening page (14 December 2026).')
sub(RD, '**"Syntax Error" at line 1963, `Hwidth := cltMW;`, means that the copy was saved from another app.** A copy of '
    'Solve gave exactly that on the Virtual Calculator, and so did a copy of Statistics 2Var',
    '**"Syntax Error" at the line `Hwidth := cltMW;` (line 1990 of beta ver03) means that the copy was saved from another '
    'app.** With beta ver02 a copy of Solve gave exactly that on the Virtual Calculator, at that line (then line 1963), '
    'and so did a copy of Statistics 2Var')
sub(RD, '**CentralLimit** (beta ver02, 13 December 2026:',
    '**CentralLimit** (beta ver03, 14 December 2026: no pragma line, because with it the app pasted in by the Connectivity '
    'Kit started on the Symbolic view; Plot population and Plot sample means, from the dashboard\'s own menu, show the '
    'Prime\'s own histogram with **Pop**, **Means** and **Back** buttons, where before there was no way back to the '
    'dashboard; and the six forms take numbers only ([round 85](verify/round85/README.md); '
    '[notes](docs/changes/CentralLimit_beta_ver03_CHANGES.md)); beta ver02, 13 December 2026:')

# ---------------------------------------------------------------- prime-loader/README.md
PL = 'prime-loader/README.md'
sub(PL, '| `PrimeLoader_v3e.html` |', '| `PrimeLoader_v3f.html` |')
sub(PL, '| `loader_template_v3e.html` |', '| `loader_template_v3f.html` |')
sub(PL, '| `build_loader_v3e.py` | `python3 build_loader_v3e.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip',
    '| `build_loader_v3f.py` | `python3 build_loader_v3f.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip')
sub(PL, '| `tests/test_loader_v3e.js` | The Chromium test: `node tests/test_loader_v3e.js PrimeLoader_v3e.html '
    '../starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip`',
    '| `tests/test_loader_v3f.js` | The Chromium test: `node tests/test_loader_v3f.js PrimeLoader_v3f.html '
    '../starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip`')
sub(PL, '### What v3e changes (13 December 2026): new versions of 48 programs\n',
    '### What v3f changes (14 December 2026): CentralLimit beta ver03\n\n'
    'v3f is v3e\'s page built from starter pack v39, whose CentralLimit is beta ver03 (round 85, `verify/round85/README.md`): '
    'its program has no pragma line, the dashboard menu\'s two plots carry Pop, Means and Back buttons, and its six forms '
    'take numbers only. Every other file of the pack is v38\'s, byte for byte (`verify/round85/pack_compare_output.txt`). '
    'CentralLimit gains one older name, CentralLimit_beta_ver02, which the Virtual Calculator\'s route moves into the '
    'backup. CentralLimit, the app, does not travel by the cable, so the cable\'s counts and the Samples are v3e\'s.\n\n'
    '### What v3e changes (13 December 2026): new versions of 48 programs\n')

# ---------------------------------------------------------------- verify/README.md
VR = 'verify/README.md'
sub(VR, "**Round 84** (14 December 2026;",
    "**CentralLimit beta ver03** (14 December 2026, round 85; `verify/round85/`, whose README is the round's account): no "
    "pragma line; the dashboard menu's two plots carry Pop, Means and Back buttons; the six forms take numbers only. "
    "`verify_CentralLimit_beta_ver03.py` and its saved output: the build, the text, the harness's paths through the new "
    "page, START() and Plot() as beta ver02, 300 monkey runs and two sets of directed runs, and the checked file.\n\n"
    "**Round 84** (14 December 2026;")
print('done')
