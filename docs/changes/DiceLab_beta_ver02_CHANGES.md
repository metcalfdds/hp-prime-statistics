# DiceLab beta ver02 (7 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/DiceLab_beta_ver02.txt`, and the zip with its checked file is now `verify/round72/checked/DiceLab_beta_ver02_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 4, Chapters 10–12, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. It is one of the six that went onto Roger's G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

DiceLab is still a candidate. This version replaces beta ver01 in `candidates/`.

## Why

Roger, 7 December 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some caps if it will make calculations run faster".

Round 68 counted the work of every program's long jobs in the PC harness, in PPL statements, and turned each count into seconds at 0.17 ms a statement, the speed of a G1 that SpeedProbe measured. A real calculator takes at least that long. DiceLab's page of many dice rolls each fair die and each loaded die n times:

| Dice of each kind | Rolls of each die | Seconds on a G1, at least |
|---|---|---|
| 50 | 60 | 7 |
| 200 (the old usual number and the number at the start) | 60 | 28 |
| 500 (the old largest) | 300 | about 334, which is 5.6 minutes |

The rule this round keeps is about 10 seconds or less at the usual number, and about a minute or less at the largest.

## What changed

Built by `verify/round68/make_round68.py`, 13 exact replacements:

1. The label `beta ver02` in the header (line 4) and on the welcome page (line 934).
2. The header's "what changed" block (from line 74).
3. The form of many dice: the help line of Dice reads "Of each kind, from 20 to 100; 50 is usual" (line 788), and the check refuses a number above 100 (line 799) with the sentence "The dice of each kind must be a whole number from 20 to 100, so nothing was changed." (line 800).
4. The number at the start is 50 dice of each kind, rolled 60 times (line 916, and its comment at line 913). That takes about 7 seconds on a G1, and 100 dice of each kind rolled 300 times, the new largest, take about 67 seconds.
5. Help page 4 says "50 fair dice and 50 loaded dice, and counts the fair dice" (line 660).
6. The box that says which die is being rolled comes every 5 dice instead of every 20 (line 724). The program reads the keys only when it draws that box, so Esc is read sooner.
7. An Esc read before die 21 is kept now, and the job still stops at die 21 (lines 716, 718 and 727 to 729: a new local, `mrEsc`, as CorrLab, CoinLab, FishLab and MontyLab already had). Beta ver01 threw away an Esc that it read before die 21. That mattered little when the keys were read only at dice 1, 21, 41 and so on, because a key pressed during dice 2 to 20 waited until die 21; with the box every 5 dice, an Esc pressed at die 3 would have been read at die 6 and lost.

The number of rolls (6 to 300) and alpha did not change. Drawing the box reads no random numbers, so the dice are the same as before. No arithmetic changed, and no menu item moved.

**For the book's next draft:** the page of many dice starts with 50 dice of each kind, not 200, and takes from 20 to 100.

## Checks

- **The gate**, with beta ver01 as the original: PASS (`verify/round68/gate/gate_DiceLab_beta_ver02.txt`). `tools/case_scan_v3.py --strict`: no problems. `tools/fleet_names_v2.py`: 0 collisions. `tools/screen_text_v1.py`: no place against the rules.
- **`verify/verify_round68_caps_v1.py`**: 97 checks, 0 failed. For DiceLab it checks that beta ver02 is beta ver01 with the build's replacements and nothing else; that the form takes 20 and 100 and refuses 19, 101 and 500 with the new sentence and changes nothing; that Cancel changes nothing; that the number at the start is the usual number of the help line; the work at 50 dice (7.1 seconds on a G1) and at 100 dice of 300 rolls (66.7 seconds); the old numbers that the header gives (28.2 seconds for 200 dice, and about 334 seconds for 500 dice of 300 rolls, counted from 20 dice); that beta ver01 and beta ver02 roll the same dice with the same seed; that the changed texts are no wider than the old ones, and the refusal takes 3 lines of its box; and that an Esc pressed at the start stops the job after 20 dice, with "(stopped)" on the page.
- **beta ver01's own script** (`verify/verify_DiceLab_beta_ver01.py`), run on beta ver02: 44 checks, and its only failures are the version names (S1), the name DiceLab in the comments of games written after it (S7), and beta ver01's checked file (Z1). Its check B8, an Esc in the middle of many dice, passes; on the first build of beta ver02, before the Esc was kept, it failed.
- **The monkey test**: 1,000 runs, 1,000 OK, in 179 seconds (beta ver01 took 469 seconds).
- **The Virtual Calculator**: Checked, "No errors in the program", and the file it wrote back collected into `candidates/DiceLab_beta_ver02_checked.zip` before anything ran. The tour (`verify/round68/vc_record.txt`): the welcome page says beta ver02; after a call, Many rolled 50 dice of each kind; Set showed the new help line; 101 was refused with the new sentence, and the page stayed as it was; 100 dice of each kind were then rolled.

## Device checklist

1. On a G1, time the page of many dice at the start (50 of each kind, 60 rolls) with a stopwatch: the count says at least 7 seconds.
2. Set: 100 dice of 300 rolls. Press Esc at once: the job should stop at die 21, and the page should say "(stopped)".
3. Set: type 101. The box "The dice of each kind must be a whole number from 20 to 100, so nothing was changed." appears, and the page stays as it was.

## Unresolved

- Not run on a G1 or a G2. The times above are counts of statements at SpeedProbe's speed, which is a floor.
