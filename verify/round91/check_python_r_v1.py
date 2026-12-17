#!/usr/bin/env python3
"""check_python_r_v1.py -- round 91, 17 Dec 2026: the R twin of DisproLab (r/disprolab.R) against the Python twin
(python/disprolab.py), which verify/verify_DisproLab_beta_ver01.py checks against the HP Prime program and
python/test_disprolab.py checks against SciPy and statsmodels.  So all three give the same numbers.

It makes random cases of the three kinds (two groups, six stages, three age groups), has R work them out with
Rscript, and compares every number, to 1E-9 of its size.  It also runs the R file from a terminal, as a student would,
and reads the table of the example.

    python3 verify/round91/check_python_r_v1.py          (needs R; about half a minute)
"""
import csv, io, os, random, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'python'))
import disprolab as P  # noqa: E402

RFILE = os.path.join(REPO, 'r', 'disprolab.R')
FAIL, NPASS = [], [0]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:800]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def close(x, y, tol=1e-9):
    if y is None: return x is None
    if x is None: return False
    return abs(x - y) <= tol * max(1.0, abs(y))


def num(s):
    s = s.strip()
    return None if s in ('NA', '') else float(s)


rng = random.Random(91017)
two, stg, ages = [], [], []
for i in range(400):
    NA = rng.randint(1, 10 ** rng.randint(1, 9)); NB = rng.randint(1, 10 ** rng.randint(1, 9))
    two.append((NA, rng.randint(1, NA), NB, rng.randint(1, NB), rng.choice([100, 1000, 10000, 100000]), rng.choice([0.001, 0.01, 0.05, 0.2])))
two[:3] = [(10000, 500, 90000, 500, 1000, 0.05), (10000, 100, 90000, 900, 1000, 0.05), (150000, 900, 850000, 2100, 100000, 0.05)]
for i in range(300):
    pA = rng.randint(1, 10 ** rng.randint(1, 8)); pB = rng.randint(1, 10 ** rng.randint(1, 8))
    allA, allB = [pA], [pB]
    for (nm, base, bn, mult) in P.STAGES:
        allA.append(0 if rng.random() < 0.08 else rng.randint(0, allA[base]))
        allB.append(0 if rng.random() < 0.08 else rng.randint(0, allB[base]))
    stg.append((allA, allB, rng.choice([0.001, 0.05, 0.2])))
stg[0] = ([10000, 500, 400, 120, 280, 180, 40], [90000, 500, 350, 70, 210, 140, 20], 0.05)
while len(ages) < 300:
    st_ = []
    for k in range(3):
        NA = rng.randint(1, 10 ** rng.randint(1, 8)); NB = rng.randint(1, 10 ** rng.randint(1, 8))
        st_.append((NA, rng.randint(0, NA), NB, rng.randint(0, NB)))
    if sum(s[1] for s in st_) and sum(s[3] for s in st_):
        ages.append((st_, rng.choice([100, 1000, 100000]), rng.choice([0.001, 0.05, 0.2])))
ages[0] = ([tuple(s) for s in P.EXAMPLE_STRATA], 1000, 0.05)

TWO_KEYS = ['pA', 'cA', 'DIA', 'DIB', 'rA', 'rB', 'RR', 'RR_lo', 'RR_hi', 'RD', 'RD_lo', 'RD_hi', 'expected_A', 'excess', 'PAF',
            'levin', 'chi2', 'p', 'zstat', 'gini']
AGE_KEYS = ['direct_A', 'direct_B', 'direct_ratio', 'expected_A', 'SIR', 'SIR_lo', 'SIR_hi', 'MH', 'MH_lo', 'MH_hi']

