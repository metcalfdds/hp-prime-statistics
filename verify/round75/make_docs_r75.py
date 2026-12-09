#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r75.py -- the documents of round 75 (9 December 2026): SpatterLab beta ver02 in the READMEs, in CLAUDE.md and in
Lessons Learned v7zzzk (round 74's letter, which is not merged yet, so it gains a paragraph and keeps its letter).  Every
replacement is exact and counted.

    python3 verify/round75/make_docs_r75.py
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


edit('README.md', [(
    'SpatterLab (beta ver01, 9 December 2026) draws bloodstains on a floor:',
    'SpatterLab (beta ver02, 9 December 2026) draws bloodstains on a floor:', 1),
    ('and how gravity makes the strings pass above it. All four',
     'and how gravity makes the strings pass above it; its page of one stain also shows six painted stains, which are pictures that travel inside the program. All four', 1)])
edit('extras/README.md', [(
    '**SpatterLab** (beta ver01) draws bloodstains on a floor, the lines back along them, and the strings that rise from them, with a source of the blood that a finger moves.',
    '**SpatterLab** (beta ver02) draws bloodstains on a floor, the lines back along them, and the strings that rise from them, with a source of the blood that a finger '
    'moves, and it carries six painted stains as pictures inside the program.', 1)])
edit('extras/showcase/README.md', [(
    '| `SpatterLab_beta_ver01.txt` | **Bloodstains on a floor**', '| `SpatterLab_beta_ver02.txt` | **Bloodstains on a floor**', 1),
    ('A third page shows one stain and the angle that makes it. Help page 4 tells how the picture is drawn.',
     'A third page shows one stain and the angle that makes it, with a painted stain beside the drawn one: six pictures that travel inside the program, in `ICON` lines '
     '(beta ver02). Help page 4 tells how the picture is drawn, and help page 5 how a picture gets into a program.', 1),
    ('Checked and toured on the Virtual Calculator (round 74); not yet on a G1 or a G2. Change note: `docs/changes/SpatterLab_beta_ver01_CHANGES.md`. |',
     'Checked and toured on the Virtual Calculator (beta ver01 in round 74, beta ver02 in round 75); not yet on a G1 or a G2. Change notes: '
     '`docs/changes/SpatterLab_beta_ver02_CHANGES.md` and, for the program as a whole, `docs/changes/SpatterLab_beta_ver01_CHANGES.md`. |', 1)])
edit('verify/README.md', [(
    '**Round 44: the Handbook\'s year in six candidates, and IDLab\'s two colors**',
    '**SpatterLab beta ver02: six painted stains, pictures inside the program** (9 December 2026, round 75; `verify/round75/`, whose README is the round\'s account): '
    '`verify_SpatterLab_beta_ver02.py` and its saved output, 55 checks, 0 failures, the checked file included: beta ver01\'s checks, written from its script by '
    '`round75/make_verify_ver02.py`, and a part P for the pictures (each `ICON` line is the PNG file that `round75/make_pictures.py` paints, with every alpha 0; each painted '
    'stain is as long as its angle says; the page of one stain draws the nearest picture in its frame at each of its 81 angles). The monkey test: 1,000 runs, 1,000 OK. On '
    'the Virtual Calculator `round75/read_pictures.py` compares the 6,480 pixels of each picture on the screen with its PNG file: all the same, in 7 captures. Beta ver01\'s '
    'script and output stay beside it; that script reads its program from git (`git show 686747e:extras/showcase/SpatterLab_beta_ver01.txt`).\n\n'
    '**Round 44: the Handbook\'s year in six candidates, and IDLab\'s two colors**', 1)])
edit('tools/README.md', [(
    '`monkey_v1b.py` and the verify scripts of SampDist v2.3e and BayesTree beta 8f apply it, and so do the newer verify scripts.',
    '`monkey_v1b.py` and the verify scripts of SampDist v2.3e and BayesTree beta 8f apply it, and so do the newer verify scripts. Since 9 December 2026 (fact 15, round 75) '
    'the harness reads past a program\'s `ICON` lines, keeps each picture\'s size and the share of its pixels that the Prime draws (those whose alpha is 0) in `Harness.icons`, '
    'records a `BLIT_P` from a picture\'s name as a shape named ICON, answers `GROBW_P` and `GROBH_P` for a picture\'s name, and calls a name with no `ICON` line an error.', 1)])
edit('CLAUDE.md', [(
    'round 74\'s (9 Dec 2026: SpatterLab beta ver01, a fourth showcase program,',
    'round 75\'s (9 Dec 2026, afternoon: SpatterLab beta ver02, with six painted stains as pictures inside the program, built from round 74\'s template by '
    '`verify/round75/make_spatterlab_ver02.py`, the pictures painted by `verify/round75/make_pictures.py`, the verify script written from beta ver01\'s by '
    '`verify/round75/make_verify_ver02.py` with a part P, fact 15 of `tools/prime_facts_v1.py`, and a Virtual Calculator tour in which '
    '`verify/round75/read_pictures.py` found every pixel of every picture equal to its PNG file\'s) is the newest, round 74\'s (9 Dec 2026: SpatterLab beta ver01, a fourth showcase program,', 1),
    ('with Lessons Learned v7zzzk) is the newest, round 73\'s', 'with Lessons Learned v7zzzk) the one before it, round 73\'s', 1),
    ('SpatterLab beta ver01, bloodstains on a floor (round 74, 9 Dec 2026; Roger: "Sure add them in--we want to show off the HP and your amazing work"), is the fourth,',
     'SpatterLab, bloodstains on a floor (beta ver01 in round 74, 9 Dec 2026; Roger: "Sure add them in--we want to show off the HP and your amazing work"; beta ver02 in '
     'round 75, with six painted stains as pictures inside the program), is the fourth,', 1),
    ('No program of ours carries one: when Roger saw SpatterLab\'s drawn pages beside the probe\'s pictures, he kept the drawings ("These disgrams you drew would be better", 12:24).',
     '**SpatterLab beta ver02 is the first program of ours that carries pictures** (round 75): Roger kept the drawings at first ("These disgrams you drew would be better", '
     '12:24), and then said "well, let\'s do version 2 so we can demo how to do that" (12:29). Its six painted stains, 120 by 54 pixels with one palette of 32 colours, are '
     '39,224 characters; they are painted by a script with numpy and are not photographs, and its help says so. **The harness reads past `ICON` lines and records a `BLIT_P` '
     'from a picture\'s name as a shape named ICON, with the share of the picture\'s pixels that the Prime draws** (`tools/prime_facts_v1.py`, fact 15), so a verify script '
     'checks which picture a page draws and where, and that every alpha is 0; **the tour then compares the screen\'s pixels with the PNG files** '
     '(`verify/round75/read_pictures.py`: every pixel the same). Draw a picture with its name written out in quotation marks; a name put together by the program was not tried.', 1)])
edit('docs/lessons-learned_v7zzzk.md', [(
    '*Roger Metcalf & Claude · v7zzzk · 9 December 2026, round 74: a picture inside a program, and SpatterLab beta ver01 (v7zzzj',
    '*Roger Metcalf & Claude · v7zzzk · 9 December 2026, rounds 74 and 75: a picture inside a program, and SpatterLab beta ver01 and beta ver02 (v7zzzj', 1),
    ('- **A file put into the calculator\'s folder is listed last in the Program Catalog, and the list wraps** (§16). The catalog lists',
     '- **Round 75: SpatterLab beta ver02 carries six pictures, and the screen showed each one pixel for pixel** (`verify/round75/README.md`). Six painted stains of 120 by 54 '
     'pixels, 39,224 characters in all, drawn into `G1` by `BLIT_P(G1, 194, 124, "sxP30")`: on the Virtual Calculator all 6,480 pixels of each picture were the PNG file\'s own, '
     'to the last bit (`verify/round75/read_pictures.py`). Three things were learned on the way. **Several pictures share one palette**: quantized one by one, the small round '
     'stain of 90 degrees came out pale, because few of its pixels are red and its palette gave the reds one colour. **The harness needed a fact**: it stopped at an `ICON` '
     'line, so `tools/prime_facts_v1.py` (fact 15) reads past the lines and records a `BLIT_P` from a picture\'s name. **The gate is slow on long lines of digits**: it took '
     'more than two minutes on IconProbe\'s 198,000 characters, and passed.\n'
     '- **A file put into the calculator\'s folder is listed last in the Program Catalog, and the list wraps** (§16). The catalog lists', 1)])
