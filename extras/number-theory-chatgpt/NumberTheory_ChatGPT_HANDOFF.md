# Handoff to Claude: Volume IV number theory labs (18 December 2026)

Roger requested an advanced *Statisticles* Volume IV section, **Explorations in Number Theory and the Great Mathematical Conjectures**, and asked that the programs also appear on the Statisticles.org website and GitHub. These are **ChatGPT-authored prototypes**, not release candidates yet. Keep the requested naming convention `<Name>_ChatGPT.txt` and the matching callable entry point `<Name>_ChatGPT()`. If the fleet's versioning requires a further suffix, discuss that with Roger rather than silently changing his convention. Do not add these drafts to the existing verified program count, starter pack or Loader until the necessary checks are complete. This handoff is deliberately an isolated review branch and does not change main.

## Programs ready for firmware review

| Source | Purpose and expected reference checks |
| --- | --- |
| CollatzLab_ChatGPT.txt | Single trajectories, 2–5000 seed batches, summary statistics, histograms, scatterplots, profiled Burr XII fit and log-log survival plot. n=27: 111 steps, peak 9232 at step 77; all seeds 1–5000 reached 1; greatest peak 8153620 (4591); longest 237 (3711). Reference fit of raw peaks: c=1.38999045, k=1.07480255, scale=9380.02761, LL=-53595.90754. Conditional positive excess: n=4462, c=1.74071661, k=0.61377075, scale=2.26735909. No IID inference. |
| RiemannLab_ChatGPT.txt | Evaluate complex zeta by accelerated Dirichlet eta, plot modulus on lines sigma=.3,.5,.7, scan and refine approximate critical-line zeros for 0<=t<=50. First ten t values approximately 14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832. Not a certified root bound, and no claim to prove RH. NIST DLMF 25.2.3 and 25.10. |
| GoldbachLab_ChatGPT.txt | Sieve and enumerate unordered prime pairs for even n; batch count and plot. n=100 has six: 3+97, 11+89, 17+83, 29+71, 41+59, 47+53. n=4 has one. |
| TwinPrimeLab_ChatGPT.txt | Sieve, twin pairs, consecutive prime gaps, cumulative count. For endpoint 10000: 1229 primes, 205 twin pairs (both <=10000), largest gap 36 after 9551. |
| PerfectLab_ChatGPT.txt | Divisor sum via prime factorization, odd perfect-number finite search, Euclid–Euler construction using Mersenne primes through p=19. 6, 28, 496, 8128, 33550336, 8589869056, 137438691328. No odd perfect numbers through 9999. |
| PrimeLab_ChatGPT.txt | Sieve of Eratosthenes; pi(x) and x/ln(x) graph. At 10000, pi(x)=1229, x/ln(x)=1085.7362. |
| EuclidLab_ChatGPT.txt | Extended Euclid, Bezout coefficients, inverse if coprime, square-and-multiply modular power. gcd(240,46)=2, coefficients -9,47; 7^560 mod 561=1 (illustrative Fermat pseudoprime). |
| EllipticLab_ChatGPT.txt | Finite-field nonsingular elliptic curves. Plot affine points and count with the point at infinity; compare Hasse bounds. p=97, a=2, b=3 yields #E=100, 99 affine points. An illustration related to elliptic curves, NOT a Birch–Swinnerton-Dyer solution or a rank/L-function calculator. |

The reference Python script checks the arithmetic independently, not the PPL, and includes the 100-term zeta formula against mpmath and the Burr density against SciPy. The first 1,000 Collatz benchmark rows are supplied as CSV. The Word chapter with three actual reference-computation figures is in Roger's ChatGPT Library; its prose is provided in the private manuscript-repo handoff separately if available. The earlier program versions CollatzLab and CollatzLab2 predate incorporation of the repository's current firmware rules; use this source instead, and do not install the older CollatzLab2 and this version together because their saved data names overlap.

## Claude's requested next steps

