# Round 67 (7 December 2026): what we took from Schroeder's finite mathematics guide

Roger asked for Larry Schroeder's *HP Prime Guide: Finite Mathematics for the Management, Natural, and Social Sciences* (Computer Learning Service, 2022) to be read for what we could use (13:34), and then for us to adapt what we want "without infringing" (14:09). This round takes facts about the Prime and the arithmetic, not the guide's words, problems or numbers. The faults found in the guide are listed for our own use in `D:\HP-Prime\Finite_Math_Schroeder\Finite_Math_Schroeder_errors_v1.md` on Roger's computer (not in this repository).

| File | What it is |
| --- | --- |
| `../../diagnostics/ListProbe_beta1.txt`, `ListProbe_beta1_vc.png` | a probe run once on the Virtual Calculator 2.4.2 (build 2026-09-09): `DIFFERENCE` is the symmetric difference, `INTERSECT` of three lists, `UNION`'s order, `EQ` and `==` on lists, and `1-3*(1/3)`; its answers are in the picture; it was taken off the calculator afterwards |
| `finance_crosscheck_v1.py`, `finance_crosscheck_v1_output.txt` | FinanceLab beta ver08's routines (`fyExSet` and `fySolve`, `fyIcEff`) through the PC harness beside the exact answers (mpmath) of 15 standard problems of a finite mathematics course: a loan's present value and payment, an annuity due, a sinking fund, a retirement account, compound interest and effective rates; 15 passed, 0 failed |

Lessons Learned v7zzzh (`docs/lessons-learned_v7zzzh.md`) has the new rules 128 to 131. The book's text for the guide (Appendix F's list of books, the "Caution: something to watch out for" paragraph that Roger asked for at 14:17, and Chapter 5's reading of a probability table in *Statistics 1Var*) is items 19 to 22 of `editorial/integration/Next_draft_corrections_Part_I_v4.md` in the private manuscript repository (development, commit `99ff437`).

Still to try on the Virtual Calculator: what *Statistics 1Var* shows for sX, serrX and ssX when the frequency column holds probabilities (the guide's printed screens show NaN and 1,067,521.02537).
