#!/usr/bin/env python3
"""
disprolab.py -- DisproLab in Python: disproportionality and rate comparisons
for two groups, the stage-by-stage Relative Rate Index (RRI), and rates
adjusted for age.  The Python twin of the HP Prime program DisproLab
(beta ver01), and the reference that the Prime program is checked against.

Roger D. Metcalf, 2026.  Written with AI assistance: the concept, direction
and decisions are Roger D. Metcalf's; the code, drafting and source-checking
were done with Claude Opus 5.5 (Anthropic), December 2026.

FREE FOR EDUCATIONAL AND PERSONAL USE.  Keep this header with the file and
credit the author if you pass it on.  Not for sale or commercial
redistribution.  Provided as is, with no warranty: check any result you
intend to rely on.
DISCLAIMER: a teaching and demonstration aid.  Not validated for forensic,
clinical or legal use; do not rely on its results for legal purposes.

Run it:      python3 disprolab.py          (menus and prompts; Enter keeps a default)
Use it:      import disprolab; disprolab.two_groups(10000, 500, 90000, 500)
It needs only Python 3.8 or later: no SciPy, no NumPy.

THE METHODS (each is in a function below, and in the Prime program)
  Two groups, A (the group of interest) and B (the comparison group):
    proportion of the population   pA = NA / (NA + NB)
    proportion of the counts       cA = a / (a + b)
    disproportionality index       DI = cA / pA       (1 means in proportion)
    rates                          rA = a / NA x unit, rB = b / NB x unit
    rate ratio                     RR = rA / rB, with a CI on the log scale,
                                   SE(ln RR) = (1/a + 1/b)^0.5  (counts as Poisson)
    rate difference                RD = rA - rB,
                                   SE = (a / NA^2 + b / NB^2)^0.5 x unit
    excess counts and PAF          a - NA x rB / unit, over a + b; the same number
                                   as Levin's (1953) p(RR - 1) / (1 + p(RR - 1))
    test of proportionality        chi-square goodness of fit, 1 df, with the
                                   expected counts (a + b) pA and (a + b) pB
    Lorenz curve and Gini          for two groups the Gini is |cA - pA|
  Stage by stage (OJJDP's Relative Rate Index), each stage over the stage that
  feeds it: arrests per 1,000 people; referrals per 100 arrests; detention and
  petitions per 100 referrals; adjudications per 100 petitions; placements per
  100 adjudications.  RRI = rate of A / rate of B, with a CI from
  SE(ln RRI) = (1/a - 1/nA + 1/b - 1/nB)^0.5  (counts as binomial).
  Adjusted for age (three age groups):
    direct standardization, with both groups together as the standard;
    indirect standardization, SIR = observed / expected with B's rates, its
    CI from exact Poisson limits for 1,000 or fewer counts and from Byar's
    approximation above that (Breslow and Day 1987);
    the Mantel-Haenszel rate ratio with Greenland and Robins's (1985) variance.
"""

import math
from statistics import NormalDist

VERSION = "DisproLab.py 1.0 (17 Dec 2026), the twin of DisproLab beta ver01"

# ----------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------

def z_for(alpha):
    """The z of a two-sided (1 - alpha) interval: 1.959964 for alpha 0.05."""
    return NormalDist().inv_cdf(1 - alpha / 2)


def chi2_1df_upper(x):
    """The upper tail of chi-square with 1 df, as 2 x a lower normal tail
    (erfc keeps its digits where 1 - CDF would be 0)."""
    return math.erfc(math.sqrt(x / 2.0))


def poisson_cdf(k, lam):
    """P(X <= k) for a Poisson count with mean lam: a sum of positive terms,
    added in logarithms so that EXP(-lam) cannot underflow."""
    logs = [-lam + j * math.log(lam) - math.lgamma(j + 1) for j in range(k + 1)] if lam > 0 else [0.0]
    top = max(logs)
    return min(1.0, math.exp(top) * sum(math.exp(v - top) for v in logs))


