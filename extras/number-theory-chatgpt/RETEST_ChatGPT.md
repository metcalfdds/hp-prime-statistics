# HP Prime math labs · ChatGPT revision 2

The eight programs here are ready for calculator review. The [original submissions](https://github.com/metcalfdds/hp-prime-statistics/tree/3adfda74b7d74395db2e0faf0baf9b4a937358e0/extras/number-theory-chatgpt) preserve the comparison with Claude’s labs. [Issue #103](https://github.com/metcalfdds/hp-prime-statistics/issues/103) tracks the separate Claude review.

## Loading and running

Keep a backup of the previous calculator version. Create a program with the exact filename stem, such as CollatzLab_ChatGPT. Paste its entire text into the editor, run Check, then select the program in the Program Catalog and press Run. The text files contain PPL source. Changing their extension will not create calculator binaries.

## What to check on the calculator

Use the same firmware and active app for each version. Record the build, input, displayed result, time and any clipping. Test a cancellation as well as a successful run. All eight programs now save and restore HSeparator, HFormat, HAngle and Entry on ordinary returns and handled errors. A forced interruption with ON can bypass cleanup.

| Program | Test | Expected result |
| --- | --- | --- |
| CollatzLab_ChatGPT | Start at 27. Then graph untransformed peaks for 1 through 1,000. | 111 steps, peak 9,232 at step 77. Small bars remain visible with counts 4, 11, 1 and 2. Observations appear over the fitted Burr XII curve. |
| EuclidLab_ChatGPT | Enter 89 and 55. Use the page keys in both directions. | Nine divisions, ending in quotient 2. All rows are available on screen and in EUSteps. |
| PerfectLab_ChatGPT | Enter 2,097,152. | Deficient by 1, even though the rounded ratio is 1.000000. Odd scans show both absolute and relative comparisons. |
| PrimeLab_ChatGPT | Run 10 and 50,000. | Nine different x values from 2 to 10 in the first PLData table. 5,133 primes through 50,000. |
| GoldbachLab_ChatGPT | Run 100 and 50,000. | Six and 450 unordered pairs respectively. The screen shows up to eight pairs. GBPairs retains all of them. |
| TwinPrimeLab_ChatGPT | Run 10,000 and 50,000. | 205 and 705 pairs respectively. The largest gap through 10,000 is 36 after 9,551. TPGaps includes 2 to 3. |
| RiemannLab_ChatGPT | Enter real part 0.5 and height 14.134725. Repeat the search with Solve set to degrees and radians. | The input remains visible to six decimal places. Magnitude is near 0.0000001124. The search should find ten candidates through 50. |
| EllipticLab_ChatGPT | Use the built-in example. Cancel a second run. | 99 plotted points and one at infinity. Check that Home preferences are restored. |

The revised Prime, Goldbach and TwinPrime programs process at most 5,000 odd candidates per segment. The original single-list method failed at 10,002 in the project’s desktop model with the 10,000-element limit enabled. All three revisions returned the correct 1,229 primes at that boundary. The Riemann routine keeps its weights and logarithms inside the session and passes them to the calculations.

## Desktop evidence and limits

All eight files passed the repository’s v1e gate and full parser, strict case checks and name checks among these eight. The gate reports the three familiar unrecognized Home names per file, HSeparator, HFormat and Entry. Its older naming check also flags existing result exports. Both are nonblocking under the current gate. The existing export names were kept for compatibility.

The source was executed with the [project desktop harness](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/tools/ppl_run_v3e.py) and [hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit/tree/b455e82a1b8bc9e1eec699833d162722f8a0279c). The tests include actual PPL calls, independent reference counts, graphics commands and modeled settings. No HP firmware test has been completed for this revision. Physical memory, speed, key handling and screen appearance remain open. A short randomized smoke test is preliminary. The full 1,000-run campaign is still outstanding.

For a repeatable desktop check, use Python 3 with HPKIT set to the hp-prime-kit checkout and PYTHONPATH set to the repository’s tools directory. Keep the repository’s verify/round11 glyph data available. Run each test in a separate process from this folder.

```text
python tests/test_collatz.py
python tests/test_euclid_perfect.py
python tests/test_prime_ppl.py
python tests/test_riemann.py
python tests/test_segmented_counts.py
python tests/test_settings.py
```
