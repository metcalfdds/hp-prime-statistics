#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r74.py -- the documents of round 74 (9 December 2026): Lessons Learned v7zzzk (from v7zzzj, moved first with
git mv), the links to it, and SpatterLab and IconProbe in the READMEs and in CLAUDE.md.  Every replacement is exact and counted.

    git mv docs/lessons-learned_v7zzzj.md docs/lessons-learned_v7zzzk.md
    python3 verify/round74/make_docs_r74.py
"""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)


def edit(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new, n in pairs:
        if s.count(old) != n: sys.exit('STOP %s: found %d, expected %d: %s' % (path, s.count(old), n, old[:70]))
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='\n').write(s)
    print('edited', path)


LL = 'docs/lessons-learned_v7zzzk.md'
OLD_HEAD = '*Roger Metcalf & Claude \u00b7 v7zzzj \u00b7 8 December 2026, night, round 71: what our Virtual Calculator said about the programs printed in a new book on the Prime (v7zzzi \u00b7'
NEW_HEAD = ('*Roger Metcalf & Claude \u00b7 v7zzzk \u00b7 9 December 2026, round 74: a picture inside a program, and SpatterLab beta ver01 '
            '(v7zzzj \u00b7 8 December 2026, night, round 71: what our Virtual Calculator said about the programs printed in a new book on the Prime (v7zzzi \u00b7')
WHAT = '''**What changed in v7zzzk** (9 Dec 2026; round 74, `verify/round74/README.md`). Roger asked for more showcase programs ("Sure add them in--we want to show off the HP and your amazing work"), and SpatterLab beta ver01, bloodstains on a floor, is the first of three. While it was written he asked "CAn our programs use photos?", and `diagnostics/IconProbe_beta1.txt` answered on our Virtual Calculator 2.4.2 (build 2026-09-09). No program of the main set changed.

- **A program can carry a picture, and the Prime draws it only where the picture's alpha is 0** (\u00a76; \u00a714 rule 139). A line `ICON name 89504E47...;`, before the first routine, holds a PNG file written as hexadecimal digits, and `BLIT_P(G0, x, y, "name")` draws it (Pong and IMC2 in `D:\\HP-Prime` do this). The first probe held six ordinary PNG files: Check said "No errors in the program", `GROBW_P("name")` gave each picture's width, and **nothing was drawn**. A picture of IMC2 drew at once. Its PNG has a tRNS chunk (one alpha value for each colour of the palette), and every alpha is 0. A PNG file says 0 for see-through and 255 for solid; the Prime reads the number the other way round, as its own colours do (`#AARRGGBB` with AA = 0 solid). An ordinary PNG has no alpha, which is read as 255, and so it is drawn see-through. The second probe proved it picture by picture: a palette with a tRNS chunk of zeros drew and the same palette without one did not; RGBA with alpha 0 drew and RGBA with alpha 255 did not.
- **What a picture costs** (\u00a76). A made-up photograph of 72 by 54 pixels cost 5,740 characters with a palette of 64 colours and 2,990 with 16 colours at 4 bits (coarser, but it drew); 160 by 120 cost 35,686; the whole screen, 320 by 240 with 256 colours, cost 119,948 characters in one line, and Check took that line. The 10-argument `BLIT_P` drew the small picture at twice its size, a picture went through `G1` and on to the screen, and `GROBW_P("name")` and `GROBH_P("name")` gave 72 and 54. Every ICON of the library is a PNG; a JPEG was not tried. None of this has run on a G1 or a G2.
- **A file put into the calculator's folder is listed last in the Program Catalog, and the list wraps** (\u00a716). The catalog lists the programs last used first and a new file at the bottom; Up from the top row goes to the last row. `check_all.py` did not find the new file in 300 seconds; going Up from the top found it at once.
- **A search for "a program like ours" covers the worksheets too, and the credits say what the search covered** (\u00a714 rule 140). The search before SpatterLab looked through the library's programs and found none about bloodstains. A worksheet in the same folder, "Blood Spots" (MORAVIA Education, 2014), has students drop ink from several heights and fit the stain's diameter to the height with the Statistics 2Var app. It has no program and asks a different question, so SpatterLab's "written new" stands, and its change note names the worksheet.
- **From SpatterLab's checks.** The harness gives `ASIN(1) / 1.5707963267949` as 0.9999999999999978 where the Prime's 12 digits give 1, so a verify script compares the angle unit within 1E-12. The harness captures a page at its `BLIT_P`, before `DRAWMENU`, so the soft keys of a page are read from the next capture that has them. And six of the program's variables (`sxX`, `sxN` and four more) were spelled like locals of other programs: harmless on the calculator, where only routine names are shared, and renamed all the same.

'''
G6_OLD = '- Screen is 320\u00d7240, origin top-left, y increases **down**.'
G6_NEW = ('- **A picture in a program: an `ICON` line, with alpha 0** (v7zzzk; `diagnostics/IconProbe_beta1.txt` on the Virtual Calculator, `verify/round74/vc_iconprobe/`). '
          '`ICON name <the PNG file in hexadecimal>;` before the first routine, then `BLIT_P(G0, x, y, "name")`, or the 10-argument form to draw it larger. The Prime draws a pixel '
          'only where the PNG\'s alpha is 0, the other way round from the PNG standard, so save a palette picture with a tRNS chunk of zeros (Pillow: `img.save(f, "PNG", '
          'transparency=bytes(n))` for n colours) or an RGBA picture with its alpha channel at 0. An ordinary PNG passes Check, answers `GROBW_P`, and is not drawn. 72 by 54 pixels '
          'with 64 colours is about 5,700 characters of program; the whole screen is about 120,000.\n' + G6_OLD)
R_OLD = '138. **A program printed in a book is Checked and run on the Virtual Calculator before anything is taken from it, and its answers are worked out again** (v7zzzj).'
R_NEW = ('139. **A picture for an `ICON` line is saved with alpha 0, by the program\'s build script, and is looked at on the Virtual Calculator before it is called drawn** (v7zzzk). '
         'Check and `GROBW_P` both pass for a picture that the Prime does not draw, and the harness does not draw pictures at all. A photograph is the author\'s own, with nothing '
         'from a case in it, and its EXIF data are stripped before it goes into the repository.\n'
         '140. **A search for "a program like ours" covers the library\'s worksheets and PDFs as well as its programs, and the credits say what the search covered** (v7zzzk). '
         '"Blood Spots" (MORAVIA Education, 2014) was in `D:\\HP-Prime` beside the programs that the search for SpatterLab read.\n')
S16_OLD = '## 16 \u00b7 Testing on the Virtual Calculator (v7h, v7i)\n'
S16_NEW = (S16_OLD + '\n- **A file put into the calculator\'s folder is listed last in the Program Catalog, and the list wraps** (v7zzzk). The catalog lists the programs last used '
           'first; Up from the top row goes to the last row, which is the quick way to a new file.\n')

s = io.open(LL, encoding='utf-8').read()
for old, n in ((OLD_HEAD, 1), ('**What changed in v7zzzj**', 1), (G6_OLD, 1), (R_OLD, 1), (S16_OLD, 1)):
    if s.count(old) != n: sys.exit('STOP Lessons Learned: found %d, expected %d: %s' % (s.count(old), n, old[:60]))
s = s.replace(OLD_HEAD, NEW_HEAD)
lines = s.split('\n')
if not lines[1].endswith(')))))))*'): sys.exit('STOP: the header line does not end as expected')
lines[1] = lines[1][:-1] + ')*'
s = '\n'.join(lines)
s = s.replace('**What changed in v7zzzj**', WHAT + '**What changed in v7zzzj**').replace(G6_OLD, G6_NEW).replace(S16_OLD, S16_NEW)
i = s.index(R_OLD); j = s.index('\n', i) + 1
s = s[:j] + R_NEW + s[j:]
io.open(LL, 'w', encoding='utf-8', newline='\n').write(s)
print('wrote', LL)

for path, n in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    edit(path, [('lessons-learned_v7zzzj.md', 'lessons-learned_v7zzzk.md', n)])

edit('README.md', [(
    'All three have been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2**.',
    'SpatterLab (beta ver01, 9 December 2026) draws bloodstains on a floor: a finger moves the source of the blood, every stain changes its shape and its direction with '
    'it, the lines drawn back along the stains cross under the source, and the strings that rise from the stains show how high the source was, and how gravity makes '
    'the strings pass above it. All four have been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2**.', 1)])
edit('extras/README.md', [(
    'that show off the Prime\'s graphics (6 December 2026).', 'that show off the Prime\'s graphics (6 December 2026), and since 9 December 2026 a fourth, from forensic science.', 1),
    ('with a tap to zoom in. See its own README. |',
     'with a tap to zoom in. **SpatterLab** (beta ver01) draws bloodstains on a floor, the lines back along them, and the strings that rise from them, with a source of '
     'the blood that a finger moves. See its own README. |', 1)])
edit('extras/showcase/README.md', [(
    'He chose the electric field for physics, the bridge truss for engineering, and the Mandelbrot set for mathematics.\n',
    'He chose the electric field for physics, the bridge truss for engineering, and the Mandelbrot set for mathematics. On 9 December 2026 he asked "are there any new plots '
    'you would add to the Gallery/Showcase?", and then said "Sure add them in--we want to show off the HP and your amazing work": bloodstain patterns, from forensic science, '
    'is the first of three more, and the chaos game and the Lorenz attractor are to follow.\n', 1),
    ('Each program\'s `_checked.zip` holds',
     '| `SpatterLab_beta_ver01.txt` | **Bloodstains on a floor**, seen from above: each stain is an oval whose shape gives the angle at which its drop hit, and a finger moves '
     'the source of the blood while every stain changes with it. Lines drawn back along the long stains cross under the source (least squares), and a second page shows the '
     'strings that rise from the stains, from the side, with each drop\'s true path. With gravity turned on, every string passes above the source by exactly the distance that '
     'its drop fell. A third page shows one stain and the angle that makes it. Help page 4 tells how the picture is drawn. A teaching aid: not validated for forensic or legal '
     'use. | Checked and toured on the Virtual Calculator (round 74); not yet on a G1 or a G2. Change note: `docs/changes/SpatterLab_beta_ver01_CHANGES.md`. |\n\n'
     'Each program\'s `_checked.zip` holds', 1),
    ('| Program | What it shows | Status |\n| --- | --- | --- |\n', '| Program | What it shows | Status |\n| --- | --- | --- |\n', 1)])
edit('verify/README.md', [(
    '**Round 44: the Handbook\'s year in six candidates, and IDLab\'s two colors**',
    '**SpatterLab, the fourth showcase program** (9 December 2026, round 74; `extras/showcase/`; `verify/round74/`, whose README is the round\'s account): '
    '`verify_SpatterLab_beta_ver01.py` and its saved output, 51 checks, 0 failures, the checked file included (S the source, with the build script\'s own check; A `sxCalc` '
    'against numpy and against a projectile worked out another way, `sxEst` against numpy\'s least squares, the two exact facts of help page 3, every refusal, a model of the '
    'calculator\'s 12 digits, the page of one stain at its 81 angles, and what the two pages draw against what they list; B every soft key, key, tap, drag, menu item, refusal '
    'and Cancel, the hidden source, and the same pictures in degrees; T the work of one frame). Its monkey test: 1,000 runs, 1,000 OK (`round74/monkey_SpatterLab_beta_ver01.txt`); '
    'its Check and tour are `round74/vc_record_r74.txt`, with 42 captures in `round74/vc_spatterlab/`, 16 of which `round74/read_tour.py` reads and compares with their own '
    'pixels. The same record has `diagnostics/IconProbe_beta1.txt`, the probe of pictures in a program, with its captures in `round74/vc_iconprobe/`.\n\n'
    '**Round 44: the Handbook\'s year in six candidates, and IDLab\'s two colors**', 1)])
edit('CLAUDE.md', [(
    'round 73\'s (9 Dec 2026, morning: the Prime Loader v3b, with TTestLabG in Chapter 15, made by `verify/round73/make_v3b.py` after the check of the book\'s reading pin v20 '
    'against the main set found that Chapter I.15 uses it) is the newest, round 72\'s',
    'round 74\'s (9 Dec 2026: SpatterLab beta ver01, a fourth showcase program, bloodstains on a floor, written by `verify/round74/make_spatterlab.py` from a template, '
    'FieldLab\'s helpers and help pages set by the measured glyph widths, with its Virtual Calculator tour, whose captures `verify/round74/read_tour.py` reads, and '
    '`diagnostics/IconProbe_beta1.txt`, which showed that a program can carry a picture in an ICON line and that the Prime draws it only where its alpha is 0, with Lessons '
    'Learned v7zzzk) is the newest, round 73\'s (9 Dec 2026, morning: the Prime Loader v3b, with TTestLabG in Chapter 15, made by `verify/round73/make_v3b.py` after the check '
    'of the book\'s reading pin v20 against the main set found that Chapter I.15 uses it) the one before it, round 72\'s', 1),
    ('whose picture is drawn by a `#PYTHON` block that `verify/round60/py_engine.py` runs in CPython beside the harness. Whether the pack or the Loader offers them is the author\'s decision.',
     'whose picture is drawn by a `#PYTHON` block that `verify/round60/py_engine.py` runs in CPython beside the harness. SpatterLab beta ver01, bloodstains on a floor (round 74, '
     '9 Dec 2026; Roger: "Sure add them in--we want to show off the HP and your amazing work"), is the fourth, and the first of three more: the chaos game and the Lorenz '
     'attractor are to follow. Whether the pack or the Loader offers them is the author\'s decision.\n'
     '- **A picture in a program** (9 Dec 2026, round 74; Roger: "CAn our programs use photos?"; "OK let\'s try that --small photos"). A line `ICON name <a PNG file in '
     'hexadecimal>;` before the first routine holds it, and `BLIT_P(G0, x, y, "name")` draws it. **The Prime draws a pixel only where the PNG\'s alpha is 0**, the other way '
     'round from the PNG standard, so a picture is saved with a tRNS chunk of zeros (a palette) or an alpha channel of zeros (RGBA); an ordinary PNG passes Check and is not '
     'drawn (`diagnostics/IconProbe_beta1.txt`, `verify/round74/make_iconprobe.py`, Lessons Learned v7zzzk rule 139). A picture is written into its program by the build script, '
     'never pasted, and is looked at on the Virtual Calculator, because the harness draws no pictures. About 5,700 characters for 72 by 54 pixels with 64 colours; keep a '
     'program\'s pictures small. A photograph is Roger\'s own, with nothing from a real case, and its EXIF data are stripped before it goes into the repository. No program of '
     'ours carries one: when Roger saw SpatterLab\'s drawn pages beside the probe\'s pictures, he kept the drawings ("These disgrams you drew would be better", 12:24).', 1)])