def poisson_limits(O, alpha):
    """The limits of a two-sided (1 - alpha) interval for the mean of a Poisson
    count O (at least 1): exact for O up to 1,000, found by bisection on the
    Poisson sums (the same numbers as the chi-square quantiles
    chi2(alpha/2, 2 O) / 2 and chi2(1 - alpha/2, 2 O + 2) / 2); above 1,000,
    Byar's approximation (Breslow and Day 1987), whose error is then below
    0.01% for alpha from 0.001 to 0.2."""
    z = z_for(alpha)
    if O > 1000:
        lo = O * (1 - 1 / (9 * O) - z / (3 * math.sqrt(O))) ** 3
        hi = (O + 1) * (1 - 1 / (9 * (O + 1)) + z / (3 * math.sqrt(O + 1))) ** 3
        return lo, hi
    def solve(f, a, b):
        for _ in range(64):
            m = (a + b) / 2
            if f(m) > 0:
                a = m
            else:
                b = m
        return (a + b) / 2
    # lower: P(X >= O) = alpha/2, i.e. 1 - cdf(O - 1) = alpha/2; P(X >= O) rises with lam
    lo = solve(lambda lam: alpha / 2 - (1 - poisson_cdf(O - 1, lam)), 0.0, O + 0.0)
    # upper: P(X <= O) = alpha/2; P(X <= O) falls with lam
    hi = solve(lambda lam: poisson_cdf(O, lam) - alpha / 2, O + 0.0, 10.0 * O + 50)
    return lo, hi


STAGES = [
    # name, index of its base (0 = population), the base's name, multiplier
    ("Arrests", 0, "people", 1000),
    ("Referrals", 1, "arrests", 100),
    ("Detention", 2, "referrals", 100),
    ("Petitions", 2, "referrals", 100),
    ("Adjudications", 4, "petitions", 100),
    ("Placements", 5, "adjudications", 100),
]

# ----------------------------------------------------------------------
# two groups
# ----------------------------------------------------------------------

def two_groups(NA, a, NB, b, unit=1000, alpha=0.05):
    """Every measure of the page 'Two groups' as a dict.
    NA, NB: the populations; a, b: the counts; unit: rates per 'unit' people."""
    if not (NA > 0 and NB > 0 and a > 0 and b > 0):
        raise ValueError("populations and counts must be above 0")
    N, M = NA + NB, a + b
    pA, pB = NA / N, NB / N
    cA, cB = a / M, b / M
    z = z_for(alpha)
    rA, rB = a / NA * unit, b / NB * unit
    RR = rA / rB
    se_ln = math.sqrt(1 / a + 1 / b)
    RD = rA - rB
    se_rd = math.sqrt(a / NA ** 2 + b / NB ** 2) * unit
    expected_A = NA * b / NB          # A's count at B's rate
    excess = a - expected_A
    PAF = excess / M
    levin = pA * (RR - 1) / (1 + pA * (RR - 1))
    EA, EB = M * pA, M * pB
    chi2 = (a - EA) ** 2 / EA + (b - EB) ** 2 / EB
    p = chi2_1df_upper(chi2)
    # Lorenz: the groups in the order of their rates, lowest first
    if rA >= rB:
        lorenz = [(0.0, 0.0), (pB, cB), (1.0, 1.0)]
    else:
        lorenz = [(0.0, 0.0), (pA, cA), (1.0, 1.0)]
    gini = 1 - sum((x1 - x0) * (y1 + y0)
                   for (x0, y0), (x1, y1) in zip(lorenz, lorenz[1:]))
    return dict(
        NA=NA, a=a, NB=NB, b=b, unit=unit, alpha=alpha, z=z,
        pA=pA, pB=pB, cA=cA, cB=cB, DIA=cA / pA, DIB=cB / pB,
        rA=rA, rB=rB, RR=RR, RR_lo=RR * math.exp(-z * se_ln),
        RR_hi=RR * math.exp(z * se_ln), se_lnRR=se_ln,
        RD=RD, RD_lo=RD - z * se_rd, RD_hi=RD + z * se_rd, se_RD=se_rd,
        expected_A=expected_A, excess=excess, PAF=PAF, levin=levin,
        EA=EA, EB=EB, chi2=chi2, p=p, reject=(p < alpha),
        zstat=math.copysign(math.sqrt(chi2), a - EA),
        lorenz=lorenz, gini=gini,
    )

# ----------------------------------------------------------------------
# stage by stage
# ----------------------------------------------------------------------

