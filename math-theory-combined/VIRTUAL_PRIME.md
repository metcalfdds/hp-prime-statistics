# Virtual Prime review for Claude

Roger would like to use these six examples in Volume IV of *Statisticles*. Please test the **combined** files in the HP Prime Virtual Calculator and report on the draft pull request. The [three-version demonstration](DEMO.md) shows the intended teaching sequence. Its images were drawn by the desktop interpreter. The Virtual Calculator results below are **pending**.

## Set up one clean session

1. Record the Virtual Calculator version, firmware build, platform, and commit. Back up any existing programs or use a fresh calculator profile. Work from the pull request head.
2. In the Program Catalog, create a program whose name exactly matches the filename without `.txt`. Replace the template with the **entire source**, including the first pragma. Use **Check**, then **Run**. Record the first reported line and exact message if Check fails. Check each file independently before trying all six together.
3. Start with the short cases below. Save a screen capture for each **illustration**. Catch text that runs past 320 × 240, missing minus signs, stale labels, clipped menus, hidden dots, and flicker. Note the actual time and any memory errors on the larger cases.
4. For each lab, use both touch and physical keys where offered. Try Esc, Cancel in an input box, a fraction in a whole-number field, and a second run. Check that Cancel leaves the prior data intact and does not dismiss an extra screen. Check Home angle, separator, number format, and entry mode on return. Try degrees and a nondefault display format as well as radians.
5. With all six loaded, run one short example per lab. Recheck earlier results in Home. For the three-version exercise, add the six matched originals from each source listed in [README.md](README.md) to a test profile if memory permits. Record any naming or capacity problem.

Enter whole numbers without grouping commas. Exact counts below should agree. For estimates report the displayed digits and differences. The desktop interpreter works at higher precision than the Prime.

## 1. [CollatzLab_Combined](programs/CollatzLab_Combined.txt)

- In **Guided path and peak**, use 27. Expect 111 steps, 41 odd steps, and a peak of 9,232 at step 77. The marker belongs on the peak in both Linear and Log. Tap **n+1** for 28 and expect 18 steps and peak 52 at step 7. Check **List**.
- In **Step by step**, run 6 to 1 in 8 steps. Try Next, Run, Stop, and Again. Starting at 33,554,431 should stop at the precision guard after 46 steps, with status 3 in `jcl_CL2Result`.
- **Illustration.** Choose **New range** from 1 to 300. Select **Burr XII fit and survival** and **Raw peak value**. Record the fitted values, then advance to the survival graph. Desktop estimates are c ≈ 1.06034, k ≈ 0.57607, and scale ≈ 253.95. The teal observations should be visible on top of the curve. The positive excess option uses 248 observations.
- Check **Analyze saved range**, the histogram, and scatterplot. Inspecting one path should preserve the batch. For 316 through 320 the step counts are 37, 37, 55, 55, and 11. A one-row sample SD should read N/A. If resources allow, try 1 through 5,000 and check for 5,000 rows and seven columns in `jcl_CL2Data`.

## 2. [RiemannLab_Combined](programs/RiemannLab_Combined.txt)

- **Illustration.** In **Evaluate zeta and compare**, enter 0.5 and 14.134725. The two estimated magnitudes are about 1.12 × 10⁻⁷ and 2.60 × 10⁻⁶. The absolute difference is about 2.49 × 10⁻⁶. Repeat in degrees. Enter 2 and 0 to check against π²/6 ≈ 1.644934. The input 1 and 0 should be declined.
- Use **Find zeros and gaps** through 100, then 300. Expect 29 and 138 sign-change candidates, respectively. The second run gives 137 scaled gaps. Try **List**, **Count**, **Gaps**, and **New**. A close count cannot exclude missed crossings.
- Use **Critical line and spiral**. Switch views, then enter 10 and 11. The width-one interval should be accepted with no candidates. The window has its own result in `jrl_RL_Window`. The previous full scan still belongs in `jrl_RL_Zeros` and `jrl_RL_Gaps`.
- Check the single and three-line plots, the 10 eta candidates up to 50 and **Count primes**. Counts at 100 and 1,000 are 25 and 168. Change K and open **Table**. Verify all About pages.

## 3. [EuclidLab_Combined](programs/EuclidLab_Combined.txt)

