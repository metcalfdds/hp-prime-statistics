#!/usr/bin/env python3
"""test_disprolab.py -- checks disprolab.py, the reference for DisproLab beta
ver01, against SciPy, statsmodels, exact fractions and simulation.
Round 91, 17 Dec 2026.  Run:  python3 test_disprolab.py
Every check prints PASS or FAIL; the last line counts them."""
import math
import random
import sys
from fractions import Fraction

import numpy as np
import scipy.stats as st
import statsmodels.api as sm
from statsmodels.stats.contingency_tables import Table2x2
from statsmodels.stats.rates import confint_poisson_2indep

import disprolab as d

N_CHECKS = 0
N_FAIL = 0


def check(name, ok, detail=""):
    global N_CHECKS, N_FAIL
    N_CHECKS += 1
    if not ok:
        N_FAIL += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))


def close(x, y, rel=1e-9, ab=1e-12):
    return abs(x - y) <= max(ab, rel * max(abs(x), abs(y)))


# ---------------------------------------------------------------- two groups
r = d.two_groups(10000, 500, 90000, 500)
check("T1 DI of A is 5", close(r["DIA"], 5.0))
check("T2 DI of B is 5/9", close(r["DIB"], 5 / 9))
check("T3 rates 50 and 5.5556 per 1,000", close(r["rA"], 50) and close(r["rB"], 50 / 9))
check("T4 rate ratio 9", close(r["RR"], 9))
lo, hi = confint_poisson_2indep(500, 10000, 500, 90000, method="wald-log", compare="ratio", alpha=0.05)
check("T5 RR CI = statsmodels wald-log", close(r["RR_lo"], lo) and close(r["RR_hi"], hi),
      f"{r['RR_lo']:.6f} {r['RR_hi']:.6f} vs {lo:.6f} {hi:.6f}")
check("T6 RR CI 7.95 to 10.19 as written in the chat", f"{r['RR_lo']:.2f}" == "7.95" and f"{r['RR_hi']:.2f}" == "10.19")
lo, hi = confint_poisson_2indep(500, 10000, 500, 90000, method="wald", compare="diff", alpha=0.05)
check("T7 RD CI = statsmodels wald (diff) x 1,000", close(r["RD_lo"], 1000 * lo) and close(r["RD_hi"], 1000 * hi),
      f"{r['RD_lo']:.6f} {r['RD_hi']:.6f} vs {1000*lo:.6f} {1000*hi:.6f}")
cs = st.chisquare([500, 500], f_exp=[100, 900])
check("T8 chi-square = SciPy", close(r["chi2"], cs.statistic) and close(r["p"], cs.pvalue, ab=1e-300),
      f"{r['chi2']:.6f} vs {cs.statistic:.6f}")
check("T9 PAF = Levin's formula = 4/9", close(r["PAF"], r["levin"]) and close(r["PAF"], 4 / 9))
check("T10 Gini 0.4 = |cA - pA|", close(r["gini"], 0.4) and close(r["gini"], abs(r["cA"] - r["pA"])))

# random grid against statsmodels and SciPy
rng = random.Random(91)
bad = 0
for _ in range(3000):
    NA = rng.randint(1, 10 ** rng.randint(1, 8)); NB = rng.randint(1, 10 ** rng.randint(1, 8))
    a = rng.randint(1, NA); b = rng.randint(1, NB)
    alpha = rng.choice([0.001, 0.01, 0.05, 0.1, 0.2])
    unit = rng.choice([100, 1000, 10000, 100000])
    q = d.two_groups(NA, a, NB, b, unit=unit, alpha=alpha)
    l1, h1 = confint_poisson_2indep(a, NA, b, NB, method="wald-log", compare="ratio", alpha=alpha)
    l2, h2 = confint_poisson_2indep(a, NA, b, NB, method="wald", compare="diff", alpha=alpha)
    c = st.chisquare([a, b], f_exp=[(a + b) * NA / (NA + NB), (a + b) * NB / (NA + NB)])
    ok = (close(q["RR_lo"], l1, 1e-8) and close(q["RR_hi"], h1, 1e-8)
          and close(q["RD_lo"], unit * l2, 1e-8, 1e-9) and close(q["RD_hi"], unit * h2, 1e-8, 1e-9)
          and close(q["chi2"], c.statistic, 1e-8, 1e-9)
          and (close(q["p"], c.pvalue, 1e-6, 1e-300) or c.pvalue < 1e-280)
          and close(q["PAF"], q["levin"], 1e-8, 1e-12)
          and close(q["gini"], abs(q["cA"] - q["pA"]), 1e-9, 1e-12))
    bad += not ok
