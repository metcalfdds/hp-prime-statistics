# Can One AI Teach Another to Program the HP Prime?
### A practical experiment in transferring lessons learned between AI assistants
*Statisticles*, Volume IV — Advanced Statisticles & Programming in PPL for the HP Prime  
Roger Metcalf (project design and direction); ChatGPT (draft and implementation); Claude (earlier lessons learned and forthcoming independent implementation). | 18 December 2026

## Why bother?
The HP Prime's programming language, PPL, looks straightforward. But a program that looks plausible can fail the calculator's Check command, silently give incorrect results, or put important numbers off the edge of its little 320 × 240 screen. A talented assistant with general programming knowledge is not necessarily a good HP Prime programmer. An assistant with access to a set of observations from actual calculator experiments might do much better.

Over the course of the *Statisticles* project, Roger and Claude accumulated a substantial body of practical evidence about PPL. The project's **Lessons Learned**, distilled into the fifth edition of *The Rules, Condensed for Any AI Assistant* (16 December 2026), records observations on the G1, G2 and Virtual Calculator. The next question is whether the investment in those lessons can be used by another assistant, rather than having to rediscover the same mistakes each time.

## The experiment as it happened
Roger asked ChatGPT to develop calculator-based explorations of number theory, including the Collatz conjecture and the Riemann zeta function. ChatGPT began with a general programming approach, drafted eight programs, and independently computed reference results on a desktop. Roger then directed attention to the existing project materials and requested a handoff to Claude. ChatGPT read the condensed guide and used the project's available static-checking tools to revise the prototypes. Roger subsequently proposed asking Claude to write comparable programs independently.

This is a practical transfer trial, not a randomized experiment. The initial source had already been drafted when ChatGPT found the guide; the static-check totals below compare two stages *after access to the guide*, not a controlled no-guide versus guide experiment. Claude's independent implementations are not yet available. No claims about one model's superiority or HP firmware compatibility follow from these preliminary results.

## What the guide changed

| Lesson from Roger and Claude | Earlier ChatGPT pattern | Revised ChatGPT pattern |
|---|---|---|
| The firmware's remainder operator is infix | `MOD(n,2)` | `(n MOD 2)` |
| Program settings matter | Rely on Home defaults | Required pragma and four explicit Home settings |
| Names must not collide across programs or with built-ins | General-purpose helper names | Unique program and routine prefixes; case-insensitive check |
| Input fields must be numeric | Plain variable names in forms | Typed fields `{name,[0]}`; range checks; cancel guards |
| A menu's selected index is state | Test the return of `CHOOSE` | Reset index to 0; call `CHOOSE`; test selected index |
| Compose graphics offscreen | Implicit graphics target | Explicit G1 buffer and final blit to G0 |
| Formatting requires deliberate precision | One-argument `STRING` | Three arguments; integer, decimal or scientific format |
| A stale key may skip the next screen | Basic wait | Drain, wait, drain; touch behavior still to be tested |
| The Prime uses 12 significant digits | Desktop double assumptions | Bound integer operations; compare approximate zeta results, not “exact roots” |

These are examples of lessons that are useful far beyond the eight programs. The first item is especially instructive: the project's actual firmware tests report that the plausible-looking function call fails Check, whereas the infix operator is accepted.

## The resulting program collection

| Program | Independent reference example |
|---|---|
| CollatzLab_ChatGPT | Start 27: 111 steps; peak 9232 at step 77. All seeds 1–5000 reach 1. |
| RiemannLab_ChatGPT | On the critical line, the first two near-zero ordinates are about 14.134725 and 21.022040. |
| GoldbachLab_ChatGPT | 100 has six unordered prime pairs. |
| TwinPrimeLab_ChatGPT | 205 twin-prime pairs with both members at most 10000. |
| PerfectLab_ChatGPT | 6, 28, 496, 8128 are the first four even perfect numbers. |
| PrimeLab_ChatGPT | pi(10000) = 1229, compared to 10000/ln(10000) ≈ 1085.7362. |
| EuclidLab_ChatGPT | gcd(240,46) = 2; Bézout coefficients (-9,47). |
| EllipticLab_ChatGPT | Curve y² = x³ + 2x + 3 over F_97 has 100 points, counting infinity. |

The ambition is to make mathematical ideas visible: graph a Collatz trajectory, explore how primes are distributed, count Goldbach representations, and approximate the zeta function. Finite experiments illustrate mathematical patterns; they do not settle conjectures about infinitely many objects. The separate Collatz chapter also uses the first 5,000 starting integers to illustrate exploratory Burr XII fitting, without treating these dependent, discrete data as an independent random sample.

## Initial static-check results

Eight programs were run through unmodified copies of three project checkers and the older linter. The same eight files were checked again after targeted revisions.

