# CoinLab beta ver02 (7 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/CoinLab_beta_ver02.txt`, and the zip with its checked file is now `verify/round72/checked/CoinLab_beta_ver02_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 2, Chapters 4–6, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. It is one of the six that went onto Roger's G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

CoinLab is still a candidate. This version replaces beta ver01 in `candidates/`.

## Why

Roger, 7 December 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some caps if it will make calculations run faster".

Round 68 counted the work of every program's long jobs in the PC harness, in PPL statements, and turned each count into seconds at 0.17 ms a statement, the speed of a G1 that SpeedProbe measured. A real calculator takes at least that long. CoinLab's page of many lists makes pairs of lists, a real one and a made-up one:

| Pairs | Flips in each list | Seconds on a G1, at least |
|---|---|---|
| 50 | 200 | 10 |
| 100 (the old usual number and the number at the start) | 200 | 21 |
| 500 (the old largest) | 400 | about 208, which is 3.5 minutes |

The rule this round keeps is about 10 seconds or less at the usual number, and about a minute or less at the largest.

## What changed

Built by `verify/round68/make_round68.py`, 8 exact replacements:

1. The label `beta ver02` in the header (line 4) and on the welcome page (line 973).
2. The header's "what changed" block (from line 81).
3. The form of many lists: the help line of Pairs reads "From 20 to 100; 50 is usual" (line 833), and the check refuses a number above 100 (line 840) with the sentence "The pairs must be a whole number from 20 to 100, so nothing was changed." (line 841).
4. The number at the start is 50 pairs of lists of 200 flips (line 955, and its comment at line 953). That takes about 10 seconds on a G1, and 100 pairs of 400 flips, the new largest, take about 42 seconds.

The flips in each list (20 to 400) did not change, and neither did the box of progress, which already came every 10 pairs. No arithmetic changed, no help page names the number of pairs, and no menu item moved.

**For the book's next draft:** the page of many lists starts with 50 pairs, not 100, and takes from 20 to 100.

## Checks

- **The gate**, with beta ver01 as the original: PASS (`verify/round68/gate/gate_CoinLab_beta_ver02.txt`). `tools/case_scan_v3.py --strict`: no problems. `tools/fleet_names_v2.py`: 0 collisions. `tools/screen_text_v1.py`: no place against the rules.
- **`verify/verify_round68_caps_v1.py`**: 97 checks, 0 failed. For CoinLab it checks that beta ver02 is beta ver01 with the build's replacements and nothing else; that the form takes 20 and 100 and refuses 19, 101 and 500 with the new sentence and changes nothing; that Cancel changes nothing; that the number at the start is the usual number of the help line; the work at 50 pairs (10.5 seconds on a G1) and at 100 pairs of 400 flips (41.5 seconds); the old numbers that the header gives (21.1 seconds for 100 pairs, and about 208 seconds for 500 pairs of 400 flips, counted from 20 pairs); that beta ver01 and beta ver02 make the same lists with the same seed; that the changed texts are no wider than the old ones, and the refusal takes 3 lines of its box; and that an Esc pressed at the start stops the job after 20 pairs, with "(stopped)" on the page.
- **beta ver01's own script** (`verify/verify_CoinLab_beta_ver01.py`), run on beta ver02 with the files of the other games that it reads taken from git: 47 checks, and its only failures are the version names (S1), the name CoinLab in the comments of games written after it (S7), and beta ver01's checked file (Z1).
- **The monkey test**: 1,000 runs, 1,000 OK, in 573 seconds.
- **The Virtual Calculator**: Checked, "No errors in the program", and the file it wrote back collected into `candidates/CoinLab_beta_ver02_checked.zip` before anything ran. The tour: `verify/round68/vc_record.txt`.

## Device checklist

1. On a G1, time the page of many lists at the start (50 pairs of 200 flips) with a stopwatch: the count says at least 10 seconds.
2. Set: 100 pairs of 400 flips. Time it; the count says at least 42 seconds.
3. Set: type 101. The box "The pairs must be a whole number from 20 to 100, so nothing was changed." appears, and the page stays as it was.

## Unresolved

- Not run on a G1 or a G2. The times above are counts of statements at SpeedProbe's speed, which is a floor.
