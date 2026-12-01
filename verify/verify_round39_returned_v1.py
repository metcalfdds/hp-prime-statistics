#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_round39_returned_v1.py -- round 39 (30 Nov 2026): four returned lines in five lines of the Program Catalog's box.

Run from the Program Catalog, the calculator shows what a program returns in a box of five lines, after the program's
name with its label, and drops the rest without a mark (round 38: tools/msgbox_fit_v1.py, returned_lines(), 179 pixels of
the 14-pixel font shown whole, 182 broken).  Round 39 shortens the lines of BayesTree, BurrLab, FitCheck and TrendTest
(verify/round39/make_round39.py builds each beta ver02 from its beta ver01 on main), and renames the pairs of names that
tools/case_scan_v3.py --strict reports in BayesTree and FitCheck.

  T1  THE BUILD.  Each file in programs/ is make_round39.make() of its ver01 on main, character for character; every
      line that differs from ver01 belongs to one of the build's replacements or renames, and the hunks are listed with
      their line numbers (the change notes take them from here).
  T2  THE FILES' CHECKS.  tools/case_scan_v3.py --strict finds nothing in the four files; tools/fleet_names_v2.py finds
      nothing in programs/ and candidates/; tools/screen_text_v1.py passes the four; the gate's records
      (verify/round39/gate_<Name>_beta_ver02.txt) say PASS with the kit's lint at 0 errors; "ver01" stands in comments
      only.
  T3  THE WIDEST LINES.  The code that builds each returned line is taken from the file as it stands and run in the PC
      harness (tools/ppl_run_v3e.py) inside a small routine added to a copy of the program, with every value set to
      the widest text the program can give it (below); every line is set as the Program Catalog's box sets it, and
      none takes more than five lines.  The same is done with ver01's code, to count the lines that were too long.
      Values that a program gives in fixed text (a p-value, "< 0.001") are taken in every form; a number is taken at
      the most digits it can have.  The digits of the 14-pixel font are all 8 pixels wide, so any number with as many
      digits, commas and points is as wide as the one taken.
  T4  THE SAME KEYS.  The monkey of tools/monkey_v1b.py (random keys, taps, menu picks and typed values) runs each
      seed on ver01 and on ver02: every text drawn, every message box, every menu and form, and every Home variable
      at the end must be the same in both (with "ver01" read as "ver02"); each line ver02 returns takes five lines at
      most, and every number in it stands in the line that ver01 returned for the same keys.
  T5  A STUDENT WHO LEAVES AT ONCE.  Esc at the first wait: each program returns a line with no harness warning.

    python3 verify/verify_round39_returned_v1.py [--seeds N] [--only NAME]       (N 150 by default)