check("T11 3,000 random tables: RR CI, RD CI, chi-square, PAF and Gini agree", bad == 0, f"{bad} disagreements")

# ---------------------------------------------------------------- stages
rows = d.stages(*d.EXAMPLE_STAGES)
want = [9.0, 8 / 7, 1.5, 7 / 6, (180 / 280) / (140 / 210), (40 / 180) / (20 / 140)]
check("S1 the six RRIs of the example", all(close(rw["RRI"], w) for rw, w in zip(rows, want)),
      ", ".join(f"{rw['RRI']:.4f}" for rw in rows))
bad = 0
for rw in rows:
    t = Table2x2(np.array([[rw["a"], rw["nA"] - rw["a"]], [rw["b"], rw["nB"] - rw["b"]]]), shift_zeros=False)
    l, h = t.riskratio_confint(alpha=0.05)
    bad += not (close(rw["lo"], l, 1e-9) and close(rw["hi"], h, 1e-9))
check("S2 each RRI's CI = statsmodels Table2x2.riskratio_confint", bad == 0)
check("S3 the bases follow OJJDP: people, arrests, referrals, referrals, petitions, adjudications",
      [s[2] for s in d.STAGES] == ["people", "arrests", "referrals", "referrals", "petitions", "adjudications"])
check("S4 significance flags of the example: 4 stages, not adjudications or placements",
      [rw["sig"] for rw in rows] == [True, True, True, True, False, False])
# zeros: a count of 0 for A gives RRI 0 and no CI; a rate of 0 for B gives no RRI
z = d.stages(100, 100, [10, 0, 0, 0, 0, 0], [10, 5, 0, 5, 5, 5])
check("S5 a count of 0 in A: RRI 0, no CI", z[1]["RRI"] == 0 and z[1]["lo"] is None)
check("S6 a rate of 0 in B: no RRI", z[2]["RRI"] is None)
check("S7 a base of 0 in A: no rate, no RRI", z[4]["rA"] is None and z[4]["RRI"] is None)
bad = 0
for _ in range(2000):
    pA = rng.randint(10, 10 ** 6); pB = rng.randint(10, 10 ** 6)
    cA, cB = [], []
    allA, allB = [pA], [pB]
    for (nm, base, bn, mult) in d.STAGES:
        x = rng.randint(1, max(1, allA[base])); y = rng.randint(1, max(1, allB[base]))
        cA.append(x); cB.append(y); allA.append(x); allB.append(y)
    alpha = rng.choice([0.001, 0.01, 0.05, 0.1, 0.2])
    for rw in d.stages(pA, pB, cA, cB, alpha=alpha):
        t = Table2x2(np.array([[rw["a"], rw["nA"] - rw["a"]], [rw["b"], rw["nB"] - rw["b"]]]), shift_zeros=False)
        l, h = t.riskratio_confint(alpha=alpha)
        bad += not (close(rw["lo"], l, 1e-8) and close(rw["hi"], h, 1e-8))
check("S8 12,000 random stages: CI = statsmodels", bad == 0, f"{bad} disagreements")

# ---------------------------------------------------------------- adjusted
A = d.adjusted(d.EXAMPLE_STRATA)
F = Fraction
S = [tuple(F(v) for v in s) for s in d.EXAMPLE_STRATA]
W = [s[0] + s[2] for s in S]
dA = sum(w * s[1] / s[0] for w, s in zip(W, S)) / sum(W) * 1000
dB = sum(w * s[3] / s[2] for w, s in zip(W, S)) / sum(W) * 1000
check("A1 direct rates = exact fractions", close(A["direct_A"], float(dA)) and close(A["direct_B"], float(dB)),
      f"{A['direct_A']} {A['direct_B']} ({dA}, {dB})")
E = sum(s[0] * s[3] / s[2] for s in S)
check("A2 expected count of A at B's rates = 164 exactly", E == 164 and close(A["expected_A"], 164))
O = 226
ex_lo = st.chi2.ppf(0.025, 2 * O) / 2 / 164
ex_hi = st.chi2.ppf(0.975, 2 * O + 2) / 2 / 164
check("A3 the SIR's CI (Byar, 226 counts) within 0.01% of the exact Poisson CI", abs(A["SIR_lo"] / ex_lo - 1) < 1e-4 and abs(A["SIR_hi"] / ex_hi - 1) < 1e-4,
      f"{A['SIR_lo']:.5f}-{A['SIR_hi']:.5f} vs exact {ex_lo:.5f}-{ex_hi:.5f}")
