#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzf.py -- round 27 (29 Nov 2026): Lessons Learned v7zzf from v7zze, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzf" block at the top; in section 2
a list's limit of 10,000 elements; in section 3 the Prime's random numbers (RANDSEED, RANDOM, RANDINT, randperm) and
the harness's zero after ROUND; in section 6 room for a comma and a column too narrow for its number; in section 11
finite-population sampling theory as the check of a sampler, and a replica that draws the harness's numbers; in section
13 a lab that starts afresh, a note asked for before a standing note, a count's noun, and the ends of the data rounded
toward the inside; in section 14 rule 47 (look at the drawn page, not the variable) and rule 5 broken again; in section
15 SampleLab on the candidates' line; in section 16 what the Virtual Calculator showed of SampleLab.  Then it removes
v7zze (git keeps it).  It reads v7zze from round 26's commit (R27_BASE), as make_docs_r27.py does.

Run from the repository's root:   python3 verify/round27/make_ll_v7zzf.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R27_BASE', '3312514')
OLD, NEW = 'docs/lessons-learned_v7zze.md', 'docs/lessons-learned_v7zzf.md'
s = subprocess.run(['git', 'show', BASE + ':' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1: sys.exit('BUILD STOPPED: %s: %d matches (wanted 1)' % (what, c))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zze · 29 November 2026, the third candidate: one spelling for two things, an exact reference, and a model of 12 digits (v7zzd ',
    '*Roger Metcalf & Claude · v7zzf · 29 November 2026, the fourth candidate: HP\'s random numbers, a list\'s limit, and a lab that starts afresh '
    '(v7zze 29 November 2026, the third candidate: one spelling for two things, an exact reference, and a model of 12 digits; v7zzd ', 'the title line')

rep('**What changed in v7zze** (29 Nov 2026; round 26, `verify/round26/README.md`:',
    '''**What changed in v7zzf** (29 Nov 2026, before dawn; round 27, `verify/round27/README.md`: the fourth candidate, SampleLab beta ver01, random samples, random assignment, six ways to sample a town, and synthetic data):

- **The Prime's random numbers are HP's own** (§3; `diagnostics/RandProbe_beta1.txt` and `RandProbe_beta1a.txt`, the Virtual Calculator, 29 Nov 2026). `RANDSEED(3.14)` and then `RANDOM(5)` gave 3.34681220106, the value of HP's own Command tree; `RANDSEED(1)` and then `RANDOM` gave 0.731362440213, twice; `RANDINT(1, 6)` drew 1 to 6 and nothing else in 6,000 draws (1,033, 991, 993, 988, 984 and 1,011); `RANDINT(3, 1, 6)` gives a list of three; and `randperm(4)` gave [2, 3, 4, 1], counting from 1, where the User Guide and Commands.pdf say it counts from 0. The harness's are Python's (`random.Random`), so a seeded run in the harness and on the calculator draw different numbers: the verify script checks every sampler against a replica that draws the harness's own numbers, value for value, and the tour checks each screen against itself.
- **A list holds at most 10,000 elements** (§2; the same probe): `MAKELIST` of 10,000 elements gave a list, and of 10,001 an error; D9 took 10,000 values. The harness made lists of any length until `tools/prime_facts_v1.py`'s fact 9.
- **A negative value that rounds to zero is 0 in the harness too** (§3, `tools/prime_facts_v1.py` fact 8): the Prime's `ROUND(-0.004, 2)` is 0 (Home, round 2), and the harness gave −0, which `STRING` writes "-0.00". SampleLab's difference in prior convictions, −0.0046, showed it; on the Virtual Calculator the same page reads "real study: 0.00". The three earlier candidates' verify scripts give the same results with the change.
- **With a seed, a lab that keeps its runs counts the same numbers twice** (§13). Re-runs kept from the last visit, beside the same re-runs drawn again from the same seed, would have made two copies of one set; a lab now starts afresh when it opens, and the seed's promise ("the same keys give the same samples") is true.
- **A note that a student asked for goes before a standing note** (§13). The note of a chart's scale ("Each dot stands for 4 re-runs.") was set as the page was drawn and took the place of the limit's note and of a tap's note, so "1,000 re-runs is the most." was never seen; the verify script's first check of the limit had read the variable, not the page (§14 rule 47).
- **Round the ends of data toward the inside** (§13). Four digits printed the greatest of 2,000 values from Uniform(0, 10), 9.9997, as "max 10", a value that the model cannot reach (the first tour, `verify/round27/vc_first_file/extra_uniform_2000.png`); the least and the greatest now print to six digits, the least rounded up and the greatest down.
- **Room for the comma, and a number too wide for its column** (§6): a line of numbers filled to its width by the estimate ran one pixel past it when its comma was added; 0.0000006674 ran past lab 4's 80 pixels, and takes a power of ten now.
- **Finite-population sampling theory checks a sampler exactly** (§11): the mean and SD of each way's means come from the 400 homes themselves, so 1,000 samples a way are compared with exact numbers, not with a simulation.
- **Rule 5 again** (§14): a routine was cut out of a template at its first `END;`, which closed an `IF`, and half of it stayed behind; the gate's block count stopped the build.

**What changed in v7zze** (29 Nov 2026; round 26, `verify/round26/README.md`:''', 'the block at the top')

rep('- **`LOCAL` inside `IF`/`CASE` is genuinely rejected.**',
    '- **A list holds at most 10,000 elements** (v7zzf; Virtual Calculator, `diagnostics/RandProbe_beta1a.txt`): `MAKELIST` of 10,000 gave a list and of 10,001 an error, and the Statistics 1Var app\'s D9 took 10,000 values. SampleLab keeps its re-runs to 1,000 and its data to 2,000; `tools/prime_facts_v1.py` (fact 9) makes `MAKELIST` and `CONCAT` raise past 10,000 in the harness.\n'
    '- **`LOCAL` inside `IF`/`CASE` is genuinely rejected.**', 'section 2')

rep('- **`ROUND` rounds halves away from zero**, and a negative value that rounds to zero prints without a sign: `STRING(ROUND(-0.004, 2), 2, 2)` = `"0.00"`, not `"-0.00"` (typed in Home, round 2). The harness, which rounds in Python, can show a `-0.0` the Prime does not.',
    '- **`ROUND` rounds halves away from zero**, and a negative value that rounds to zero prints without a sign: `STRING(ROUND(-0.004, 2), 2, 2)` = `"0.00"`, not `"-0.00"` (typed in Home, round 2). The harness, which rounds in Python, showed a `-0.0` the Prime does not, until v7zzf: `tools/prime_facts_v1.py` fact 8 gives 0 now (SampleLab\'s "real study: 0.00" for −0.0046, on the Virtual Calculator too).\n'
    '- **The random numbers** (v7zzf; Virtual Calculator, `diagnostics/RandProbe_beta1.txt` and `RandProbe_beta1a.txt`). `RANDSEED(value)` seeds them: `RANDSEED(3.14)` and then `RANDOM(5)` gave 3.34681220106, the value of HP\'s Command tree, and `RANDSEED(1)` and then `RANDOM` gave 0.731362440213 twice. `RANDOM` lay from 0.000189 to 0.999939 in 10,000 draws; `RANDINT(1, 6)` drew both ends and nothing else in 6,000 (1,033, 991, 993, 988, 984 and 1,011); `RANDINT(3, 1, 6)` gives a list of three. **`randperm(4)` gave [2, 3, 4, 1], counting from 1**, where the User Guide and Commands.pdf say from 0: write a shuffle with `RANDINT` (Fisher-Yates), as SampleLab does, rather than rely on either. With seed 7, SampleLab\'s lab 1 drew 94, 18, 79, 85, 7, 44, 39, 63, 1, 13 both times it opened.',
    'section 3')

rep('- **Measure text by its glyphs** (v7zq).',
    '- **Room for what follows a number** (v7zzf). A line of numbers filled to its width by the estimate ran one pixel past it (153 of 152) when the comma that follows its last number was added: measure the line with its comma. A column of 80 pixels does not hold 0.0000006674 in fixed form; write it with a power of ten when it does not fit (SampleLab\'s `smpFit`, `smpEnd`). A label may reach past its row\'s start into a plot only where no data can fall, and the verify script counts that claim ("Simple random", 70 pixels, over means below 0.42).\n'
    '- **Measure text by its glyphs** (v7zq).', 'section 6')

rep('## 11 · Numerical methods\n\n',
    '## 11 · Numerical methods\n\n'
    '- **A sampler is checked against exact finite-population theory** (v7zzf; SampleLab\'s verify script, A11). From the population itself: a simple random sample\'s mean has SD √((1 − n/N)S²/n); a systematic sample\'s, the SD of the k possible samples\' means, enumerated; a stratified sample\'s, √(ΣW_h²(1 − n_h/N_h)S_h²/n_h); a cluster sample\'s, √((1 − m/M)S_c²/m) over the clusters\' means. A self-selected sample has no formula, and is simulated. 1,000 samples of each way then agree with exact numbers, and a help page\'s claim ("stratified and systematic samples scatter least, cluster samples most") is checked at every n. A random assignment of N to two groups of n₁ and n₂ gives a difference in means with SD S√(N/(n₁n₂)).\n'
    '- **The harness draws Python\'s random numbers, so a replica draws the same ones** (v7zzf). Each routine that draws is written again in Python, drawing from a `random.Random` seeded as the harness\'s is (`RANDINT(a, b)` is `randint(a, b)`, `RANDOM` is `random()`), and must give the same answer value for value; then the chances are tested over thousands of draws (chi-square or Kolmogorov-Smirnov at 0.001).\n'
    '- **Inverse transform from the mode outward** (v7zzf; SampleLab\'s `smpTabBuild`): a binomial or Poisson table\'s chances are built outward from the most likely value, where a term is largest, so that nothing underflows; the cumulative chances are kept at most 1 and the last is set to 1 exactly, and a `RANDOM` number is looked up by a binary search.\n', 'section 11')

rep('**"t-test", with the hyphen** (v7zn;',
    '**A lab starts afresh when it opens** (v7zzf; SampleLab). With a seed, a lab that kept its re-runs from the last visit would add the same re-runs again; empty a lab\'s tallies when it opens, so that the same keys give the same samples and none is counted twice.\n\n'
    '**A note the student asked for goes before a standing note** (v7zzf). A tap\'s note or a limit\'s ("1,000 re-runs is the most.") is set before the page is drawn; a note that the drawing sets (a chart\'s scale) is set only when no other is waiting.\n\n'
    '**A count\'s noun is singular for 1** (v7zzf): "1 prior", "1 value", "1 draw", "Replace it", by one routine (SampleLab\'s `smpPl`).\n\n'
    '**The ends of data are rounded toward the inside** (v7zzf): the least value up and the greatest down, to six digits, so that a value the model cannot reach is never printed ("max 10" for 9.9997 from Uniform(0, 10)). One value has no SD: "s: none, n = 1", not a dash that a student might read as a minus sign.\n\n'
    '**"t-test", with the hyphen** (v7zn;', 'section 13')

rep('5. **Never parse PPL block structure by counting `END;`.**',
    '5. **Never parse PPL block structure by counting `END;`** (broken again in v7zzf: a routine cut out of SampleLab\'s template at its first `END;`, which closed an `IF`, left half of it behind, and the gate\'s block count stopped the build).', 'section 14, rule 5')

rep('as a second reference.\n\n## 15 · Current fleet',
    'as a second reference.\n'
    '47. **Check the drawn page, not only the variable** (v7zzf). SampleLab\'s first check of the re-runs\' limit read the note\'s variable, which held "1,000 re-runs is the most."; the page, drawn after it, put the dots\' scale in its place. Part B of a verify script reads the texts on the captured page.\n\n## 15 · Current fleet', 'section 14, rule 47')

rep('(v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, 29 Nov 2026)', '(v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, 29 Nov 2026; v7zzf, round 27)', 'section 15, the candidates\' dates')
rep('PC harness (54 checks against an exact answer, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. SampleLab and DescribeLab are to follow them there.',
    'PC harness (54 checks against an exact answer, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. **SampleLab beta ver01**: a simple random sample with `RANDINT` and every unit\'s chance over 100 samples at a time; random assignment, and the Rossi experiment\'s assignment re-run with both tails; a made-up town sampled six ways side by side; synthetic data from six models, stored in D1 to D9; a seed. PC harness (88 checks, every sampler against a replica and every chance against exact theory, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. DescribeLab is to follow them there.', 'section 15, SampleLab')

rep('so a tour\'s check string is written for what it reads, and the picture is looked at.',
    'so a tour\'s check string is written for what it reads, and the picture is looked at.\n\n'
    '**SampleLab beta ver01 on the Virtual Calculator (v7zzf; 29 Nov 2026, `verify/round27/vc_record.txt`).** `diagnostics/RandProbe_beta1a.txt` first (§3). `diagnostics/SmpSeed_beta1.txt` filled C1 and C2 with a die and D1, D2 and D5 for the store, and SampleLab, Checked ("No errors in the program"), was toured with seed 7 through every lab, form, menu, refusal and help page. **The calculator\'s random numbers are not the harness\'s, so each screen was checked against itself** (`vc_numbers.py`, 54 lines, 0 differ): its picture was read pixel by pixel (lab 1\'s red squares, the band\'s marks, 31 subjects\' and 432 men\'s colours, the town\'s red homes) and had to be what the page lists, and the means worked from the picture had to be the page\'s, rounded as the Prime rounds (4.55 − 4.355 shows "+0.20": 0.195, half away from zero). With seed 7, lab 1 opened twice drew the same sample pixel for pixel. The first tour found "max 10" for the greatest of 2,000 values from Uniform(0, 10), which was fixed; the final file, toured again from the same seed, gave the first file\'s screens pixel for pixel but for the lines that changed and the catalog behind a dialog (`vc_same_screens.txt`). **`vcdrive.norm` keeps letters and digits only**, so a tour\'s check looks for "1to1000000", not "1,000,000"; tesseract does not read a menu\'s white title or its highlighted item, and it reads a message box\'s lines in turn with the catalog\'s behind it, so a check looks for words of one line of the box. A program\'s file grows with the lists it keeps: the Program Catalog showed SampleLab at 234 KB before the tour and 316 KB after 1,000 re-runs and six ways\' means.', 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)):
    os.remove(os.path.join(ROOT, OLD))
print('wrote', NEW, len(s.split('\n')), 'lines; removed', OLD)
