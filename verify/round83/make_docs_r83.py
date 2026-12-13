#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r83.py -- round 83 (13 Dec 2026): ChaosLab beta ver03's change note, the round's README and record of the
Virtual Calculator, the places of four documents that name ChaosLab, and Lessons Learned v7zzzq with rule 158.  Every
count is read from the round's own records, and each edit of a document is an exact replacement that must match once.
It runs after round 82's make_docs_r82.py, because its anchors are texts that that script writes.

    python3 verify/round83/make_docs_r83.py [--dry]
"""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import make_round83 as B  # noqa: E402
os.chdir(ROOT)
DRY = '--dry' in sys.argv
WROTE = []


def rd(p): return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    WROTE.append(p)
    if not DRY:
        io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        sys.exit('make_docs_r83: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


def last(p): return rd(p).strip().split('\n')[-1].strip()


# ---- the round's records ----
V = rd('verify/verify_ChaosLab_beta_ver03_output.txt')
m = re.match(r'(\d+) checks, 0 failed', last('verify/verify_ChaosLab_beta_ver03_output.txt'))
if not m: sys.exit('make_docs_r83: verify_ChaosLab_beta_ver03_output.txt does not end "N checks, 0 failed"')
NCHK = int(m.group(1))
m2 = re.search(r'PASS L2 .*\((\S+) bars in all\).*the least is (\S+) rows', V); m3 = re.search(r'PASS L3 .*\((\S+) of the bars of the sweep\).*everywhere else \((\S+) bars\)', V)
m4 = re.search(r'PASS L4 .*: in (\S+) of its bars the black line runs through the percent', V)
if not (m2 and m3 and m4): sys.exit('make_docs_r83: part L of the verify output was not found')
BARS, LEAST, LIFTED, KEPT, MET = m2.group(1), int(float(m2.group(2))), m3.group(1), m3.group(2), m4.group(1)
mk = rd('verify/round83/monkey_ChaosLab_beta_ver03.txt')
m = re.search(r'(\d+) runs, (\d+) events each', mk); k = re.search(r'^\s*OK\s+(\d+)\s*$', mk, re.M)
if not (m and k and m.group(1) == k.group(1)): sys.exit('make_docs_r83: the monkey test did not end all OK')
MONKEY = int(m.group(1))
CHK = rd('verify/round83/check_log.txt')
m = re.search(r'^ChaosLab_beta_ver03 \| editor title [^\n]*\| box \'[^\']*No errors in the program\' \| (\d\d:\d\d)', CHK, re.M)
if not m: sys.exit('make_docs_r83: no Check of ChaosLab_beta_ver03 in check_log.txt')
CHECK = m.group(1)
g = rd('verify/round83/gate_ChaosLab_beta_ver03.txt')
if 'RESULT: PASS' not in g or '1. hp-prime-kit lint: 0 error(s)' not in g: sys.exit('make_docs_r83: the gate')
RB = rd('verify/round83/read_bars_output.txt')
m = re.search(r'(\d+) captures of beta ver03 read; (\d+) bars end 3 to 16 pixels under their black line and have their percent above the line; 0 bars not clear', RB)
if not m: sys.exit('make_docs_r83: read_bars_output.txt does not say that every bar is clear')
NCAP, NLIFT = int(m.group(1)), int(m.group(2))
NBARS = len(re.findall(r'^  v3_bars_\S+\s+bar [A-H]:', RB, re.M))
OTHERS = {}
for f in ('LorenzLab_beta_ver02', 'FieldLab_beta_ver01', 'TrussLab_beta_ver01', 'MandelLab_beta_ver01', 'SpatterLab_beta_ver02'):
    m = re.match(r'(\d+) checks, 0 failed', last('verify/verify_%s_output.txt' % f))
    if not m: sys.exit('make_docs_r83: verify_%s_output.txt does not end "N checks, 0 failed"' % f)
    OTHERS[f] = int(m.group(1))
new = rd('%s/%s.txt' % (B.SHOW, B.NEW)); old = B.old_source()
LN = next(i + 1 for i, l in enumerate(new.split('\n')) if l.startswith('      shP := 190 - ROUND(150 * kgPr(shK) / shT, 0);'))

# ---- the change note ----
wr('docs/changes/ChaosLab_beta_ver03_CHANGES.md', '''# ChaosLab_beta_ver03: changes (13 December 2026)

Round 83 of 13 December 2026. On ChaosLab's page of bars, a bar's percent now keeps clear of the black line at its corner's probability.

## Why

The page of bars shows, for each corner, a bar as tall as the proportion of the moves that went toward that corner, with the percent written above the bar, and a black line at the corner's probability. Round 82's tour on the Virtual Calculator, which looked at the new words of beta ver02, showed a fault that has nothing to do with words: the third bar stood at 31.5%%, a little under its black line at 33.3%%, and the line ran through "31.5%%" (`verify/round82/vc/chaos_bars.png`).

The page drew each percent 13 pixels above the top of its bar and drew the black line afterwards, 2 pixels thick. On that capture a percent drawn at y has its ink in the 8 rows from y to y + 7. So the line met the percent whenever a bar ended 6 to 14 pixels under its line, and that happens often in the first few thousand moves: at 1,000 moves on the triangle, to about one bar in seven. The code of the page was beta ver01's, line for line, so beta ver01 and beta ver02 both did this. Roger's standing rule for a fault that is found: "FIX IT".

## What changed

1. **The title line 4**: `// CHAOSLAB - beta ver02` became `// CHAOSLAB - beta ver03`, and the header's two lines that name the verify script name `verify_ChaosLab_beta_ver03.py`.
2. **The header's history**: a new entry, which says what changed and why.
3. **The second LOCAL line of `kgShares`**: `LOCAL shY, shV;` became `LOCAL shY, shV, shP, shL;`.
4. **Lines %s to %s of `kgShares`**, before the statement that draws a bar's percent: `shP := 190 - ROUND(150 * kgPr(shK) / shT, 0);` (the row of the black line), `shL := shY;` (the top of the bar), and `IF shY > shP + 2 AND shY < shP + 17 THEN shL := shP + 2; END;`. The percent is then drawn at `shL - 13` where it was drawn at `shY - 13`. So when a bar ends 3 to 16 pixels under its black line, the percent is drawn 11 pixels above the line, and its ink ends 3 rows above the line. In every other case the percent stands where it stood, 13 pixels above the top of its bar.
5. **The opening page**: "beta ver03".

No other line changed: no word, no number and no key. The file has %s lines (ChaosLab_beta_ver02 had %s).

## Checks

- `verify/verify_ChaosLab_beta_ver03.py` (its output is beside it): %d checks, 0 failed, the checked file included. It was written from beta ver02's script by `verify/round83/make_verify_ver03.py`, with a part L new:
  - L1: read back, beta ver03 is beta ver02, and outside the comments three places differ, the ones listed above.
  - L2: the page of bars was drawn in the PC harness for every proportion of the first bar from 0 to 100%% in 600 steps, on the triangle, the triangle with corner A loaded, the square, the carpet's 8 corners and the fern's 4 moves, %s bars in all. The ink of every percent keeps at least %d rows clear of its black line and ends above the top of its own bar.
  - L3: %s of those bars end 3 to 16 pixels under their line and have the percent above the line; the other %s have it where beta ver02 drew it; and but for the lifted percents, the two versions put every percent, line and bar at the same place.
  - L4: beta ver02, run through the same sweep, has the black line through the percent in %s of its bars, each of which ends 6 to 14 pixels under its line.
- The monkey test (`verify/round83/monkey_ChaosLab_beta_ver03.txt`): %s runs of random keys, %s OK.
- `tools/ppl_gate_v1e.py` (`verify/round83/gate_ChaosLab_beta_ver03.txt`): PASS, the kit's lint 0 errors; `tools/case_scan_v3.py --strict` finds nothing, and `tools/fleet_names_v2.py` finds nothing in `programs/` and `extras/showcase/` together.
- The five other showcase scripts were run again, because each reads the other programs' names: LorenzLab %d, FieldLab %d, TrussLab %d, MandelLab %d and SpatterLab %d checks, 0 failed.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at %s under the name ChaosLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`extras/showcase/ChaosLab_beta_ver03_checked.zip`). The program was then run from the Program Catalog (the highlight on its name, then Run), and the page of bars was captured %d times: the triangle at 1,000, 2,000 and 3,000 points, the square at 1,000 and 2,000, the fern at 1,000, and the triangle with corner A loaded at 1,000. `verify/round83/read_bars.py` read the %d bars of those captures pixel by pixel (`read_bars_output.txt`): %d of them end 3 to 16 pixels under their line and have the percent above the line, and no black line comes within 2 rows of a percent. The same reading of round 82's capture of beta ver02 finds the line against the percent of its third bar.

## For the book

No word and no key changed. A picture of the page of bars taken from beta ver01 or beta ver02 may show a black line through a percent; a new capture from beta ver03 does not.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ChaosLab_beta_ver03.hpprgm` on the calculator (the file from `extras/showcase/ChaosLab_beta_ver03_checked.zip`, with the Connectivity Kit), and take any older copy of ChaosLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run. The opening page says "beta ver03".
3. Press a key, then soft key +1,000, then soft key Bars. Look at the three percents: none has a black line through it. A bar that ends a little under its line has its percent above the line.
4. Soft key +1,000 a few more times; look again each time.

## Unresolved

- Not yet on a G1 or a G2.
- With 8 corners (the carpet) the percents of neighboring bars stand close together, as they did before: a percent is about 30 pixels wide and the bars are about 34 pixels apart.
''' % ('{:,}'.format(LN), '{:,}'.format(LN + 2), '{:,}'.format(new.count('\n')), '{:,}'.format(old.count('\n')), NCHK, BARS, LEAST, LIFTED, KEPT, MET,
       '{:,}'.format(MONKEY), '{:,}'.format(MONKEY), OTHERS['LorenzLab_beta_ver02'], OTHERS['FieldLab_beta_ver01'], OTHERS['TrussLab_beta_ver01'],
       OTHERS['MandelLab_beta_ver01'], OTHERS['SpatterLab_beta_ver02'], CHECK, NCAP, NBARS, NLIFT))

# ---- the record of the Virtual Calculator ----
wr('verify/round83/vc_record_r83.txt', '''Round 83: ChaosLab beta ver03, whose page of bars keeps each percent clear of its black line, on the cloud Virtual Calculator
(HP Prime Virtual Calculator 2.4.2, build 2026-09-09, under Wine), 13 December 2026

Before: the new file was written as .hpprgm by hp-prime-kit (it reads back) and copied into Documents\\HP Prime\\Calculators\\Prime while
the calculator was closed; ChaosLab_beta_ver02 was moved out of that folder first.

%s  Program Catalog, Edit, Check (tools/vc_cloud_v2/check_all.py; check_log.txt): "No errors in the program".  Nothing was run.
12:06  Calculator > Exit; the Checked file collected before anything was run (round 82's make_checked_zip.py: it holds the program's
       source and a compiled block; the zip is beside the program in extras/showcase/).

12:07 to 12:09  The tour (vc_tour.py; its log is vc_tour_output.txt): the program from the Program Catalog with the highlight on its
       labeled name, then Run.  The captures are in vc/.
  v3_welcome                 The opening page says "beta ver03".
  v3_bars_triangle_1000      Soft key +1,000, soft key Bars: 35.2%%, 33.3%% and 31.5%%.  The third bar ends 7 pixels under its black line,
                             and "31.5%%" stands above the line, whole.  (In round 82 the same percent, by coincidence, had the line
                             through it.)
  v3_bars_triangle_2000, _3000   +1,000 twice more.
  v3_bars_square_1000, _2000 Rule, Square: 26.3%%, 26.2%%, 24.2%% and 23.3%% at 1,000 points; the two bars under the line at 25%% have
                             their percents above the line.
  v3_bars_fern_1000          Rule, Fern: 0.8%%, 84.9%%, 6.6%% and 7.7%%, on a scale to 100%%.
  v3_bars_loaded_1000        Triangle with corner A loaded: 50.0%%, 25.7%% and 24.3%%.
  chaoslab_ver03_returned    Esc: "ChaosLab: Triangle, 1,000 points; see KG_VALS", whole in the box.
12:10  Calculator > Exit.

read_bars.py read the %d bars of the %d captures of the page of bars pixel by pixel (read_bars_output.txt): %d bars end 3 to 16 pixels
under their black line and have the percent above the line, with 3 rows clear; no black line comes within 2 rows of a percent.  The
same reading of round 82's capture of beta ver02 (verify/round82/vc/chaos_bars.png) finds the line against the percent of the third bar.

The calculator's random numbers are its own, so the percents are what this run drew.  Nothing here ran on a G1 or a G2.
''' % (CHECK, NBARS, NCAP, NLIFT))

# ---- the round's README ----
wr('verify/round83/README.md', '''# Round 83: ChaosLab beta ver03, whose page of bars keeps each percent clear of its black line (13 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Round 82's tour on the Virtual Calculator looked at the new words of ChaosLab beta ver02 and showed a fault of layout on the page of bars: a black line ran through a bar's percent ("31.5%%" under the line at 33.3%%). The page drew a percent 13 pixels above the top of its bar and drew the black line of the corner's probability afterwards, so the two met whenever a bar ended 6 to 14 pixels under its line, which happens often in the first few thousand moves (at 1,000 moves on the triangle, to about one bar in seven). The code was beta ver01's.

Beta ver03 mends it: when a bar ends 3 to 16 pixels under its line, the percent stands above the line. Two more locals and three statements in `kgShares`; no word, number or key changed. `docs/changes/ChaosLab_beta_ver03_CHANGES.md` has the lines.

## The files

| File | What it is |
| --- | --- |
| `make_round83.py` | the build: beta ver03 from beta ver02 (round 82's commit) by exact, counted replacements |
| `gate_ChaosLab_beta_ver03.txt` | the gate: PASS, the kit's lint 0 errors |
| `make_verify_ver03.py`, `part_L.py.txt`, `../verify_ChaosLab_beta_ver03.py` and its output | the verify script, written from beta ver02's with a part L new: %d checks, 0 failed |
| `monkey_ChaosLab_beta_ver03.txt` | the monkey test: %s runs, all OK |
| `check_log.txt`, `make_checked_zip_output.txt` | the Check on the Virtual Calculator, and the zip of the Checked file, which is beside the program |
| `vc_tour.py`, `vc_tour_output.txt`, `vc/`, `read_bars.py`, `read_bars_output.txt`, `vc_record_r83.txt` | the tour of the page of bars on the Virtual Calculator, and the reading of its captures pixel by pixel |
| `make_docs_r83.py` | this README, the record, the change note, the edits of four documents and Lessons Learned v7zzzq |

## What was checked, and what was found

- **In the harness (part L).** The page of bars was drawn for every proportion of the first bar from 0 to 100%% in 600 steps on five rules, %s bars: every percent keeps at least %d rows clear of its line and ends above its own bar; %s percents are lifted above the line, and the other %s stand where beta ver02 drew them. Beta ver02, through the same sweep, has the line through the percent in %s bars.
- **On the Virtual Calculator.** Checked ("No errors in the program"), then %d captures of the page of bars, %d bars: none has a line within 2 rows of its percent, and %d percents stand above their lines (`read_bars_output.txt`).
- **Everything else is beta ver02's.** The script's other checks are beta ver02's and pass; the five other showcase scripts were run again and pass.

## What this taught

The layout check of a verify script compares texts with texts. It does not see a line drawn through a text, and no check of rounds 77 or 82 asked whether a percent and its line could meet. Lessons Learned v7zzzq has the rule (158): where a page draws a label beside a mark whose place depends on the data, sweep the data and ask that the label's ink and the mark keep apart; and measure where a text's ink is on a capture of the calculator (a text of font 1 drawn at y has its ink in rows y to y + 7).

## Not yet done

No G1 or G2 has run beta ver03.
''' % (NCHK, '{:,}'.format(MONKEY), BARS, LEAST, LIFTED, KEPT, MET, NCAP, NBARS, NLIFT))

# ---- extras/showcase/README.md ----
p = 'extras/showcase/README.md'
s = rd(p)
s = rep(s, '| `ChaosLab_beta_ver02.txt` | **The chaos game**:', '| `ChaosLab_beta_ver03.txt` | **The chaos game**:', p + ' the file')
s = rep(s, 'Beta ver02 (13 December 2026) has the book\'s words on its screens, "probability" and "proportion". | Checked and toured on the Virtual '
        'Calculator (beta ver01 in round 77, beta ver02 in round 82); not yet on a G1 or a G2. Change notes: `docs/changes/ChaosLab_beta_ver02_CHANGES.md` and, for the '
        'program as a whole, `docs/changes/ChaosLab_beta_ver01_CHANGES.md`. |',
        'Beta ver02 (13 December 2026) has the book\'s words on its screens, "probability" and "proportion", and beta ver03 (the same day) keeps each bar\'s percent '
        'clear of the black line on the page of bars. | Checked and toured on the Virtual Calculator (beta ver01 in round 77, beta ver02 in round 82, beta ver03 in '
        'round 83); not yet on a G1 or a G2. Change notes: `docs/changes/ChaosLab_beta_ver03_CHANGES.md`, `docs/changes/ChaosLab_beta_ver02_CHANGES.md` and, for the '
        'program as a whole, `docs/changes/ChaosLab_beta_ver01_CHANGES.md`. |', p + ' the status')
wr(p, s)

# ---- the front README ----
p = 'README.md'
s = rd(p)
s = rep(s, 'ChaosLab (beta ver02, 13 December 2026) plays the chaos game:', 'ChaosLab (beta ver03, 13 December 2026) plays the chaos game:', p + ' ChaosLab')
s = rep(s, 'Both have the book\'s words on their screens since 13 December 2026 ([round 82](verify/round82/README.md)).',
        'Both have the book\'s words on their screens since 13 December 2026 ([round 82](verify/round82/README.md)), and ChaosLab beta ver03 keeps each bar\'s percent '
        'clear of the black line on its page of bars ([round 83](verify/round83/README.md)).', p + ' round 83')
wr(p, s)

# ---- verify/README.md ----
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**ChaosLab and LorenzLab beta ver02** (13 December 2026, round 82;',
        '**ChaosLab beta ver03** (13 December 2026, round 83; `extras/showcase/`; `verify/round83/`, whose README is the round\'s account): on the page of bars a '
        'bar\'s percent keeps clear of the black line at its corner\'s probability. `verify_ChaosLab_beta_ver03.py` and its saved output, %d checks, 0 failed, the '
        'checked file included, written from beta ver02\'s script by `round83/make_verify_ver03.py` with a part L new (the page drawn for every proportion on five '
        'rules, %s bars: no percent within 2 rows of its line; beta ver02, through the same sweep, has the line through %s percents). The monkey test: %s runs, all '
        'OK. The Check and the tour are `round83/vc_record_r83.txt`, with %d captures of the page of bars, which `round83/read_bars.py` reads pixel by pixel. The five '
        'other showcase scripts were run again and passed.\n\n'
        '**ChaosLab and LorenzLab beta ver02** (13 December 2026, round 82;' % (NCHK, BARS, MET, '{:,}'.format(MONKEY), NCAP), p)
wr(p, s)

# ---- Lessons Learned v7zzzq ----
s = rd('docs/lessons-learned_v7zzzp.md')
s = rep(s, '*Roger Metcalf & Claude · v7zzzp · 13 December 2026, round 81: the book\'s words on the screens of 48 programs, and how two runs are compared when only words change (',
        '*Roger Metcalf & Claude · v7zzzq · 13 December 2026, round 83: a label and a mark that must not meet (v7zzzp · 13 December 2026, round 81: the book\'s words on '
        'the screens of 48 programs, and how two runs are compared when only words change (', 'the header of Lessons Learned')
i = s.index('\n', s.index('*Roger Metcalf & Claude'))
line = s[:i].rstrip()
if not line.endswith(')*'): sys.exit('make_docs_r83: the header line of Lessons Learned does not end with ")*"')
s = line[:-1] + ')*' + s[i:]
s = rep(s, '**What changed in v7zzzp** (13 Dec 2026; round 81, `verify/round81/README.md`).',
        '**What changed in v7zzzq** (13 Dec 2026; round 83, `verify/round83/README.md`). One rule, from a fault that a tour on the Virtual Calculator showed and no check '
        'had asked about.\n\n'
        '- **A label and a mark whose place depends on the data must be kept apart by the program, and the check must sweep the data** (§6; §14 rule 158). ChaosLab\'s '
        'page of bars wrote each percent 13 pixels above the top of its bar and then drew a black line, 2 pixels thick, at the corner\'s probability. When a bar ended 6 '
        'to 14 pixels under its line, the line ran through the percent, and that happens often in the first few thousand moves ("31.5%" under the line at 33.3%, '
        'on the Virtual Calculator in round 82). Two verify scripts and two tours had passed the page: the layout check compares a text with other texts, not with '
        'lines, and the pages that the scripts drew happened to have their bars above the lines or well under them. Beta ver03 puts the percent above the line when '
        'the bar ends 3 to 16 pixels under it, and its script draws the page for every proportion from 0 to 100% on five rules and asks that the ink of a percent and '
        'its line keep 2 rows apart (`verify/verify_ChaosLab_beta_ver03.py`, part L; `verify/round83/read_bars.py` asks the same of the calculator\'s captures, pixel '
        'by pixel).\n'
        '- **Where a text\'s ink is** (§6). On the Virtual Calculator a text of font 1 drawn at y has its ink in the 8 rows from y to y + 7 (digits and "%": "32.6%" '
        'drawn at y = 55 fills rows 55 to 62). Use that, and not the 13 pixels of a line of text, when a mark must clear a label.\n\n'
        '**What changed in v7zzzp** (13 Dec 2026; round 81, `verify/round81/README.md`).', 'what changed')
s = rep(s, '157. **Build a self-wrapped page in the harness from both files and count its lines and pages** (v7zzzp; `verify/round81/reflow_check.py`).\n',
        '157. **Build a self-wrapped page in the harness from both files and count its lines and pages** (v7zzzp; `verify/round81/reflow_check.py`).\n'
        '158. **Where a label stands beside a mark whose place depends on the data, sweep the data and ask that the two keep apart** (v7zzzq; ChaosLab beta ver03): '
        'the layout check compares texts with texts and does not see a line through a text.\n', 'rule 158')
wr('docs/lessons-learned_v7zzzq.md', s)
if not DRY:
    os.remove('docs/lessons-learned_v7zzzp.md')
nlinks = 0
for p in ('README.md', 'docs/README.md', 'START_HERE.md', 'CLAUDE.md'):
    t = rd(p)
    c = t.count('lessons-learned_v7zzzp.md')
    if c < 1: sys.exit('make_docs_r83: %s does not link Lessons Learned v7zzzp' % p)
    wr(p, t.replace('lessons-learned_v7zzzp.md', 'lessons-learned_v7zzzq.md')); nlinks += c

# ---- CLAUDE.md ----
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'ChaosLab, the chaos game (beta ver01 in round 77, 9 Dec 2026; beta ver02 in round 82, 13 Dec 2026, with the book\'s words on its screens), is the fifth:',
        'ChaosLab, the chaos game (beta ver01 in round 77, 9 Dec 2026; beta ver02 in round 82, 13 Dec 2026, with the book\'s words on its screens; beta ver03 in round '
        '83, the same day, whose page of bars keeps each percent clear of its black line), is the fifth:', p + ' the showcase paragraph')
s = rep(s, 'its records and a README; round 82\'s (13 Dec 2026: the same new words on the screens of two showcase programs,',
        'its records and a README; round 83\'s (13 Dec 2026: ChaosLab beta ver03, built from beta ver02 by `verify/round83/make_round83.py`: on the page of bars a '
        'bar\'s percent stands above the black line of its corner\'s probability when the bar ends a little under the line, after round 82\'s tour showed the line '
        'through a percent; its verify script draws the page for every proportion and asks that percent and line keep apart, and `verify/round83/read_bars.py` reads '
        'the Virtual Calculator\'s captures pixel by pixel; Lessons Learned v7zzzq with rule 158) is the newest, round 82\'s (13 Dec 2026: the same new words on the '
        'screens of two showcase programs,', p + ' round list')
s = rep(s, 'by the monkey test, and by a Check and a tour on the Virtual Calculator) is the newest, round 81\'s (13 Dec 2026: new',
        'by the monkey test, and by a Check and a tour on the Virtual Calculator) the one before it, round 81\'s (13 Dec 2026: new', p + ' round 82 no longer newest')
s = rep(s, '**A showcase program\'s verify script reads the other programs, so all of them are run again when one is added** (round 77: FieldLab\'s check S7 had failed '
        'since round 74).',
        '**A showcase program\'s verify script reads the other programs, so all of them are run again when one is added** (round 77: FieldLab\'s check S7 had failed '
        'since round 74), **or when a program of the main set that they read gets a new version** (round 81: three of them read NetworkLab\'s file by its name of that '
        'day and stopped; `verify/round81/mend_showcase.py`). **Where a page draws a label beside a mark whose place depends on the data, the verify script sweeps the '
        'data and asks that the two keep apart** (round 83: ChaosLab\'s black line ran through a bar\'s percent, and the layout check, which compares texts with texts, '
        'did not see it).', p + ' the showcase rules')
wr(p, s)
print('make_docs_r83%s: %d documents %s; verify %d checks; sweep %s bars, %s lifted, %s kept, %s met in beta ver02; %d captures, %d bars, %d lifted; %d links moved to v7zzzq'
      % (' --dry' if DRY else '', len(set(WROTE)), 'would be written' if DRY else 'written', NCHK, BARS, LIFTED, KEPT, MET, NCAP, NBARS, NLIFT, nlinks))
