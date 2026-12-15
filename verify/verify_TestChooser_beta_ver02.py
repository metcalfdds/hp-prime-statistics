#!/usr/bin/env python3
"""verify_TestChooser_beta_ver02.py -- checks TestChooser beta ver02 (14 Dec 2026, round 87): the two t-test pages name
TTestLabG, the general t-test program of the book's Volume I, where beta ver01 named TTestLab, the advanced one, which goes
to Volume III (Roger, 14 Dec 2026), and the page of test 10 names ChiTable, of Volume I, before EpiStats, of Volume IV.
The script is verify_TestChooser_beta2c.py's, which checked the change that brought
TTestLab in (31 Oct 2026), turned round; its arithmetic and dialog checks are verify_TestChooser_beta2a.py's, which ran on
the logic that no version since has touched.

  B  the build: verify/round87/make_testchooser_ver02.py, run on beta ver01 (git), gives this file byte for byte.
  1  the details pages of tests 1, 3 and 10, as drawn: the new lines, at their places and in their colours.
  2  every details line of all 24 tests fits its box (296 px at font 1, measured with the glyph widths of the Virtual
     Calculator); the widest is the 209 px that the comment above tcDetail now gives.
  3  nothing else changed: the routines that differ (tcDetail only), the code lines that differ (three strings), the
     hatched cells, the header (label, note, status line, credit, comment).
  4  the words: no screen of beta ver02 names TTestLab; test 10's names ChiTable first; none says "chance" or "share";
     no glyph is new.
  5  TTestLabG does what the two pages say: the pooled and the separate-variances t, and pairs in D1 and D2; and
     ChiTable gives what test 10 asks: the relative risk and the odds ratio with their 95% intervals.
  6  the layout: text_overlap_v1 over the 24 details pages of both versions: no new firm finding.
  7  the monkey: 300 random runs of beta ver02 all end OK.  (The three strings are data that tcDetail returns: sections
     1 and 3 show that every other line drawn and every other line of code is beta ver01's.)
  8  the files' checks: the gate's record (verify/round87/gate_TestChooser_beta_ver02.txt) says PASS with the kit's
     lint at 0 errors; case_scan_v3 says of beta ver02 what it says of beta ver01; fleet_names_v2 finds nothing in
     programs/; screen_text_v1 passes.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source.
Run from the repository's root or from verify/.   python3 verify/verify_TestChooser_beta_ver02.py [RUNS=300]
"""
import difflib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import warnings
import zipfile

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(REPO, 'verify', 'round81'))
from ppl_run_v3e import Harness  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import text_overlap_v1 as OV  # noqa: E402
from fit import width  # noqa: E402

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
NAME, OLDNAME = 'TestChooser_beta_ver02', 'TestChooser_beta_ver01'
NEW = os.path.join('programs', NAME + '.txt')
SN = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok:
        NPASS[0] += 1
    else:
        FAIL.append(name)


def from_git(rel):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', rel], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is not in git' % rel)


TMP = tempfile.mkdtemp(prefix='r87_')
OLD = os.path.join(TMP, OLDNAME + '.txt')
SO = from_git('programs/%s.txt' % OLDNAME)
io.open(OLD, 'w', encoding='utf-8', newline='').write(SO)

print('=== B. the build')
r = subprocess.run([sys.executable, os.path.join('verify', 'round87', 'make_testchooser_ver02.py'), '--check'],
                   capture_output=True, text=True)
check('verify/round87/make_testchooser_ver02.py, run on beta ver01, gives %s byte for byte' % NEW, r.returncode == 0,
      r.stdout + r.stderr)

OV.install()


def details(path, i):
    h = Harness(path, strict=False, cas='fail', stall_limit=30000, idle_key=4)
    h.call('tcInit')
    h.reset_records()
    h.call('tcDetails', float(i), 1.0, 1.0)
    return h.pages[0]