| Check | First measured pass | Revised pass |
|---|---:|---:|
| Strict case scan | 8 files, pass | 8 files, pass |
| Fleet names (eight prototypes only) | 73 routines; 0 collisions | 73 routines; 0 collisions |
| Older lint_ppl.py | 392 flagged issues | 20 flagged issues |
| ppl_check_v5.py | 24 E7 diagnostics; 24 warnings | 24 E7 diagnostics; 1 warning |

The remaining older-linter findings are exported result variables that do not use its historical EP_* naming convention. The condensed guide explicitly permits student-facing results to be exported; we preserved distinctive names such as CL2Data so the draft chapter and saved-data instructions agree. These are known exceptions, not a clean pass. The other checker reports Entry, HFormat and HSeparator as undeclared in each program, although the guide explicitly prescribes those settings. This points to a built-in-name-list discrepancy to verify with Claude, not a reason to delete required settings. Its remaining warning is a continued IF line. No checkers were modified to make a pass look better.

The reduction in old-linter flags, from 392 to 20, is useful process evidence: it shows that the guide and its checks gave concrete corrective feedback. It does not measure functional defects, programming skill as a whole, or actual calculator performance. These prototypes have **not** undergone the complete project gate or HP firmware Check and execution. All numerical reference results were independently computed in Python; they are not outputs captured from the HP Prime.

## The next round: compare Claude and ChatGPT independently

Give each assistant the same versioned guide, functional specification, initial test oracle, target firmware and time/revision budget. Have Claude write matching programs from scratch without reading ChatGPT's implementation; do not give Claude the ChatGPT errors as hints before its first submission. Preserve each first submission, then supply the exact same compiler and runtime feedback process to both. Suggested names: Name_ChatGPT.txt and Name_Claude.txt; keep both on separate review branches. Begin with CollatzLab, RiemannLab and PrimeLab, extending to the other five when the procedure works.

### Shared test card

| Dimension | Record for both assistants |
|---|---|
| Specification coverage | Required features completed / requested |
| First-pass static checks | Errors and warnings by checker and category; deviations from rules |
| Firmware Check | Pass or fail, exact firmware and diagnostic |
| Numerical accuracy | Results versus independent reference; error and tolerance where appropriate |
| Input and cancellation | Valid, invalid, boundary, list/text attempts, Cancel and Esc |
| Readability and presentation | Screenshots; clipped labels; accessible numeric formatting |
| Runtime | Virtual Calculator plus G1 and G2 elapsed time at same inputs |
| Iteration cost | Number of revisions to pass, elapsed human review time |
| Integration | Names, documented outputs, collisions with the existing entire fleet |

**Proposed matched specifications:** CollatzLab: single trajectory and inclusive batch, steps, peak and status, plot, range 1–5000, and descriptive summary; optional Burr fit separately scored. RiemannLab: evaluate zeta using its accelerated eta representation for Re(s) = 0.3, 0.5, 0.7 and 0 ≤ t ≤ 50; compare the three moduli and search the critical line, clearly marking approximation and numerical limitations. PrimeLab: sieve through 10,000, count primes, plot pi(x) versus x/ln(x). For subsequent programs use the source-independent expected results in the handoff and agree identical caps/UI requirements before submission.

At the first-zero ordinate, compare the actual displayed t and modulus against a high-precision reference. Specify an agreed numerical tolerance before testing, based on the Prime's arithmetic limits; do not change it after seeing who performed better. For exact integer tests require exact agreement wherever the program promises exact output.

If time permits, add a paired control: repeat small, equivalent tasks in fresh contexts with the guide withheld, then with the guide supplied, rotating order and holding model/settings constant. That is a stronger way to estimate transfer benefit than treating this evolving trial as a controlled experiment.

## Provisional conclusion

The valuable product of our earlier work was not simply the programs. It was the portable, versioned record of what actually worked and what did not. ChatGPT was able to turn that record into specific source corrections and a measurable reduction in static-check diagnostics. Whether the corrected programs compile, run correctly, and serve students on real HP Primes is the next question. The forthcoming independent Claude implementation and shared test procedure will help answer it. It is precisely this distinction between a convincing draft and a verified program that makes the experiment worth documenting.

**Project records:** Roger Metcalf, with Claude's assistance, *HP Prime PPL: the rules, condensed for any AI assistant*, v5, 16 Dec 2026; repository `docs/ppl-rules-for-any-assistant.md` and `docs/lessons-learned_v7zzzw.md`. ChatGPT prototype branch and draft PR #102, 18 Dec 2026: https://github.com/metcalfdds/hp-prime-statistics/pull/102. Reference calculations and static-check logs accompany the draft. Student-facing publication is contingent on firmware verification and review.
