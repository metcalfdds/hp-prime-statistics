# FishLab beta ver03 (7 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/FishLab_beta_ver03.txt`, and the zip with its checked file is now `verify/round72/checked/FishLab_beta_ver03_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 1, Chapters 1–3, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. It is one of the six that went onto Roger's G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FishLab is still a candidate. This version replaces beta ver02 in `candidates/`.

## Why

Roger, 7 December 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some caps if it will make calculations run faster".

Round 68 counted the work of every program's long jobs in the PC harness, in PPL statements, and turned each count into seconds at 0.17 ms a statement, the speed of a G1 that SpeedProbe measured. A real calculator takes at least that long. FishLab's page of many ponds uses both nets on each pond, and its work depends on the number of ponds and the size of the nets, not on the number of fish:

| Ponds | Nets | Seconds on a G1, at least |
|---|---|---|
| 200 | 40 and 40 | 5 |
| 500 (the old usual number and the number at the start) | 40 and 40 | 13 |
| 2,000 (the old largest) | 50 and 50 | 75 |

The rule this round keeps is about 10 seconds or less at the usual number, and about a minute or less at the largest.

## What changed

Built by `verify/round68/make_round68.py`, 8 exact replacements:

1. The label `beta ver03` in the header (line 4) and on the welcome page (line 980).
2. The header's "what changed" block (from line 91).
3. The form of many ponds: the help line of Ponds reads "From 20 to 1,000; 200 is usual" (line 829), and the check refuses a number above 1,000 (line 836) with the sentence "The ponds must be a whole number from 20 to 1,000, so nothing was changed." (line 837).
4. The number at the start is 200 ponds of 300 fish (line 962, and its comment at line 959). That takes about 5 seconds on a G1, and 1,000 ponds with nets of 50 and 50, the new largest, take about 38 seconds.

The fish in each pond (100 to 2,000), the nets and the box of progress, which comes every 100 ponds, did not change. No arithmetic changed, no help page names the number of ponds, and no menu item moved.

**For the book's next draft:** the page of many ponds starts with 200 ponds, not 500, and takes from 20 to 1,000.

## Checks

- **The gate**, with beta ver02 as the original: PASS (`verify/round68/gate/gate_FishLab_beta_ver03.txt`). `tools/case_scan_v3.py --strict`: no problems. `tools/fleet_names_v2.py`: 0 collisions. `tools/screen_text_v1.py`: no place against the rules.
- **`verify/verify_round68_caps_v1.py`**: 97 checks, 0 failed. For FishLab it checks that beta ver03 is beta ver02 with the build's replacements and nothing else; that the form takes 20 and 1,000 and refuses 19, 1,001 and 2,000 with the new sentence and changes nothing; that Cancel changes nothing; that the number at the start is the usual number of the help line; the work at 200 ponds (5.1 seconds on a G1) and at 1,000 ponds with nets of 50 and 50 (37.6 seconds); the old numbers that the header gives (12.8 seconds for 500 ponds, and 75.3 seconds for 2,000 ponds with nets of 50 and 50); that beta ver02 and beta ver03 fill the same ponds with the same seed; that the changed texts are no wider than the old ones, and the refusal takes 3 lines of its box; and that an Esc pressed at the start stops the job at the next box, after 100 ponds, with "(stopped)" on the page.
- **beta ver02's own script** (`verify/verify_FishLab_beta_ver02.py`), run on beta ver03: 47 checks, and its only failures are the version names (S1), the name FishLab in the comments of CorrLab (S7), the part of A11 that rebuilds beta ver02 from beta ver01 and compares it with the file (every number of A11 passes), and beta ver02's checked file (Z1).
- **The monkey test**: 1,000 runs, 1,000 OK, in 312 seconds (beta ver02 took 443 seconds).
- **The Virtual Calculator**: Checked, "No errors in the program", and the file it wrote back collected into `candidates/FishLab_beta_ver03_checked.zip` before anything ran. The tour: `verify/round68/vc_record.txt`.

## Device checklist

1. On a G1, time the page of many ponds at the start (200 ponds of 300 fish) with a stopwatch: the count says at least 5 seconds.
2. Settings: nets of 50 and 50; then Set on the page of many ponds: 1,000 ponds. Time it; the count says at least 38 seconds.
3. Set: type 1001. The box "The ponds must be a whole number from 20 to 1,000, so nothing was changed." appears, and the page stays as it was.

## Unresolved

- Not run on a G1 or a G2. The times above are counts of statements at SpeedProbe's speed, which is a floor.
