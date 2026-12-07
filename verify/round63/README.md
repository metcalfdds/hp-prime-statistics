# Round 63: FinanceLab beta ver05, interest rates and depreciation (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger, 6 December 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have very cool plots". Round 61 added Bonds, Cash flows and Amortization; Roger merged round 62 (the 12C's dates) at 17:22, and this round adds the next two pages, each from the menus of HP's 17BII and 19BII business calculators and each with plots: **Interest rates** (the ICNV menu: the nominal rate a year and the effective rate, compounded P times a year or at every instant, with a curve of the effective rate against P that levels off at the rate at every instant, and 100 growing over a year in steps beside the smooth curve) and **Depreciation** (the DEPRC menu: declining balance, the sum of the years' digits and straight line, year by year, with a plot of the book value or of each year's amount as bars). The change note, [`docs/changes/FinanceLab_beta_ver05_CHANGES.md`](../../docs/changes/FinanceLab_beta_ver05_CHANGES.md), says what changed, line by line.

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver05.txt` | the program, built from beta ver04 by `make_financelab_ver05.py` |
| `make_financelab_ver05.py`, `financelab_ver05_replacements.json`, `financelab_ver05_block.txt`, `make_replacements_v1.py` | the build: 18 exact replacements, each matching once, applied to beta ver04 (from `candidates/` while it is there, else from git at 2395f6c); one of them puts in the block of the two new pages; `make_replacements_v1.py` wrote the JSON |
| `icnv_deprc_reference_v1.py`, `icnv_deprc_reference_output.txt` | the conversions at 50 digits (mpmath) and the depreciation exactly (Python's fractions); they reproduce the 31 answers that the 12c guide, the 17BII and 19BII manuals and the 10bII+ guide print (32 checks, 0 failed) |
| `icnv_deprc12_model_v1.py` | a model of the Prime's 12 digits for the two pages' arithmetic, step by step in the program's order |
| `../../candidates/FinanceLab_beta_ver05_checked.zip` | the file that the Virtual Calculator wrote back after Check (18:19, after Codex's review), collected before anything ran |
| `../verify_FinanceLab_beta_ver05.py`, `../verify_FinanceLab_beta_ver05_output.txt` | the verify script and its output: 127 checks, 0 failed |
| `gate_FinanceLab_beta_ver05.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver05.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FinanceLab_ver05.txt`, `vc_financelab_ver05/`, `read_tour.py`, `read_tour_output.txt` | the three Checks and the two tours of the new pages on the Virtual Calculator (2.4.2, build 2026-09-09), its captures and tour script, and the reader that compares every number on them with the references: 33 readings, 0 failed |

Beta ver04's files stay where round 62 left them: its source and checked file are in git (`git show 2395f6c:candidates/FinanceLab_beta_ver04.txt`), and its verify script, `../verify_FinanceLab_beta_ver04.py`, runs again with that file put back in `candidates/`.

## What was found

- **The 17BII rounds the remaining value, not the year's amount.** For year 3 of its camera the manual prints SOYD 1,672.72 (page 109), where (BASIS - SALV) 8/55 is 1,672.7272..., which rounds to 1,672.73. The printed number is the drop between the remaining values rounded to the cent, 7,527.27 and 5,854.55, as the 19BII manual's note says the values are rounded inside (page 141). FinanceLab works the same way, so every year adds up to BASIS - SALV exactly.
- **Half a cent is common.** SL and SOYD are fractions with small whole numbers of a sum of cents, and DB's first year is one too, so they often fall exactly on half a cent: with a LIFE of 2, SL's first year does so for every odd number of cents. FinanceLab divides whole numbers of cents with their remainder for SL and SOYD, and keeps DB's power to about 24 digits (Dekker's product); in a model of the 12 digits every remaining value of 1,000 random assets was the exact cents, where a plain power would have been a cent or more off in 546 of 24,617 values, and each of 586 assets built so that DB's first year falls exactly on half a cent was rounded up, as the rule does.
- **Codex's review of pull request #86** found that even 24 digits can land a hair below an exact half cent: BASIS 999,951,950.00, LIFE 19, FACT% 3 has a remaining value of exactly 99,679,669,995.5 cents after year 2, and the model of the 12 digits rounded it down. A DB value that is a whole number of cents or exactly half of one (v^j divides 2 BASIS, with the ratio in lowest terms u / v) is now worked out in whole numbers; the verify script builds such values in every year (ND2b) and runs Codex's example through the keys (ND2c), and the Virtual Calculator showed 996,796,699.96 for it. Before this, the PC harness, which counts in binary, had also rounded 8 such values down; now it gives the same as the 12 digits.
- **The verify script's first run** found two lines of the rate page and one text of the depreciation table that ran past their width or off the screen; the lines are shorter, and the table's right-hand texts are placed by the measured glyph widths.
- **The Virtual Calculator** showed the tallest bar of the bars' plot touching the plot's top edge; the plot now has one step of the grid above the tallest bar.
- **The harness's CONCAT takes two lists**, where the program had added a number to a list (`CONCAT(dbL, x)`); the program writes `CONCAT(dbL, {x})`, which the calculator takes too.

[Lessons Learned v7zzze](../../docs/lessons-learned_v7zzze.md) (rules 116 to 119) has them.

## Not yet done

- **A G1 and a G2.** FinanceLab has not run on either.
- Partial years and ACRS on the depreciation page.
- Forecasting, the economic order quantity and the break-even chart (round 64).