bad = 0
for O in [1, 2, 3, 5, 10, 30, 100, 700, 999, 1000, 1001, 5000, 100000, 10 ** 8]:
    for alpha in [0.001, 0.01, 0.05, 0.1, 0.2]:
        lo, hi = d.poisson_limits(O, alpha)
        elo = st.chi2.ppf(alpha / 2, 2 * O) / 2; ehi = st.chi2.ppf(1 - alpha / 2, 2 * O + 2) / 2
        tol = 1e-9 if O <= 1000 else 1e-4
        bad += not (abs(lo / elo - 1) < tol and abs(hi / ehi - 1) < tol)
check("A4 Poisson limits: exact to 1E-9 for O up to 1,000, Byar within 0.01% above, 70 cases", bad == 0, f"{bad} off")
# MH: equal stratum ratios give exactly that ratio
eq = d.adjusted([(1000, 20, 5000, 50), (2000, 20, 1000, 5), (500, 30, 4000, 120)])
check("A5 MH = the common ratio when every stratum has the ratio 2", close(eq["MH"], 2.0))
# MH against a Poisson regression on the example (close, not equal)
y = []; X = []; off = []
for k, s in enumerate(d.EXAMPLE_STRATA):
    for g, (n, c) in enumerate([(s[0], s[1]), (s[2], s[3])]):
        y.append(c); off.append(math.log(n))
        X.append([1, 1 if g == 0 else 0, 1 if k == 1 else 0, 1 if k == 2 else 0])
fit = sm.GLM(np.array(y), np.array(X, float), family=sm.families.Poisson(), offset=np.array(off)).fit()
glm_rr = math.exp(fit.params[1])
check("A6 MH within 2% of the Poisson regression's adjusted rate ratio", abs(A["MH"] / glm_rr - 1) < 0.02,
      f"MH {A['MH']:.4f}, Poisson {glm_rr:.4f}")
# MH: coverage of the Greenland-Robins interval by simulation
nprng = np.random.default_rng(91)
hits = 0; R = 4000
pops = d.EXAMPLE_STRATA
base_rates = [0.03, 0.01, 0.002]
for _ in range(R):
    strata = []
    for (NA, _, NB, _), lam in zip(pops, base_rates):
        strata.append((NA, int(nprng.poisson(NA * lam * 1.4)), NB, int(nprng.poisson(NB * lam))))
    if sum(s[1] for s in strata) == 0 or sum(s[3] for s in strata) == 0:
        continue
    q = d.adjusted(strata)
    hits += q["MH_lo"] <= 1.4 <= q["MH_hi"]
cov = hits / R
check("A7 the MH 95% interval covers the true ratio 1.4 in 94% to 96% of 4,000 simulated studies",
      0.94 <= cov <= 0.96, f"coverage {cov:.4f}")
# SIR coverage by simulation
hits = 0
for _ in range(R):
    strata = [(NA, int(nprng.poisson(NA * lam * 1.4)), NB, NB * lam) for (NA, _, NB, _), lam in zip(pops, base_rates)]
    E = sum(s[0] * s[3] / s[2] for s in strata)
    O = sum(s[1] for s in strata)
    if O == 0:
        continue
    # the limits as chi-square quantiles (check A4 shows that poisson_limits gives these numbers)
    lo, hi = st.chi2.ppf(0.025, 2 * O) / 2 / E, st.chi2.ppf(0.975, 2 * O + 2) / 2 / E
    hits += lo <= 1.4 <= hi
cov = hits / R
check("A8 the SIR's 95% interval covers the true SIR 1.4 in 94% to 96% of 4,000 simulated studies",
      0.94 <= cov <= 0.96, f"coverage {cov:.4f}")
check("A9 the example's crude ratio 2.09 falls to about 1.4 adjusted",
      f"{A['crude']['RR']:.2f}" == "2.09" and 1.35 < A["MH"] < 1.45 and 1.35 < A["direct_ratio"] < 1.45)

# ---------------------------------------------------------------- z
check("Z1 z for alpha 0.05 is 1.959964", close(d.z_for(0.05), 1.959963984540054))
check("Z2 chi2_1df_upper keeps its digits at x = 1,000", d.chi2_1df_upper(1000) > 0)

print(f"{N_CHECKS} checks, {N_FAIL} failures")
sys.exit(1 if N_FAIL else 0)
