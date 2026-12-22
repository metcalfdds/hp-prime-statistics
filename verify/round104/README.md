# Round 104 (22 December 2026): the improvement loop, tried on five Labs

Roger asked how the programs could be improved again and again, then said "Try it on five", and later "Test them all" and "I meant all of 'em not just he 5". This round is the five. The other programs follow in their own rounds.

**Not yet Checked on the Virtual Calculator, and not run on a G1 or a G2.** `calculator_check.md` is the list for that check. Until it is done, `math-theory-claude/MathLabs_hpprgm.zip` and the Prime Loader v3r keep the earlier versions of these five Labs, which were Checked.

## The loop

1. Score every program on one card (`review/SCORECARD.md`): 20 yes-or-no points under correct math, clear screens, speed, errors, and matching style.
2. Pick the five lowest, and fix the weakest points.
3. Check the numbers against R and against the old version, then walk every screen.
4. A reviewer who has not seen the program scores the old and the new side by side, as A and B in random order. The old one stays unless the new one is clearly better.
5. Stop when a pass brings no real gain. Every fault found goes on a list that is looked for in all programs.

The five lowest were GoldbachLab_Claude 1.01, PerfectNumberLab_Claude 1.02, PrimeRaceLab_Claude 1.02, PrimeSpiralLab_Claude 1.01 and TwinPrimeLab_Claude 1.01 (the versions they have now). To see whether the card is fair to the main programs, five were scored by hand with it: DataLoad 10, Norm3 11, TrendTest 14, CollatzLab_Claude 7, TwinPrimeLab_Claude 7. So the Labs were truly the lowest, and the main programs also have points to gain.

## Scores by the reviewers (of 20)

| Lab | Pass 1, old to new | Pass 2 | Pass 3 | Pass 4 | Gain in pass 4 |
|---|---|---|---|---|---|
| Goldbach | 5 to 8 | 7 to 19 | 17 to 19 | 19 to 20 | clear (a very slow Run) |
| Perfect Number | 7 to 10 | 10 to 20 | 19 to 19 | 19 to 20 | small |
| Prime Race | 6 to 8 | 8 to 19 | 18 to 19 | 20 to 20 | small |
| Prime Spiral | 7 to 9 | 8 to 19 | 15 to 18 | 18 to 19 | small |
| Twin Prime | 8 to 14 | 13 to 20 | 19 to 19 | 20 to 20 | small |

Each pass had a fresh reviewer, so the same file can get a slightly different score in two passes (pass 3's reviewer gave no program the point for check values, because that folder did not show them). The new version won every comparison. `review/key_p*.json` says which of A and B was which. After pass 4, two last small faults that its reviewer named were mended (a message that was wiped too soon in Prime Spiral, and a red line through its own label in Prime Race). Those two were tested but not reviewed again.

## What changed

Each Lab's notes file lists its own changes. In all five: an opening page, a Help page for every working screen, a Menu key at the right end and Quit on the menu, forms that say which numbers are allowed and ask again, no left-over key or finger acting on the next screen, a page of sources, and plainer words.

- **One wrong number was on a screen:** Twin Prime Lab's Number Grid expected "about 8.5" twin pairs from 1 to 100. It is 13.5 (`check_with_R_output.txt`).
- **One way to stop a program:** a 7 x 7 spiral with no prime in it (first at start 19,610) divided by zero. This was found and mended in pass 1.
- **Two name clashes** between programs on one calculator are gone (PerfectNumberLab with PvsNPLab, GoldbachLab with GlassLab).
- **Speed:** counts of PPL steps fell to between a sixth and a fourteenth for the slowest screens. A list operation counts as one step in these numbers, so the gain on a real G1 will be smaller.

## What was run, and where

All of it ran in a small PPL runner written for this round in Python (`run/ppl.py`, `run/ppl2.py`), on a PC. It is not the calculator, and not hp-prime-kit.

- `old_against_new_output.txt`: the counts, statistics and lists of the old and new versions are the same for every N tried (edges and random values), and the charts of Classify are the same pixel for pixel.
- `check_with_R.R` and its output: R's own values for numbers that the Labs quote.
- `random_student_output.txt`: random keys, taps, menu picks and typed numbers, 8,900 events in the five Labs: every routine was reached, with no error and no text past the edge.
- `static_output.txt`: `tools/fleet_names_v2.py` (0 collisions in 81 files), `case_scan_v3.py`, `lint_ppl.py`, `ppl_check_v5.py` and `screen_text_v1.py`. The three E7 lines a program are Home settings (`HFormat`, `HSeparator`, `Entry`).
- **Not run:** `harness.py`, `gate.py` and `monkey.py` (they need hp-prime-kit, which was not on this computer), Check, the Virtual Calculator, a real calculator, and the web pages.

## Files

`build/` holds the exact replacements, in the order p1 and p_ (pass 1), p2 (pass 2), p3, p4. They read and write `/home/user/loop/stage/0` to `4`; stage 0 is the five files of commit b226b84. `make_docs.py` wrote the notes files.

## Left for later

- `math-labs/`, `program-index/`, the web pages and the book's pictures still show the earlier screens.
- CollatzLab_Claude says "Mean > median: skewed right", which is not true for every list (N = 76 to 80). DataLoad's page of lists cuts a list's description to 14 characters, so "M1 col 12 = 100" reads "= 10". Both go into the next batches.
