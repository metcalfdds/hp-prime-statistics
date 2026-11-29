#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_round29_boxes_v1.py -- round 29 (29 Nov 2026): the four programs whose message boxes the calculator cut at
five lines, in their new versions: AgreeLab, BiNorm3D, DNAMixLR and PowerViz beta ver02 (verify/round29/make_round29.py).

Only the boxes changed, so this one script checks the round for all four, as round 17's did for a round of words:

  T1  each file is what make_round29.py writes from its ver01 on main, and every line it changes is a comment of the
      header, a comment within 15 lines of a changed line of code (the note beside each box), one of the lines of the
      boxes named there, or (DNAMixLR) the four lines of the note on dmThS (nothing else in the code moved);
  T2  the label: each title line says beta ver02, and AgreeLab's opening page shows it;
  T3  PowerViz: the end of every one of its five tests shows two boxes, the result in five lines and the names put in
      Home in four, and the result's lines fit one line each with the longest values a student can give; T3b: the
      largest d a student can reach is 2,000,000, as the comment beside the box says; T3c: the old box needed six lines
      with every test, and seven where the line of n wraps (tests 2 and 5 as they open), as the header says;
  T4  DNAMixLR: the worked example's note shows theta as dmThS gives it and takes five lines at most for every theta,
      the longest forms (ten decimals) among them, and ends ", as Results shows."; T4b: the note on dmThS, counted
      over 2,202 thetas (200 a decade from 0.000000000001 to 0.1, and 0.4999): a theta below 0.000000001 shows as
      0.000, and no form has more than ten decimals (the Virtual Calculator's tour of the new box found that 0.00000000003 shows as 0.000, where
      the first draft of this check took it for the smallest theta shown in full, with eleven decimals);
  T5  AgreeLab: a tap on each of the six ICC rows of the Shrout-Fleiss preset shows two boxes, what the ICC measures and
      its F-test, and the F-test's sentence fits with a 12-digit F and 9,999 and 89,991 df, as do the two sentences
      for an ICC that is undefined or an F that is infinite; T5b: the old note's lines, set by the model, for the F and df
      that the header names;
  T6  BiNorm3D: Menu, Frame timing shows five lines, and each fits one line with times of 99,999 ms; T6b: the old box
      needed six lines once the frame from above took 1,000 ms or more, as the header says;
  T7  the model itself: tools/msgbox_fit_v1.py at 225 pixels gives the calculator's count of lines for every box the
      tours captured (round 28's 44, and the three of verify/round29/vc_before/);
  T8  every box the four programs show under the monkey (100 runs each, 150 events, lists on, seeds 3000 and up) needs
      five lines at most, set as the calculator sets them;
  T9  the monkey test, 300 runs each: every run OK;
  T10 each program runs to its end from the Program Catalog with Esc, with no warning;
  T11 the Virtual Calculator: every box of the tours of the Checked files (vc_after.py; the final files, and the earlier
      ones that differ only in comments) takes the lines the model gives the harness's text for the same keys, five at
      most, and shows its last word (vc_after_check.py);
  T12 every message box of the fleet and the candidates, read from its source at its widest (msgbox_static.py): each
      that could need six lines is set again with the widest values its program allows, and takes five at most.

    python3 verify/round29/verify_round29_boxes_v1.py
"""
import io, os, re, subprocess, sys, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
import prime_facts_v1  # noqa: E402
R = prime_facts_v1.apply()
import msgbox_fit_v1 as MF  # noqa: E402
T0 = time.time()
BASE = 'e2f1aae'
NAMES = ['AgreeLab', 'BiNorm3D', 'DNAMixLR', 'PowerViz']
CALL = {'AgreeLab': 'AgreeLab()', 'BiNorm3D': 'BiNorm3D()', 'DNAMixLR': 'DNAMixLR()', 'PowerViz': 'POWERVIZ()'}
PASS, FAIL = [0], []
M, X, H0, TH = '−', '×', 'H₀', 'θ'


PASS_LABELS = []


def check(label, ok, detail=None):
    if ok: PASS[0] += 1; PASS_LABELS.append(label.split()[0]); print('PASS ' + label, flush=True)
    else: FAIL.append(label); print('FAIL ' + label + ('\n     ' + repr(detail)[:900] if detail is not None else ''), flush=True)


def new(n): return os.path.join(ROOT, 'programs', n + '_beta_ver02.txt')
def old(n): return subprocess.run(['git', 'show', BASE + ':programs/%s_beta_ver01.txt' % n], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
def src(n): return io.open(new(n), encoding='utf-8').read()


def run(n, steps, seed=1):
    h = R.Harness(new(n), idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    steps(h)
    err = None
    try: h.execute(CALL[n])
    except Exception as e: err = '%s: %s' % (type(e).__name__, e)
    return h, err


def lines(t): return MF.box_lines(t)


print('==== T1, T2: the build and the label', flush=True)
# T1: build again into a scratch tree from main, and compare
import difflib  # noqa: E402
code_ok = {
    'PowerViz': ['MSGBOX(pv_TName()+", "+pv_Cm(STRING(TL,1,0))+"-sided"+nl+', 'pv_Cm(ns5)+", α"+pv_Rel(pv_Cm(pv_FMTP(AL,3)))+nl+',
                 '"effect = "+pv_Cm(pv_FMT(M1v-M0v,4))+nl+', 'pv_Cm(IFTE(pv_MeanT()==1,"d","h"))+" = "+pv_Cm(pv_FMT(pv_EffSz(),3))+nl+',
                 '"POWER"+pv_Rel(pv_Cm(pv_FMTP(PW,4)))+"   (β"+pv_Rel(pv_Cm(pv_BetaS(4)))+")");',
                 'MSGBOX("PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations.");',
                 # the old box's lines, taken out
                 'MSGBOX(pv_TName()+nl+', 'pv_Cm(ns5)+"  α"+pv_Rel(pv_Cm(pv_FMTP(AL,3)))+"  "+pv_Cm(STRING(TL,1,0))+"-sided"+nl+',
                 '"effect = "+pv_Cm(pv_FMT(M1v-M0v,4))+"   "+pv_Cm(IFTE(pv_MeanT()==1,"d","h"))+" = "+pv_Cm(pv_FMT(pv_EffSz(),3))+nl+',
                 '"POWER"+pv_Rel(pv_Cm(pv_FMTP(PW,4)))+"   (β"+pv_Rel(pv_Cm(pv_BetaS(4)))+")"+nl+', '"Exported: EP_PWR EP_NPG EP_ALPHA EP_DELTA EP_ZCRIT");'],
    'DNAMixLR': [], 'BiNorm3D': [],
    'AgreeLab': ['ag_Band("AgreeLab - beta ver02");', 'ag_Band("AgreeLab - beta ver01");', 'LOCAL iwS, iwT;', 'LOCAL iwS;', 'RETURN iwS;', 'END;', '',
                 'ag_ITest(itR)', 'BEGIN', 'RETURN iwS + iwT;'],
}
# the one comment that changed outside a header: DNAMixLR's note on dmThS (how theta is shown)
DM_THS = ['// beta ver02: a theta less than 0.000000001 from a whole thousandth', '// shows as that thousandth (the first test below), so a theta below',
          '// 0.000000001 shows as 0.000, and the longest form has ten decimals', '// (0.0000000099).']


def hdr_end(ls):
    """the index of the first line of code (the header is the #pragma line and the comments above the code)"""
    return next(i for i, l in enumerate(ls) if l.strip() and not l.strip().startswith(('//', '#pragma')))


bad_lines = {}
for n in NAMES:
    a, b = old(n).split('\n'), src(n).split('\n')
    ha, hb = hdr_end(a), hdr_end(b)
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    code = lambda l: l.strip() and not l.strip().startswith('//')
    ca = [i for _, i1, i2, _j1, _j2 in ops for i in range(i1, i2) if code(a[i])]       # the changed lines of code
    cb = [j for _, _i1, _i2, j1, j2 in ops for j in range(j1, j2) if code(b[j])]
    changed = []      # (line, whether a comment may change there: in the header, or within 15 lines of a changed line of code)
    for _, i1, i2, j1, j2 in ops:
        changed += [(a[i], i < ha or any(abs(i - k) <= 15 for k in ca)) for i in range(i1, i2)]
        changed += [(b[j], j < hb or any(abs(j - k) <= 15 for k in cb)) for j in range(j1, j2)]
    odd = []
    for l, place_ok in changed:
        s = l.strip()
        if s.startswith('//') and (place_ok or (n == 'DNAMixLR' and s in DM_THS)): continue
        if s in code_ok[n]: continue
        if n == 'DNAMixLR' and s.startswith('MSGBOX(dmCm(("Loaded: victim + suspect vs victim + 1 unknown, 3 loci, "'): continue
        if n == 'BiNorm3D' and s.startswith('MSGBOX("3-D frame'): continue
        if n == 'AgreeLab' and (s.startswith(('IF agIDf(iwR) == 0', 'IF agIF(iwR) == -1', 'iwT := " F = ', 'IF agIDf(itR) == 0', 'IF agIF(itR) == -1',
                                              'RETURN "The F-test of "', 'IF cvR >= 1 AND cvR <= 6 THEN agISel := cvR;'))): continue
        odd.append(l)
    if odd: bad_lines[n] = odd
    print('   %s: %d lines changed' % (n, len(changed)))
check('T1 every line the four new versions change is a comment of the header, a comment within 15 lines of a changed line of'
      ' code, a line of the boxes named in make_round29.py, or (DNAMixLR) the four lines of the note on dmThS', not bad_lines, bad_lines)
# the build again, into a scratch copy of the folder, must give the same files
import shutil, tempfile  # noqa: E402
tmp = tempfile.mkdtemp()
try:
    subprocess.run(['git', 'worktree', 'add', '-f', '--detach', os.path.join(tmp, 'wt'), BASE], cwd=ROOT, capture_output=True)
    wt = os.path.join(tmp, 'wt'); os.makedirs(os.path.join(wt, 'verify', 'round29'), exist_ok=True)
    shutil.copy(os.path.join(HERE, 'make_round29.py'), os.path.join(wt, 'verify', 'round29', 'make_round29.py'))
    r = subprocess.run([sys.executable, os.path.join(wt, 'verify', 'round29', 'make_round29.py')], cwd=wt, capture_output=True, text=True)
    same = all(io.open(os.path.join(wt, 'programs', n + '_beta_ver02.txt'), encoding='utf-8').read() == src(n) for n in NAMES)
    check('T1b make_round29.py, run on a clean copy of main (%s), writes the four files byte for byte' % BASE, r.returncode == 0 and same, r.stderr[-300:])
finally:
    subprocess.run(['git', 'worktree', 'remove', '--force', os.path.join(tmp, 'wt')], cwd=ROOT, capture_output=True)
    shutil.rmtree(tmp, ignore_errors=True)
titles = {'AgreeLab': '// AGREELAB - beta ver02  (29 Nov 2026)', 'BiNorm3D': '// BINORM3D - beta ver02', 'DNAMixLR': '// DNAMIXLR - beta ver02',
          'PowerViz': '// POWERVIZ - beta ver02'}
check('T2 the label: each title line says beta ver02, each header starts its What changed with beta ver02 (29 Nov 2026), Round 29,'
      ' and AgreeLab\'s opening page shows "AgreeLab - beta ver02"; no ver01 is left in a quoted string',
      all(titles[n] + '\n' in src(n) and '// beta ver02 (29 Nov 2026): Round 29:' in src(n) for n in NAMES)
      and 'ag_Band("AgreeLab - beta ver02");' in src('AgreeLab')
      and not any(re.search(r'"[^"\n]*ver01[^"\n]*"', l) for n in NAMES for l in src(n).split('\n') if not l.strip().startswith('//')))

print('==== T3 PowerViz', flush=True)
TESTS = ['1-Sample Mean (z)', '2-Sample Means (z)', '2 Means, σ₁≠σ₂ (z)', 'One Proportion', 'Two Proportions']
rows, ok3 = [], True
for t in range(1, 6):
    h, err = run('PowerViz', lambda h: (h.choose(t), h.press('Esc')))
    bx = h.msgboxes
    good = (err is None and len(bx) == 2 and len(bx[0].shown) == 5 and bx[0].shown[0].startswith(TESTS[t - 1] + ', ') and bx[0].shown[1].startswith('n')
            and bx[0].shown[2].startswith('effect = ') and bx[0].shown[3][:4] in ('d = ', 'h = ') and bx[0].shown[4].startswith('POWER')
            and ' '.join(bx[1].lines) == 'PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations.'
            and len(bx[1].shown) == 4)
    ok3 = ok3 and good
    rows.append((t, err, [m.shown for m in bx]))
widest = ['2-Sample Means (z), 2-sided', '2 Means, σ₁≠σ₂ (z), 2-sided', 'n₁ = 5,000, n₂ = 5,000, α = 0.050', 'n = 5,000 per group, α = 0.050',
          'effect = %s20,000.0000' % M, 'd = %s2,000,000.000' % M, 'd = %s20,000,000,000.000' % M, 'h = %s3.142' % M, 'POWER > 0.9999   (β < 0.0001)', 'POWER < 0.0001   (β > 0.9999)']
wide_bad = [(w, MF.px(w)) for w in widest if len(lines(w)) != 1]
check('T3 PowerViz: the end of each of its five tests shows two boxes, the result in five lines (the test and its sides; n and alpha;'
      ' the effect; d or h; the power and beta) and "PowerViz stored its results in Home as EP_PWR, ... and EP_ZCRIT, for use in other'
      ' calculations." in four; and each line of the result fits one line with the longest values a student can give (n = 5,000 per'
      ' group or n₁ = n₂ = 5,000, an effect of %s20,000.0000, a d of %s2,000,000.000, the largest PowerViz allows (T3b), and even a d'
      ' of 11 digits)' % (M, M), ok3 and not wide_bad, (rows, wide_bad))

# T3b: the d that the comment beside the box names is the largest a student can reach
hb = R.Harness(new('PowerViz'), idle_key=4, home_minus=True, seed=1)
d3b, bad3b = [], []
for tt in (1, 2, 5):
    for m in (10000, 5000, 100, 1, 0.5, 0.001, 0.000001):
        sg = max(0.000001, m * 0.000001)                 # sigma at its floor (pv_BadMsg): a millionth of the larger mean, or 0.000001
        for m0, m1 in ((m, -m), (-m, m), (m, 0), (0, m)):
            hb.globals_.update({'TT': tt, 'MM0': m0, 'MM1': m1, 'SG': sg, 'SG2': sg})
            if hb.execute('pv_BadMsg(%r, %r, %r, %r)' % (m0, m1, sg, sg)) != '': bad3b.append(('refused at the floor', tt, m0, m1, sg))
            if hb.execute('pv_BadMsg(%r, %r, %r, %r)' % (m0, m1, sg * 0.999, sg * 0.999)) == '': bad3b.append(('taken below the floor', tt, m0, m1, sg))
            d3b.append(abs(hb.execute('pv_EffSz()')))
top3b = max(d3b)
check('T3b PowerViz\'s largest d (the comment beside its box names %s2,000,000.000): with the means at %s10,000 to %s0.000001 and sigma at'
      ' its floor (a millionth of the larger mean, or 0.000001), in the three tests of means (1-Sample, 2-Sample, and 2 Means with unequal'
      ' sigmas), %d cases: pv_BadMsg'
      ' takes every one and refuses sigma a thousandth below it, and |d| is at most %s' % (M, '±', '±', len(d3b), format(top3b, ',.3f')),
      not bad3b and abs(top3b - 2000000) < 0.001, (bad3b[:4], top3b))

# T3c: the old box (ver01, from git) at the end of each test, set by the model
import tempfile  # noqa: E402
OLDPV = os.path.join(tempfile.mkdtemp(), 'PowerViz_beta_ver01.txt'); io.open(OLDPV, 'w', encoding='utf-8').write(old('PowerViz'))


def run_old(steps):
    h = R.Harness(OLDPV, idle_key=4, home_minus=True, seed=1); h.max_screens = 20000
    steps(h)
    h.execute(CALL['PowerViz'])
    return [m.text for m in h.msgboxes]


old3c = [run_old(lambda h: (h.choose(t), h.press('Esc')))[-1] for t in range(1, 6)]
n3c = [len(lines(t)) for t in old3c]
nwrap = [len(lines(t.split('\n')[1])) == 2 for t in old3c]           # whether the line of n (the box's second) takes two lines
last2 = all(len(lines(t.split('\n')[-1])) == 2 for t in old3c)      # the last, "Exported: ...", takes two in every test
big3c = run_old(lambda h: (h.choose(3), h.answer({'e5a': 5000, 'e5b': 5000}), h.press('Esc')))[-1]
check('T3c the old box (ver01) that PowerViz showed at its end, set by the model, as its header says: with each of the five tests as'
      ' they open it needs six lines, because its last line, "Exported: EP_PWR EP_NPG EP_ALPHA EP_DELTA EP_ZCRIT", takes two, and seven'
      ' where the line of n wraps too, which it does in tests 2 and 5 (%s); and seven with n₁ = n₂ = 5,000 in test 3 (%d)'
      % (', '.join(map(str, n3c)), len(lines(big3c))),
      last2 and n3c == [6 + w for w in nwrap] and nwrap == [False, True, False, False, True] and len(lines(big3c)) == 7, (n3c, nwrap, lines(big3c)))

print('==== T4 DNAMixLR', flush=True)
import math  # noqa: E402


def ths(v):
    """theta as dmThS's comments say it is shown, worked out here in Python: a theta less than 0.000000001 from a whole
    thousandth as that thousandth; below 0.0001, two significant digits; else four decimals"""
    if abs(v * 1000 - round(v * 1000)) < 0.000001: return '%.3f' % round(v, 3)
    if 0 < v < 0.0001:
        d = min(11, 1 - math.floor(math.log10(v)))
        return '%.*f' % (d, round(v, d))
    return '%.4f' % round(v, 4)


res4 = []
for th in (0.0, 0.01, 0.03, 0.4999, 0.000000025, 0.000000001, 0.0000000099, 0.00000000999, 0.00000000003, 0.000123456789):
    h, err = run('DNAMixLR', lambda h: (h.choose(3), h.answer({'stT': th}), h.choose(9), h.choose(12)))
    t = ' '.join(h.msgboxes[-1].lines) if h.msgboxes else ''
    res4.append((th, err, ths(th), ('3 loci, %s = %s.' % (TH, ths(th))) in t, len(lines(t)), t.endswith(', as Results shows.')))
check('T4 DNAMixLR: Load the worked example shows its note with theta as dmThS gives it (0, 0.01, 0.03, 0.4999, 0.000000025,'
      ' the longest forms 0.0000000010, 0.0000000099 and 0.0000000100, 0.00000000003 as 0.000, and 0.000123456789 as 0.0001), in'
      ' five lines at most, and the note ends ", as Results shows."',
      all(e is None and inside and n_ <= 5 and endok for _, e, _f, inside, n_, endok in res4), res4)
hT = R.Harness(new('DNAMixLR'), idle_key=4, home_minus=True, seed=1)
grid = [10 ** (-12 + k / 200.0) for k in range(0, 2201)] + [0.4999]
bad4b, most = [], 0
for v in grid:
    f = hT.execute('dmThS(%r)' % v)
    most = max(most, len(f.split('.')[1]) if '.' in f else 0)
    if f != ths(v) or (v < 0.000000001 and f != '0.000'): bad4b.append((v, f, ths(v)))
check('T4b the note on dmThS, counted over %s thetas (200 a decade from 0.000000000001 to 0.1, and 0.4999): dmThS gives the'
      ' form its comments describe for each, every theta below 0.000000001 shows as 0.000, and the longest form has %d decimals'
      % (format(len(grid), ','), most), not bad4b and most == 10, bad4b[:6])

print('==== T5 AgreeLab', flush=True)
DESC = {1: 'ICC(1,1): each target has its own random raters (one-way). Reliability of ONE rating.',
        2: "ICC(2,1): the same random raters rate every target. ABSOLUTE agreement of one rating: a rater's offset counts as error.",
        3: 'ICC(3,1): these raters only. CONSISTENCY of one rating: a rater who is always 2 points high is not penalised.',
        4: 'ICC(1,k): as ICC(1,1), for the MEAN of k ratings.', 5: "ICC(2,k): as ICC(2,1), for the MEAN of the k raters' ratings.",
        6: "ICC(3,k): as ICC(3,1), for the MEAN of k ratings (= Cronbach's alpha)."}
res5 = []
for row in range(1, 7):
    h, err = run('AgreeLab', lambda h: (h.press('Enter'), h.choose(5, 7), h.tap(100, 36 + 19 * (row - 1) + 9), h.press('Esc'), h.choose(9)))
    bx = [' '.join(m.lines) for m in h.msgboxes]
    res5.append((row, err, bx))
ok5 = all(e is None and len(b) == 2 and b[0] == DESC[r] and re.fullmatch(r'The F-test of H₀: ICC = 0 gives F = [0-9.,]+ on [0-9,]+ and [0-9,]+ df, p [=<>] [0-9.]+\.', b[1])
          and all(len(lines(x)) <= 5 for x in b) for r, e, b in res5)
wide5 = ['The F-test of %s: ICC = 0 gives F = 1,234,567.89 on 9,999 and 89,991 df, p < 0.0001.' % H0,
         'Here the ICC is undefined, because its denominator is 0.', 'Here F is infinite, because its denominator, a mean square, is 0.'] + list(DESC.values())
check('T5 AgreeLab: with the Shrout-Fleiss preset a tap on each ICC row shows two boxes, what the ICC measures and "The F-test of H₀: ICC = 0'
      ' gives F = ... on ... and ... df, p = ...", each five lines at most; and the F-test\'s sentence fits with F = 1,234,567.89 on 9,999 and'
      ' 89,991 df, as do the sentences for an undefined ICC and an infinite F (%s lines at most)' % max(len(lines(w)) for w in wide5),
      ok5 and all(len(lines(w)) <= 5 for w in wide5), res5)


def old_icc(r, f, d1, d2, pv):
    """ver01's note of a tap on ICC row r: the description and its F-test in one box (make_round29.py, AG_OLD_RET)"""
    return DESC[r] + ' F = %s on %s, %s df, %s (%s: ICC = 0).' % (f, d1, d2, pv, H0)


c5b = [(2, '11.03', '5', '15', 'p = 0.0001', 5, ''), (2, '123.45', '5', '15', 'p < 0.0001', 6, '0).'), (2, '245.67', '29', '87', 'p < 0.0001', 6, '0).'),
       (3, '245.67', '29', '87', 'p < 0.0001', 5, ''), (3, '1,234,567.89', '9,999', '89,991', 'p < 0.0001', 6, 'ICC = 0).')]
got5b = [(r, f, len(lines(old_icc(r, f, a, b, pv))), ' '.join(lines(old_icc(r, f, a, b, pv))[5:])) for r, f, a, b, pv, _n, _l in c5b]
l4 = lines(old_icc(2, '11.03', '5', '15', 'p = 0.0001'))[3]          # the fourth line of the box the Virtual Calculator showed whole
check('T5b the old note (ver01: the description and the F-test in one box), set by the model, as AgreeLab\'s header says: ICC(2,1) with'
      ' Shrout and Fleiss\'s F = 11.03 on 5 and 15 df takes five lines, its fourth 225 pixels (and the Virtual Calculator showed five,'
      ' vc_before/), with F = 123.45'
      ' on 5 and 15 df or F = 245.67 on 29 and 87 df six, losing "0)."; ICC(3,1) with F = 245.67 on 29 and 87 df five, and six only with'
      ' a far larger F and more targets (F = 1,234,567.89 on 9,999 and 89,991 df)',
      [(g[2], g[3]) for g in got5b] == [(c[5], c[6]) for c in c5b] and l4 == 'offset counts as error. F = 11.03 on' and MF.px(l4) == 225, (got5b, l4))

print('==== T6 BiNorm3D', flush=True)
h, err = run('BiNorm3D', lambda h: (h.press('Enter', 'Enter'), h.choose(6)))
bx = [m.shown for m in h.msgboxes]
wide6 = '3-D frame, slice off:\n99,999 ms at 15%s15\n99,999 ms at 11%s11\nFrom above, slice on: 99,999 ms\nA drag feels sticky over 250 ms.' % (X, X)
check('T6 BiNorm3D: Menu, Frame timing (G1 test) shows one box of five lines ("3-D frame, slice off:", the two times, "From above, slice on: ... ms",'
      ' "A drag feels sticky over 250 ms."), and with times of 99,999 ms each line still fits one line',
      err is None and len(bx) == 1 and len(bx[0]) == 5 and bx[0][0] == '3-D frame, slice off:' and bx[0][4] == 'A drag feels sticky over 250 ms.'
      and len(lines(wide6)) == 5, (err, bx))


def old_tm(f, c, p, sl='off'):
    """ver01's timing box (make_round29.py, BN_OLD)"""
    return ('3-D frame (slice ' + sl + '): ' + f + ' ms at 15' + X + '15, ' + c + ' ms at 11' + X + '11.\nFrom above with the slice: ' + p +
            ' ms.\nOver about 250 ms a drag feels sticky.')


c6b = [(('4', '2', '3'), 5), (('999', '999', '999'), 5), (('1,000', '1,000', '999'), 5), (('999', '999', '1,000'), 6), (('1,234', '1,234', '1,234'), 6),
       (('99,999', '99,999', '99,999'), 6)]
got6b = [(t, sl, len(lines(old_tm(*t, sl=sl))), ' '.join(lines(old_tm(*t, sl=sl))[5:])) for t, _n in c6b for sl in ('off', 'on')]
check('T6b the old timing box (ver01), set by the model, as BiNorm3D\'s header says: five lines with times of a few milliseconds, as on'
      ' the Virtual Calculator (4, 2 and 3 ms), and with every time below 1,000 ms; six, losing "sticky.", once the frame from above takes 1,000 ms or more, whatever'
      ' the other two (slice off and on alike)',
      [(g[2], g[3]) for g in got6b] == [(n_, 'sticky.' if n_ == 6 else '') for _t, n_ in c6b for _sl in ('off', 'on')], got6b)

print('==== T7 the model against every box the calculator showed', flush=True)
agree, n7 = 0, 0
for f in (os.path.join(ROOT, 'verify', 'round28', 'vc_boxes.txt'), os.path.join(ROOT, 'verify', 'round28', 'vc_third_file', 'vc_boxes_second_third.txt')):
    s = io.open(f, encoding='utf-8').read()
    for head, q, text in re.findall(r"((?:\S+\s+\S+\s+seen \d+, model \d+.*\n)+)      (['\"])(.*?)\2\n", s):
        for m in re.finditer(r'seen (\d+), model (\d+)', head):
            n7 += 1; agree += int(m.group(1)) == min(len(lines(text)), 5)
before = [('PowerViz exit box, test 1', '1-Sample Mean (z)\nn = 30  α = 0.050  1-sided\neffect = 5.0000   d = 0.333\nPOWER = 0.5718   (β = 0.4282)\nExported: EP_PWR EP_NPG EP_ALPHA EP_DELTA EP_ZCRIT', 5, 6),
          ('AgreeLab ICC(2,1), Shrout-Fleiss', "ICC(2,1): the same random raters rate every target. ABSOLUTE agreement of one rating: a rater's offset counts as error. F = 11.03 on 5, 15 df, p = 0.0001 (%s: ICC = 0)." % H0, 5, 5),
          ('DNAMixLR example, theta 0.000000025', 'Loaded: victim + suspect vs victim + 1 unknown, 3 loci, θ = 0.000000025.  Locus 1: victim 12/13, suspect 14/15, mixture 12,13,14,15.  Now see Results and the plots.', 5, 6)]
b7 = [(w, len(lines(t)), seen, need) for w, t, seen, need in before if not (min(len(lines(t)), 5) == seen and len(lines(t)) == need)]
check('T7 the model at %d pixels gives the calculator\'s count of lines for every box captured: %d of the %d of round 28\'s tours, and the'
      ' three of verify/round29/vc_before/ (PowerViz\'s exit box needs six lines and showed five; AgreeLab\'s ICC(2,1) note five, its fourth'
      ' line 225 pixels; DNAMixLR\'s example note six, showed five)' % (MF.WIDTH, agree, n7), agree == n7 == 44 and not b7 and MF.WIDTH == 225, b7)

print('==== T8 every box under the monkey; T9 the monkey; T10 the run to its end', flush=True)
sys.argv = ['monkey_v1b.py']
os.chdir(os.path.join(ROOT, 'tools'))
import monkey_v1b as MK  # noqa: E402
SEEN = []
_init = R.MsgBox.__init__
def _rec(self, text, func):
    _init(self, text, func); SEEN.append(text)
R.MsgBox.__init__ = _rec
over, nbox, verdicts = [], {}, {}
for n in NAMES:
    seen = set()
    vd = {}
    for k in range(300):
        del SEEN[:]
        r = MK.one_run(new(n), CALL[n], 3000 + k, 150, 60, True)
        vd[r['verdict']] = vd.get(r['verdict'], 0) + 1
        if k < 100:
            for t in SEEN:
                if t not in seen:
                    seen.add(t)
                    try: nl_ = len(MF.box_lines(t))
                    except KeyError: nl_ = len(MF.box_lines(''.join(c if str(ord(c)) in MF._G else 'W' for c in t)))
                    if nl_ > 5: over.append((n, 3000 + k, nl_, t[:120]))
    nbox[n] = len(seen); verdicts[n] = vd
    print('   %-9s 300 runs %s, %d different boxes in the first 100' % (n, dict(sorted(vd.items())), len(seen)), flush=True)
check('T8 every box that the four programs show in 100 monkey runs each (%s different boxes) needs five lines at most, its words set as the'
      ' calculator sets them' % ', '.join('%s %d' % (n, nbox[n]) for n in NAMES), not over, over[:4])
check('T9 the monkey test, 300 runs of 150 events each, lists on, seeds 3000 and up: every run OK (%s)' % '; '.join(
      '%s %s' % (n, verdicts[n]) for n in NAMES), all(set(verdicts[n]) == {'OK'} for n in NAMES), verdicts)
smoke = {}
for n in NAMES:
    h = R.Harness(new(n), idle_key=4, home_minus=True, seed=1)
    try: h.execute(CALL[n]); smoke[n] = (None, len(getattr(h, 'warnings', [])))
    except Exception as e: smoke[n] = ('%s: %s' % (type(e).__name__, str(e)[:100]), None)
check('T10 each program, run with nothing but Esc, ends with no error and no warning', all(v == (None, 0) for v in smoke.values()), smoke)
vcs = io.open(os.path.join(HERE, 'vc_after_check.txt'), encoding='utf-8').read()
m11 = re.search(r"(\d+) boxes of the tours of the new versions; the model gives the calculator's count of lines for (\d+); every one is five"
                r" lines at most and ends with its last word: (PASS|FAIL)", vcs)
nb = len(re.findall(r'^(?:ok|BAD) ', vcs, re.M))
check('T11 the Virtual Calculator, the Checked files (vc_after.py, vc_after_check.txt): each of the %s boxes that the tours captured'
      ' (the final files: PowerViz 10, AgreeLab 12, DNAMixLR 2, BiNorm3D 1; the earlier files, which differ only in comments: PowerViz 10,'
      ' AgreeLab 12, DNAMixLR 2, BiNorm3D 2) takes the lines the model gives, five at most, and shows its last word' % (m11.group(1) if m11 else '?'),
      bool(m11) and m11.group(3) == 'PASS' and m11.group(1) == m11.group(2) == str(nb) == '51', m11.groups() if m11 else vcs[-300:])
# T12: every box of every program, read from its source and set at its widest (msgbox_static.py), and each that the reading
# lists set again with the widest values its program allows
r12 = subprocess.run([sys.executable, os.path.join(HERE, 'msgbox_static.py')], capture_output=True, text=True, env=dict(os.environ, REPO=ROOT))
tot12 = re.search(r'(\d+) boxes in (\d+) files; (\d+) need more than five lines at their widest', r12.stdout)
flag12 = sorted((f, int(l)) for f, l in re.findall(r'^(\S+) line (\d+), \S+: \d+ lines at its widest', r12.stdout, re.M))
TM = lambda f, c, p: '3-D frame: ' + f + ' ms at 25' + X + '11, ' + c + ' ms at 13' + X + '6.\nCurves frame: ' + p + ' ms.\nOver about 250 ms a drag feels sticky.'
OCT = 'looks for a true mean %s -8,888.888888, so it cannot catch -8,888.888888, and no sample size was worked out.'
RGD = 'x has too few different values for a curve of degree 5, so its x^5 term cannot be told from the others. Nothing was changed.'
REAL12 = {   # (file, line): the widest text the program can give there, and why; or the check that covers it
    ('AgreeLab_beta_ver02.txt', 2033): ('A6,B1: weight 0.000, 5 categories apart. A disagreement this far apart earns 100% of the credit of an exact match.',
                                        'a table of 2 to 6 categories, a weight from 0 to 1 at three decimals'),
    ('AnovaLab_beta_ver01.txt', 3092): ("Dunnett's test here needs a control group with at least 1/100 of all the values: Unattractive has 999 of 99,999.",
                                        'the longest name of a group, a preset\'s Unattractive (a student\'s own groups are D1 to D9), and counts of five digits'),
    ('TDist3D_beta_ver01.txt', 891): (TM('99,999', '99,999', '99,999'), 'frame times of up to 99,999 ms'),
    ('OCLab_beta_ver01.txt', 1475): ('An upper-tail test ' + OCT % 'above', 'means from -10,000 to 10,000, as typed, with up to six decimals'),
    ('OCLab_beta_ver01.txt', 1479): ('A lower-tail test ' + OCT % 'below', 'the same'),
    ('RegressLab_beta_ver01.txt', 1272): (RGD, 'a curve of degree 1 to 5'), ('RegressLab_beta_ver01.txt', 1552): (RGD, 'the same'),
    ('RegressLab_beta_ver01.txt', 1823): (RGD, 'the same'),
    ('SampleLab_beta_ver01.txt', 1654): ('C1 and C2 must hold the same number of entries, from 1 to 1,000: C1 has 99,999 and C2 99,999, so the model was not changed.',
                                         'counts of five digits'),
    ('PowerViz_beta_ver02.txt', 4232): ('T3', ''), ('DNAMixLR_beta_ver02.txt', 3200): ('T4', ''), ('BiNorm3D_beta_ver02.txt', 1259): ('T6', ''),
}
for ln in (1823, 1826, 1834, 2022, 2112):
    REAL12[('DescribeLab_beta_ver01.txt', ln)] = ('D11', 'verify/verify_DescribeLab_beta_ver01.py, D11: every MSGBOX of its source with its numbers at their widest')
bad12 = [(k, len(lines(v[0]))) for k, v in REAL12.items() if v[0] not in ('T3', 'T4', 'T6', 'D11') and len(lines(v[0])) > 5]
covered = all(x in PASS_LABELS for x in ('T3', 'T4', 'T6'))
check('T12 every message box of the fleet and the candidates, read from its source with every number taken as %s (msgbox_static.py:'
      ' %s boxes in %s files): the %s that would then need more than five lines are the 17 this script knows, and each, set again with'
      ' the widest values its program allows, takes five lines at most (AgreeLab\'s weight note, AnovaLab\'s control group, TDist3D\'s'
      ' timing box, OCLab\'s two one-tailed refusals, RegressLab\'s three on a curve\'s degree and SampleLab\'s C1 and C2), or is the'
      ' work of T3, T4 and T6 here (PowerViz, DNAMixLR, BiNorm3D) or of DescribeLab\'s D11 (five)'
      % ('−1.23456789012E-300', tot12.group(1) if tot12 else '?', tot12.group(2) if tot12 else '?', tot12.group(3) if tot12 else '?'),
      bool(tot12) and flag12 == sorted(REAL12) and not bad12 and covered, (flag12, bad12))
print('\n%d checks, %d failed   (%.0f s)' % (PASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
