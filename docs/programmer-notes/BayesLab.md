# BayesLab: notes for programmers

`programs/BayesLab_beta_ver06.txt`. PPL only. One exported routine, `BayesLab()`, and 69 private ones, all named `by...`.

## What it does

BayesLab shows Bayes' rule as a picture: a prior curve, the data's own curve, and the posterior curve, with a marker to drag and both tails at the marker.

- **A proportion:** a Beta prior, then one case at a time (+ Success, + Failure). The posterior moves and grows narrower. The credible interval stands beside Wilson's confidence interval.
- **A mean with sigma known:** a normal prior and normal data; the posterior is normal.
- **Two proportions:** each group's posterior, with P(p1 > p2) beside P(p1 < p2).
- It leaves the list `BY_POST` in Home with the posterior's numbers.

## How it is built

- **The Beta curve comes from the F commands.** The Prime has no Beta command outside the CAS, and this collection keeps its numbers out of the CAS. If F has (2a, 2b) degrees of freedom, then aF/(b + aF) follows Beta(a, b). So:
  - the lower tail at p is `FISHER_CDF(2a, 2b, bp/(a(1 - p)))`;
  - the upper tail is the lower tail of the mirror image, `FISHER_CDF(2b, 2a, a(1 - p)/(bp))`, never 1 minus the other tail;
  - a limit comes from `FISHER_ICDF`.
- **One F call draws a whole curve** (`byBetaCv`). The height at the curve's mean comes from `FISHER`; the Beta formula in logarithms carries it to 65 points across the chart.
- **The posterior of a proportion needs no integral:** Beta(a + k, b + n - k).
- **P(p1 > p2) is an integral** (`byPgt`). With p = sin(t)^2 a Beta curve is close to a normal curve in t, so 32 Gauss-Legendre nodes cover it. The nodes are OCLab's routine (`byGLInit`), worked out by the program. Both probabilities are summed as positive terms, so neither is 1 minus the other.
- **The program measures the angle unit** before it uses a sine, so an app set to Degrees changes nothing.
- **The chart and the touch code share one geometry:** `byXP`, `byYP`, `byXV` turn values into pixels and back, and both the drawing and the drag use them.

## Decisions, and why

- **a and b are whole numbers or end in .5.** The F commands refuse degrees of freedom that are not whole. The form says so when it refuses a value. StatDist's own Beta routine could lift this; it was left out to keep BayesLab's arithmetic on the Prime's commands.
- **"Report both."** Every screen that prints a tail area prints the other tail beside it. For two proportions a bar under the chart is cut in the same proportion.
- **A probe before the program.** Before any of this was written, a small diagnostic (`diagnostics/FProbe_beta1b.txt`) ran the three F lines on the Virtual Calculator at 15 pairs of a and b up to 10,500, beside SciPy's values. The tails agreed to 6 digits or better, even on a tail of 1E-93.
- **It repeats no page of BayesTree.** BayesTree shows Bayes' rule for a diagnostic test as a tree of 1,000 people. BayesLab is about estimating a proportion or a mean.
- **HP's published examples are in the menu, with credit.** No HP program is in the file.

## What we learned

- **16 digits hid a fault that 12 digits showed.** The PC runner works in 16 digits and the Prime in 12. Wilson's interval for 1 success in 1 trial has an upper end of exactly 1 by the algebra. On the calculator it came out a hair below 1 and printed as "1.000000" with six decimals. All 84 checks on the PC had passed. The ends are now set exactly when k = n or k = 0.
- **The PC runner's F commands are SciPy's own.** So a check against SciPy on the PC proves the formulas, not the Prime's commands. Only the probe on the calculator proves those.
- **A curve of 65 points can miss its own top.** With a narrow posterior the top fell between two points, and the curve was drawn at a fourteenth of its height. The numbers beside the chart were right.
- **A name in another case is a built-in.** The first draft had a parameter `caS` and a local `caT`: the Prime reads them as CAS and cat. They became `cvS` and `cvT`.
- **"Each case makes the curve narrower" is false.** It is true over many cases, but one surprising case makes it wider. Help said it; it no longer does.
- **Two lines written apart can contradict each other.** P(Z < z) stood under P(p1 < p2), which means the opposite. They now stand in the same order, with a line that says what a small value means.
- **A curve that lies under another needs a word.** With a flat prior the data's curve is exactly under the posterior. The legend now says that the two are one.

## Limits, and what is not done

- Not run on a G1 or a G2. Times in the notes are worked out from the number of statements, not measured.
- A prior with a or b that is not a whole number or a half is refused.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 28 November 2026, 23:14 (commit `3bce897`, "Round 25: the second candidate, BayesLab beta ver01, and Lessons Learned v7zzd").
- **The commit before it** (merges not counted) was 1 h 14 min earlier ("Round 24: OCLab beta ver01, the first candidate (OC curves and power curves)"). If work on this program began after that commit, its first version and its tests took at most that long. The repository cannot say more.
- **Now:** beta ver06, 2,170 lines, 92,503 characters, 70 PPL routines.
- **Changed on 6 days** (28 November, 29 November, 7 December, 13 December, 22 December, 23 December), in 13 commits that touch a file of its name.
- **6 notes of changes**, one for each version: `docs/changes/BayesLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_BayesLab.py`** (137 lines): 124 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_BayesLab_beta_ver01.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver06: Check, the first page, and the page after it, 23 Dec 2026 (beta ver05: Check, and all 4 of HP's published examples as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
