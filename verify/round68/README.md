# Round 68 (7 December 2026): caps that make the long jobs faster

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger, 7 December 2026, 18:10: "Keep in mind we do restrict the values entered to "reasonable" numbers", and 18:14: "Well, keep in mind for all our programs that these are demos for students and we can limit the values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some caps if it will make calculations run faster".

## How the slow places were found

1. **`caps_speed_survey_v1.py`** reads every form of `programs/` and `candidates/` and follows each typed value one step, to the loops and the lists whose size it sets. It found 51 such fields, and prints each with the loops that it bounds (`python3 verify/round68/caps_speed_survey_v1.py`).
2. **`action_cost_v1.py`** drives a program at random in the PC harness, as the caps probe does (keys, taps, menu picks, and values from a ladder typed into every form, with random lists in D1 and D2), and counts every PPL statement that the harness runs. It charges the statements to the action before them, and it also measures the longest stretch in which the screen was not drawn again, with the routines that the stretch ran in, because that stretch is what a student waits through. `run_cost_list.sh` ran it on all 66 programs, candidates and showcase programs, 20 runs of 120 events each; the results are in `cost/`, and `cost_summary.txt` lists them, longest first.
3. **`run_cost_v1.py`** counts one long job at chosen settings, such as `gqManyRun()` with 200 plots of 100 points. That is how each cap was chosen and checked.

A count of statements becomes seconds at 0.17 ms a statement, the speed of a G1 that SpeedProbe measured (Lessons Learned v7t), and at 0.05 ms on a G2. A built-in command such as RANDOM or a drawing command counts as one statement here and costs more on the calculator, so these times are floors: a calculator takes at least that long.

## What was found

**The rule this round keeps:** about 10 seconds or less on a G1 at a program's usual number, and about a minute or less at the largest number that it takes.

Five candidates broke it, and each now takes smaller numbers:

| Program | What changed | Usual number, before → now (G1) | Largest, before → now (G1) |
|---|---|---|---|
| CorrLab beta ver02 | plots 20 to 200, 100 usual (was 2,000, 500 usual); the box of progress every 10 plots | 500 plots: 52 s → 100 plots: 10 s | 2,000 plots of 100 points: 11 minutes → 200 plots of 100 points: 66 s |
| DiceLab beta ver02 | dice of each kind 20 to 100, 50 usual (was 500, 200 usual); the box every 5 dice, and an early Esc kept | 200 dice: 28 s → 50 dice: 7 s | 500 dice of 300 rolls: 5.6 minutes → 100 dice of 300 rolls: 67 s |
| CoinLab beta ver02 | pairs 20 to 100, 50 usual (was 500, 100 usual) | 100 pairs: 21 s → 50 pairs: 10 s | 500 pairs of 400 flips: 3.5 minutes → 100 pairs: 42 s |
| FishLab beta ver03 | ponds 20 to 1,000, 200 usual (was 2,000, 500 usual) | 500 ponds: 13 s → 200 ponds: 5 s | 2,000 ponds: 75 s → 1,000 ponds: 38 s |
| TippettLab beta ver03 | at most 500 values in each list (was 1,000) | the practice sets, unchanged: about 4 s a change | two lists of 1,000: 15 s a change and up to 65 s for the fit → two lists of 500: 8 s and up to 29 s |

Two games were within the rule and did not change: MontyLab (10,000 games, the largest, take about 24 seconds on a G1) and TankLab (2,000 rounds, the largest, about 40 seconds).

**No program of `programs/` changed**, because none of its slow places comes from a number that a student types, or each already has its own limit:

- BurrLab, StudRange, ErrorRate, NormExplorer and GaltonBoard do their long work in MicroPython on the calculator. The harness cannot run MicroPython, so it ran their PPL paths, and those are what `cost_summary.txt` shows (BurrLab's PPL fit, about 104 seconds here; its help page says "slow on a G1: about 45 s for 300 values" for that path).
- ResampLab already stops a run that would take more than about 60 seconds on the calculator it runs on: it times its first 20 resamples and sets the number of resamples from them.
- PowerViz's Levene page simulates about 24,000 values whatever n is (100 to 400 pairs), with a bar of progress and Esc; SampDist draws each mean straight from its curve when n is above 100; SampleLab draws its grid of squares only when N is 400 or less.
- SampleLab's repeated samples (about 22 seconds, fixed at 100), RankLab's Kendall's tau on the 366 days of the 1970 draft lottery (about 12 seconds), and StatDist's curves for the gamma family (10 to 23 seconds, for every shape from 5 to 5,000: a lower cap on the shape would save little) are slow by their design, not by a number that a student types, so a cap would not make them faster.
- The showcase programs are not *Statisticles*; MandelLab draws its picture in MicroPython on the calculator.

## The checks

- **`verify/verify_round68_caps_v1.py`**: 97 checks, 0 failed (`verify/verify_round68_caps_v1_output.txt`). T1: each new file is its version before, read from git, with the build's replacements and nothing else. T2: each changed form takes its new ends, refuses one past them and the old largest with the sentence that names the new range, and changes nothing; Cancel changes nothing. T3: the number at the start is the help line's usual number. T4: each long job's work at the usual number and at the largest, and every time that the files' notes give, within 20% of the count. T5: the old and the new file give the same numbers with the same seed. T6: the changed texts are no wider than the old ones, and each refusal fits its box. T7: TippettLab takes two lists of 500 and refuses 501 and 1,000. T8: an Esc pressed at the start stops each job after 20 runs (FishLab, which reads the keys every 100 ponds, after 100). T9: each checked zip holds its file as the Virtual Calculator wrote it back after Check.
- **The old verify scripts**, run on the new files: their only failures are the version names, the old checked files, the names of these games in the comments of games written after them, files that are no longer in `candidates/`, and the checks that name the old numbers (each change note lists them).
- **The gate** (`gate/`), `tools/case_scan_v3.py --strict`, `tools/fleet_names_v2.py` and `tools/screen_text_v1.py`: all pass.
- **The monkey test**, 1,000 runs each: 1,000 OK for all five (`monkey_*.txt`).
- **The Virtual Calculator**: each Checked and its checked file collected before anything ran; then a tour (`vc_record.txt`, `vc_tour_r68.py`, captures in `vc/`), with `diagnostics/TpSeed_beta1.txt` for TippettLab's lists.

## Files

- `make_round68.py` builds the five new files from their versions before (read from git when they are no longer in `candidates/`).
- `caps_speed_survey_v1.py`, `action_cost_v1.py`, `run_cost_list.sh`, `run_cost_v1.py`, `cost/`, `cost_summary.txt`: the measuring.
- `old/` is written by the verify script when it runs (the five versions before, from `git show`) and is not kept in the repository.
- `gate/`, `monkey_*.txt`, `vc_tour_r68.py`, `vc_record.txt`, `vc/`: the checks.