Y = {1: 55, 2: 81, 3: 119, 4: 145, 5: 171}
WANT = {(1, 3): 'Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂.', (1, 4): 'Also T-Int: μ₁ - μ₂ for the difference.',
        (3, 3): 'Fleet: TTestLabG, pairs in D1 and D2.', (3, 4): 'Or Inference > T-Test: 1 μ, diffs, μ₀ = 0.',
        (10, 3): 'Fleet: ChiTable; EpiStats > Risk; Inference χ².', (10, 4): 'Ordered exposure levels?  TrendTest.'}
WAS = {(1, 3): 'Fleet: TTestLab.  Inference: T-Test μ₁-μ₂.', (3, 3): 'Fleet: TTestLab, pairs in D1 and D2.',
       (10, 3): 'Fleet: EpiStats > Risk; Inference χ².'}
got, old_got, widest, over = {}, {}, (0, ''), []
for i in range(1, 25):
    for path, into in ((NEW, got), (OLD, old_got)):
        pg = details(path, i)
        for t in pg.texts:
            if round(t.x) != 14:
                continue
            for ln, y in Y.items():
                if round(t.y) == y:
                    into[(i, ln)] = (t.text, t.hex)
            if path == NEW:
                w = width(t.text, 1)
                if w > widest[0]:
                    widest = (w, t.text)
                if w > 296:
                    over.append((i, t.text, w))
print('=== 1. the new lines, as drawn')
for k, v in WANT.items():
    g = got.get(k, (None, None))
    check('details page of test %d, line %d (y %d) reads %r' % (k[0], k[1], Y[k[1]], v), g[0] == v, g)
for k, v in WAS.items():
    check('beta ver01 drew %r there' % v, old_got.get(k, (None,))[0] == v, old_got.get(k))
check('the "On the Prime" lines are blue, as before (%s), and the "Afterwards" lines magenta (%s)'
      % (got[(1, 3)][1], got[(1, 4)][1]),
      got[(1, 3)][1] == old_got[(1, 3)][1] == got[(5, 3)][1] and got[(1, 4)][1] == old_got[(1, 4)][1])
same_rest = [k for k in old_got if k not in WAS and old_got[k] != got.get(k)]
check('every other line of the 24 pages is drawn as beta ver01 drew it (%d lines)' % len(old_got), not same_rest, same_rest)

print('=== 2. every details line fits')
check('all 24 details pages: every line inside its box of 296 px at font 1 (the widest: %d px, %r)' % widest,
      not over, over)
check('the comment above tcDetail gives the widest line, 209 px', widest[0] == 209 and
      '// Each line fits its box, 296 px at font 1 from x = 14: the widest is\n// 209 px' in SN.replace('\r\n', '\n'))


def routines(src):
    out, name, buf = {}, None, []
    for ln in src.split('\n'):
        code = ln.split('//')[0].rstrip() if not ln.strip().startswith('//') else ''
        m = re.match(r'^(?:EXPORT\s+)?(\w+)\s*\(', code)
        if m and not code.endswith(';'):
            if name:
                out[name] = '\n'.join(buf)
            name, buf = m.group(1), []
        if name and code:
            buf.append(code)
    if name:
        out[name] = '\n'.join(buf)
    return out


print('=== 3. nothing else changed')
rn, ro = routines(SN), routines(SO)
diff_r = sorted(k for k in set(rn) | set(ro) if rn.get(k) != ro.get(k))
check('the routines that differ from beta ver01: %s (want tcDetail only); %d routines' % (diff_r, len(rn)),
      diff_r == ['tcDetail'] and set(rn) == set(ro))
cn = [ln.split('//')[0] for ln in SN.split('\n') if not ln.strip().startswith('//')]
co = [ln.split('//')[0] for ln in SO.split('\n') if not ln.strip().startswith('//')]
ch = [d for d in difflib.unified_diff(co, cn, lineterm='', n=0) if d[:1] in '+-' and d[:3] not in ('+++', '---')]
want_ch = ['-      "Fleet: TTestLab.  Inference: T-Test μ₁-μ₂.",', '-      "Fleet: TTestLab, pairs in D1 and D2.",',
           '-      "Fleet: EpiStats > Risk; Inference χ².",',
           '+      "Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂.",', '+      "Fleet: TTestLabG, pairs in D1 and D2.",',
           '+      "Fleet: ChiTable; EpiStats > Risk; Inference χ².",']
