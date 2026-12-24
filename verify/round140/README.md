# Round 140 (24 December 2026): BetaDistLab beta ver01, a candidate for Volume IV

**What Roger asked.** In the Claude session, on the morning of 24 December 2026, he was asked whether BetaDistLab should be built for Volume IV from ChatGPT's note of that day in the handoff log, starting with a review of the existing programs for overlap, and he answered "Yes". The yes covers building and testing the program as a candidate. It does not cover the website, the student downloads or the books. Later that morning he wrote "I'll be on a plane to LAX for a few hours and out of touch. Please carry on!", and this round was the work in hand.

**What was done.** `candidates/BetaDistLab_beta_ver01.txt`, written new, with the letters `bd` in front of its names. It fits a normal curve and a beta curve to the same mean and SD of scores that have a lowest and a highest possible value, shades the part of the normal curve where no score can be, and gives the percent of scores at a cutoff under each curve. A second page sets the binomial model for number-correct scores beside the beta-binomial one, and a third shows the floor and the ceiling of a test, censored and truncated. Its change note tells what each page shows and where it departs from ChatGPT's note: `docs/changes/BetaDistLab_beta_ver01_CHANGES.md`. No other program changed, and nothing on the website or in the downloads changed.

## The review of the existing programs, which came first

Every file of `programs/`, `extras/`, `math-labs/`, `math-theory-claude/` and `cipherlab/` was searched for the beta distribution, the beta-binomial, a floor or a ceiling, truncation and censoring, bounded scales, the method of moments, and test scores (GRE, SAT, IQ). The four programs that hold a beta curve were then read at those places.

| Program | What is there | Overlap with BetaDistLab |
|---|---|---|
| **StatDist** (Volume I) | Beta(α, β) from 0 to 1 is family 25 of 27 ("Beta: clearance rates"): its density, both tails, quantiles, and the curve, by the program's own incomplete beta (`st_betaI`, `st_betacf`, `st_BtLn`) | The same curve, as one family among many. It has no scale from a lowest to a highest score, no fit from a mean and an SD, no normal curve beside it, and nothing on the part of a model that lies outside a scale. BetaDistLab carries StatDist's incomplete beta, word for word, so the two give the same areas. |
| **BayesLab** (Volume IV) | A beta curve as the prior and the posterior of a proportion, from the calculator's F commands for whole and half shapes | A different question (updating a belief). Its route through the F commands takes whole and half shapes only, and a fit from a mean and an SD gives any shapes. |
| **ErrorRate** (Volume III) | A beta posterior for an error rate, by `FISHER_CDF` with doubled shapes | As BayesLab. |
| **DrugSampLab** (Volume III) | The beta-binomial for the untested units of a seizure (Aitken, 1999), with its own incomplete beta | The same distribution in a forensic sampling plan. It does not compare it with the binomial for test scores. BetaDistLab builds its beta-binomial probabilities from the ratio of each term to the one before, as DrugSampLab's `sz_BBS` does, written new here. |
| **NormExplorer**, **Norm3** (Volume I) | Areas under a normal curve | No bounds, and no second model. |
| **SurvLab** (Volume III), **TestChooser** | Censored survival times | Another meaning of censoring (a time not yet seen), with Kaplan-Meier. |
| **BurrLab** (Volume IV) | A curve fitted to times with a long right tail; it leaves the right-censored cases out and says so | Unbounded on the right. |
| **MeasureLab**, **RTMLab** (Volume II) | Reliability, and regression to the mean | Neither treats a floor or a ceiling. |