1. Read current CLAUDE.md, docs/ppl-rules-for-any-assistant.md and the full Lessons Learned before compiling. These drafts were normalized for the v5 rules (pragma, infix MOD, RGB, numbered numeric-only input fields, prefixed local/helper names, one exported entry, basic key wait, Home settings). The strict case scan and the eight-program fleet name check both passed. The original and revised static-check reports and experiment write-up are included; the older linter dropped from 392 to 20 flags (remaining flags are exported result name conventions), and ppl_check_v5 still reports the three prescribed Home settings per file as undeclared, plus one continuation warning. They have not been run through the complete repository lint gate, harness, screen/monkey checks, firmware Check or real-hardware tests. Do not label them as tested except for independent arithmetic checks.
2. Run the fleet name check including all new prototypes; rename any globals that conflict (update documentation and saved-data labels in lockstep). The previously saved Collatz data names CL2Data/CL2Rows/CL2Trace/CL2Fit intentionally match the chapter.
3. Compile and run every program on the 2026-09-09 Virtual Calculator, then G1 and G2. Check cancel and invalid inputs, list/matrix type, edge cases and every screen. Pay particular attention to Riemann trigonometry and cancellation at zeros in 12 significant digits; check Collatz parity and precision-limit cases; test fit convergence and O(N) memory; verify one-row and small-range cases.
4. Optimize long loops and actual caps on G1/G2. The largest Goldbach batch, 5000-row Burr search, zeta multi-line scan, odd search and 50000-element sieve can be slow in PPL. Add progress, a proper Esc cancellation path, and smaller defaults/caps based on measured timings (or optional MicroPython engine with PPL fallback where appropriate). The revised files compose off-screen in G1 and blit once per screen or progress refresh; verify all labels and complete the fleet's touch/key convention. Check if actual PPL syntax rejects underscored entry names, and discuss with Roger only if unavoidable.
5. Create device checklists, independent numeric verification scripts (extend provided reference script), verification logs and checked binary zips in the repo's usual format. No .hpprgm extension on plain text.
6. After review, integrate into Volume IV as a separate Number Theory group, public program catalog, starter pack and Prime Loader, and update all counts, chapter cross-links and release tests together. The current repository README mentions Statisticles.com; Roger explicitly referred to Statisticles.org. Confirm the live domain and deployment route before changing or publishing either. Do not replace any existing site or release.
7. Keep the mathematical claims carefully scoped. The Clay Mathematics Institute's 4 December 2026 update says a formally verified Riemann proof was announced on 20 November, with evaluation and broad mathematical understanding ongoing; do not call a sampling demonstration a proof or make a claim about an award. Link https://www.claymath.org/news/millennium-prize-problems-update/ and NIST https://dlmf.nist.gov/25.10. Other finite computations illustrate patterns; they do not resolve infinite conjectures.

## Independent implementation trial

Roger will ask Claude to implement comparable programs independently, without reading these ChatGPT sources beforehand. Use the shared specification and test card in Claude_to_ChatGPT_PPL_Handoff_Demo.md, preserve first submissions, and compare after equal review iterations. The historical project guide is the source of shared knowledge, not an implementation to copy.

## Additional Volume IV candidates to design

- **MersenneLab**: Lucas–Lehmer test, relationship between Mersenne primes and even perfect numbers, explicit numeric limits; use CAS or exact modular arithmetic for larger values.
- **UlamSpiral**: draw primes in a square spiral and highlight diagonals, with adjustable size.
- **ContinuedFractionLab**: rational approximations to square roots, convergents, Pell equations.
- **CongruenceLab**: Chinese remainder theorem, modular inverses, Euler's totient function and the Euclidean algorithm.
- **ComplexityLab**: demonstrate verification of a subset-sum witness vs exhaustive search (P vs NP illustration only, no claim to settle the complexity classes).
- **FareyLab**: rational approximations, mediants, and Farey sequences.
- **MobiusLab**: prime factorization, Möbius function, summatory plots, and how cancellations differ from proof of an asymptotic conjecture.

This is a foundation for a modest, separate advanced-programming section, not a replacement for Statistics Volume I. Roger asked to put it in Volume IV and on the website. Credit the initial source and reference calculations to ChatGPT and subsequent review/firmware work to Claude as appropriate.
