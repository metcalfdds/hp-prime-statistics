# Round 65: FinanceLab beta ver07, three faults of Codex's review of pull request #87 (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Pull request #87 (round 64, FinanceLab beta ver06, with Forecasting, Order size and Break-even) was opened at 20:43 Central time on 6 December 2026. Codex, the automatic reviewer that GitHub runs on this repository, posted its review at 20:48 with three findings, and Roger merged the pull request a few seconds later. Each finding was read again in the code and shown in the PC harness on beta ver06 as merged; all three were real, so this round mends them as a new version, beta ver07 (a merged version's next change takes the next label). The change note, `../../docs/changes/FinanceLab_beta_ver07_CHANGES.md`, says what changed, line by line.

1. **A forecast below 2E-478 was given as 0.** For the EXP curve through (0, 1) and (1, 0.5), x = 1,600 gave y = 0 with a bound of 0, where y is 2^-1,600, about 2.24909E-482, and FIN_FCST held that 0. Such a forecast is now refused in a sentence, as one above 5E477 already was, and a B of EXP or PWR beyond the same range goes into FIN_FCST as the text the page shows, e^(b), where it went in as 0.
2. **FIN_BKEV kept an old value.** With UNITS worked out (3,200) and COST then typed as 300, the page said that no UNITS can be worked out, but FIN_BKEV was {3200, 300, 300, 150000, 10000}, whose numbers do not fit together. It is now {}.
3. **A chart with FIXED below 0.** UNITS 100, PRICE 1, COST 0.9999 and PROFIT 10,000 give FIXED = −9,999.99, and Chart still drew the chart, with the break-even point 230 million pixels to its left and a dashed line of 18,285,697 dashes. The chart is now refused in a sentence, as the page already says that no business has such a value, and the point is drawn only inside the chart.

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver07.txt` | the program, built from beta ver06 by `make_financelab_ver07.py` |
| `make_financelab_ver07.py` | the build: 14 exact replacements, each matching once, applied to beta ver06 (from `candidates/` while it is there, else from git at b9a46ff, the merge of pull request #87) |
| `make_verify_ver07.py`, `verify_x_part.py` | they write `../verify_FinanceLab_beta_ver07.py` from beta ver06's verify script: 18 exact replacements (the names, S1, S8, R1, the model of the 12 digits, the checked file) and part X, which shows each fault in beta ver06 and its mend in beta ver07 |
| `fcst12_model_v2.py`, `fcst12_model_v2_output.txt` | round 64's model of the Prime's 12 digits with beta ver07's refusal below 2E-478, and `edges()`, which tries forecasts on both sides of e^(−1,100) and e^(1,100): 13 shown, each with the exact digits and a bound of 1.6E-484 or more; 9 refused; the sweep of round 64 unchanged (50,167 values, 0 wrong) |
| `../../candidates/FinanceLab_beta_ver07_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_FinanceLab_beta_ver07.py`, `../verify_FinanceLab_beta_ver07_output.txt` | the verify script and its output: 160 checks, 0 failed |
| `gate_FinanceLab_beta_ver07.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver07.txt` | the monkey test: 1,000 runs, 999 OK, and 1 stopped by the harness at e^966, which the Prime holds, as in round 64 |
| `vc_record_FinanceLab_ver07.txt`, `vc_financelab_ver07/`, `read_tour.py`, `read_tour_output.txt` | the Check and the tour of the three mends on the Virtual Calculator (2.4.2, build 2026-09-09), its captures and tour script, and the reader of the captures: 10 readings, 0 failed |

Beta ver06's files stay where round 64 left them: its source and checked file are in git (`git show b9a46ff:candidates/FinanceLab_beta_ver06.txt`), and its verify script, `../verify_FinanceLab_beta_ver06.py`, runs again with that file put back in `candidates/`.

## What was found

- **A cutoff that returns 0 gives a wrong answer that looks right.** Beta ver06 refused a forecast above 5E477 in a sentence but turned one below 2E-478 into 0; the harness could not show the difference, because its numbers stop near 1E-308 and e^(−1,100) is 0 there too. The model of the 12 digits, which has no such floor, now tries both ends (`edges()`).
- **The range is set by the bound as well as by the Prime.** The Prime holds 1E-499, but a bound of 1E-10 of a value rounds to 0 below 1E-489, and a value with a bound of 0 would show digits that are not known. FinanceLab keeps its forecasts from 2E-478 to 5E477 and says so in the sentences.
- **A list left in Home must not mix an old answer with new values.** FIN_BKEV now follows the page: no answer, no list.
- **A mark at a computed point needs the point inside the plot.** The break-even chart's ranges hold the break-even point whenever every value is one a business can have; for 3,000 random pages every chart drawn had its point inside (part X, X8). A value below 0 no longer reaches the chart.
- **The minus key types a negative number into a form on the Virtual Calculator**, as the tour's y = −999,999,999 showed.

Lessons Learned v7zzzg adds rules 125 to 127 from this round.
