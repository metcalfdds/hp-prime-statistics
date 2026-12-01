#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r41.py -- round 41 (1 Dec 2026): the documents that name FitCheck's version, the starter pack, the Prime
Loader and Lessons Learned, by exact replacements (each old text must stand exactly as many times as listed, or the run
stops and writes nothing):

  README.md                  the pack's link (v34), the Loader's history (v2z), FitCheck's row (beta ver03)
  CLAUDE.md                  the rounds, the Loader v2z and its files, the deletes' count, the largest Sample, the next
                             pack's number
  START_HERE.md, docs/README.md, README.md, CLAUDE.md   the links to Lessons Learned v7zzt
  docs/test-status.md        a new entry for round 41
  verify/README.md           a line for round 41
  prime-loader/README.md     "What v2z changes", and the page's files
  tools/README.md            the next pack's number
  docs/changes/StarterPack_v34_NOTES.md   written new
Its numbers are read from the round's records.
Run from the repository's top folder, after make_ll_v7zzt.py:  python3 verify/round41/make_docs_r41.py
"""
import io, os, re, sys, hashlib

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
EDITS = {}


def edit(path, old, new, times=1):
    EDITS.setdefault(path, []).append((old, new, times))


def rd(p):
    return io.open(p, encoding='utf-8').read()


def grab(pat, text, what):
    m = re.search(pat, text, re.M)
    if not m:
        sys.exit('make_docs_r41: no %s' % what)
    return m.groups()


def n(x):
    return '{:,}'.format(int(x))


# ---------------------------------------------------------------- the records
V = rd('verify/verify_FitCheck_beta_ver03_output.txt')
NCHK = int(grab(r'^(\d+) checks, 0 failed', V, 'verify result')[0])
MO = rd('verify/monkey_FitCheck_beta_ver03_output.txt')
if int(grab(r'^\s+OK\s+(\d+)\s*$', MO, 'monkey OK')[0]) != 1000:
    sys.exit('make_docs_r41: the monkey has not ended 1,000 OK')
SIM = rd('verify/round41/lineup_sim_output.txt')
grab(r'^(12) checks, 0 failed', SIM, 'simulation result')
L3 = re.findall(r'8 or more of 25 do so ([0-9.]+) of the time, where the binomial distribution says ([0-9.e+-]+)', SIM)
if len(L3) != 2:
    sys.exit('make_docs_r41: the two L3 lines')
P8 = '%d to %d times in 100' % (round(100 * min(float(a) for a, b in L3)), round(100 * max(float(a) for a, b in L3)))
B8 = '%g times in 100,000' % round(1e5 * float(L3[0][1]), 1)
LT = rd('prime-loader/tests/test_loader_v2z_output.txt')
NLP, NLF = (int(x) for x in grab(r'^(\d+) PASS, (\d+) FAIL', LT, 'the Loader test'))
if NLF:
    sys.exit('make_docs_r41: the Loader test has failures')
A11 = rd('verify/round41/pages_a11y_output.txt')
NAP, NAF = (int(x) for x in grab(r'^(\d+) PASS, (\d+) FAIL', A11, 'the accessibility check'))
DL = rd('verify/round41/data_loader_page_check_output.txt')
NDP, NDF = (int(x) for x in grab(r'^(\d+) PASS, (\d+) FAIL', DL, 'the Data Loader check'))
BL = rd('verify/round41/build_loader_v2z_output.txt')
SAMPLES = dict((int(a), int(b.replace(',', ''))) for a, b in re.findall(r'^Sample (\d+), [^:]*: \d+ programs?, ([0-9,]+) characters', BL, re.M))
LARGEST = int(grab(r'the largest Sample: ([0-9,]+)', BL, 'largest Sample')[0].replace(',', ''))
MK = rd('verify/round41/make_v2z_output.txt')
CHARS, G1R, G2R, ROOM = grab(r'pack v34: 35 programs by cable, ([0-9,]+) characters, ([0-9,]+) reports of a G1, ([0-9,]+) of a G2, room (\d+)', MK, 'the cable numbers')
P2 = rd('verify/round41/pack_v34_pass2_output.txt')
MB = grab(r'HP_Prime_Statistics_Starter_Pack_v34\.zip: 35 programs and 1 app, and 1 bonus program, ([0-9.]+) MB', P2, 'pack size')[0]
SHA = hashlib.sha256(open('starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip', 'rb').read()).hexdigest()[:12]
NCAP = len([f for f in os.listdir('verify/round41/vc') if f.endswith('.png') and not f.endswith('_x3.png')])
R41 = '([round 41](verify/round41/README.md))'

# ---------------------------------------------------------------- README.md
edit('README.md', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip)**', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip)**')
edit('README.md', 'v2y since 30 November, evening, with starter pack v33, in which BayesTree, BurrLab, FitCheck and TrendTest are beta ver02)',
     'v2y since 30 November, evening, with starter pack v33, in which BayesTree, BurrLab, FitCheck and TrendTest are beta '
     'ver02; v2z since 1 December, with starter pack v34, in which FitCheck is beta ver03)')
edit('README.md', '**FitCheck** (beta ver02, 30 November: when a session has run several tests,',
     '**FitCheck** (beta ver03, 1 December: a lineup of 20 plots on its normality pages, one of the data and 19 of normal '
     'samples of the same size, in which a student tries to pick the data\'s plot, the second idea that Roger asked for from '
     'the journal *Technology Innovations in Statistics Education* ' + R41 + '; beta ver02, 30 November: when a session has '
     'run several tests,')
for path, times in (('README.md', 3), ('START_HERE.md', 2), ('CLAUDE.md', 1), ('docs/README.md', 1)):
    edit(path, 'lessons-learned_v7zzs.md', 'lessons-learned_v7zzt.md', times)

# ---------------------------------------------------------------- CLAUDE.md
edit('CLAUDE.md', "round 40's (30 Nov 2026, night: the candidate BenfordLab, a seventh program for the second volume, with its "
     "Virtual Calculator tours, `diagnostics/BjSeed_beta1.txt`, which puts the ends of the Prime's range into D1, and "
     "Lessons Learned v7zzs) is the newest, round 39's",
     "round 41's (1 Dec 2026, morning: FitCheck beta ver03, a lineup of 20 plots on its normality pages, with "
     "`lineup_sim.py`, which tries the lineup's design with an automatic viewer, a Virtual Calculator tour that found the "
     "data's plot in each capture by its points, starter pack v34, the Prime Loader v2z and Lessons Learned v7zzt) is the "
     "newest, and the newest of the fleet's, round 40's (30 Nov 2026, night: the candidate BenfordLab, a seventh program "
     "for the second volume, with its Virtual Calculator tours, `diagnostics/BjSeed_beta1.txt`, which puts the ends of the "
     "Prime's range into D1, and Lessons Learned v7zzs) the one before it, round 39's")
edit('CLAUDE.md', "returned boxes whole, and Lessons Learned v7zzr) the newest of the fleet's,",
     "returned boxes whole, and Lessons Learned v7zzr) the fleet's newest before round 41's,")
edit('CLAUDE.md', "(`BONUS` in `prime-loader/build_loader_v2y.py`)", "(`BONUS` in `prime-loader/build_loader_v2z.py`)")
edit('CLAUDE.md', "(`prime-loader/`, v2y since 30 Nov 2026, evening, which is v2x's page built from starter pack v33, whose "
     "BayesTree, BurrLab, FitCheck and TrendTest are beta ver02; v2x",
     "(`prime-loader/`, v2z since 1 Dec 2026, which is v2y's page built from starter pack v34, whose FitCheck is beta ver03; "
     "v2y, of 30 Nov 2026, evening, was v2x's page built from starter pack v33, whose BayesTree, BurrLab, FitCheck and "
     "TrendTest are beta ver02; v2x")
edit('CLAUDE.md', "The build makes the groups (`build_loader_v2y.py`:", "The build makes the groups (`build_loader_v2z.py`:")
edit('CLAUDE.md', "(78 less the programs sent since v2y, when four more programs gained a second older name, 74 less them in "
     "v2w and v2x",
     "(79 less the programs sent since v2z, when FitCheck gained a third older name, 78 less them in v2y, when four more "
     "programs gained a second older name, 74 less them in v2w and v2x")
edit('CLAUDE.md', "Its test (`tests/test_loader_v2y.js`, about thirteen minutes)", "Its test (`tests/test_loader_v2z.js`, about thirteen minutes)")
edit('CLAUDE.md', "**One file, one name**: `PrimeLoader_v2y.html`, which needs nothing beside it;",
     "**One file, one name**: `PrimeLoader_v2z.html`, which needs nothing beside it;")
edit('CLAUDE.md', "(`python3 tools/make_starter_pack_v8.py v34 --kit $HPKIT`)", "(`python3 tools/make_starter_pack_v8.py v35 --kit $HPKIT`)")
edit('CLAUDE.md', "the largest Sample, Chapters 7–9, is 1,343,428 characters", "the largest Sample, Chapters 7–9, is %s characters" % n(LARGEST))

# ---------------------------------------------------------------- tools/README.md
edit('tools/README.md', "make_starter_pack_v8.py v34 --kit PATH --checked FOLDER` builds every program in `programs/` into "
     "`starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip` (the next pack's number; v33 is the current one, round 39)",
     "make_starter_pack_v8.py v35 --kit PATH --checked FOLDER` builds every program in `programs/` into "
     "`starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip` (the next pack's number; v34 is the current one, round 41)")

# ---------------------------------------------------------------- docs/test-status.md
edit('docs/test-status.md', "**Test status, 30 November 2026.**\n\n- **30 November 2026, night: round 40.",
     "**Test status, 1 December 2026.**\n\n"
     "- **1 December 2026, morning: round 41. FitCheck beta ver03, a lineup of plots; starter pack v34, the Prime Loader "
     "v2z and Lessons Learned v7zzt (`verify/round41/README.md`).** Roger asked for the two ideas found in the journal "
     "*Technology Innovations in Statistics Education*; this is the second, Casement and McSweeney's (2022) classroom "
     "lineup. On FitCheck's normality pages, More and then Lineup draw 20 small plots, one of the data and 19 of normal "
     "samples of the same size, all in standard units and, when the data are written to a unit, rounded like them; a tap "
     "picks a plot, and the data's plot is framed in red. Finding it is evidence against normality with a p-value of 0.05. "
     "No p-value is given for a class, because everyone's lineup shows the same data and the picks are not independent: "
     "in a simulation, 8 or more of 25 people found normal data %s, where the binomial distribution says %s. "
     "The verify script: %d checks, 0 failed (every made-up value the same as a replica's that draws the same random "
     "numbers, every point and bar where the replica puts it); the design's simulation: 12 checks, 0 failed; the monkey "
     "test: 1,000 runs, 1,000 OK. On the Virtual Calculator the final file was Checked and toured, and in each capture "
     "the tour found the data's plot by its points, the plot that FitCheck framed. The Prime Loader v2z's test: %d PASS, "
     "0 FAIL; the two pages against WCAG 2.1 AA: %d PASS, 0 FAIL. **Not yet run on a G1 or a G2.**\n"
     "- **30 November 2026, night: round 40." % (P8, B8, NCHK, NLP, NAP))

# ---------------------------------------------------------------- verify/README.md
edit('verify/README.md', "\n**BenfordLab beta ver01, a seventh candidate for the second volume** (30 November 2026, night, round 40;",
     "\n**FitCheck beta ver03, a lineup of plots** (1 December 2026, morning, round 41; `verify/round41/`, whose README is the "
     "round's account): `verify_FitCheck_beta_ver03.py` and its saved output, %d checks, 0 failures (S, the source: ver03 is "
     "ver02 with the build's replacements and nothing else; A, the arithmetic: the unit of rounded data, every made-up value "
     "against a replica that draws the same random numbers, every point and bar of the 20 plots; B, every key, tap and "
     "refusal; D, the layout; Z, the checked file); `round41/lineup_sim.py`, the design tried with an automatic viewer, 12 "
     "checks, 0 failures; the monkey test, 1,000 runs, 1,000 OK (`monkey_FitCheck_beta_ver03_output.txt`); and the Virtual "
     "Calculator's tour (`round41/vc_FitCheck.py`, with `round41/vc_lineup.py`, which finds the data's plot in a capture). "
     "FitCheck's earlier scripts still hold its arithmetic and dialog checks: only the lineup, the soft keys of the "
     "normality pages, help and the opening page changed.\n"
     "\n**BenfordLab beta ver01, a seventh candidate for the second volume** (30 November 2026, night, round 40;" % NCHK)

# ---------------------------------------------------------------- prime-loader/README.md
edit('prime-loader/README.md', "The page is one file, `PrimeLoader_v2y.html`,", "The page is one file, `PrimeLoader_v2z.html`,")
edit('prime-loader/README.md', "### What v2y changes (30 November 2026, evening): starter pack v33",
     "### What v2z changes (1 December 2026): starter pack v34\n\n"
     "v2y's page, word for word: its words, its controls and its code did not change "
     "([round 41](../verify/round41/README.md)). It is built from starter pack v34, in which FitCheck is beta ver03, with a "
     "lineup of plots on its normality pages. FitCheck has three older names now, its plain name and its labels of beta "
     "ver01 and beta ver02, and the page takes all three away, as it takes away the older copies of every program: by the "
     "cable, a delete for each, and on the Virtual Calculator, into the backup.\n\n"
     "The Samples hold the same programs as in v2y; the four that hold FitCheck grew with its new file: Sample 1 (Chapters "
     "1–3) %s characters by cable, Sample 2 (Chapters 4–6) %s, Sample 3 (Chapters 7–9) %s, the largest, Sample 4 (Chapters "
     "10–12) %s; Sample 5 (Chapters 13–15) %s, Advanced 1 (EpiStats) %s, Advanced 2 %s and Advanced 3 %s are as before. The "
     "35 programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can "
     "stand on a calculator under %s names in all, each program's own name and its older names.\n\n"
     "`verify/round41/make_v2z.py` made the build, the page's source and the test from v2y's, each by exact replacements, "
     "with the cable's numbers counted from pack v34. `loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change. "
     "`tests/test_loader_v2z.js`: **%d PASS, 0 FAIL** (`tests/test_loader_v2z_output.txt`). The accessibility check of "
     "both pages (`tools/pages_a11y_v1.js`): %d PASS, 0 FAIL; the Data Loader's page check against this page: %d PASS, 0 "
     "FAIL.\n\n"
     "**Not yet seen on a calculator:** any Sample as v2z makes it, by the cable or by the Kit.\n\n"
     "### What v2y changes (30 November 2026, evening): starter pack v33"
     % (n(SAMPLES[1]), n(SAMPLES[2]), n(SAMPLES[3]), n(SAMPLES[4]), n(SAMPLES[5]), n(SAMPLES[6]), n(SAMPLES[7]),
        n(SAMPLES[8]), CHARS, G1R, G2R, ROOM, NLP, NAP, NDP))
edit('prime-loader/README.md', "| `PrimeLoader_v2y.html` | The page, built: open this one.", "| `PrimeLoader_v2z.html` | The page, built: open this one.")
edit('prime-loader/README.md', "| `loader_template_v2y.html` |", "| `loader_template_v2z.html` |")
edit('prime-loader/README.md', "| `build_loader_v2y.py` | `python3 build_loader_v2y.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip",
     "| `build_loader_v2z.py` | `python3 build_loader_v2z.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip")
edit('prime-loader/README.md', "| `tests/test_loader_v2y.js` | The Chromium test: `node tests/test_loader_v2y.js PrimeLoader_v2y.html "
     "../starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip`",
     "| `tests/test_loader_v2z.js` | The Chromium test: `node tests/test_loader_v2z.js PrimeLoader_v2z.html "
     "../starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip`")

# ---------------------------------------------------------------- apply, all or nothing
out = {}
for path, eds in EDITS.items():
    s = out.get(path, rd(path))
    for old, new, times in eds:
        c = s.count(old)
        if c != times:
            sys.exit('make_docs_r41: %s: the old text stands %d times, not %d: %r' % (path, c, times, old[:100]))
        s = s.replace(old, new)
    out[path] = s
for path, s in out.items():
    io.open(path, 'w', encoding='utf-8', newline='').write(s)

# ---------------------------------------------------------------- the pack's notes
notes = '''# Starter pack v34: notes (1 December 2026)

Built by `tools/make_starter_pack_v8.py v34 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `%s`.

## Why

Round 41 (1 December 2026, morning), a lineup of plots. Roger asked for the two ideas found in the journal *Technology Innovations in Statistics Education*; the second, Casement and McSweeney's (2022) classroom lineup, is a new page of FitCheck. `verify/round41/README.md` is the round's account.

## What changed

- **FitCheck is beta ver03**: `FitCheck_beta_ver03.hpprgm`, with a lineup of 20 plots on its normality pages (the sixth soft key is More; the second row of keys holds Lineup and Menu). Its ver02 file is no longer in the pack. `docs/changes/FitCheck_beta_ver03_CHANGES.md` says what changed, line by line.
- **Nothing else.** The other 34 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat` are v33's, byte for byte. `READ_ME_FIRST.txt` differs from v33's in its first line (v34, 2026-12-01) and in FitCheck's row of its table. The builder is v8, unchanged. The zip is %s MB.

## What has been tested

The new file was Checked on the Virtual Calculator 2.4.2 in the cloud workspace on 1 December 2026, with "No errors in the program" (05:27), and collected before anything was run from it (`verify/round41/checked/`). The pack holds that file byte for byte. The second pass of the builder read the Checked file's source back, found it equal to `programs/FitCheck_beta_ver03.txt`, and found a compiled block in it (`verify/round41/pack_v34_pass2_output.txt`). Then FitCheck was toured on the Virtual Calculator: Darwin's differences and Rossi's ages, each with a lineup, a pick, Hist, New, Show and Why, a refusal for crimtab, the help pages and Quit (`verify/round41/vc_record.txt`). **It has not run on a G1 or a G2.**

## What the version means for someone who copies the pack by hand

A new version has a new name, so `FitCheck_beta_ver03.hpprgm` does not replace `FitCheck_beta_ver02.hpprgm`. Someone who copies this pack over v33 has two copies of FitCheck, which share the names of their routines. Step 2 of the instructions says to move the older copies out first, and why; the Prime Loader (v2z) does it for the person who uses it.
''' % (SHA, MB)
io.open('docs/changes/StarterPack_v34_NOTES.md', 'w', encoding='utf-8').write(notes)
print('make_docs_r41: %d files changed, StarterPack_v34_NOTES.md written; %d checks, Loader %d PASS, a11y %d PASS, '
      'Data Loader %d PASS, largest Sample %s, %d captures'
      % (len(out), NCHK, NLP, NAP, NDP, n(LARGEST), NCAP))