def stages(popA, popB, countsA, countsB, alpha=0.05):
    """The Relative Rate Index at each stage.  countsA and countsB: the six
    counts of STAGES, in order.  Returns a list of dicts, one a stage; a
    value that cannot be worked out is None."""
    z = z_for(alpha)
    allA = [popA] + list(countsA)
    allB = [popB] + list(countsB)
    rows = []
    for k, (name, base, base_name, mult) in enumerate(STAGES, start=1):
        a, nA = allA[k], allA[base]
        b, nB = allB[k], allB[base]
        row = dict(name=name, base=base_name, mult=mult, a=a, nA=nA, b=b, nB=nB,
                   rA=None, rB=None, RRI=None, lo=None, hi=None, sig=None)
        if nA > 0:
            row["rA"] = a / nA * mult
        if nB > 0:
            row["rB"] = b / nB * mult
        if row["rA"] is not None and row["rB"] is not None and row["rB"] > 0:
            row["RRI"] = row["rA"] / row["rB"]
            if a > 0:
                var = 1 / a - 1 / nA + 1 / b - 1 / nB
                se = math.sqrt(max(0.0, var))
                row["lo"] = row["RRI"] * math.exp(-z * se)
                row["hi"] = row["RRI"] * math.exp(z * se)
                row["sig"] = row["lo"] > 1 or row["hi"] < 1
        rows.append(row)
    return rows

# ----------------------------------------------------------------------
# adjusted for age
# ----------------------------------------------------------------------

def adjusted(strata, unit=1000, alpha=0.05):
    """strata: a list of (NA_i, a_i, NB_i, b_i), one an age group.
    Returns crude, stratum, direct, indirect and Mantel-Haenszel results."""
    z = z_for(alpha)
    NA = sum(s[0] for s in strata); a = sum(s[1] for s in strata)
    NB = sum(s[2] for s in strata); b = sum(s[3] for s in strata)
    if a <= 0 or b <= 0:
        raise ValueError("each group's total count must be above 0")
    rows = []
    for (NAi, ai, NBi, bi) in strata:
        rAi, rBi = ai / NAi * unit, bi / NBi * unit
        rows.append(dict(rA=rAi, rB=rBi, RR=(rAi / rBi if bi > 0 else None)))
    crude = dict(rA=a / NA * unit, rB=b / NB * unit)
    crude["RR"] = crude["rA"] / crude["rB"]
    # direct: the standard is both groups together, age group by age group
    W = [s[0] + s[2] for s in strata]
    dA = sum(w * s[1] / s[0] for w, s in zip(W, strata)) / sum(W) * unit
    dB = sum(w * s[3] / s[2] for w, s in zip(W, strata)) / sum(W) * unit
    # indirect: A's count expected at B's rates
    E = sum(s[0] * s[3] / s[2] for s in strata)
    SIR = a / E
    lo, hi = poisson_limits(a, alpha)
    lo, hi = lo / E, hi / E
    # Mantel-Haenszel rate ratio, Greenland and Robins's variance
    R = sum(s[1] * s[2] / (s[0] + s[2]) for s in strata)
    S = sum(s[3] * s[0] / (s[0] + s[2]) for s in strata)
    V = sum(s[0] * s[2] * (s[1] + s[3]) / (s[0] + s[2]) ** 2 for s in strata)
    MH = R / S
    se = math.sqrt(V / (R * S))
    return dict(
        unit=unit, alpha=alpha, z=z, rows=rows, crude=crude,
        direct_A=dA, direct_B=dB, direct_ratio=dA / dB,
        expected_A=E, SIR=SIR, SIR_lo=lo, SIR_hi=hi,
        MH=MH, MH_lo=MH * math.exp(-z * se), MH_hi=MH * math.exp(z * se),
        se_lnMH=se,
    )

# ----------------------------------------------------------------------
# the examples (all made up), the same as the Prime program's
# ----------------------------------------------------------------------

EXAMPLES_TWO = {
    "10% of people, 50% of counts": (10000, 500, 90000, 500),
    "Counts in proportion": (10000, 100, 90000, 900),
    "A county, per 100,000": (150000, 900, 850000, 2100),
}
EXAMPLE_STAGES = (10000, 90000,
                  [500, 400, 120, 280, 180, 40],
                  [500, 350, 70, 210, 140, 20])
EXAMPLE_STRATA = [(4000, 160, 18000, 540),
                  (4000, 60, 36000, 360),
                  (2000, 6, 36000, 72)]
AGE_NAMES = ["Ages 15-24", "Ages 25-44", "Ages 45+"]

# ----------------------------------------------------------------------
# the interactive program
# ----------------------------------------------------------------------

def _f(x, d=2):
    """A number with d decimals and commas, or '--' for None."""
    if x is None:
        return "--"
    return f"{x:,.{d}f}"


