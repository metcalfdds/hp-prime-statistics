# Statisticles Workbook — Chapter 8 companion: Confidence intervals

Draft 1 • 4 December 2026 • Roger D. Metcalf
Editorial prototype; not a replacement for the existing manuscript.

**Calculate. Visualize. Explore. Understand.**

## Learning objectives

After completing this module, students should be able to construct z- and t-intervals for a population mean, explain repeated-sampling coverage, distinguish confidence from precision, and distinguish confidence, prediction and tolerance intervals.

## 1. What are we estimating?

A sample mean is an estimate of a population mean. If we take another random sample, we will usually obtain a different sample mean. A confidence interval is a way to express the sampling uncertainty associated with an estimate under a specified statistical model. It does not account automatically for bias, measurement error, nonrepresentative sampling or incorrect model assumptions.

A 95% confidence procedure produces intervals that contain the fixed population parameter in 95% of repeated samples under the assumptions of an exact procedure. Some approximate procedures achieve only approximately their nominal coverage. Once an interval has been calculated, it either contains the parameter or it does not. We generally do not know which.

## 2. Calculate: two worked examples

For independent observations from a normal population with known population standard deviation σ, a two-sided confidence interval for μ is x̄ ± z* σ/√n. When σ is unknown, use x̄ ± t* s/√n with n−1 degrees of freedom under the normal model. Large-sample approximations require appropriate sampling conditions.

### Example A — known population standard deviation

In a hypothetical laboratory exercise, 25 independent measurements have mean 100 and the population standard deviation is known to be 15. Assume normality.

SE = 15/√25 = 3.
95% margin of error = 1.959964 × 3 = 5.879892.
Interval: (94.12, 105.88).

At 99% confidence, the margin is 2.575829 × 3 = 7.727487, giving (92.27, 107.73). Greater confidence comes at the cost of a wider interval.

### Example B — unknown population standard deviation

A hypothetical independent normal sample of 16 measurements has mean 52 and sample SD 8. SE = 8/√16 = 2. The 95% t critical value with 15 df is 2.13145. The interval is 52 ± 4.26290, or (47.74, 56.26).

Neither interval is a range expected to contain 95% of individual measurements.

## 3. Visualize and explore — Statisticles Lab 8A

**Does 95% really mean 95%?**