check('the code lines that changed are the three strings, and only they', sorted(x.rstrip() for x in ch) == sorted(want_ch), ch)
hn = Harness(NEW, strict=False, cas='fail')
hn.call('tcInit')
ho = Harness(OLD, strict=False, cas='fail')
ho.call('tcInit')
check('tcNotP (the hatched cells) is beta ver01\'s', hn.globals_['tcNotP'] == ho.globals_['tcNotP'])
cm_old = [d for d in difflib.unified_diff(SO.split('\n'), SN.split('\n'), lineterm='', n=0)
          if d[:1] in '+-' and d[:3] not in ('+++', '---') and d[1:].strip().startswith('//')]
check('the header names beta ver02 and has its note, its status line and the credit; the comment above tcDetail gives '
      'the measure in pixels',
      '// TESTCHOOSER - beta ver02\n' in SN.replace('\r\n', '\n') and '// beta ver02 (14 Dec 2026): Round 87:' in SN and
      'Checked on the HP Prime Virtual Calculator' in SN and 'Claude Opus 5.5 (Anthropic), October to' in SN and
      '// Each line is at most 42 characters' not in SN)
cm = [d for d in difflib.unified_diff(SO.split('\n'), SN.split('\n'), lineterm='', n=0)
      if d[:1] in '+-' and d[:3] not in ('+++', '---') and not d[1:].strip().startswith('//')]
check('every line that changed but the three strings is a comment', sorted(x.rstrip() for x in cm) == sorted(want_ch), cm)
lines_changed = sum(1 for d in difflib.unified_diff(SO.split('\n'), SN.split('\n'), lineterm='', n=0)
                    if d[:1] in '+-' and d[:3] not in ('+++', '---'))
print('     (%d lines differ in all, comments included; the change note lists them)' % lines_changed)


def screen_strings(src):
    out = []
    for ln in src.split('\n'):
        if ln.strip().startswith('//'):
            continue
        out += re.findall(r'"([^"]*)"', ln.split('//')[0])
    return out


print('=== 4. the words')
ss = screen_strings(SN)
check('no screen of beta ver02 names TTestLab (it names TTestLabG twice)',
      not [s for s in ss if re.search(r'TTestLab(?!G)', s)] and sum('TTestLabG' in s for s in ss) == 2)
check('test 10\'s line names ChiTable, of Volume I, before EpiStats, of Volume IV, and keeps the Prime\'s own Inference app',
      [x for x in ss if 'EpiStats > Risk' in x] == ['Fleet: ChiTable; EpiStats > Risk; Inference χ².'])
check('no screen says "chance", "chances", "share" or "shares"',
      not [s for s in ss if re.search(r'\b(chances?|shares?)\b', s, re.I)])
gn = set(c for s in ss for c in s if ord(c) > 126)
go = set(c for s in screen_strings(SO) for c in s if ord(c) > 126)
check('no glyph that beta ver01 did not already show', gn <= go, sorted(gn - go))

print('=== 5. TTestLabG and ChiTable do what the pages say')
tg = [f for f in os.listdir('programs') if f.startswith('TTestLabG_beta_ver')]
st = io.open(os.path.join('programs', tg[0]), encoding='utf-8').read() if tg else ''
check('%s is in programs/, with the pooled and the separate-variances t, and reads pairs from D1 and D2' % tg,
      len(tg) == 1 and '"Pooled-variances t-test"' in st and '"Separate-variances t-test"' in st and
      '"Pairs in D1 (x₁) and D2 (x₂)"' in st and 'EXPORT TTESTLABG()' in st)
ct = [f for f in os.listdir('programs') if f.startswith('ChiTable_beta_ver')]
sc = io.open(os.path.join('programs', ct[0]), encoding='utf-8').read() if ct else ''
check('%s is in programs/, and its page of a 2 x 2 table gives the relative risk and the odds ratio with their 95%% '
      'intervals' % ct,
      len(ct) == 1 and '"Relative risk p"' in sc and '"Odds ratio ad/bc = "' in sc and
      '"(95% CIs; Newcombe for RD, log for RR and OR)"' in sc and 'EXPORT ChiTable()' in sc)