def _ask(prompt, default, lo, hi, whole=True):
    """Ask for a number; Enter keeps the default; a value outside lo..hi is
    refused with a sentence, and asked again."""
    while True:
        s = input(f"  {prompt} [{_f(default, 0 if whole else 3)}]: ").strip().replace(",", "")
        if s == "":
            return default
        try:
            v = float(s)
        except ValueError:
            print("    That is not a number.")
            continue
        if whole and v != int(v):
            print("    It must be a whole number.")
            continue
        if not (lo <= v <= hi):
            print(f"    It must be from {_f(lo, 0 if whole else 3)} to {_f(hi, 0 if whole else 3)}.")
            continue
        return int(v) if whole else v


def show_two(r):
    u = _f(r["unit"], 0)
    lvl = _f(100 * (1 - r["alpha"]), 1).rstrip("0").rstrip(".")
    print()
    print(f"{'':10}{'Population':>14}{'Prop.':>8}{'Count':>10}{'Prop.':>8}{'Rate per ' + u:>18}{'DI':>7}")
    print(f"{'Group A':10}{_f(r['NA'], 0):>14}{_f(r['pA'], 3):>8}{_f(r['a'], 0):>10}{_f(r['cA'], 3):>8}{_f(r['rA'], 2):>18}{_f(r['DIA'], 2):>7}")
    print(f"{'Group B':10}{_f(r['NB'], 0):>14}{_f(r['pB'], 3):>8}{_f(r['b'], 0):>10}{_f(r['cB'], 3):>8}{_f(r['rB'], 2):>18}{_f(r['DIB'], 2):>7}")
    print()
    print(f"Rate ratio A/B        = {_f(r['RR'], 3)}   ({lvl}% CI {_f(r['RR_lo'], 3)} to {_f(r['RR_hi'], 3)})")
    print(f"Rate difference A - B = {_f(r['RD'], 2)} per {u}   ({lvl}% CI {_f(r['RD_lo'], 2)} to {_f(r['RD_hi'], 2)})")
    print(f"A's count at B's rate = {_f(r['expected_A'], 1)}; excess = {_f(r['excess'], 1)}")
    print(f"Excess / all counts (PAF) = {_f(100 * r['PAF'], 1)}%   (Levin's formula: {_f(100 * r['levin'], 1)}%)")
    print(f"Chi-square for proportionality = {_f(r['chi2'], 3)}, 1 df, "
          + ("p < 0.0001" if r["p"] < 0.0001 else f"p = {r['p']:.4f}"))
    print(f"  expected counts if in proportion: A {_f(r['EA'], 1)}, B {_f(r['EB'], 1)}")
    if r["reject"]:
        print("  REJECT H0 because the counts are not in proportion to the populations, and ACCEPT H1.")
    else:
        print("  DO NOT REJECT H0 because there is not enough evidence that the counts are out of")
        print("  proportion to the populations; do not accept H1.")
    pts = ", ".join(f"({x:.3f}, {y:.3f})" for x, y in r["lorenz"])
    print(f"Lorenz curve: {pts};  Gini = {_f(r['gini'], 3)}")


def show_stages(rows, alpha):
    lvl = _f(100 * (1 - alpha), 1).rstrip("0").rstrip(".")
    print()
    print(f"{'Stage':14}{'Rate per':>24}{'Rate A':>9}{'Rate B':>9}{'RRI':>7}  {lvl}% CI")
    for r in rows:
        per = f"{r['mult']:,} {r['base']}"
        ci = "--" if r["lo"] is None else f"{_f(r['lo'], 2)} to {_f(r['hi'], 2)}" + (" *" if r["sig"] else "")
        print(f"{r['name']:14}{per:>24}{_f(r['rA'], 2):>9}{_f(r['rB'], 2):>9}{_f(r['RRI'], 2):>7}  {ci}")
    print("  * the interval does not include 1")