**Programs by other authors** (Roger's collection, `D:\HP-Prime\Community_Library`, its `INDEX.md`, its technique catalog and `Routine_Pool_Index_v1.md`, read on Rogers-HP): one library of distribution functions (`statistic.zip`, by Salvo Micciché) has `betad` and `betad_cdf`, a beta density and its CDF from 0 to 1 as functions for Home. No program there fits a beta curve to a bounded scale, sets it beside a normal curve, or treats number-correct scores or a floor and a ceiling. None of their code was read or used.

**So the program is new.** StatDist, in Volume I, shows what a beta curve is; BetaDistLab, for Volume IV, shows why one is needed.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/BetaDistLab_beta_ver01.txt` | the program |
| `source_facts.json` | what was read in the sources, and what was not. The verify script checks the help pages, the header and the presets against it. |
| `screen_wording.md`, `make_wording.py` | every text of the program's screens, routine by routine, for ChatGPT's copyedit, and the script that wrote the list |
| `screens_simulation.png`, `make_screens.py` | nine pages as one picture, painted by `tools/page_render_v1.py` from what the PC harness recorded, and the script that made it. They are not pictures of a calculator: the letters are not the Prime's own. |
| `gate_output.txt` | the gate (PASS), the case scan, and the name check over all programs |
| `../verify_BetaDistLab_beta_ver01.py`, `..._output.txt` | the verify script and its saved output |
| `../standard/tests/test_BetaDistLab.py` | the four-point standard in the second runner. `python3 verify/standard/run_all.py BetaDistLab` runs it. |
| `../monkey_BetaDistLab_beta_ver01_output.txt` | 1,000 runs, 1,000 OK |
| `calculator_check.md`, `vc/` | not yet: see "Still to do" |

The table of the four-point standard (`verify/standard/RESULTS.md`) lists the finished programs. BetaDistLab gets its row there when it goes into `programs/`.

## What the round taught

- **A tail that is not 0 must not print as "0%".** A normal curve's tail 50 SDs out is below the smallest number the calculator holds, and so is the part of a beta curve with shapes of 1,249 near an end; both came out as an exact 0, and the page said "0%" where the rule of the page is that "0%" stands only for an exact 0. Such a part is now held at 1E-300, and the page says "under 0.01%". The second runner found it, because its normal curve does not underflow where SciPy's does.
- **A name that no other program uses, anywhere.** `fleet_names_v2` compares routines with routines. Nine names of the first draft (`bdF`, `bdT`, `bdLo`, `bdHi` and others) were spelled like a local variable of another program, where round 79 had renamed such locals in FinanceLab. The verify script's check S7 reads every word of every other program.
- **The layout check keeps the frames of the page before.** The first page of Help is drawn on the screen itself, over the main page, and `text_overlap_v1` reported one of its lines as lying across the main page's plot frame, which that page's own white rectangle has painted over. The verify script leaves that one finding out and checks that the white rectangle comes first.
- **A form that rounds must not show the rounded numbers back after a refusal.** The form keeps what was typed until it is accepted; only then are the numbers kept to 2 decimals, and the page says so.

## Another candidate of the same morning

While this round was being worked, another Claude session opened draft pull request #150, BloodLab beta ver01, a candidate for Volume III (branch `claude/bloodlab`). Its files are all new, and it left the README lines that list the candidates alone, because this round holds them; they need one line for BloodLab when it is merged. This round changes none of BloodLab's files. The two candidates were held against each other (24 December 2026, with BloodLab's file read from its branch): `fleet_names_v2` over `programs/`, BetaDistLab and BloodLab, 67 files and 5,216 routine names, finds 0 collisions; no name of either program stands anywhere in the other's code; BetaDistLab's names begin with `bd` and BloodLab's with `wb`, and they leave `BD_VALS` and `BL_VALS`.

## Still to do

**The Check and the tour on the Virtual Calculator.** The calculator is set up in the cloud workspace (`tools/vc_cloud_v2/`), and the program's file for it is built. At its first start HP's installer shows its licence dialog, and Claude does not accept a licence without Roger's yes in the chat; he was asked on 24 December 2026, while he was on a plane. Until the Check, the program has no checked file (`BetaDistLab_beta_ver01_checked.zip`), its verify script runs with `--no-zip`, its header and help page 6 say that it has run only in a model on a PC, and no pull request is open. After the tour: the header and help page 6 are set right, the Check is made on that text, and every check here is run again.