- **Illustration.** In **Step Through Euclid** enter 89 and 55. Try **Steps**, **Squares**, and **Facts**. Expect nine divisions, gcd 1, coefficients −21 and 34, and inverse 34 modulo 55. Verify `jeu_EL_Bezout` gives {89,55,−21,34,1}.
- Enter 2 and 4. The fraction reduces to 1/2, the gcd is 2, and `jeu_EL_Inverse` is empty. Check that reversing the input preserves the association of each coefficient with its number. Page through **Fibonacci Pairs** to 57 divisions.
- **Every Pair** through 10 gives 63 coprime pairs out of 100. For **Random Pairs**, try 10 draws through 10. The Wilson interval should stay within [0,1]. The small-sample warning should appear on **Test**. Tap **More**. The number of trials increases, while the count of successes depends on the draws.
- After entering 3 and 7 in Step, open **Modular Powers**, accept its first example, tap **Pair**, and set the exponent to 5. Check that 3⁵ leaves remainder 5 on division by 7.

## 4. [PerfectNumberLab_Combined](programs/PerfectNumberLab_Combined.txt)

- **Illustration.** Use **One Number** at 28. The proper sum is 28, the full sum is 56, the ratios are 1 and 2, and the gap is zero. Tap **New** for 2,097,152. The displayed ratios round to the same values, but the exact gap is −1 and the classification must be deficient.
- In **Classify 1 to N**, try 10,000, check **Hist** and **Trend**, then change the bound to 100 in **Amicable Pairs**. Check that `jpn_PN_Counts` changes to {76,2,22}. At 220 the pair 220 and 284 qualifies by its smaller member.
- In **Aliquot Chains**, tap **New** and try 6,678. It reaches 1 at step 80. Compare 138, which is still running at the cutoff. Try the list and the plot.
- **Odd Number Search** from 1 to 999 should select 1 by absolute gap and 315 by relative gap. Tap **Rel gap** to see a signed gap of −6. Check **Euclid and Mersenne** for 2¹¹ − 1 = 23 × 89. Inspect the About pages.

## 5. [GoldbachLab_Combined](programs/GoldbachLab_Combined.txt)

- **One Even Number** at 100 gives six unordered pairs, beginning with 3 + 97 and ending with 47 + 53. Check **Pairs**, then **New** at 20,000. The first pair should remain visible in red. Confirm that 101 is declined.
- In **Try Each Prime** use 10. Check **Next**, **Run**, **Finish**, and **Again**. Count 3 + 7 and 5 + 5 once each. At 50,000, **Finish** should give 450 rows in `jgl_GL_Pairs`.
- **Illustration.** In **The Goldbach Comet** enter 4 and 1,002. Expect 500 rows in `jgl_GL_Data`, with a maximum of 52 at 990. Try **Ratio**, **New**, Cancel, and another **New**. For a larger run, 49,002 through 50,000 fits the 500-even limit. Starting at 49,000 would require 501 and should be declined.

## 6. [TwinPrimeLab_Combined](programs/TwinPrimeLab_Combined.txt)

- In **Twin Primes up to N** use 10,000. Expect 1,229 primes, 205 pairs, and a largest gap of 36 starting at 9,551. Page through the list. Try **Count vs Prediction**, **Log**, and **Ratio**.
- **Illustration.** Open **Gaps Between Odd Primes** at 10,000. Compare 1,228 entries in `jtp_TP_Gaps` with 1,227 gaps in the histogram. The omitted gap is 2 to 3. Check **Table**. Try N = 3, 5, and 13 for no odd gaps, a single odd gap, and three twin pairs.
- In **Number Grid**, set the start to 100. The window must show 100 through 199, 21 primes, and seven complete pairs. The grid should leave the main bound unchanged.
- If resources allow, run 100,000. Expect 9,592 primes, 1,224 pairs, and a largest gap of 72 after 31,397. Record time separately from the smaller example.

## Report back on the pull request

Copy the table into a comment with the tested commit, Virtual Calculator version, and firmware. Replace each dash with a result or **untested**. For a failure, give the shortest input and key sequence that reproduces it, the observed result, the expected result, and a screen capture. Please identify any physical G1 or G2 run separately.

| Lab | Check | Short example | Other pages and Cancel | Settings and exports | Larger case and time | Image or issue |
| --- | --- | --- | --- | --- | --- | --- |
| Collatz | — | — | — | — | — | — |
| Riemann | — | — | — | — | — | — |
| Euclid | — | — | — | — | — | — |
| Perfect numbers | — | — | — | — | — | — |
| Goldbach | — | — | — | — | — | — |
| Twin primes | — | — | — | — | — | — |
