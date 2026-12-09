# CorrLab beta ver02 (7 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/CorrLab_beta_ver02.txt`, and the zip with its checked file is now `verify/round72/checked/CorrLab_beta_ver02_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 5, Chapters 13–15, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. It is one of the six that went onto Roger's G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

CorrLab is still a candidate. This version replaces beta ver01 in `candidates/`.

## Why

Roger, 7 December 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some caps if it will make calculations run faster".

Round 68 counted the work of every program's long jobs in the PC harness, in PPL statements, and turned each count into seconds at 0.17 ms a statement, the speed of a G1 that SpeedProbe measured. A real calculator takes at least that long, because a built-in command such as RANDOM counts as one statement here and costs more on the calculator. CorrLab's page of many plots was the slowest page of the games:

| Plots | Points in each plot | Seconds on a G1, at least |
|---|---|---|
| 100 | 30 | 10 |
| 500 (the old usual number and the number at the start) | 30 | 52 |
| 2,000 (the old largest) | 100 | about 650, which is 11 minutes |

So a student who opened the page of many plots waited almost a minute on a G1 before seeing anything, and the largest numbers the form took would have kept the calculator busy for 11 minutes. The rule this round keeps is about 10 seconds or less at the usual number, and about a minute or less at the largest.

## What changed

Built by `verify/round68/make_round68.py`, 10 exact replacements:

1. The label `beta ver02` in the header (line 4) and on the welcome page (line 1095).
2. The header's "what changed" block (from line 93).
3. The form of many plots: the help line of Plots reads "From 20 to 200; 100 is usual" (line 942), and the check refuses a number above 200 (line 953) with the sentence "The plots must be a whole number from 20 to 200, so nothing was changed." (line 954).
4. The number at the start is 100 plots of 30 points (line 1076, and its comment at line 1073). That takes about 10 seconds on a G1, and 200 plots of 100 points, the new largest, take about 65 seconds.
5. Help page 4 says "At the start, Many draws 100 plots of 30 points each from" (line 770).
6. The box that says which plot is being drawn comes every 10 plots instead of every 50 (line 859). The program reads the keys only when it draws that box, so Esc now stops the job sooner: with plots of 100 points, the box came about every 16 seconds on a G1 and now comes about every 3 seconds. Drawing the box reads no random numbers, so the plots are the same as before.

The number of points in each plot (5 to 100) and the population's r did not change. No arithmetic changed, and no menu item moved.

**For the book's next draft:** the page of many plots starts with 100 plots, not 500, and takes from 20 to 200.

## Checks

- **The gate**, with beta ver01 as the original: PASS (`verify/round68/gate/gate_CorrLab_beta_ver02.txt`). `tools/case_scan_v3.py --strict`: no problems. `tools/fleet_names_v2.py` over `programs/` and `candidates/`: 0 collisions. `tools/screen_text_v1.py`: no place against the rules.
- **`verify/verify_round68_caps_v1.py`**, which checks the five programs of round 68 together: 97 checks, 0 failed. For CorrLab it checks that beta ver02 is beta ver01 with the build's replacements and nothing else; that the form takes 20 and 200 and refuses 19, 201 and 2,000 with the new sentence and changes nothing; that Cancel changes nothing; that the number at the start is the usual number of the help line; the work at 100 plots (10.3 seconds on a G1) and at 200 plots of 100 points (65.6 seconds); the old numbers that the header gives (51.7 seconds for 500 plots, and about 654 seconds for 2,000 plots of 100 points, counted from 20 plots); that beta ver01 and beta ver02 draw the same plots with the same seed; that the changed texts are no wider than the old ones, and the refusal takes 3 lines of its box; and that an Esc pressed at the start stops the job after 20 plots, with "Stopped at plot 20 of 200." on the page.
- **beta ver01's own script** (`verify/verify_CorrLab_beta_ver01.py`), run on beta ver02 with the file of FishLab that it reads taken from git: 48 checks, and its only failures are the version names (S1), beta ver01's checked file (Z1), and three checks that name the old numbers: Many starts with 500 plots (A9, whose numbers of the help pages all pass), Set refuses 2,001 plots and plays 500 at first (B7), and an Esc stops "at plot 20 of 500" (B8; beta ver02 stops at plot 20 of 100).
- **The monkey test**: 1,000 runs, 1,000 OK, in 526 seconds (beta ver01 took 1,449 seconds, because its page of many plots drew 500 plots).
- **The Virtual Calculator**: Checked, "No errors in the program", and the file it wrote back collected into `candidates/CorrLab_beta_ver02_checked.zip` before anything ran. The tour (`verify/round68/vc_record.txt`): the welcome page says beta ver02; Many drew 100 plots of 30 points; Set showed "From 20 to 200; 100 is usual"; 201 was refused with the new sentence, and the page stayed as it was; 200 plots were then drawn.

## Device checklist

1. On a G1, time the page of many plots at the start (100 plots of 30 points) with a stopwatch: the count says at least 10 seconds.
2. Set: 200 plots of 100 points. Time it, and press Esc halfway: the job should stop within a few seconds, at the next box, and the page should say where it stopped.
3. Set: type 201. The box "The plots must be a whole number from 20 to 200, so nothing was changed." appears, and the page stays as it was.

## Unresolved

- Not run on a G1 or a G2. The times above are counts of statements at SpeedProbe's speed, which is a floor.
