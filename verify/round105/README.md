# Round 105 (22 December 2026): the faults found by reading every program, mended in 26 programs

Round 104 tried an improvement loop on five Labs. Roger then asked for all of them ("Test them all"; "I meant all of 'em not just he 5"). All 96 other programs were read by hand, played by a random student in a PPL runner on a PC, and their numbers worked out again in R or Python. This round mends the 26 programs with a wrong number or a false statement, and the smaller faults in the same files.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps for each program. After that check, and before this goes to `main`, the starter pack, the Prime Loader, the Data Loader and `program-index/` need the new files: they still hold or link the old ones.

## Before a change, the reason

Each fault was held against the program's own notes first. Three of the first five on the list turned out to be decisions with a reason, or questions already left for Roger, and their arithmetic did not change: FDAES's x 1.25 for one method, BayesTree's limit of 0.999, and DNAMixLR's word "Excluded" for an LR of 0. All such choices are listed in `../standard/RESULTS.md`, under "Choices that wait for Roger".

## Real faults, and why each happened

| Program | What was wrong | Why it happened |
|---|---|---|
| AnovaLab | Leaving a form of the Variances pages halfway put the label of the new numbers over the old result | The label was stored before the last form was answered |
| AnovaLab | A one-sided test said "No evidence they differ" when they differed in the other direction | One sentence was written for all three alternatives |
| BayesTree | Counts with no false positives gave a tree that did not match the counts, and nothing said so | Sensitivity and specificity stop at 0.999 on purpose; only the message was missing |
| BenfordLab | Small sets that follow Benford's law were called "nonconformity" | Limits meant for large sets were used at any size |
| BurrLab | How rare is this? used the shape left from another page under the data's name: 1 in 10,000 where the fit gives 1 in 35 | Two pages shared one set of shape numbers |
| BurrLab | The hazard page said that the risk falls where its curve only rises | The Weibull limit is a special case that the sentence did not know |
| CentralLimit | The square-root law drew a curve when there was no population | One of two plots had no test for an empty population |
| DNAMixLR | The same allele could be entered twice and was taken as two alleles (LR 45.080) | The form asked for different alleles but did not test for them |
| DNAMixLR | The fallacy page printed a probability above 1 when the LR was below 1 | The formula was written for an LR above 1 |
| DataLoad | A list's description was cut, so "= 100" could read "= 10" | Text was cut after 14 characters, whatever stood there |
| DataLoad | A list of one value showed an SD of 0 | The SD of one value does not exist; 0 was used as a stand-in |
| DiceLab | Help said that rolling enough to be sure pays, and that the false accusations stay at alpha for any number of rolls | The sentences were written from the idea of the game, not worked out from its points |
| EpiStats | "Significant" stood on the tests page for every table | It was the key to the stars, printed whether or not a star was shown |
| EpiStats | PPV or NPV of 0/0 read 0.0%, and an odds ratio of exactly 999 read "undefined" | 999 was both a number and the code for undefined, and two places had no test for 0/0 |
| EpiStats | The sample size for a power near 0 was wrong | Under half of alpha the formula squares a negative number; the form took any power |
| FDAES | A Liversidge age that its own page rejects could still be pooled, and gave "probably < 18, P < 0.1%" | The page tested the estimate against the lower limit from the mature teeth; the pool's menu did not |
| FDAES | The same teeth could be counted twice in the pool with no warning | Only a help page said not to do it |
| FinanceLab | TOTAL and NPV did not agree for a flow with more than two decimals | One rounded to the cent and the other did not |
| FinanceLab | IRR% gave rates when every flow was 0 | Every rate balances zero flows, and the search took the first it met |
| FinanceLab | Amortization worked with an old payment while the payment was still "?" | It read the register's last value without asking whether it was known |
| FitCheck | A sentence could say "Median = 10.5 < mean = 8.90" | The sentence went by the skewness and did not compare the two numbers |
| Norm3 | x was shown with two decimals beside the probability of the unrounded x: 3.12 beside 0.7734, which belongs to 3.115 | The number of decimals did not depend on the size of the SD |
| RankLab | Spearman with ties colored both tails for a p-value that uses one | The picture took the null distribution to be symmetric |
| RegressLab | Help said that a power that adds nothing means that the degree before it is enough | True for most curves, false for an S-shaped one |
| RegressLab | A fit that misses a little printed R² 1.0000 | Rounded up |
| ResampLab | After 10 shuffles the page could say "less than once in 10,000" | A count of 0 was read as a very small probability |
| ScatterLab | An arrow key also moved the point along the other axis | Both coordinates were rounded at each step |
| ScatterLab | "Low leverage: little pull" stood where one point swings the slope | The page calls leverage high above 4/n, a limit that a set of 4 points or fewer can never pass |
| StatDist | Right entries were refused, such as a Normal with mean 10,000 and SD 1 at x = 10,000 | The program tested two bounds of its own that the student had not typed |
| StudRange | A typed 100 was drawn and labeled as 60 | The plot's limit was applied without a word |
| TTestLabG | With long decimals step 4 showed another t than step 5 | Step 4 was written from rounded numbers |
| TTestLab | With long decimals step 4 showed another t than step 5 | Step 4 was written from rounded numbers |
| TankLab | Help said that the rule spreads the least; the largest number seen spreads less | "Least among unbiased rules" was shortened |
| TestChooser | One column of the table read "Cox regress." for four other tests | The table's list had no words for those four, and its last entry was used for anything not listed |
| Blackjack | Hint said to stand on two aces, whatever the dealer shows; to hit is right | The table of soft hands starts at 13. Two aces count 12, so the program asked for item 0 of a list, which the calculator reads as the last item |
| Keno | "Half the players did worse" could stand beside the worst result possible | The median was described without looking for ties |
| Roulette | "More spins: fewer players ahead" is false for bets on one number | True for even-money bets, written for all |

Why nobody had seen them: the earlier rounds checked that the programs run, that the screens fit, and that ordinary examples agree with R. These faults show only with unusual entries, or in a sentence that is true for the example and false for another result. The new standard (`../standard/README.md`) asks for both.

Beside these, wording, layout and slow spots were mended in the same files. Each change note (`docs/changes/`, and `extras/games/` for the games) has all of them, with line numbers, what the book or a web page would need, and what was left.

## What was run

- `python3 verify/standard/run_all.py`: 26 saved tests, 585 checks, 0 failed (`run_all_output.txt`). Each check uses the entries that showed the fault; most also show the old version's answer, and compare numbers with R or Python.
- `fix/fix_<Name>.py` builds each new file from the one at commit c0c778f by exact, counted replacements. All 26 were built again and are the same byte for byte.
- Random students in the runner, with and without lists typed into number fields: no stop, no new text past an edge.
- `fleet_names_v2.py`: 0 collisions in 90 files. `case_scan_v3.py`, `lint_ppl.py`, `screen_text_v1.py`: no complaint that the old files did not have.
- **Not run:** `harness.py`, `ppl_gate_v1e.py` and `monkey.py` (hp-prime-kit is not on this computer), the CAS and MicroPython parts, the Virtual Calculator, a real calculator.

The runner (`test/ppl.py`, `test/ppl2.py`) is a simulation. Its times are counts of steps at 0.17 thousandths of a second each.

## Forensic programs

Each fix in DNAMixLR, FDAES and BayesTree was worked out three ways: the program, R, and by hand. The worked examples are in their change notes.
