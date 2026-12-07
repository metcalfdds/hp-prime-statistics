# Round 67 (7 December 2026): what we took from Schroeder's finite mathematics guide, and FinanceLab beta ver09

Roger asked for Larry Schroeder's *HP Prime Guide: Finite Mathematics for the Management, Natural, and Social Sciences* (Computer Learning Service, 2022) to be read for what we could use (13:34), and then for us to adapt what we want "without infringing" (14:09). This round takes facts about the Prime and the arithmetic, not the guide's words, problems or numbers. The faults found in the guide are listed for our own use in `D:\HP-Prime\Finite_Math_Schroeder\Finite_Math_Schroeder_errors_v1.md` on Roger's computer (not in this repository).

| File | What it is |
| --- | --- |
| `../../diagnostics/ListProbe_beta1.txt`, `ListProbe_beta1_vc.png` | a probe run once on the Virtual Calculator 2.4.2 (build 2026-09-09): `DIFFERENCE` is the symmetric difference, `INTERSECT` of three lists, `UNION`'s order, `EQ` and `==` on lists, and `1-3*(1/3)`; its answers are in the picture; it was taken off the calculator afterwards |
| `finance_crosscheck_v1.py`, `finance_crosscheck_v1_output.txt` | FinanceLab beta ver08's routines (`fyExSet` and `fySolve`, `fyIcEff`) through the PC harness beside the exact answers (mpmath) of 15 standard problems of a finite mathematics course: a loan's present value and payment, an annuity due, a sinking fund, a retirement account, compound interest and effective rates; 15 passed, 0 failed |

## Part 2: FinanceLab beta ver09, a linear-programming page

Roger approved the plan at 14:14 ("go for it all~"), which included a linear-programming page for FinanceLab, for *Beyond the Iconic 12C*: our own example, a crime lab deciding how many DNA cases and how many toxicology cases to take each week, with colored regions, the corners listed, and a line of equal profit that a finger can drag until it leaves the region. The page, its five examples and its three help pages are written new; nothing of the guide's text, problems or numbers is used. The change note is `docs/changes/FinanceLab_beta_ver09_CHANGES.md`.

| File | What it is |
| --- | --- |
| `make_financelab_ver09.py`, `financelab_ver09_lp_block.txt` | the build: 20 exact replacements on beta ver08 (29617c9), one of which puts in the block of the new page (the routines `fyOp...`) |
| `lp_reference_v1.py`, `lp_reference_v1_output.txt` | the references: the corner-point method in exact fractions, SciPy's `linprog` (which shares nothing with it), and a model of the Prime's 12 digits that takes the program's own steps; the sweep of 12,000 random problems of four kinds |
| `make_verify_ver09.py`, `verify_l_part.py` | the verify script's maker: beta ver08's script with its names, menus, returned line and static checks changed, R2 for the build, and part L for the new page, put in before part D so that D's layout checks read its screens too |
| `../verify_FinanceLab_beta_ver09.py`, `../verify_FinanceLab_beta_ver09_output.txt` | the verify script and its output |
| `gate_FinanceLab_beta_ver09.txt` | the gate: PASS |
| `monkey_FinanceLab_beta_ver09.txt`, `monkey_lp_directed_ver09.txt` | the monkey test, and the monkey started on the new page |
| `vc_record_FinanceLab_ver09.txt`, `vc_financelab_ver09/` | the Virtual Calculator: five Checks and the tours, with 58 captures |
| `../../candidates/FinanceLab_beta_ver09_checked.zip` | the file that the Virtual Calculator wrote back after the fifth Check (16:59 Central), collected before anything ran |

Four things were changed after the first Check, each found by the tour of the first file or by part D of the verify script: the rows wrote CHAR(8722) between two terms, which the Prime draws small and raised ("x ⁻ y ≤ 4"), and now write a hyphen; the opening page said that every page's examples come from HP's books, and now says that the new page's are our own; help page 2's title, "The corner-point method", was 302 pixels at font 2 where a title has 296, and the calculator cut it ("metho"), so it is now "Corner points"; and a row's gray note now keeps room beside the row's text at the overlap tool's average widths (`tools/text_overlap_v1.py` had found a note 10 pixels from a long row, which the measured widths allow but the averages do not).

**Codex's review of pull request #89** found that the first file let a corner keep a limit within a tolerance (1E-10 of the sizes, counted twice) wider than the gap between two limits that a student can type: with MAX P = x + y, x ≤ 999,998.9999, x ≥ 999,999 and y ≤ 1, which no mix meets, the page named the best mix (999,998.9999, 1). The finding was real (the model of the 12 digits gave the same). The mended file tests a corner without dividing, so that the products of short numbers are exact, with a bound of 2E-11, and where a corner keeps a limit only within that bound and the answer rests on it, the page says "12 digits cannot decide this problem" and names no best mix. The verify script's L15 to L17, the reference's `codex89()`, and the fifth Check and its tour (`s*.png`) show the case mended.

Lessons Learned v7zzzh (`docs/lessons-learned_v7zzzh.md`) has the new rules 128 to 131, and 132 to 136 from part 2. The book's text for the guide (Appendix F's list of books, the "Caution: something to watch out for" paragraph that Roger asked for at 14:17, and Chapter 5's reading of a probability table in *Statistics 1Var*) is items 19 to 22 of `editorial/integration/Next_draft_corrections_Part_I_v4.md` in the private manuscript repository (development, commit `99ff437`).

Still to try on the Virtual Calculator: what *Statistics 1Var* shows for sX, serrX and ssX when the frequency column holds probabilities (the guide's printed screens show NaN and 1,067,521.02537).