print('=== 6. layout')
rep = OV.report()


def firm(f):
    out = set()
    for c in f['collisions']:
        if c['severity'] == 'overlap' and c['firm']:
            out.add(('overlap', c['a'].replace('TTestLabG', 'TTestLab'), c['b'].replace('TTestLabG', 'TTestLab')))
    for x in f['straddles']:
        if x['firm']:
            out.add(('straddle', x['text'].replace('TTestLabG', 'TTestLab'), x['edge']))
    for x in f['overruns']:
        if x['firm']:
            out.add(('overrun', x['text'].replace('TTestLabG', 'TTestLab')))
    return out


tn = [t for t in rep if 'ver02' in t]
to = [t for t in rep if 'ver01' in t]
fn = firm(rep[tn[0]]) if tn else None
fo = firm(rep[to[0]]) if to else None
check('text_overlap_v1 over the 24 details pages: beta ver02 adds no firm overlap, straddle or overrun (beta ver01 %s, '
      'beta ver02 %s)' % (len(fo) if fo is not None else '?', len(fn) if fn is not None else '?'),
      fn is not None and fo is not None and not (fn - fo), sorted(fn - fo) if fn is not None else '')

print('=== 7. the monkey')
ok_runs = subprocess.run([sys.executable, 'tools/monkey_v1b.py', NEW, 'TestChooser()', '--runs', str(RUNS)],
                         capture_output=True, text=True, timeout=7200)
mk = os.path.join('verify', 'round87', 'monkey_TestChooser_beta_ver02.txt')
io.open(mk, 'w', encoding='utf-8').write(ok_runs.stdout + ok_runs.stderr)
counts = dict((k, int(v)) for k, v in re.findall(r'^\s+([A-Z]+)\s+(\d+)\s*$', ok_runs.stdout, re.M))
check('the monkey, %d random runs from TestChooser(): every run ends OK (%s)' % (RUNS, counts),
      ok_runs.returncode == 0 and counts == {'OK': RUNS})

print('=== 8. the files\' checks')
g = io.open(os.path.join('verify', 'round87', 'gate_TestChooser_beta_ver02.txt'), encoding='utf-8').read()
check('the gate\'s record says PASS, with the kit\'s lint at 0 errors and no hard errors',
      'RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g and 'hard errors (E2/E3/E6/E8/E10/E11/E12): none' in g
      and 'GATE  TestChooser_beta_ver02.txt' in g)
cs_new = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', NEW], capture_output=True, text=True).stdout
cs_old = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', OLD], capture_output=True, text=True).stdout
norm = lambda s: re.sub(r'TestChooser_beta_ver0\d', 'X', s)
check('case_scan_v3 says of beta ver02 what it says of beta ver01 (%s)' % cs_new.strip().split('\n')[0],
      norm(cs_new) == norm(cs_old))
fl = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(os.path.join('programs', f) for f in os.listdir('programs')
                    if f.endswith('.txt')), capture_output=True, text=True).stdout
check('fleet_names_v2 over programs/: %s' % fl.strip().split('\n')[-1],
      '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl)
stx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', NEW], capture_output=True, text=True).stdout
check('screen_text_v1: %s' % stx.strip().split('\n')[-1], 'places against the rules: 0' in stx)

print('=== K. the checked file')
sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as HP  # noqa: E402
ck = os.path.join('verify', 'round87', 'checked', NAME + '_checked.zip')
if os.path.exists(ck):
    with zipfile.ZipFile(ck) as z:
        names = z.namelist()
        raw = z.read(names[0]) if names else b''
    text, _, start, end = HP.read(raw)
    check('the file that the Virtual Calculator wrote back after Check (%s, %d bytes) holds this source and a compiled block'
          % (names, len(raw)), HP.normalize_source(text).rstrip() == HP.normalize_source(SN).rstrip()
          and HP.has_compiled_block(raw, start))
else:
    check('the checked file %s is here' % ck, False)

print('\n%d passed, %d failed' % (NPASS[0], len(FAIL)))
for f in FAIL:
    print('  FAILED: ' + f)
sys.exit(1 if FAIL else 0)