def show_adjusted(r, names):
    u = _f(r["unit"], 0)
    lvl = _f(100 * (1 - r["alpha"]), 1).rstrip("0").rstrip(".")
    print()
    print(f"{'':14}{'Rate A':>12}{'Rate B':>12}{'Ratio':>8}   (per {u})")
    for nm, row in zip(names, r["rows"]):
        print(f"{nm:14}{_f(row['rA']):>12}{_f(row['rB']):>12}{_f(row['RR'], 3):>8}")
    c = r["crude"]
    print(f"{'Crude':14}{_f(c['rA']):>12}{_f(c['rB']):>12}{_f(c['RR'], 3):>8}")
    print(f"{'Direct':14}{_f(r['direct_A']):>12}{_f(r['direct_B']):>12}{_f(r['direct_ratio'], 3):>8}"
          "   (standard: both groups together)")
    print(f"Indirect: A's count expected at B's rates = {_f(r['expected_A'], 1)}; "
          f"SIR = {_f(r['SIR'], 3)} ({lvl}% CI {_f(r['SIR_lo'], 3)} to {_f(r['SIR_hi'], 3)})")
    print(f"Mantel-Haenszel rate ratio = {_f(r['MH'], 3)} ({lvl}% CI {_f(r['MH_lo'], 3)} to {_f(r['MH_hi'], 3)})")


def main():
    print(VERSION)
    print("A teaching aid; not validated for forensic, clinical or legal use.")
    unit, alpha = 1000, 0.05
    two = EXAMPLES_TWO["10% of people, 50% of counts"]
    stg = EXAMPLE_STAGES
    strata = [list(s) for s in EXAMPLE_STRATA]
    menu = ["Two groups: rates and ratios", "Stage by stage (RRI)", "Adjusted for age",
            "Load an example", "Settings", "Quit"]
    while True:
        print()
        for k, m in enumerate(menu, 1):
            print(f"  {k}. {m}")
        pick = _ask("Choose", 6, 1, 6)
        if pick == 1:
            NA = _ask("Population of Group A", two[0], 1, 100_000_000)
            a = _ask("Count of Group A", min(two[1], NA), 1, NA)
            NB = _ask("Population of Group B", two[2], 1, 100_000_000)
            b = _ask("Count of Group B", min(two[3], NB), 1, NB)
            two = (NA, a, NB, b)
            show_two(two_groups(*two, unit=unit, alpha=alpha))
        elif pick == 2:
            pA = _ask("People in Group A", stg[0], 1, 100_000_000)
            pB = _ask("People in Group B", stg[1], 1, 100_000_000)
            cA, cB = list(stg[2]), list(stg[3])
            allA, allB = [pA], [pB]
            for k, (name, base, base_name, mult) in enumerate(STAGES):
                cA[k] = _ask(f"{name} of A (at most {base_name} of A)", min(cA[k], allA[base]), 0, allA[base])
                allA.append(cA[k])
                cB[k] = _ask(f"{name} of B (at most {base_name} of B)", min(cB[k], allB[base]), 0, allB[base])
                allB.append(cB[k])
            stg = (pA, pB, cA, cB)
            show_stages(stages(*stg, alpha=alpha), alpha)
        elif pick == 3:
            for k, nm in enumerate(AGE_NAMES):
                s = strata[k]
                s[0] = _ask(f"{nm}: population of A", s[0], 1, 100_000_000)
                s[1] = _ask(f"{nm}: count of A", min(s[1], s[0]), 0, s[0])
                s[2] = _ask(f"{nm}: population of B", s[2], 1, 100_000_000)
                s[3] = _ask(f"{nm}: count of B", min(s[3], s[2]), 0, s[2])
            if sum(s[1] for s in strata) == 0 or sum(s[3] for s in strata) == 0:
                print("    Each group needs a count above 0 in at least one age group.")
                continue
            show_adjusted(adjusted(strata, unit=unit, alpha=alpha), AGE_NAMES)
        elif pick == 4:
            names = list(EXAMPLES_TWO)
            for k, nm in enumerate(names, 1):
                print(f"  {k}. {nm}")
            e = _ask("Example", 1, 1, len(names))
            two = EXAMPLES_TWO[names[e - 1]]
            if e == 3:
                unit = 100000
            stg = EXAMPLE_STAGES
            strata = [list(s) for s in EXAMPLE_STRATA]
            print(f"  Loaded: {names[e - 1]} (rates per {unit:,})")
        elif pick == 5:
            unit = _ask("Rates per (100, 1000, 10000 or 100000)", unit, 100, 100000)
            while unit not in (100, 1000, 10000, 100000):
                print("    It must be 100, 1,000, 10,000 or 100,000.")
                unit = _ask("Rates per", 1000, 100, 100000)
            alpha = _ask("Alpha (0.001 to 0.2)", alpha, 0.001, 0.2, whole=False)
        else:
            print("Goodbye.")
            return


if __name__ == "__main__":
    main()
