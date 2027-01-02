# Round 155 (2 January 2027): five more candidates from the old statistics programs, and two facts about the calculator

**What Roger asked.** 1 January 2027, 21:19: "ANd all these old stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it". 23:16, after a list of seven ideas, of which two were already written (round 154): "Yes build them". 2 January 2027, 02:03, when the five had been shown to him, and he was asked whether to put them on GitHub as candidates: "Put ‘em on! Good job".

**What was done.** Five programs, each written new and put into `candidates/`:

- **LaunchLab beta ver02**: does cold weather matter? The 23 space shuttle flights before *Challenger*, and what the 16 left-out flights show ([change note](../../docs/changes/LaunchLab_beta_ver02_CHANGES.md)).
- **SlopeLab beta ver01**: how much does a slope change from sample to sample? An idea from the lab Least Squares of StatConcepts ([change note](../../docs/changes/SlopeLab_beta_ver01_CHANGES.md)).
- **SkewLab beta ver02**: a slider that makes a skewed histogram symmetric. An idea from ViSta ([change note](../../docs/changes/SkewLab_beta_ver02_CHANGES.md)).
- **AlarmLab beta ver02**: is this month's crime count unusual? An alarm line on a chart of 36 months ([change note](../../docs/changes/AlarmLab_beta_ver02_CHANGES.md)).
- **BoneLab beta ver01**: male or female? A line between two groups of bones, tested on new people ([change note](../../docs/changes/BoneLab_beta_ver01_CHANGES.md)).

Two new tools, `tools/declared_twice_v1.py` and `tools/softkey_fit_v1.py`, two new entries in `tools/prime_facts_v1.py` (facts 31 and 32), and Lessons Learned v7zzzze. No program of `programs/`, no starter pack, and neither loader page changed.

## The records

| File | What it is |
| --- | --- |
| `labgen.py` | puts a program together: the header, the fleet's helper routines under the program's own prefix (from the two builds of round 154), the program's own code, and its pages of text, which it breaks into lines by the widths of the calculator's letters |
| `make_launchlab.py`, `make_slopelab.py`, `make_skewlab.py`, `make_alarmlab.py`, `make_bonelab.py` | the five builds. Each holds its program's own code and the words of its help pages |
| `skew_data.py`, `skew_data.json` | SkewLab's five made-up sets of 120 numbers, and the script that drew them |
| `band_table.py` | SlopeLab's green band, which holds 95% of the lines: the table of its widths, from a million samples of each size |
| `more_checks.py` | three checks that the five verify scripts share, beside `verify/round154/labkit.py`: no name declared twice, every soft key's word fits, and a page after very many draws |
| `../verify_<Name>_beta_ver02.py` or `_ver01.py`, `..._output.txt` | the verify scripts: LaunchLab 45 checks, SlopeLab 43, SkewLab 42, AlarmLab 42, and BoneLab 41, 0 failed in each |
| `../monkey_<Name>_beta_ver02_output.txt` or `_ver01_output.txt` | 1,000 runs of random keys for each program, 1,000 OK |
| `gate_output.txt` | the gate (PASS for all five), the case scan, the scans of the screens' words, the two new tools, and the name check over all programs |
| `<Name>_tour.png` | fifteen screens of each program from the tours on the Virtual Calculator |
| `make_ll_v7zzzze.py` | builds Lessons Learned v7zzzze from v7zzzzd, and puts the new facts into the short rules |
| `../../diagnostics/SoftProbe_beta1.txt`, `../../diagnostics/SkSeed_beta1.txt`, `../../diagnostics/HalfHalf_beta1.txt` | the probe that measured how wide a soft key's word can be, and the numbers that SkewLab's tours used as a student's own |

To run a verify script: `export HPKIT=/path/to/hp-prime-kit-HEAD`, and then `python3 verify/verify_LaunchLab_beta_ver02.py`.

## What the calculator found after every PC tool had passed

- **A name declared twice.** AlarmLab's first file had `LOCAL awMn;` in two places. Check said "Syntax Error". Five small files tried the same night gave the whole rule: `LOCAL` twice, in two statements or in one, `EXPORT` and `LOCAL`, and `EXPORT` twice are each refused, and the same letters in another case pass. The harness refuses such a file now (fact 31).
- **A word cut on its button.** The soft key "Headline" read "Headlin", so it is called "News" now. A button shows about 50 pixels of the largest font, and not 53, as the Lessons Learned had said.
- **A last letter lost after many taps.** LaunchLab's sentence about its shuffles was whole at 200 and lost its last letter at 1,000. It is shorter now, and a check draws the page with 99,800 shuffles.

## What reading the screens found

- **An unfair comparison.** BoneLab's page of two bones set its mistakes beside those of the line with one bone, which still had an undecided zone. Both are counted without one now.
- **"1 of the 23 flights are left out"** is "1 of the 23 flights is left out" now.
- **Numbers that touched the small lines of their scale** stand two pixels lower now.
- **"The best power" with a skewness that is still not near 0.** With a student's own numbers no power may make the histogram symmetric. SkewLab says so now: "This is the best power. No other one has a skewness closer to 0."

## What the automatic review found

The first form of pull request 202 had beta ver01 of all five programs. The automatic review (Codex) found three faults in it, one each in LaunchLab, SkewLab, and AlarmLab. Then all five programs were read again from the first line to the last for other faults of that kind, and a few smaller ones were mended with them, so these three programs are beta ver02. Each change note lists what changed.

- **LaunchLab**: when flights with damage and flights without damage met only at one temperature, the curve said 50% there, whatever the flights were.
- **SkewLab**: with an even number of numbers, the median was the middle of the two middle numbers as they are, and not on the changed scale.
- **AlarmLab**: after two months in a row with no burglaries, the headline said that burglars are back.

**Why our own checks had missed them.** LaunchLab's check sorted the sets of flights with the same comparison as the program, so both were wrong together. SkewLab's check compared the median on the page with the median of the numbers as they are, which is what the program did, too. AlarmLab's check looked at the month with the largest rise, which never follows a month with 0. Each of the three has a check now that starts from the definition, and each new check fails on beta ver01. The rule is in Lessons Learned v7zzzze (rule 204).

`../round154/labkit.py` reads the number of a program's version from the name of its file now, because it knew only beta ver01.

Not run on a G1, a G2, or iOS.