"""
import difflib, glob, io, itertools, os, re, signal, subprocess, sys, random, tempfile, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round39')); sys.setrecursionlimit(20000)
args = sys.argv[1:]
SEEDS = int(args[args.index('--seeds') + 1]) if '--seeds' in args else 150
ONLY = args[args.index('--only') + 1] if '--only' in args else None
argv0 = sys.argv; sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
sys.argv = argv0
import ppl_run_v3e as R  # noqa: E402
from msgbox_fit_v1 import returned_lines, px  # noqa: E402
import make_round39 as B  # noqa: E402

NAMES = [n for n in B.PROGRAMS if not ONLY or n == ONLY]
CALL = {'BayesTree': 'BayesTree()', 'BurrLab': 'BurrLab()', 'FitCheck': 'FitCheck()', 'TrendTest': 'TrendTest()'}
FAILS, COUNT = [], [0]


def check(ok, label, detail=''):
    COUNT[0] += 1
    print('  %s  %s%s' % ('PASS' if ok else 'FAIL', label, ('  -- ' + detail) if detail else ''), flush=True)
    if not ok:
        FAILS.append(label)
    return ok


def path02(name):
    return os.path.join(ROOT, 'programs', '%s_beta_ver02.txt' % name)


SRC01 = {n: B.old_source(n) for n in NAMES}
SRC02 = {n: io.open(path02(n), encoding='utf-8').read() for n in NAMES}
TMP = tempfile.mkdtemp(prefix='r39_')


def tmpfile(tag, text):
    p = os.path.join(TMP, tag + '.txt')
    io.open(p, 'w', encoding='utf-8', newline='\n').write(text)
    return p


# ===================================================================== T1
print('T1  THE BUILD: each file is the build of its ver01, and every changed line belongs to the build')
for n in NAMES:
    reps, renames = B.PROGRAMS[n]
    check(B.make(n, SRC01[n]) == SRC02[n], '%s: programs/%s_beta_ver02.txt is make_round39.make() of ver01 on main' % (n, n))
    renamed = SRC01[n]
    for a, b, k, what in renames:
        renamed = B.rename_pattern(a).sub(b, renamed)
    l1 = SRC01[n].split('\n'); lr = renamed.split('\n'); l2 = SRC02[n].split('\n')
    rl = [i + 1 for i in range(len(l1)) if l1[i] != lr[i]]
    if renames:
        print('      renames (%s) change ver01 lines %s, the same line numbers before the first insertion' % (
            ', '.join('%s -> %s' % (a, b) for a, b, k, w in renames), ', '.join(map(str, rl))))
    sm = difflib.SequenceMatcher(None, lr, l2, autojunk=False)
    bad = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        old = '\n'.join(lr[i1:i2]); new = '\n'.join(l2[j1:j2])
        owner = [w for a, b, w in reps if (old in a or a.strip('\n') in old) and (new in b or b.strip('\n') in new)]
        print('      ver02 lines %d-%d (%d) for ver01 lines %d-%d (%d): %s' % (j1 + 1, j2, j2 - j1, i1 + 1, i2, i2 - i1,
                                                                            owner[0] if owner else 'NOT THE BUILD\'S'))
        bad += 0 if owner else 1
    check(bad == 0, '%s: every hunk between ver01 (renamed) and ver02 is one of the build\'s replacements' % n)
    check(len(l2) - len(l1) == sum(b.count('\n') - a.count('\n') for a, b, w in reps),
          '%s: ver02 has %d lines, ver01 %d; the replacements account for the difference' % (n, len(l2), len(l1)))

# ===================================================================== T2
print('\nT2  THE FILES\' CHECKS')
files = [path02(n) for n in NAMES]
r = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), '--strict'] + files, capture_output=True, text=True)
check(r.returncode == 0 and 'CASE' not in r.stdout, 'case_scan_v3 --strict: no two names of one file differ only in case',
      (r.stdout + r.stderr).strip().split('\n')[-1])
fleet = sorted(glob.glob(os.path.join(ROOT, 'programs', '*.txt'))) + sorted(glob.glob(os.path.join(ROOT, 'candidates', '*.txt')))
r = subprocess.run([sys.executable, os.path.join(TOOLS, 'fleet_names_v2.py')] + fleet, capture_output=True, text=True)
last = r.stdout.strip().split('\n')[-1]
check(' 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in last, 'fleet_names_v2 over programs/ and candidates/', last)
r = subprocess.run([sys.executable, os.path.join(TOOLS, 'screen_text_v1.py'), '--quiet'] + files, capture_output=True, text=True)
check(r.returncode == 0, 'screen_text_v1: no place against the rules for a statistic\'s letter',
      (r.stdout + r.stderr).strip().split('\n')[-1][:120])
for n in NAMES:
    g = io.open(os.path.join(HERE, 'round39', 'gate_%s_beta_ver02.txt' % n), encoding='utf-8').read()
    check('RESULT: PASS' in g and 'hp-prime-kit lint: 0 error(s)' in g, '%s: the gate\'s record says PASS, the kit\'s lint 0 errors' % n)
    stray = [i + 1 for i, l in enumerate(SRC02[n].split('\n')) if 'ver01' in l and not l.lstrip().startswith('//')]
    check(not stray, '%s: "ver01" stands only in comments (the header\'s history)' % n, 'lines %s' % stray if stray else '')

# ===================================================================== T3
print('\nT3  THE WIDEST LINES: the code that builds each returned line, run at the widest values')


def block(src, start, end, nth_start=-1):
    """the lines from the line that starts with `start` (the last such line, or the nth) to the next line that
    contains `end`, inclusive"""
    lines = src.split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith(start)]
    assert idx, start
    i = idx[nth_start]
    j = next(k for k in range(i, len(lines)) if end in lines[k])
    return '\n'.join(lines[i:j + 1])


def wrapped(name, ver, src):
    """a copy of the program with a routine that runs the code which builds the returned line"""
    if name == 'BayesTree':
        body = block(src, '  bcS := "";', '+ bcS;')
        w = 'btR39T(ppv, npv, prior, sens, spec, prEf)\nBEGIN\n  LOCAL bcS, xS;\n' + body + '\nEND;\n'
    elif name == 'BurrLab':
        a = block(src, '  buSum := buShort + ', 'buSum := buSum + " ("') if ver == 2 else block(src, '  buSum := buName + ', '" s)";')
        b = block(src, '  IF buFitOK == 1 THEN', 'RETURN "BurrLab: no fit; explorer at C = ')
        w = 'buR39T()\nBEGIN\n' + a + '\n' + b + '\nEND;\n'
    elif name == 'FitCheck':
        w = 'fcR39T()\nBEGIN\n  LOCAL mnS;\n' + block(src, '  mnS := "FitCheck:";', '  RETURN mnS;') + '\nEND;\n'
    else:
        w = 'trR39T()\nBEGIN\n  LOCAL mnS;\n' + block(src, '  IF trHas == 1 THEN', 'RETURN "TrendTest: no table";') + '\nEND;\n'
    return tmpfile('%s_v%d_t3' % (name, ver), src.rstrip('\n') + '\n\n' + w)


def harness(path):
    return R.Harness(path, idle_key=4, home_minus=True, seed=1)


P3 = [0.00001, 0.5678, 0.99999]           # a p-value in each of its forms: "p < 0.0001", "p = 0.5678", "p > 0.9999"


def cases(name, h):
    """every combination of the widest values: yields (label, the call, a dict of file-level values)"""
    if name == 'BayesTree':
        # ppv, npv: any chance ("< 0.001", "0.ddd", "1.000"); prior: 0.0001 to 0.999 (bt_PBad and the clamp after it);
        # sens, spec: 0.01 to 0.999; prEf: the prior of the test shown, any chance; the exact fraction at most 15
        # characters before its commas (DIM(btXP) <= 15), widest as 7 digits over 7 digits.
        for ns, ppv, npv, prior, se, sp, pe, xp in itertools.product(
                [1, 2], [0.0005, 0.954, 0.99999], [0.0005, 0.898, 0.99999], [0.0001, 0.055, 0.999], [0.01, 0.999],
                [0.01, 0.999], [0.0005, 0.572, 0.99999], ['', '9999999/9999999']):
            g = {'btNS': ns, 'btSSe': [0.95], 'btSSp': [0.9], 'btXP': xp}
            g['btXK'] = h.execute('bt_XKey(%r, %r, %r)' % (prior, se, sp))      # the key of these values: xS when btXP holds a fraction
            yield ('ns=%d' % ns, 'btR39T(%r, %r, %r, %r, %r, %r)' % (ppv, npv, prior, se, sp, pe), g, ns)
    elif name == 'BurrLab':
        # C: e^-4 to e^7 (0.0183 to 1,097), K: e^-12 to e^14 (0.000006 to 1,202,604), the edges of the search; S: any
        # scale, to "beyond range"; the fit's time: up to the TICKS counter's wrap (4,294,967.3 s).  After a fit the
        # explorer holds the fit's C, K and S (or K = 50 at the Weibull limit).
        shorts = ['BJS months served', 'Rossi weeks', 'Danish 300', 'Danish 2,156 binned', 'D1']
        names = ['BJS: months served, 41 homicide offenders', 'Rossi: weeks to re-arrest, the 114 re-arrested',
                 'Danish fire losses: 300 of 2,156, excess over 1M DKK', 'Danish fire losses: all 2,156 in 60 log bins',
                 'My data: D1 (n = 5,000)']
        for k, (sh, nm) in enumerate(zip(shorts, names)):
            for c, kk, s, t, eng in itertools.product([0.0183, 1096.63], [0.000006, 1202604.28],
                                                      [0.00001, 999999999, 999999999999, 2e12],
                                                      [0.6, 9999.9, 10000.0, 4294967.3],
                                                      ['MicroPython 1.9.4', 'PPL (Python unavailable)']):
                g = {'buShort': sh, 'buName': nm, 'buFC': c, 'buFK': kk, 'buFS': s, 'buTFit': t, 'buFitOK': 1,
                     'buFLL': -7060.9, 'buFAIC': 14127.79, 'BU_ENGINE': eng}
                yield ('fit', 'buR39T()', g, 'fit')
        for c, kk, s in itertools.product([1096.63, 50], [1202604.28, 50], [0.00001, 999999999999, 2e12]):
            yield ('no fit', 'buR39T()', {'buFitOK': 0, 'buC': c, 'buK': kk, 'buS': s}, 'no fit')
    elif name == 'FitCheck':
        h.execute('fc_PreCrim()')                           # crimtab, the one sample in bins: its skewness, kurtosis
        skw, kur = h.globals_['fcSkw'], h.globals_['fcKur']
        print('      crimtab (the one sample in bins): skewness %.4f, excess kurtosis %.4f' % (skw, kur))
        for hf, hn, bn, dx, ht, df, bd, x2, p1, p2, p3 in itertools.product(
                [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 9999], [0, 1], [999999999999, 1.5e15], P3, P3, P3):
            g = {'fcHasF': hf, 'fcHasN': hn, 'fcBin': bn, 'fcDxOK': dx, 'fcHasT': ht, 'fcDF': df, 'fcBad': bd,
                 'fcX2': x2, 'fcP': p1, 'fcW': 0.9876, 'fcPW': p2, 'fcDxI': 2, 'fcDxJ': 3, 'fcDxRL': 0.999,
                 'fcDxRH': 0.5, 'fcDxP': p3 / 2, 'fcTp2': p3, 'fcSkw': skw, 'fcKur': kur}
            yield ('F%d N%d B%d D%d T%d' % (hf, hn, bn, dx, ht), 'fcR39T()', g, (hf, hn, bn, dx, ht))
    else:
        # a level's total is at most 99,999 and there are 2 to 6 levels, so N <= 599,994, and both chi-squares are at
        # most N: any of them has at most 6 digits before the point, as 999,999.9999 has
        for has, x2t, x2p, pt, k, sc, ed in itertools.product([0, 1], [999999.9999, 0.5], [999999.9999], [0.00001, 0.5678, 1.0],
                                                             [2, 6], [0, 1, 2, 3], [0, 1]):
            g = {'trHas': has, 'trX2T': x2t, 'trX2P': x2p, 'trPT': pt, 'trK': k, 'trScM': sc, 'trEdit': ed}
            yield ('scores %d edited %d' % (sc, ed), 'trR39T()', g, (sc > 0 or ed == 1))


T3RES = {}
for n in NAMES:
    for ver in (1, 2):
        src = SRC01[n] if ver == 1 else SRC02[n]
        h = harness(wrapped(n, ver, src))
        label = '%s_beta_ver0%d' % (n, ver)
        most, over, sign, seen, widest = 0, 0, 0, 0, 0
        overs = {}
        for tag, call, g, key in cases(n, h):
            h.globals_.update(g)
            t = h.execute(call)
            assert isinstance(t, str), (n, call, t)
            if 'ᴇ' in t:      # the scientific form: its E glyph was not measured; set it at the widest glyph's width
                t2 = t.replace('ᴇ', 'W')
            else:
                t2 = t
            ls = returned_lines(label, t2)
            seen += 1
            most = max(most, len(ls)); widest = max(widest, max(px(l) for l in ls))
            if len(ls) > 5:
                over += 1; overs.setdefault(key, (len(ls), t))
            if any(l[-1:] in '<>' for l in ls):
                sign += 1
        T3RES[(n, ver)] = (seen, most, over, sign)
        print('      %-22s %5d lines set: at most %d lines; %d over five; %d with "<" or ">" at the end of a line; widest line %d px' % (
            label, seen, most, over, sign, widest))
        for key, (k, t) in list(overs.items())[:3]:
            print('        %d lines: %s' % (k, t[:150]))
    check(T3RES[(n, 2)][1] <= 5, '%s: ver02 sets every widest line in five lines or fewer' % n,
          'at most %d lines' % T3RES[(n, 2)][1])
    check(T3RES[(n, 1)][2] > 0, '%s: ver01\'s code, at the same values, needed more than five lines (what round 39 fixes)' % n,
          '%d of %d' % (T3RES[(n, 1)][2], T3RES[(n, 1)][0]))

# ===================================================================== T4 / T5
print('\nT4  THE SAME KEYS on ver01 and ver02 (%d seeds a program, 7000 and up), and T5, Esc at the first wait' % SEEDS)
NUM = re.compile(r'(?<![A-Za-z_\d.,])[+\-−]?\d+(?:,\d{3})*(?:\.\d+)?(?![A-Za-z_\d])')   # a number with its commas, and not the comma after it
EXPORTS = {}
for n in NAMES:
    ex = set()
    for m in re.finditer(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*,\s*[A-Za-z_][A-Za-z0-9_]*)*)\s*(?:;|:=)', SRC02[n], re.M):
        ex.update(x.strip() for x in m.group(1).split(','))
    EXPORTS[n] = sorted(ex)


def norm(x):
    return x.replace('ver01', 'ver02') if isinstance(x, str) else x


def record(h):
    texts = [(norm(t.text), t.x, t.y) for t in h.texts]
    boxes = [norm(m.text) for m in h.msgboxes]
    dialogs = [repr(d) for d in h.dialogs]
    return texts, boxes, [norm(d) for d in dialogs]


def run(path, seed, exports, seconds=60):
    rng = random.Random(seed)
    app, kind = M.random_lists(rng)
    h = M.Monkey(path, rng, app, 150)
    for k in range(10):
        h.globals_.setdefault('M%d' % k, R.interp.Matrix([[0.0]]))
    m1, mkind = M.random_matrix(seed)
    if m1 is not None:
        h.globals_['M1'] = m1
    signal.signal(signal.SIGALRM, M._alarm); signal.alarm(seconds)
    err = None
    try:
        h.execute(CALL[os.path.basename(path).split('_beta_')[0]])
    except BaseException as e:      # noqa: B902 -- a run that does not end is compared as it stands
        err = type(e).__name__
    finally:
        signal.alarm(0)
    home = {k: repr(h.globals_.get(k)) for k in exports}
    return h.result, record(h), home, err


for n in NAMES:
    p1 = tmpfile('%s_beta_ver01' % n, SRC01[n]); p2 = path02(n)
    # T5
    hq = R.Harness(p2, idle_key=4, home_minus=True, seed=1)
    rq = hq.execute(CALL[n])
    check(isinstance(rq, str) and not hq.warnings and len(returned_lines('%s_beta_ver02' % n, rq)) <= 5,
          '%s: Esc at the first wait returns "%s" with no harness warning' % (n, rq), '; '.join(hq.warnings)[:150])
    same, diff_runs, changed, over, missing, errs = 0, [], 0, 0, [], 0
    t0 = time.time()
    examples = []
    for s in range(7000, 7000 + SEEDS):
        a = run(p1, s, EXPORTS[n]); b = run(p2, s, EXPORTS[n])
        if a[3] or b[3]:
            errs += 1
        if a[1] != b[1] or a[2] != b[2] or (a[3] != b[3]):
            diff_runs.append(s)
            continue
        same += 1
        r1, r2 = a[0], b[0]
        if isinstance(r2, str):
            if len(returned_lines('%s_beta_ver02' % n, r2)) > 5:
                over += 1
            if r1 != norm(r2) and r1 != r2:
                changed += 1
                nums1 = set(NUM.findall(r1 or ''))
                lost = [x for x in NUM.findall(r2) if x not in nums1]
                if lost:
                    missing.append((s, lost, r1, r2))
                if len(examples) < 2:
                    examples.append((s, r1, r2))
    print('      %s: %d seeds in %.0f s; %d runs the same in both, %d not; %d returned a new line; %d runs stopped (the same in both)' % (
        n, SEEDS, time.time() - t0, same, len(diff_runs), changed, errs))
    for s, r1, r2 in examples:
        print('        seed %d  ver01: %s\n                    ver02: %s' % (s, r1, r2))
    check(not diff_runs, '%s: every seed drew the same texts, boxes, menus and forms and left the same Home variables (%d names) in both' % (
        n, len(EXPORTS[n])), 'seeds %s' % diff_runs[:8] if diff_runs else '')
    check(over == 0, '%s: every line ver02 returned takes five lines or fewer' % n)
    check(not missing, '%s: every number in ver02\'s line stands in ver01\'s line for the same keys' % n,
          '; '.join('seed %d: %s' % (s, l) for s, l, a1, a2 in missing[:3]))

print('\n%d checks, %d failed%s' % (COUNT[0], len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