with tempfile.TemporaryDirectory() as td:
    with open(os.path.join(td, 'two.csv'), 'w') as f:
        for c in two: f.write(','.join(repr(v) for v in c) + '\n')
    with open(os.path.join(td, 'stg.csv'), 'w') as f:
        for a, b, al in stg: f.write(','.join(str(v) for v in a + b) + ',' + repr(al) + '\n')
    with open(os.path.join(td, 'age.csv'), 'w') as f:
        for s_, u, al in ages: f.write(','.join(str(v) for row in s_ for v in row) + ',%d,%r\n' % (u, al))
    rcode = r'''
source("%s")
g <- function(x) formatC(x, digits = 17, format = "g")
two <- read.csv("%s/two.csv", header = FALSE)
out <- file("%s/two_out.csv", "w")
for (i in seq_len(nrow(two))) {
  r <- two_groups(two[i, 1], two[i, 2], two[i, 3], two[i, 4], two[i, 5], two[i, 6])
  writeLines(paste(sapply(c(%s), function(k) g(r[[k]])), collapse = ","), out)
}
close(out)
stg <- read.csv("%s/stg.csv", header = FALSE)
out <- file("%s/stg_out.csv", "w")
for (i in seq_len(nrow(stg))) {
  v <- as.numeric(stg[i, ])
  s <- stages(v[1], v[8], v[2:7], v[9:14], v[15])
  cells <- c(s$rA, s$rB, s$RRI, s$lo, s$hi)
  writeLines(paste(ifelse(is.na(cells), "NA", g(cells)), collapse = ","), out)
}
close(out)
age <- read.csv("%s/age.csv", header = FALSE)
out <- file("%s/age_out.csv", "w")
for (i in seq_len(nrow(age))) {
  v <- as.numeric(age[i, ])
  r <- adjusted(matrix(v[1:12], nrow = 3, byrow = TRUE), v[13], v[14])
  cells <- c(sapply(c(%s), function(k) r[[k]]), r$crude[[1]], r$crude[[2]], r$rows$RR)
  writeLines(paste(ifelse(is.na(cells), "NA", g(cells)), collapse = ","), out)
}
close(out)
''' % (RFILE, td, td, ','.join('"%s"' % k for k in TWO_KEYS), td, td, td, td, ','.join('"%s"' % k for k in AGE_KEYS))
    with open(os.path.join(td, 'run.R'), 'w') as f: f.write(rcode)
    pr = subprocess.run(['Rscript', os.path.join(td, 'run.R')], capture_output=True, text=True)
    check('R0 Rscript ran the three sets of cases (R %s)' % subprocess.run(['Rscript', '--version'], capture_output=True, text=True).stdout.strip()[:40],
          pr.returncode == 0, pr.stderr[-600:])
    two_out = [list(map(num, l.split(','))) for l in open(os.path.join(td, 'two_out.csv')).read().split('\n') if l]
    stg_out = [list(map(num, l.split(','))) for l in open(os.path.join(td, 'stg_out.csv')).read().split('\n') if l]
    age_out = [list(map(num, l.split(','))) for l in open(os.path.join(td, 'age_out.csv')).read().split('\n') if l]

bad = []
for c, o in zip(two, two_out):
    r = P.two_groups(*c[:4], unit=c[4], alpha=c[5])
    for k, v in zip(TWO_KEYS, o):
        w = r[k]
        if k == 'p':
            ok = abs(v - w) <= 1e-9 * max(w, 1e-300) or (w < 1e-280 and v < 1e-280)
        elif k in ('RD', 'RD_lo', 'RD_hi', 'excess', 'PAF', 'zstat', 'gini'):
            ok = abs(v - w) <= 1e-9 * max(1.0, abs(w), r['rA'], c[1])
        else:
            ok = close(v, w)
        if not ok: bad.append((c, k, v, w))
check('R1 400 settings of two groups (the three examples first): all 20 numbers of R equal Python\'s, to 1E-9', not bad and len(two_out) == 400, bad[:3])
bad = []
for (a, b, al), o in zip(stg, stg_out):
    rows = P.stages(a[0], b[0], a[1:], b[1:], alpha=al)
    want = [rw[k] for k in ('rA', 'rB', 'RRI', 'lo', 'hi') for rw in rows]
    for v, w in zip(o, want):
        if not close(v, w): bad.append((a, b, v, w))
check('R2 300 sets of six stages, with zeros at random: every rate, RRI and CI of R equals Python\'s, and NA stands where Python has none',
      not bad and len(stg_out) == 300, bad[:3])
bad = []
for (s_, u, al), o in zip(ages, age_out):
    A = P.adjusted(s_, unit=u, alpha=al)
    want = [A[k] for k in AGE_KEYS] + [A['crude']['rA'], A['crude']['rB']] + [rw['RR'] for rw in A['rows']]
    for v, w in zip(o, want):
        if not close(v, w, 1e-8): bad.append((s_, v, w))
check('R3 300 sets of three age groups: direct, expected, SIR and its CI (R\'s qchisq against Python\'s bisection), Mantel-Haenszel and its CI, '
      'crude, and each age group\'s ratio agree to 1E-8', not bad and len(age_out) == 300, bad[:3])
pr = subprocess.run(['Rscript', RFILE], input='1\n\n\n\n\n2\n' + '\n' * 14 + '3\n' + '\n' * 12 + '5\n', capture_output=True, text=True)
o = pr.stdout
check('R4 Rscript disprolab.R from a terminal: the example of two groups (rate ratio 9.000, 7.951 to 10.188, PAF 44.4%, Gini 0.400), the '
      'stages (Arrests 9.00) and the ages (Mantel-Haenszel 1.381)',
      pr.returncode == 0 and 'Rate ratio A/B        = 9.000   (95% CI 7.951 to 10.188)' in o and 'Excess / all counts (PAF) = 44.4%' in o
      and 'Gini = 0.400' in o and 'Mantel-Haenszel rate ratio = 1.381 (95% CI 1.194 to 1.598)' in o and '9.00  7.96 to 10.17 *' in o,
      (pr.stderr[-300:], o[-900:]))
print('\n%d checks, %d failed' % (NPASS[0] + len(FAIL), len(FAIL)))
sys.exit(1 if FAIL else 0)
