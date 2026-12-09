# TippettLab beta ver03 (7 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/TippettLab_beta_ver03.txt`, and the zip with its checked file is now `verify/round72/checked/TippettLab_beta_ver03_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 9, Section II (forensic statistics), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. It is one of the six that went onto Roger's G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

TippettLab is still a candidate. This version replaces beta ver02 in `candidates/`.

## Why

Roger, 7 December 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some caps if it will make calculations run faster".

Round 68 counted the work of every program's long jobs in the PC harness, in PPL statements, and turned each count into seconds at 0.17 ms a statement, the speed of a G1 that SpeedProbe measured. A real calculator takes at least that long. TippettLab took two lists of up to 1,000 likelihood ratios (LRs) each, a same-source list and a different-source list, "so that it answers quickly". At that size it did not answer quickly:

| LRs in each list | Each change of the LRs (a new list, a shift, a stretch) | The best shift and stretch (Cllr's fit) |
|---|---|---|
| 100 and 400 (the practice sets) | about 4 seconds | 8 to 16 seconds |
| 500 and 500 | about 8 seconds | up to about 29 seconds |
| 1,000 and 1,000 (the old largest) | about 15 seconds | up to about 65 seconds |

(The seconds are on a G1, at least. The fit takes longest for an overconfident method, whose LRs are too strong.) The rule this round keeps is about 10 seconds or less for the ordinary use and about a minute or less at the largest, so each list now holds at most 500 values, as many as the practice sets' larger list and a few more.

## What changed

Built by `verify/round68/make_round68.py`, 5 exact replacements:

1. The label `beta ver03` in the header (line 4) and on the welcome page (line 1688).
2. The header's "what changed" block (from line 103).
3. Data, "Your two lists": a list of more than 500 values is refused (line 1377) with the sentence "TippettLab takes at most 500 values in each list, so that it answers quickly.  Nothing was changed." (line 1378).

No arithmetic changed, the practice sets are as they were, and no menu item moved.

**For the book's next draft:** TippettLab takes at most 500 LRs in each list, not 1,000.

## Checks

- **The gate**, with beta ver02 as the original: PASS (`verify/round68/gate/gate_TippettLab_beta_ver03.txt`). `tools/case_scan_v3.py --strict`: no problems. `tools/fleet_names_v2.py`: 0 collisions. `tools/screen_text_v1.py`: no place against the rules.
- **`verify/verify_round68_caps_v1.py`**: 97 checks, 0 failed. For TippettLab it checks that beta ver03 is beta ver02 with the build's replacements and nothing else; that two lists of 500 LRs are taken, and that a list of 501 (first or second) and two lists of 1,000 are refused with the new sentence, the LRs staying as they were; the work with two lists of 500 (7.6 seconds for a change and 29.1 seconds for the fit, on a G1) and, in beta ver02, with two lists of 1,000 (15.1 and 64.7 seconds); and that the refusal takes 4 lines of its box.
- **beta ver01's own script** (`verify/verify_TippettLab_beta_ver01.py`, the last script of TippettLab's own; beta ver02 changed only a year), run on beta ver03: 59 checks, and its only failures are the version names (S1, and B1, which reads the welcome page), the comparison with GlassLab beta ver01, which is no longer in `candidates/` (S9), the refusal of more than 1,000 values (B17), which is now a refusal of more than 500, and beta ver01's checked file (Z1).
- **The monkey test**: 1,000 runs, 1,000 OK, in 752 seconds.
- **The Virtual Calculator**: Checked, "No errors in the program", and the file it wrote back collected into `candidates/TippettLab_beta_ver03_checked.zip` before anything ran. The tour, with `diagnostics/TpSeed_beta1.txt`, which puts 501 LRs into D1 and 500 into D2 and D3: `verify/round68/vc_record.txt`.

## Device checklist

1. Run TpSeed (D1 holds 501 LRs, D2 and D3 hold 500), then TippettLab, Data, "Your two lists", Likelihood ratios, D1 and D2: the box "TippettLab takes at most 500 values in each list, so that it answers quickly.  Nothing was changed." appears.
2. The same with D3 and D2: on a G1, time how long the page takes to appear (the count says at least 8 seconds), then the best shift and stretch.

## Unresolved

- Not run on a G1 or a G2. The times above are counts of statements at SpeedProbe's speed, which is a floor.
