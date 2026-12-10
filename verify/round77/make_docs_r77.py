#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r77.py -- round 77 (9 Dec 2026): ChaosLab in the READMEs and in CLAUDE.md, and Lessons Learned v7zzzm (rules
142 to 144), by exact, counted replacements; every file is written at the end, so a failed replacement writes nothing.

    git mv docs/lessons-learned_v7zzzl.md docs/lessons-learned_v7zzzm.md
    python3 verify/round77/make_docs_r77.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
WRITES = {}


def rd(p): return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()
def wr(p, s): WRITES[p] = s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n: sys.exit('make_docs_r77: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:100]))
    return s.replace(a, b)


out = rd('verify/verify_ChaosLab_beta_ver01_output.txt').strip().split('\n')[-1]
assert out.startswith('48 checks, 0 failed'), out
assert rd('verify/round77/read_tour_output.txt').strip().endswith('9 checks, 0 failed')
assert 'OK       1000' in rd('verify/round77/monkey_ChaosLab_beta_ver01.txt')
STATUS = 'Checked and toured on the Virtual Calculator (round 77); not yet on a G1 or a G2. Change note: `docs/changes/ChaosLab_beta_ver01_CHANGES.md`.'
WHAT = ('**The chaos game**: a point jumps part of the way toward a corner that is drawn at random, again and again, and every place where it lands is '
        'marked. Chance alone chooses each corner, and still a pattern appears: the Sierpinski triangle, a carpet, a fern. A finger drags a corner, '
        'and the pattern follows it. Eight rules, among them a square that shows no pattern at all and a square that shows one when no corner may '
        'come up twice running. A second page shows, as bars, how the share of the moves that went toward each corner settles near that corner\'s '
        'chance. Help page 5 tells how the picture is drawn.')

# ------------------------------------------------------------------------------------------------ Lessons Learned v7zzzm
LL = 'docs/lessons-learned_v7zzzm.md'
s = rd(LL)
s = rep(s, '*Roger Metcalf & Claude · v7zzzl · 9 December 2026, afternoon, round 76: a tap on a program\'s name opens the program\'s text (v7zzzk · ',
        '*Roger Metcalf & Claude · v7zzzm · 9 December 2026, afternoon, round 77: ChaosLab beta ver01, and three rules from writing it (v7zzzl · 9 December '
        '2026, afternoon, round 76: a tap on a program\'s name opens the program\'s text (v7zzzk · ', 'LL head')
s = rep(s, 'v3 rewritten 28 September 2026)))))))))*', 'v3 rewritten 28 September 2026))))))))))*', 'LL head end')
s = rep(s, '\n**What changed in v7zzzl** (9 Dec 2026, afternoon; round 76, `verify/round76/README.md`).',
        '\n**What changed in v7zzzm** (9 Dec 2026, afternoon; round 77, `verify/round77/README.md`). ChaosLab beta ver01, the chaos game, is the fifth '
        'showcase program. No program of the main set changed. Three rules came out of writing it.\n\n'
        '- **A loop that runs a thousand times is counted in statements before it is kept** (§13; §14 rule 142). The first build sent each point through '
        'two routines, 26 PPL statements for each point, which is about 4.4 seconds for 1,000 points on a G1 at 0.17 ms a statement, and 6.3 seconds for '
        'the fern. A short loop for the two plain cases costs 6 and 10 statements for each point, about 1.0 and 1.6 seconds, and a dragged corner follows '
        'the finger at about 5 pictures a second by the same count, where the first build gave 1.3. The page is drawn again after every 100 points, '
        'so the wait shows the pattern growing. The two routines stay for the cases that need them, and the verify script compares every pixel of whole '
        'runs with a replica in Python, so the short loops are shown to mark the same points.\n'
        '- **A program that draws at random is checked on the calculator against its own rule** (§16; §14 rule 143). The calculator\'s random numbers are '
        'HP\'s and the harness\'s are Python\'s, so no capture of the Virtual Calculator matches a picture of the harness. In the harness a replica in '
        'Python draws the same numbers in the same order, and every point is compared. On the calculator the reader of the captures checks what the rule '
        'says about every point, whatever numbers were drawn: ChaosLab colors each point for the corner that came up, so each colored pixel must lie in '
        'the small copy of the figure at that corner, and `verify/round77/read_tour.py` found all of them there, within 1.5 pixels, with the '
        'triangle\'s middle and the carpet\'s middle ninth empty. The screen\'s colors are the program\'s own to the last bit, so a pixel is found by '
        'its exact color.\n'
        '- **A verify script that reads the other programs is run again when a program is added** (§14 rule 144). Check S7 of FieldLab\'s script said '
        'that none of FieldLab\'s names is spelled like any word of the other programs, and it read their comments. SpatterLab\'s header credits '
        'FieldLab\'s helpers, so S7 had failed since round 74, and nobody had run FieldLab\'s script since then. S7 now reads code and leaves comments '
        'out (`verify/round77/mend_s7.py`), and the five showcase scripts were all run in this round.\n'
        '- **From ChaosLab\'s checks.** A band holds 312 pixels, and a sentence with a corner\'s letter and a number such as 0.618 can pass it by 12: the '
        'build script measures every sentence with every letter and the widest numbers, and stopped three times before a screen showed a cut text. A '
        'help page said "wherever the point was" of a fact that holds only inside the figure; the verify script now checks the sentence as it is written, '
        'from a start inside and from the program\'s own starts.\n\n'
        '**What changed in v7zzzl** (9 Dec 2026, afternoon; round 76, `verify/round76/README.md`).', 'LL what changed')
s = rep(s, '\n\n## 15 · Current fleet\n',
        '\n142. **Count a loop that runs a thousand times in statements for each turn, and write the plain case short** (v7zzzm). A G1 takes about 0.17 ms '
        'for a PPL statement, so 26 statements for each of 1,000 points are 4.4 seconds and 6 statements are 1.0 second. Keep the general routines for '
        'the cases that need them, give the plain case a loop of its own that leaves out what only another page shows, and let the verify script show '
        'that both mark the same points. Draw the page again every 100 turns, so that the wait shows the work.\n'
        '143. **Check a program that draws at random against a replica in the harness, and against its own rule on the calculator** (v7zzzm). In the '
        'harness, a replica in Python that draws the same random numbers in the same order gives every point. On the calculator the numbers are HP\'s, '
        'so the reader of the captures checks what the rule says about every pixel whatever was drawn; give the pixels a color that says which case '
        'each one is, and the screen keeps that color exactly.\n'
        '144. **Run every verify script that reads the other programs when a program is added, and let a check on names read code, not comments** '
        '(v7zzzm). A credit in a header names another program on purpose.\n\n## 15 · Current fleet\n', 'LL rules')
wr(LL, s)
for p, n in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    wr(p, rep(rd(p), 'lessons-learned_v7zzzl.md', 'lessons-learned_v7zzzm.md', p + ' link', n))

# ------------------------------------------------------------------------------------------------ extras/showcase/README.md, extras/README.md
p = 'extras/showcase/README.md'
s = rd(p)
s = rep(s, 'bloodstain patterns, from forensic science, is the first of three more, and the chaos game and the Lorenz attractor are to follow.',
        'bloodstain patterns, from forensic science, is the first of three more, the chaos game is the second, and the Lorenz attractor is to follow.', p + ' intro')
s = rep(s, '`docs/changes/MandelLab_beta_ver01_CHANGES.md`. |\n\n| `SpatterLab_beta_ver02.txt` ', '`docs/changes/MandelLab_beta_ver01_CHANGES.md`. |\n| `SpatterLab_beta_ver02.txt` ', p + ' the table\'s blank line')
s = rep(s, 'for the program as a whole, `docs/changes/SpatterLab_beta_ver01_CHANGES.md`. |\n',
        'for the program as a whole, `docs/changes/SpatterLab_beta_ver01_CHANGES.md`. |\n| `ChaosLab_beta_ver01.txt` | ' + WHAT + ' | ' + STATUS + ' |\n', p + ' row')
wr(p, s)
p = 'extras/README.md'
s = rd(p)
s = rep(s, 'and since 9 December 2026 a fourth, from forensic science.', 'and since 9 December 2026 a fourth, from forensic science, and a fifth, the chaos game.', p + ' count')
s = rep(s, 'and it carries six painted stains as pictures inside the program. See its own README. |',
        'and it carries six painted stains as pictures inside the program. **ChaosLab** (beta ver01) plays the chaos game: a point jumps toward a corner '
        'drawn at random, the Sierpinski triangle, a carpet or a fern appears, a finger drags a corner, and a page of bars shows each corner\'s share of '
        'the moves beside its chance. See its own README. |', p + ' row')
wr(p, s)

# ------------------------------------------------------------------------------------------------ the front README
p = 'README.md'
s = rd(p)
s = rep(s, 'which are pictures that travel inside the program. All four have been Checked and run on the Virtual Calculator and **not yet on a G1 or a G2**.',
        'which are pictures that travel inside the program. ChaosLab (beta ver01, 9 December 2026) plays the chaos game: a point jumps part of the way '
        'toward a corner drawn at random, again and again, and the Sierpinski triangle, a carpet or a fern appears; a finger drags a corner and the '
        'pattern follows it, and a second page shows each corner\'s share of the moves settling near its chance. All five have been Checked and run on '
        'the Virtual Calculator and **not yet on a G1 or a G2**.', p + ' showcase')
wr(p, s)

# ------------------------------------------------------------------------------------------------ CLAUDE.md
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'is the fourth, and the first of three more: the chaos game and the Lorenz attractor are to follow. Whether the pack',
        'is the fourth, and the first of three more. ChaosLab beta ver01, the chaos game (round 77, 9 Dec 2026), is the fifth: a point jumps toward a '
        'corner drawn at random, a finger drags a corner, and a page of bars shows each corner\'s share beside its chance. The Lorenz attractor is to '
        'follow. **A showcase program\'s verify script reads the other programs, so all of them are run again when one is added** (round 77: FieldLab\'s '
        'check S7 had failed since round 74). Whether the pack', p + ' showcase')
