# Round 61: FinanceLab beta ver03, three pages from HP's business calculators (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger, 6 December 2026, 13:50: "can you add a bond price calculator too?", and at 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have very cool plots". FinanceLab beta ver03 adds three pages to Classic 12C, each from the menus of HP's 17BII and 19BII business calculators and each with a plot: **Bonds** (the price and the yield, with the price and yield curve), **Cash flows** (NPV and every IRR%, with the NPV curve and the flows drawn as arrows) and **Amortization** (where each payment of a loan goes, in bars, with the balance). At 14:53 Roger named the book's section "Beyond the Iconic 12C: Doing Business with the Prime", and FinanceLab's opening page now says so. What changed, and why, is in [the change note](../../docs/changes/FinanceLab_beta_ver03_CHANGES.md). Rounds 62 and 63 will add interest-rate conversion and depreciation, then forecasting and the order quantity.

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver03.txt` | the program, built from beta ver02 by `make_financelab_ver03.py` |
| `make_financelab_ver03.py`, `financelab_ver03_replacements.json`, `financelab_ver03_block.txt` | the build: 12 exact replacements, each matching once, applied to beta ver02 (from `candidates/` while it is there, else from git at fd8c6b4); one of them puts in the block of the three new pages |
| `bond_reference_v1.py` | a bond's price and yield at 50 digits (mpmath), from the 12c guide's Appendix E; it reproduces the 24 answers of the 15 bond examples that the 12c guide, the 19BII manual and the 10bII+ guide print (25 checks, 0 failed) |
| `cflo_amrt_reference_v1.py` | NPV, NUS, NFV, IRR% and amortization at 50 digits, with the calculators' rounding to the cent; it reproduces the 28 cash-flow and amortization numbers of the 19BII manual and the 12c guide, and finds the three rates of the 19BII's page 130 (28 checks, 0 failed) |
| `bond12_model_v1.py` | a model of the Prime's 12 digits for the bond's price and the NPV, step by step in the program's order |
| `../../candidates/FinanceLab_beta_ver03_checked.zip` | the file that the Virtual Calculator wrote back after Check (15:36), collected before anything ran |
| `../verify_FinanceLab_beta_ver03.py`, `../verify_FinanceLab_beta_ver03_output.txt` | the verify script and its output: 107 checks, 0 failed |
| `gate_FinanceLab_beta_ver03.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver03.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FinanceLab_ver03.txt`, `vc_financelab_ver03/`, `read_tour.py`, `read_tour_output.txt` | the Checks and four tours on the Virtual Calculator (2.4.2, build 2026-09-09), their captures and tour scripts, and the reader that compares every number on them with the references: 55 readings, 0 failed |

Beta ver02's files stay where round 57 left them: its source and checked file are in git (`git show fd8c6b4:candidates/FinanceLab_beta_ver02.txt`), and its verify script, `../verify_FinanceLab_beta_ver02.py`, runs again with that file put back in `candidates/`.

## What was found

- **The verify script's first run** found a division by zero: with FLOW(0) alone (after Clear, for example) there is no period for NUS. The page now says so, and FIN_CFLO gives NUS as 0.
- **Payments that do not keep up with the interest** made balances grow past what 12 digits hold to the cent; the random loans of NA2 found three. The schedule now stops at a balance of 999,999,999.99, or a bar's sums of 9,999,999,999.99, with the reason, as Classic 12C refuses money of a billion or more.
- **Layout**: the labels at the top and bottom of a plot's y axis met the line above the plot and the labels below it (text_overlap_v1); they are now kept within the plot's rows, and the plots start at y = 32.
- **Codex's review of pull request #84** found four more, each real in the harness: a rate below 0 charged interest where it credits it (End, PV 1,000, i −1%, PMT −90 left 920, not 900); #P could not change after a bar's sums were too large, though the sentence asked for it; TOTAL lost its cents beyond 12 digits (6 for 5.99); and a rate where the NPV touches 0 without crossing it (exactly 5% for −10,000, 21,000, −11,025) was not kept. Each is mended, and NX1 to NX4 of the verify script run its example.
- **case_scan_v3** found the routine `fyGrid` beside the colour `fyGRID`: the routine is `fyGridP`.
- **The Virtual Calculator** showed the flow diagram's second line ending at a semicolon when PV is off; it now says "PV shows each one's value now". It also showed that the calculator's own form writes a year as "2,020", with the book's digit grouping, and that Enter on the last field of a three-field form does not close it (OK does).

[Lessons Learned v7zzzc](../../docs/lessons-learned_v7zzzc.md) (rules 110 to 114) has them.

## Not yet done

- **A G1 and a G2.** FinanceLab has not run on either.
- The bound on a yield and on an IRR% comes from the bound on the price or the NPV and the slope there; it is not modelled step by step in 12 digits.