Install CICatcher using the [Prime Loader](https://metcalfdds.github.io/hp-prime-statistics/prime-loader/). For a physical calculator, use More choices to select the program individually if desired; read the loader's warnings before sending a chapter group. The Virtual Calculator is an alternative. See the repository's current device-testing notes.

1. Start CICatcher and select Mean, σ known (z) in Which interval?
2. Enter μ = 100, σ = 15, n = 25, Level = 0.95.
3. Use +50 to generate 50 intervals. The green line marks the true mean. Blue intervals contain it; red intervals miss it.
4. Record the displayed count and percentage. Use +50 repeatedly until the cumulative total is 200. Record the cumulative results, not just the most recent 50.
5. Without generating new samples, drag the confidence slider to 90%, then 99% (or use Conf to set the level). Record the cumulative coverage at each level. Observe the same intervals changing width.
6. Return to 95%. Use n to change sample size to 100; start a fresh run of 200 intervals. Compare the widths and coverage. Record the actual total shown.
7. Repeat with Mean, σ unknown (t), n = 25, and the same population parameters. Here σ is used to generate the simulated population; the interval uses each sample's s, not the true σ.

| Run | n | Level | Total | Caught | Observed coverage | Width observations |
|---|---:|---:|---:|---:|---:|---|
| z | 25 | 95% | 50 | | | |
| z | 25 | 95% | 200 | | | |
| Same samples | 25 | 90% | 200 | | | |
| Same samples | 25 | 99% | 200 | | | |
| New z run | 100 | 95% | 200 | | | |
| New t run | 25 | 95% | 200 | | | |

### Investigation questions

A. Must exactly 190 of 200 intervals catch μ? Why?
B. Why is the count nondecreasing as the confidence level rises on the same samples?
C. What happens to z-interval width when n increases from 25 to 100?
D. Why can the t-interval widths differ from one another even when n is fixed?
E. Why can we see the truth in this simulation but not in most real studies?

## 4. Practice — Calculate

1. Known σ = 12, n = 36, x̄ = 80. Find the 95% z-interval.
2. For the same sample, find the 90% interval and compare widths.
3. Unknown σ, n = 9, x̄ = 20, s = 6. Find the 95% t-interval assuming independent normal observations.
4. For a known σ of 10, what minimum integer sample size gives a 95% margin of error no greater than 2?
5. A simulation yields 187 catches in 200 independent 95% intervals. Calculate observed coverage and the theoretical standard deviation of the count under exact coverage.

## 5. Think — interpretation and applications

6. A hypothetical forensic laboratory estimates the mean turnaround time at 21 days, with a 95% confidence interval of 18 to 24 days. Does this mean 95% of individual cases take 18 to 24 days? What would be more useful for predicting one future case?
7. A convenience sample of 1,000 students produces a very narrow interval. Can we conclude that its estimate is representative of all university students?
8. An analyst uses a confidence interval for mean chronological age at a given dental-development stage to classify one individual as an adult. Explain why a confidence interval for a group mean cannot establish an individual's age. What additional evidence and validation would be necessary?
9. A laboratory wants an interval that contains at least 90% of a normally distributed population with 95% confidence. Is this a confidence interval for the mean, a prediction interval, or a tolerance interval?
10. Explain why a statistically precise estimate may still be scientifically misleading.

## 6. Solutions and instructor notes

1. SE = 2; 80 ± 3.91993 = (76.08, 83.92).
2. 80 ± 3.28971 = (76.71, 83.29); narrower.
3. SE = 2; t*(8 df) = 2.30600; (15.39, 24.61).
4. n ≥ (1.959964 × 10 / 2)² = 96.0365; round up to 97.
5. 187/200 = 93.5%; SD = √(200 × .95 × .05) = 3.0822 catches. The observed count is not surprising.
6. No. A prediction interval for an individual future case under an appropriate model addresses that question; skew and dependence may matter.
7. No. Sampling bias is not repaired by a large sample.
8. A mean interval describes uncertainty in a group mean, not individual variability. An independently validated individual-level predictive or classification model, relevant reference populations, calibration, uncertainty and error rates are needed. Even these do not establish legal suitability by themselves.
9. A tolerance interval. Its content and confidence are distinct.
10. Bias, confounding, measurement errors or model misspecification can yield a precise but wrong estimate.

Lab: A. No; the count varies randomly, with expected count 190 and SD about 3.08 for independent exact 95% intervals. B. The intervals are nested as the level increases. C. Width halves. D. Each sample has a different s. E. Simulation specifies the true parameter; in real inference it is generally unknown. The z-interval widths at n=25 and n=100 are approximately 11.76 and 5.88 at 95%. Do not grade students on obtaining an exact coverage percentage.

## 7. Extension — three different intervals

For independent normal observations with unknown μ and σ, a two-sided prediction interval for one new independent observation is x̄ ± t* s√(1+1/n). A normal tolerance interval x̄ ± k s instead targets a specified fraction of the population at a specified confidence level. CICatcher includes a tolerance mode; its documentation describes how to explore it. A prediction interval is not claimed as a CICatcher feature.

## Editorial verification and sources

All example data are hypothetical. Calculator instructions were checked against the [current CICatcher source](https://github.com/metcalfdds/hp-prime-statistics/blob/main/programs/CICatcher_beta_ver01.txt), [change notes](https://github.com/metcalfdds/hp-prime-statistics/blob/main/docs/changes/CICatcher_beta2l_CHANGES.md), [Prime Loader documentation](https://github.com/metcalfdds/hp-prime-statistics/blob/main/prime-loader/README.md), and [chapter mapping](https://github.com/metcalfdds/hp-prime-statistics/blob/main/prime-loader/build_loader_v2z.py). The manuscript itself was not located; reconcile this module with its Chapter 8 before publication. Calculator exercises have not been run on hardware by this editor. Numerical answers use standard normal and Student t quantiles; independent computational verification is pending. Preserve the repository's educational-use disclaimer and existing credits. Not validated for forensic, clinical or legal casework.
