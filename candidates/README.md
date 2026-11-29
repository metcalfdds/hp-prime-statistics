# Candidates: programs that are written and checked, and not yet among the *Statisticles*

*Begun 28 November 2026 (round 24). Roger: "yes lets start working on these extra programs for our advanced section".*

A candidate is a whole program with everything a program of the fleet has: the label in its name, the gate, a verify script that drives every Cancel and every refusal, a monkey test of 1,000 runs, a Check and a run on the Virtual Calculator, a change note and a device checklist. What it does not have yet is a place in `programs/`.

**Why they wait here.** Everything in `programs/` goes to students: the starter pack is built from that folder, the Prime Loader page is built from the pack, and the book counts them ("31 *Statisticles*"). `tools/current_check_v1.py` fails when the three disagree. A new program in `programs/` therefore means a new pack, a new Loader with new groups and new counts in its tests, and a new count in the book, on the same day. A candidate has not run on a G1 or a G2, so it should not ride to a student's calculator yet; and five new programs are better taken in by one round than by five.

**How a candidate is taken in.** When the author has run it on a calculator and says so, a round moves its file into `programs/`, rebuilds the starter pack (two passes; the candidate's checked file is kept with its round), rebuilds the Prime Loader with the program in a group, runs `tools/current_check_v1.py`, and changes the count in the front README, in `CLAUDE.md` and in the book.

**To try one now.** Each candidate's checked file is in a zip beside its source here (`OCLab_beta_ver01_checked.zip`, which holds `OCLab_beta_ver01.hpprgm` and a note; the repository keeps calculator files inside zips only): it is the file that the Virtual Calculator wrote back after Check, collected before anything was run, and the candidate's verify script stops if it does not hold the source character for character. Copy the `.hpprgm` into the Virtual Calculator's folder while the calculator is closed (`Documents\HP Prime\Calculators\Prime`), or send it to a calculator with the Connectivity Kit. It runs from the Program Catalog with no Check.

The names of a candidate's routines are in the same pool as everyone else's on a calculator, so the name check takes this folder too: `python3 tools/fleet_names_v2.py programs/*.txt candidates/*.txt`.

| Candidate | What it does | Its notes |
| --- | --- | --- |
| `OCLab_beta_ver01.txt` | Operating characteristic curves and power curves: for a test of a mean (z or t, exact by the noncentral t) and for a sampling plan (one lot or an endless process), one curve for each sample size, a marker to drag, every tail area side by side, the smallest n for a power, and the smallest plan for two risks. Does on the Prime what the HP-65 Stat Pac 2's programs 28 and 29 and the HP-67/97 Stat Pac 1's program 20 did, written new. | [the change note](../docs/changes/OCLab_beta_ver01_CHANGES.md), `verify/verify_OCLab_beta_ver01.py`, `verify/round24/` |
| `BayesLab_beta_ver01.txt` | A prior, the data and the posterior: for a proportion (Beta curves, one case at a time by buttons under the chart), for a mean with σ known (normal curves) and for two proportions; the credible interval beside the confidence interval, the data's weight, both tails at a marker, and the chance that p₁ < p₂ beside the chance that p₁ > p₂. The Beta curve comes from the Prime's own F commands. Written new. | [the change note](../docs/changes/BayesLab_beta_ver01_CHANGES.md), `verify/verify_BayesLab_beta_ver01.py`, `verify/round25/` |

Still to come, in this order: RegressLab, SampleLab, DescribeLab.