s = rep(s, 'its records and a README; round 76\'s (9 Dec 2026, afternoon: no program changed;',
        'its records and a README; round 77\'s (9 Dec 2026, afternoon: ChaosLab beta ver01, the chaos game, a fifth showcase program, written by '
        '`verify/round77/make_chaoslab.py` from a template, with a short loop for the plain cases after the first build\'s +1,000 was counted at 26 '
        'statements a point, its verify script, whose replica in Python draws the same random numbers, its Virtual Calculator tour by '
        '`verify/round77/vc_tour.py`, whose captures `verify/round77/read_tour.py` reads against the geometry of each rule, `mend_s7.py` for check S7 of '
        'the other showcase scripts, and Lessons Learned v7zzzm with rules 142 to 144) is the newest, round 76\'s (9 Dec 2026, afternoon: no program changed;',
        p + ' round list')
s = rep(s, 'equal to v35\'s, and Lessons Learned v7zzzl has rule 141) is the newest, round 75\'s', 'equal to v35\'s, and Lessons Learned v7zzzl has rule 141) the one before it, round 75\'s', p + ' round 76 no longer newest')
wr(p, s)

# ------------------------------------------------------------------------------------------------ verify/README.md
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**SpatterLab beta ver02: six painted stains, pictures inside the program** (9 December 2026, round 75;',
        '**ChaosLab, the fifth showcase program** (9 December 2026, round 77; `extras/showcase/`; `verify/round77/`, whose README is the round\'s account): '
        '`verify_ChaosLab_beta_ver01.py` and its saved output, 48 checks, 0 failures, the checked file included (S the source, with the build script\'s own '
        'check; A each rule\'s corners and chances, 48,000 moves against a replica in Python that draws the same random numbers, the facts of the help '
        'pages by counting and by geometry, and a model of the calculator\'s 12 digits; B whole runs with every key, tap, drag, menu item and refusal; '
        'T the work of the longest jobs; D the layout). The monkey test: 1,000 runs, 1,000 OK. The Check and the tour are `round77/vc_record_r77.txt`, '
        'with 62 captures in `round77/vc_chaoslab/`, which `round77/read_tour.py` reads pixel by pixel against the geometry of each rule: 9 checks, 0 '
        'failed. `round77/mend_s7.py` mended check S7 of the four other showcase scripts, which read the other programs\' comments and had failed since '
        'round 74; all five scripts were run again.\n\n'
        '**SpatterLab beta ver02: six painted stains, pictures inside the program** (9 December 2026, round 75;', p)
wr(p, s)

for _p, _s in WRITES.items():
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r77: wrote %d documents' % len(WRITES))
