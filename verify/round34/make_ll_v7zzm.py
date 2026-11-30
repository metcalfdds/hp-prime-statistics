#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzm.py -- round 34 (30 Nov 2026): Lessons Learned v7zzm from v7zzl, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzm" block at the top; in section
11, a z worked out to about 24 digits (Dekker's product in decimal), a number known through its logarithm written with
fewer digits as the logarithm grows, ln(a / b) for two numbers that differ only in their last digits, and a near tie;
in section 14, rules 60 to 63; in section 15, the candidate LRLab beta ver02; in section 16, LRLab beta ver02's tour.  The
numbers are read from the round's records (the model's output, the verify script's, the monkey test's, the tour's
captures and vc_numbers.py's output).  Then it removes v7zzl (git keeps it).

Run from the repository's root, after the checks and the tour:   python3 verify/round34/make_ll_v7zzm.py
"""
import io, os, re, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzl.md', 'docs/lessons-learned_v7zzm.md'
s = io.open(os.path.join(ROOT, OLD), encoding='utf-8', newline='').read()
R34 = os.path.join(ROOT, 'verify', 'round34')


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


def n(x):
    return '{:,}'.format(x)


def rd(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()


# ---- the numbers, from the round's records
M = rd('verify/round34/digits12_lrlab_limits_output.txt')
def grab(pat, text=M):
    m = re.search(pat, text)
    assert m, pat
    return m.groups()
D0 = grab(r"Dekker's product, q SD = p \+ e, in 12 digits: (\d+) of (\d+) not exact")
assert D0[0] == '0'
NDEK = int(D0[1])
v1far = grab(r"v1  40 to 1,000 SDs: (\d+) of (\d+) texts.*?1,000 to 100,000 SDs: (\d+) of (\d+) texts")
v4far = grab(r"v4  40 to 1,000 SDs: (\d+) of (\d+) texts.*?1,000 to 100,000 SDs: (\d+) of (\d+) texts.*?100,000 to 100,000,000 SDs: (\d+) of (\d+) texts")
assert v4far[0] == v4far[2] == v4far[4] == '0'
NFAR = int(v4far[1]) + int(v4far[3]) + int(v4far[5])
v1near = grab(r"v1  largest relative error [^;]*; texts not the exact LR's, by the limit T below which an LR is written in full:\s*T = 10,000: (\d+) \(of (\d+) in full\)")
v2near = grab(r"v2  largest relative error [^;]*; texts not the exact LR's, by the limit T below which an LR is written in full:\s*T = 10,000: (\d+) \(of (\d+) in full\)")
v3far = grab(r"v3  40 to 1,000 SDs: (\d+) of (\d+) texts.*?1,000 to 100,000 SDs: (\d+) of (\d+) texts")
six_all = grab(r"six significant digits everywhere: 0 to 10: (\d+) of (\d+); 10 to 40: (\d+) of (\d+); 40 to 100: (\d+) of (\d+); 100 to 300: (\d+) of (\d+); 300 to 1000: (\d+) of (\d+)")
six_ok = grab(r"as beta ver02: five from a logarithm of 10, four from 100: 0 to 10: (\d+) of (\d+); 10 to 40: (\d+) of (\d+); 40 to 100: (\d+) of (\d+); 100 to 300: (\d+) of (\d+); 300 to 1000: (\d+) of (\d+)")
assert six_all[0] == '0' and all(x == '0' for x in six_ok[0::2])
SIXBAD = sum(int(x) for x in six_all[2::2]); SIXBEYOND = sum(int(x) for x in six_all[3::2]); SIXBELOW = int(six_all[1])
SIXALL = sum(int(x) for x in six_ok[1::2])
c12v1 = grab(r"12-digit SDs, lrCross of beta ver01, lrXd as in beta ver01: (\d+) of (\d+) texts")
c12v2 = grab(r"12-digit SDs, lrCross of beta ver02, lrXd with at most 8 significant digits \(beta ver02\): (\d+) of (\d+) texts not the exact number's, and (\d+) near ties")
c12v9 = grab(r"12-digit SDs, lrCross of beta ver02, lrXd with at most 9 significant digits: (\d+) of (\d+) texts")
c4v2 = grab(r"4-digit SDs, lrCross of beta ver02, lrXd with at most 8 significant digits \(beta ver02\): (\d+) of (\d+) texts not the exact number's, and (\d+) near ties")
assert c12v2[0] == '0' and c4v2[0] == '0'
VF = rd('verify/verify_LRLab_beta_ver02_output.txt').strip().split('\n')[-1]
NCHK = int(grab(r'(\d+) checks, 0 failed', VF)[0])
MO = rd('verify/monkey_LRLab_beta_ver02_output.txt')
NMON, TMON = (int(x) for x in grab(r'LRLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
NCAP = len([f for f in os.listdir(os.path.join(R34, 'vc')) if f.endswith('.png')])
VN = rd('verify/round34/vc_numbers_output.txt').strip().split('\n')[-1]
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, (\d+) to read by eye', VN))
VR = rd('verify/round34/vc_record.txt')
TCHECK = grab(r'Checked at (\d\d:\d\d)', VR)[0]
TSPAN = grab(r'toured from (\d\d:\d\d) to (\d\d:\d\d)', VR)

# ---- the title line
rep('*Roger Metcalf & Claude · v7zzl · 30 November 2026, round 33: ProfileLab, the second program for the second volume, and what '
    'its checks found:',
    '*Roger Metcalf & Claude · v7zzm · 30 November 2026, round 34: LRLab beta ver02, and what a model of the calculator\'s 12 digits '
    'found in it: a z worked out to about 24 digits far out in both tails, a number known through its logarithm written with fewer '
    'digits as the logarithm grows, ln(a / b) for two numbers that differ only in their last digits, and a near tie (v7zzl 30 '
    'November 2026, round 33: ProfileLab, the second program for the second volume, and what its checks found:', 'title')

# ---- the "What changed" block
rep('**What changed in v7zzl** (30 Nov 2026, just after midnight;',
    '**What changed in v7zzm** (30 Nov 2026, night; round 34, `verify/round34/README.md`: LRLab beta ver02, the first program for '
    'the second volume of the Statisticles books, with the fixes that a model of the calculator\'s 12 digits found in beta ver01; '
    'a candidate in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **Far out in both tails, a z is worked out to about 24 digits** (§11). LRLab works out an LR\'s logarithm from z_d − z_p and '
    'z_d + z_p, and when x is far from both means one of those is a small difference of two large z\'s, which z\'s of 12 digits '
    'lose. In a model of the calculator\'s 12 digits (`verify/round34/lr12_model.py`), beta ver01\'s LR had another fourth digit for '
    '%s of %s LRs with x 1,000 to 100,000 SDs from a mean. Beta ver02\'s `lrZ2` gives each z as q + c, with what is left over found '
    'exactly by Dekker\'s product in decimal (%s of %s products exact in the model), and none of %s LRs far out had another digit.\n'
    '- **A number known through its logarithm keeps fewer digits as the logarithm grows** (§11, §14 rule 60). The error that 12 digits '
    'leave in a logarithm grows with the logarithm: six significant digits of numbers beyond 1E10 ended in another digit than the '
    'exact number\'s %d times in %s, and never in %s below 1E10. LRLab\'s `lrEL` writes at most five significant digits from a '
    'logarithm of 10 and four from 100: none wrong in %s.\n'
    '- **ln(a / b) for two numbers that differ only in their last digits** (§11). Their ratio keeps few digits of its distance from 1, '
    'so LN of the ratio put LRLab\'s points where the LR is 1 out of place (%s of %s texts for SDs of 12 digits, in the model). '
    '`lrLnR` takes the series of ln(1 + u) for u = (a − b) / b below 0.0001, and LN(a / b) otherwise, not LN(1 + u), which the '
    'harness found losing the digits instead when a is far below b.\n'
    '- **A rewrite that looks more stable is tried in the model first** (§14 rule 61). z_d − z_p rewritten as z_p (σ_p − σ_d) / σ_d '
    '+ (μ_p − μ_d) / σ_d, which is exact for equal SDs, gave %s wrong four-digit texts of %s near the curves, against %s the old way.\n'
    '- **A near tie is one unit of the 12th digit** (§11, §14 rule 62). A number within one unit of the calculator\'s 12th digit of '
    'a half-way point between two texts cannot be rounded the right way by any calculation in 12 digits; the checks count such texts '
    'apart, and no text has so many digits that they are common: LRLab writes the points where the LR is 1 with at most 8 '
    'significant digits now, because with 9 the model found %s of %s texts wrong beyond a near tie.\n'
    '- **An LR that is not 1 never prints as 1** (§12). The first whole tour of beta ver02 showed, for two SDs that differ '
    'only in their last digits, "The LR is below 1 for x from 5,199 to 6,449 cm, and it is smallest, 1.000, at x = 5,824 cm.": the '
    'smallest LR, 0.99999999982, has three significant digits 1.000. `lrTop` writes three digits, or as many as show how the LR differs '
    'from 1, up to six, and "just below 1" (or "just above 1") when six still show 1; SDs of 5.41 and 5.42 with one mean give "1.002" '
    'where three digits gave 1.00.\n'
    '- **A new version\'s build changes every version that the program shows** (§14 rule 63). The first tour of beta ver02 stopped on '
    'its welcome page, which still said "beta ver01".\n\n'
    '**What changed in v7zzl** (30 Nov 2026, just after midnight;'
    % (n(int(v1far[2])), n(int(v1far[3])), n(NDEK), n(NDEK), n(NFAR), SIXBAD, n(SIXBEYOND), n(SIXBELOW), n(SIXALL),
       n(int(c12v1[0])), n(int(c12v1[1])), n(int(v2near[0])), n(int(v2near[1])), n(int(v1near[0])), n(int(c12v9[0])), n(int(c12v9[1]))),
    'what changed')

# ---- section 11
rep('- **A number written out in full has no more digits than the Prime\'s 12 keep** (v7zzl; ProfileLab\'s `pfIn`).',
    '- **A small difference of two large numbers, worked out to about 24 digits** (v7zzm; LRLab\'s `lrZ2`). z = (x − m) / s as q + c: '
    'split x and m at their sixth decimal, so that the difference of the large parts, a, is exact and the small parts are kept aside; '
    'q = a / s has 12 digits; and what is left over, a − q s, is exact: round q s to p and find its rounding error e = q s − p from '
    'products of six-digit parts of q and s, each of which fits in 12 digits, e = (((q_h s_h − p) + q_h s_l) + q_l s_h) + q_l s_l '
    '(Dekker\'s product; %s of %s such products were exact in the model), so that a − q s = (a − p) − e; then c = (a − q s + the small '
    'parts) / s. A difference z_d − z_p = (q_d − q_p) + (c_d − c_p) keeps its digits, because q_d − q_p is exact when the two are '
    'close. Six significant digits of a number are taken through a power of ten (`lrR6`), never by ROUND with a negative number of '
    'places, which on the Prime means significant digits.\n' % (n(NDEK), n(NDEK)) +
    '- **A number known through its logarithm keeps fewer digits as the logarithm grows** (v7zzm; LRLab\'s `lrEL`). A logarithm L of '
    '12 digits carries an error that grows with L (the 12-digit constant 1/(2 ln 10) alone is 1.7E−12 of itself off), and the number 10^L carries '
    'it too: write at most six significant digits below |L| = 10, five below 100, and four beyond, and no whole number with more digits '
    'than its significant digits.\n'
    '- **ln(a / b) for two numbers that differ only in their last digits** (v7zzm; LRLab\'s `lrLnR`). The 12 digits of a / b keep '
    'few digits of u = (a − b) / b, which a − b keeps whole: below |u| = 0.0001 take the series u (1 − u (1/2 − u (1/3 − u/4))), and '
    'otherwise LN(a / b) itself, not LN(1 + u), which loses the digits when a is far below b (u near −1).\n'
    '- **A near tie is one unit of the 12th digit** (v7zzm). An exact number within one unit of the 12th significant digit of a '
    'half-way point between two texts cannot be rounded the right way by any calculation in 12 digits. Count such texts apart, and '
    'choose the digits a text shows so that they stay rare.\n'
    '- **A number written out in full has no more digits than the Prime\'s 12 keep** (v7zzl; ProfileLab\'s `pfIn`).', 'section 11')

# ---- section 12
rep('A chance below 0.01 gets three significant digits instead, so that a small chance shows what is left of it, and a chance that is '
    'not 1 never prints as 1 ("> 0.9999").',
    'A chance below 0.01 gets three significant digits instead, so that a small chance shows what is left of it, and a chance that is '
    'not 1 never prints as 1 ("> 0.9999").\n'
    '- **An LR that is not 1 never prints as 1 where the sentence says it is above or below 1** (v7zzm; LRLab\'s `lrTop`). The largest '
    'or smallest LR of two curves of almost the same SD lies very near 1 (SDs of 5.41 and 5.42 with one mean: 1.0018), and three '
    'significant digits wrote it 1.00 under "The LR is above 1"; write as many digits as show how it differs from 1, up to six, and '
    '"just above 1" or "just below 1" when six still show 1.', 'section 12')

# ---- section 14
rep('\n\n## 15 · Current fleet',
    '\n60. **A number known through its logarithm is written with fewer digits as the logarithm grows** (v7zzm). The model of the '
    'calculator\'s 12 digits says how many digits each size keeps; LRLab writes six below 1E10, five below 1E100 and four beyond.\n'
    '61. **A rewrite that looks more stable is tried in the model of the calculator\'s 12 digits before it is kept** (v7zzm). Two '
    'rewrites of z_d − z_p that each look better in one case were worse or no better over all the cases a student can type; the one '
    'that is kept, `lrZ2`, was found by the model, not by reasoning alone.\n'
    '62. **A near tie is counted apart, and a text never has so many digits that near ties are common** (v7zzm). Within one unit of '
    'the 12th digit of a half-way point, no 12-digit calculation can round right; beyond that, a text that the model finds wrong is a '
    'fault, and fewer digits fix it.\n'
    '63. **A new version\'s build changes every version that the program shows, and the verify script reads each one** (v7zzm; rule '
    '13). The build of LRLab beta ver02 changed the header\'s title and not the welcome page, and the first tour stopped there.'
    '\n\n## 15 · Current fleet', 'section 14')

# ---- section 15
rep('**A candidate, not one of the 36** (round 32, v7zzk, 29 Nov 2026, night): **LRLab** beta ver01 (`candidates/LRLab_beta_ver01.txt`),',
    '**A candidate, not one of the 36** (round 32, v7zzk, 29 Nov 2026, night; beta ver02 since round 34, v7zzm, 30 Nov 2026, with '
    'its numbers written with no more digits than the calculator\'s 12 keep, and its LR worked out to all its digits far out in both '
    'tails): **LRLab** beta ver02 (`candidates/LRLab_beta_ver02.txt`),', 'section 15')

# ---- section 16
rep('**ProfileLab beta ver01 on the Virtual Calculator (v7zzl; 29 Nov 2026, 22:58, to 30 Nov 2026, 00:18, `verify/round33/vc_record.txt`).**',
    '**LRLab beta ver02 on the Virtual Calculator (v7zzm; 30 Nov 2026, %s to %s, `verify/round34/vc_record.txt`).** The final file '
    'was Checked at %s ("No errors in the program") and collected before anything ran, and toured whole from the Program Catalog, '
    'every stage with no stop, %s captures: every text with a digit of %s of them, %s in all, is the harness\'s for the same keys, %s '
    'found by tesseract and %s read by eye in cut-outs made where the harness drew each text (`vc_look.py`). Far out in both tails '
    '(Hp a mean of 500 and an SD of 0.7, Hd 4,500 and 0.3, x = 7,500.0001, 10,000 SDs from both means), the calculator showed '
    '"LR = 2.879", the exact LR\'s text, where beta ver01\'s arithmetic gives 2.877 in the model: the calculator\'s own arithmetic '
    'returns the exact products and differences that `lrZ2` counts on. Two tours came before it: the first stopped on the welcome '
    'page, which still said "beta ver01" (§14 rule 63), and the second, of a file Checked at 01:43, ran whole and showed, for two SDs '
    'that differ only in their last three digits, "and it is smallest, 1.000," under "The LR is below 1" (§12); the final file says '
    '"just below 1" there, and its other captures are the second tour\'s, pixel for pixel, but for the clock and the program\'s size '
    'in the Program Catalog. Its verify script: %s checks, 0 failed.\n\n'
    '**ProfileLab beta ver01 on the Virtual Calculator (v7zzl; 29 Nov 2026, 22:58, to 30 Nov 2026, 00:18, `verify/round33/vc_record.txt`).**'
    % (TSPAN[0], TSPAN[1], TCHECK, NCAP, NREAD, n(NTXT), n(NTES), NEYE, NCHK), 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', '-C', ROOT, 'rm', '-q', OLD], check=True)
print('wrote %s; removed %s.  Numbers: model %s Dekker, far v1 %s/%s, v4 0 of %s; six %d/%s beyond, 0/%s below, graded 0/%s; '
      'cross v1 %s/%s, 9 digits %s; verify %d; monkey %d in %d s; tour %s captures, %d read, %s texts, %s tesseract, %d eye'
      % (NEW, OLD, n(NDEK), v1far[2], v1far[3], n(NFAR), SIXBAD, n(SIXBEYOND), n(SIXBELOW), n(SIXALL), c12v1[0], c12v1[1],
         c12v9[0], NCHK, NMON, TMON, NCAP, NREAD, n(NTXT), n(NTES), NEYE))
