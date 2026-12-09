#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_FDAES_beta_ver01.py -- round 45 (1 Dec 2026): FDAES joins the Statisticles as a candidate.

Roger, 1 Dec 2026, 21:41: "yes please add FDAES" (the plan for the second volume of the Statisticles books names FDAES for
its Chapter 12).  programs/FDAES_beta_ver01.txt is FDAES v3.9d (extras/fdaes/) with the fleet's rules that came after
v3.9d, made by verify/round45/make_fdaes.py with exact replacements.  FDAES's arithmetic, tables, pages and dialogs are
v3.9d's, whose own checks (verify_FDAES_v3.9b.py, 3,212 checks, kept in extras/fdaes/ with its output; v3.9c and v3.9d
changed glyphs, one menu item and the forms' fields, each recorded in their change notes) still hold, because no line of
its code changed but the ones that T1 lists.  This script checks what the round changed, and that nothing else did:

  T1  THE BUILD.  The candidate is make_fdaes.py's output character for character; every line that differs from v3.9d
      is one of the build's replacements, and reading each replacement back gives v3.9d exactly.
  T2  THE FILE'S CHECKS.  The gate's record says PASS with the kit's lint at 0 errors; case_scan_v3 --strict finds
      nothing; fleet_names_v2 finds nothing in programs/ and candidates/; screen_text_v1 passes; no message box needs
      more than five lines at its widest (verify/round29/msgbox_static.py); the book's four Home settings are the first
      statement of FDAES() (round 18's test T2) and the pragma is the first line (T3); every menu item of a CHOOSE with a
      written list has at most 30 characters and every menu title at most 31; the line that FDAES returns, set as the
      Program Catalog's box sets it, needs at most five lines at the program's widest values (round 38).
  T3  THE CHANGED SCREEN LINES.  Each changed text is drawn by the generic walk of tools/text_overlap_v1.py on the new
      file and fits its page at the Virtual Calculator's glyph widths; the walk of the new file finds no collision,
      straddle or overrun that the walk of v3.9d does not find.
  T4  THE SAME KEYS.  The monkey of tools/monkey_v1b.py runs each seed on v3.9d and on the candidate: every text drawn,
      every message box, every menu and form and the returned line must be the same in both, once the candidate's
      changed words are read back as v3.9d's.
  T5  THE MONKEY.  verify/monkey_FDAES_beta_ver01_output.txt: 1,000 runs with --lists, every run OK.
  Z   THE CHECKED FILE.  verify/round72/checked/FDAES_beta_ver01_checked.zip holds the candidate's source and a compiled block.

    python3 verify/verify_FDAES_beta_ver01.py [--seeds N]        (N 60 by default)
"""
import difflib, io, json, os, random, re, signal, subprocess, sys, tempfile, time, warnings, zipfile
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round45')); sys.path.insert(0, os.environ['HPKIT'])
sys.setrecursionlimit(20000)
args = sys.argv[1:]
SEEDS = int(args[args.index('--seeds') + 1]) if '--seeds' in args else 60
argv0 = sys.argv; sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
sys.argv = argv0
import ppl_run_v3e as R  # noqa: E402
import make_fdaes as B  # noqa: E402
import msgbox_fit_v1 as MF  # noqa: E402
os.chdir(ROOT)
GW = json.load(open(os.path.join(HERE, 'round11', 'glyph_widths_vc.json')))
FAILS, COUNT = [], [0]
OLDP = os.path.join('extras', 'fdaes', 'FDAES_v3.9d.txt')
NEWP = os.path.join('programs', 'FDAES_beta_ver01.txt')
OLD = io.open(OLDP, encoding='utf-8', newline='').read()
NEW = io.open(NEWP, encoding='utf-8', newline='').read()


def check(ok, label, detail=''):
    COUNT[0] += 1
    print('  %s  %s%s' % ('PASS' if ok else 'FAIL', label, ('  -- ' + str(detail)[:700]) if detail else ''), flush=True)
    if not ok:
        FAILS.append(label)
    return ok


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


# the screen texts that the build changed: new -> old
SCREEN = [('FDAES beta ver01 has run on a test', 'FDAES v3.9d has run on a PC test'),
          ('harness and the Virtual Calculator', 'harness only; it has not been'),
          ('only; not validated on casework.', 'validated on casework.'),
          ('ABOUT FDAES beta ver01', 'ABOUT FDAES v3.9d'), ('FDAES beta ver01', 'FDAES v3.9d')]
COMMAS = ['2,523', '1,265', '1,258', '2,116', '1,029', '1,087', '9,002', '4,480', '4,522']


def back(x):
    """a text of the new file read back as v3.9d's"""
    if not isinstance(x, str):
        return x
    for a, b in SCREEN:
        x = x.replace(a, b)
    for c in COMMAS:
        x = x.replace(c, c.replace(',', ''))
    return x


# ===================================================================== T1
print('T1  THE BUILD')
check(NEW == B.build(), 'the candidate is make_fdaes.py\'s output, character for character')
rev = NEW
i = rev.index('EXPORT FDAES()'); j = rev.index('END;  // EXPORT FDAES', i)
body = rev[i:j]
for a, b in reversed(B.RENAME):
    body = re.sub(r'\b%s\b' % b, a, body)
rev = rev[:i] + body + rev[j:]
for a, b, n in reversed(B.R):
    check(rev.count(b) == n, '  the replacement is in the candidate %d time%s: %r' % (n, '' if n == 1 else 's', b.strip()[:70]))
    rev = rev.replace(b, a)
check(rev == OLD, 'reading every replacement back gives v3.9d exactly')
ol, nl = OLD.split('\n'), NEW.split('\n')
hunks = [g for g in difflib.SequenceMatcher(None, ol, nl, autojunk=False).get_opcodes() if g[0] != 'equal']
print('      %d hunks; v3.9d %d lines, beta ver01 %d lines:' % (len(hunks), len(ol), len(nl)))
for tag, i1, i2, j1, j2 in hunks:
    print('        %s v3.9d %d-%d -> beta ver01 %d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))

# ===================================================================== T2
print('\nT2  THE FILE\'S CHECKS')
g = io.open(os.path.join(HERE, 'round45', 'gate_FDAES_beta_ver01.txt'), encoding='utf-8').read()
check('RESULT: PASS' in g and 'hp-prime-kit lint: 0 error(s)' in g, 'the gate\'s record: PASS, the kit\'s lint 0 errors')
r = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), '--strict', NEWP], capture_output=True, text=True)
check(r.returncode == 0 and 'CASE' not in r.stdout, 'case_scan_v3 --strict: nothing', r.stdout.strip().split('\n')[-1])
r = subprocess.run([sys.executable, os.path.join(TOOLS, 'fleet_names_v2.py')] + sorted(
    [os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')] +
    [os.path.join('candidates', f) for f in os.listdir('candidates') if f.endswith('.txt')]), capture_output=True, text=True)
last = r.stdout.strip().split('\n')[-1]
check(' 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in last, 'fleet_names_v2 over programs/ and candidates/', last)
r = subprocess.run([sys.executable, os.path.join(TOOLS, 'screen_text_v1.py'), NEWP], capture_output=True, text=True)
check('places against the rules: 0' in r.stdout, 'screen_text_v1', r.stdout.strip().split('\n')[-1])
r = subprocess.run([sys.executable, os.path.join(HERE, 'round29', 'msgbox_static.py'), NEWP], capture_output=True, text=True)
check('0 need more than five lines' in r.stdout, 'every message box in five lines at its widest', r.stdout.strip().split('\n')[-1])
LINE = B.LINE
NL = NEW.split('\n'); k = NL.index('EXPORT FDAES()') + 1
while NL[k].strip() != 'BEGIN':
    k += 1
k += 1
while True:
    code = NL[k].split('//')[0].strip()
    if code == '':
        k += 1
    elif re.match(r'LOCAL\b', code):
        while not NL[k].split('//')[0].rstrip().endswith(';'):
            k += 1
        k += 1
    else:
        break
check(NL[k].strip() == LINE, 'the four Home settings are the first statement of FDAES() (line %d)' % (k + 1))
check(bool(re.match(r'#pragma mode\(\s*separator\(\.,;\) integer\(h32\)\s*\)\n', NEW)), 'the first line is the pragma line')


def split_top(a):
    out, cur, d, q = [], '', 0, False
    for c in a:
        if c == '"': q = not q
        if not q:
            if c in '({[': d += 1
            elif c in ')}]': d -= 1
            elif c == ',' and d == 0:
                out.append(cur); cur = ''; continue
        cur += c
    out.append(cur)
    return [x.strip() for x in out]


def call_args(s, at):
    d, q, j = 0, False, at
    while True:
        c = s[j]
        if c == '"': q = not q
        if not q:
            if c == '(': d += 1
            elif c == ')':
                d -= 1
                if d == 0: return s[at + 1:j]
        j += 1


def strval(e):
    """the text of a string expression made of literals and CHAR(n), or None"""
    e = e.strip()
    while e.startswith('(') and e.endswith(')') and len(split_top(e[1:-1])) == 1:
        e = e[1:-1].strip()
    out = ''
    for part in re.split(r'\+(?=(?:[^"]*"[^"]*")*[^"]*$)', e):
        part = part.strip()
        m = re.fullmatch(r'"([^"]*)"', part); c = re.fullmatch(r'CHAR\((\d+)\)', part)
        if m: out += m.group(1)
        elif c: out += chr(int(c.group(1)))
        else: return None
    return out


items, titles, calls, open_, longi, longt = 0, 0, 0, 0, [], []
for m in re.finditer(r'\bCHOOSE\s*\(', NEW):
    ln = NEW.count('\n', 0, m.start()) + 1
    if NEW[NEW.rfind('\n', 0, m.start()) + 1:m.start()].lstrip().startswith('//'):
        continue
    calls += 1
    a = split_top(call_args(NEW, m.end() - 1))
    t = strval(a[1]) if len(a) > 1 else None
    if t is None:
        open_ += 1
    else:
        titles += 1
        if len(t) > 31: longt.append((ln, t))
    its = split_top(a[2][1:-1]) if len(a) == 3 and a[2].startswith('{') else a[2:]
    for it in its:
        v = strval(it)
        if v is None:
            open_ += 1
            continue
        items += 1
        if len(v) > 30: longi.append((ln, v))
check(not longi and not longt, 'menus, read from the source: %d CHOOSE calls; %d items at most 30 characters, %d titles at most '
      '31 (%d titles or items are worked out as it runs: T4 reads those)' % (calls, items, titles, open_), (longi + longt)[:4])
# the returned line at the program's widest: fdF1 of an age (one decimal, up to 110), fdF2 of an SD (two), the upper
# end of the interval (fdUpEnd: a number, or "> 110"), and the P part ("< 0.1", a percent, "> 99.9")
worst = 0
for age in ('0.0', '9.9', '99.9', '110.0'):
    for sd in ('0.01', '9.99', '99.99'):
        for lo in ('0.0', '99.9', '110.0'):
            for hi in ('9.9', '99.9', '110.0', '> 110'):
                for pp in (' < 0.1', ' = 50.0', ' = 99.9', ' > 99.9'):
                    t = ('FDAES (teaching aid; not for legal use): age %s yr, SD %s yr, 95%% CI [%s, %s], P(age %s 18)%s%%'
                         % (age, sd, lo, hi, chr(8805), pp))
                    worst = max(worst, len(MF.returned_lines('FDAES_beta_ver01', t)))
none = len(MF.returned_lines('FDAES_beta_ver01', 'FDAES (teaching aid; not for legal use): no estimate'))
check(worst <= 5 and none <= 5, 'the returned line in the Program Catalog\'s box: at most %d lines at its widest values, %d '
      'with no estimate (round 38: five lines show)' % (worst, none))
check(re.search(r'RETURN "FDAES \(teaching aid; not for legal use\): age " \+ fdF1\(pmu\)', NEW) is not None and
      NEW.count('RETURN "FDAES (teaching aid; not for legal use): no estimate";') == 1,
      'the two returned lines are the ones set above')

# ===================================================================== T3
print('\nT3  THE CHANGED SCREEN LINES (the generic walks, /tmp/r45/walk_new.json and walk_old.json)')
WN = json.load(open('/tmp/r45/walk_new.json')); WO = json.load(open('/tmp/r45/walk_old.json'))


def texts(w, name):
    out = set()
    for key, v in w['raw'][name]['screens'].items():
        for it in v[2]['items']:
            if 'text' in it:
                out.add((it['text'], int(it.get('font', 1)), it['x']))
    return out


TN = texts(WN, 'FDAES_beta_ver01.txt'); TO = texts(WO, 'FDAES_v3.9d.txt')
drawn = {t for t, f, x in TN}
for s_, o_ in SCREEN:
    hits = [(f, x) for t, f, x in TN if t == s_]
    check(bool(hits), 'drawn on a page of the new file: "%s"' % s_)
    for f, x in sorted(set(hits)):
        check(x + px(s_, f) <= 314, '  and it fits: %.0f px at font %d from x = %.0f (the page ends at 314)' % (px(s_, f), f, x))
cl = sorted({(t, f, x) for t, f, x in TN if any(c in t for c in COMMAS)})
check(len({c for c in COMMAS if any(c in t for t, f, x in cl)}) == len(COMMAS),
      'each of the nine counts is drawn with its comma on a help page (%d lines)' % len(cl), [t for t, f, x in cl])
for t, f, x in cl:
    check(x + px(t, f) <= 314, '  fits: %.0f px at font %d from x = %.0f: "%s"' % (px(t, f), f, x, t))


def counts(w, name):
    f = w['results'][name]['findings']
    return {'overlaps (firm)': sum(1 for c in f['collisions'] if c['severity'] == 'overlap' and c['firm']),
            'tight rows': sum(1 for c in f['collisions'] if c['severity'] != 'overlap'),
            'straddles (firm)': sum(1 for c in f['straddles'] if c['firm']),
            'overruns (firm)': sum(1 for c in f['overruns'] if c['firm']),
            'screens': '%d/%d' % (f['screens_distinct'], f['screens_total'])}


cn, co = counts(WN, 'FDAES_beta_ver01.txt'), counts(WO, 'FDAES_v3.9d.txt')
print('      the new file: %s' % cn); print('      v3.9d:        %s' % co)
check(cn['overlaps (firm)'] == 0 and cn['straddles (firm)'] == 0 and cn['overruns (firm)'] == 0,
      'the walk of the new file finds no firm overlap, straddle or overrun')
check(cn == co, 'and finds what the walk of v3.9d finds, no more (its tight rows, 14 px apart at font 2 and 11 px at font 1, '
      'are v3.9d\'s own)')
olds = {back(t) for t in drawn}; oldd = {t for t, f, x in TO}
check(olds == oldd, 'every text the new walk drew, read back, is a text the v3.9d walk drew, and the other way round',
      sorted(olds ^ oldd)[:6])

# ===================================================================== T4
print('\nT4  THE SAME KEYS on v3.9d and the candidate (%d seeds, 4500 and up)' % SEEDS)
TMP = tempfile.mkdtemp(prefix='r45_')


def record(h):
    return ([(back(t.text), t.x, t.y) for t in h.texts], [back(m.text) for m in h.msgboxes],
            [back(repr(d)) for d in h.dialogs])


def run(path, seed, seconds=60):
    rng = random.Random(seed)
    app, kind = M.random_lists(rng)
    h = M.Monkey(path, rng, app, 150)
    for kk in range(10):
        h.globals_.setdefault('M%d' % kk, R.interp.Matrix([[0.0]]))
    m1, mkind = M.random_matrix(seed)
    if m1 is not None:
        h.globals_['M1'] = m1
    signal.signal(signal.SIGALRM, M._alarm); signal.alarm(seconds)
    err = None
    try:
        h.execute('FDAES()')
    except BaseException as e:      # noqa: B902
        err = type(e).__name__
    finally:
        signal.alarm(0)
    menus = {(d.title, tuple(d.items)) for d in h.dialogs if type(d).__name__ == 'Choose'}
    return back(h.result), record(h), err, menus


same, diff_runs, errs, t0, MENUS = 0, [], 0, time.time(), set()
for s in range(4500, 4500 + SEEDS):
    a = run(OLDP, s); b = run(NEWP, s)
    MENUS |= b[3]
    if a[2] or b[2]:
        errs += 1
    if a != b:
        diff_runs.append(s)
        continue
    same += 1
print('      %d seeds in %.0f s; %d the same in both, %d not; %d stopped (the same in both)' % (
    SEEDS, time.time() - t0, same, len(diff_runs), errs))
check(not diff_runs, 'every seed drew the same texts, boxes, menus and forms and returned the same line in both',
      'seeds %s' % diff_runs[:8] if diff_runs else '')
longi = sorted({(t, it) for t, its in MENUS for it in its if isinstance(it, str) and len(it) > 30})
longt = sorted({t for t, its in MENUS if isinstance(t, str) and len(t) > 31})
check(not longi and not longt, 'the %d menus these seeds opened in the candidate: every item at most 30 characters, every '
      'title at most 31' % len(MENUS), (longi + longt)[:6])

# ===================================================================== T5
print('\nT5  THE MONKEY')
mo = io.open(os.path.join(HERE, 'monkey_FDAES_beta_ver01_output.txt'), encoding='utf-8').read()
check(re.search(r'1000 runs', mo) is not None and re.search(r'OK\s+1000\b', mo) is not None,
      'tools/monkey_v1b.py --lists: 1,000 runs, every run OK', mo.strip().split('\n')[:3])

# ===================================================================== Z
print('\nZ   THE CHECKED FILE')
zp = os.path.join('verify', 'round72', 'checked', 'FDAES_beta_ver01_checked.zip')
if not os.path.exists(zp):
    check(False, 'verify/round72/checked/FDAES_beta_ver01_checked.zip exists')
else:
    from hpkit import program as kitprog  # noqa: E402
    z = zipfile.ZipFile(zp); data = z.read('FDAES_beta_ver01.hpprgm')
    text, _, st, en = kitprog.read(data)
    check(kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(NEW).rstrip(),
          'the checked file holds the candidate\'s source, character for character')
    check(kitprog.has_compiled_block(data, st), 'and a compiled block (it was Checked)')

print('\n%d checks, %d failed%s' % (COUNT[0], len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
