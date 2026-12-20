#!/usr/bin/env python3
"""verify_DataLoad_beta_ver02.py -- checks DataLoad beta ver02 (20 Dec 2026, round 96): help page 4, "Then run", names
DrugSampLab where beta ver01 named ExhibitLab, the program's name until round 95.  The program's arithmetic and dialog
checks are its earlier scripts' (verify_DataLoad_beta1b.py and those after it), which ran on code that this version
does not touch.

  B  the build: verify/round96/make_dataload_ver02.py, run on beta ver01 (git), gives this file byte for byte.
  1  the four help pages, as drawn: page 4's line for one sample reads "FitCheck, DrugSampLab", at its place and in its
     colour, and is no wider than the widest line of its page; every other line of the four pages is drawn as beta
     ver01 drew it.
  2  nothing else changed: the routines that differ (dd_Help only), the code lines that differ (one string), and the
     header (label, note, credit).
  3  the words: no screen says "chance" or "share", or ExhibitLab or SeizureLab; no glyph is new.
  4  the layout: text_overlap_v1 over the help pages of both versions: no new firm finding.
  5  the monkey: 300 random runs of beta ver02 all end OK.
  6  the files' checks: the gate's record says PASS with the kit's lint at 0 errors; case_scan_v3 says of beta ver02 what
     it says of beta ver01; fleet_names_v2 finds nothing in programs/; screen_text_v1 passes.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source.
Run from the repository's root or from verify/.   python3 verify/verify_DataLoad_beta_ver02.py [RUNS=300]
(On Windows: python -X utf8.)
"""
import difflib, io, os, re, subprocess, sys, tempfile, warnings, zipfile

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
NAME, OLDNAME = 'DataLoad_beta_ver02', 'DataLoad_beta_ver01'
NEW = os.path.join('programs', NAME + '.txt')
SN = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]
NEWLINE, OLDLINE, Y = 'FitCheck, DrugSampLab', 'FitCheck, ExhibitLab', 99


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok:
        NPASS[0] += 1
    else:
        FAIL.append(name)


def from_git(rel, commit=None):
    if commit:
        return subprocess.run(['git', 'show', '%s:%s' % (commit, rel)], capture_output=True).stdout.decode('utf-8')
    for c in subprocess.run(['git', 'log', '--format=%H', '--', rel], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is not in git' % rel)


TMP = tempfile.mkdtemp(prefix='r96_')
OLD = os.path.join(TMP, OLDNAME + '.txt')
SO = from_git('programs/%s.txt' % OLDNAME)
io.open(OLD, 'w', encoding='utf-8', newline='').write(SO)

print('=== B. the build')
r = subprocess.run([sys.executable, os.path.join('verify', 'round96', 'make_dataload_ver02.py'), '--check'],
                   capture_output=True, text=True)
check('verify/round96/make_dataload_ver02.py, run on beta ver01, gives %s byte for byte' % NEW, r.returncode == 0,
      r.stdout + r.stderr)

OV.install()


def help_pages(path):
    h = Harness(path, strict=False, cas='fail', stall_limit=30000, idle_key=4)
    h.call('dd_Init')
    h.reset_records()
    h.press(*([30] * 4))
    h.call('dd_Help')
    return [[(round(t.x), round(t.y), t.font, t.hex, t.text) for t in pg.texts] for pg in h.pages]


pn, po = help_pages(NEW), help_pages(OLD)
print('=== 1. the help pages, as drawn')
check('both versions draw four help pages (beta ver02 %d, beta ver01 %d)' % (len(pn), len(po)), len(pn) == len(po) == 4)
p4n = pn[3] if len(pn) == 4 else []
p4o = po[3] if len(po) == 4 else []
hd = [t[4] for t in p4n if t[4].startswith('DataLoad help')]
check('page 4 is "DataLoad help 4/4: Then run" (%s)' % hd, hd == ['DataLoad help 4/4: Then run'])
ln_n = [t for t in p4n if t[1] == Y]
ln_o = [t for t in p4o if t[1] == Y]
check('page 4, the second line for one sample (x 8, y %d, font 1) reads %r' % (Y, NEWLINE),
      len(ln_n) == 1 and ln_n[0][4] == NEWLINE and ln_n[0][0] == 8 and ln_n[0][2] == 1, ln_n)
check('beta ver01 drew %r there, in the same colour' % OLDLINE,
      len(ln_o) == 1 and ln_o[0][4] == OLDLINE and bool(ln_n) and ln_o[0][3] == ln_n[0][3], ln_o)
others = [width(t[4]) for t in p4n if t[2] == 1 and t[1] != Y and t[0] == 8]
check('the new line is %d px at font 1, no wider than the widest line of its page (%d px) and inside 304 px'
      % (width(NEWLINE), max(others) if others else -1), others and width(NEWLINE) <= max(others) and width(NEWLINE) <= 304)
rest = [(i + 1, a, b) for i in range(min(len(pn), len(po))) for a, b in zip(pn[i], po[i]) if a != b and not (i == 3 and a[1] == Y)]
check('every other line of the four pages is drawn as beta ver01 drew it (%d texts)' % sum(len(p) for p in po),
      not rest and [len(p) for p in pn] == [len(p) for p in po], rest[:3])


def routines(src):
    out, name, buf = {}, None, []
    for ln in src.split('\n'):
        code = ln.split('//')[0].rstrip() if not ln.strip().startswith('//') else ''
        m = re.match(r'^(?:EXPORT\s+|LOCAL\s+)?(\w+)\s*\(', code)
        if m and not code.endswith(';'):
            if name:
                out[name] = '\n'.join(buf)
            name, buf = m.group(1), []
        if name and code:
            buf.append(code)
    if name:
        out[name] = '\n'.join(buf)
    return out


print('=== 2. nothing else changed')
SNn, SOn = SN.replace('\r\n', '\n'), SO.replace('\r\n', '\n')
rn, ro = routines(SNn), routines(SOn)
diff_r = sorted(k for k in set(rn) | set(ro) if rn.get(k) != ro.get(k))
check('the routines that differ from beta ver01: %s (want dd_Help only); %d routines' % (diff_r, len(rn)),
      diff_r == ['dd_Help'] and set(rn) == set(ro) and len(rn) > 40)
cm = [d for d in difflib.unified_diff(SOn.split('\n'), SNn.split('\n'), lineterm='', n=0)
      if d[:1] in '+-' and d[:3] not in ('+++', '---') and not d[1:].strip().startswith('//')]
want = ['- TEXTOUT_P("%s", G1, 8, 99, 1, ddCOL(3));' % OLDLINE, '+ TEXTOUT_P("%s", G1, 8, 99, 1, ddCOL(3));' % NEWLINE]
check('every line that changed but the help line is a comment', sorted(x.rstrip() for x in cm) == sorted(want), cm)
check('the header names beta ver02 and has its note and the credit to December',
      '// DATALOAD - beta ver02\n' in SNn and '// beta ver02 (20 Dec 2026): Round 96: ONE NAME ON A HELP PAGE.' in SNn and
      'beta 1i and ver02\n// with Claude Opus 5.5, November and December 2026.' in SNn and '// DATALOAD - beta ver01' not in SNn)
print('     (%d lines differ in all, comments included)' % sum(
    1 for d in difflib.unified_diff(SOn.split('\n'), SNn.split('\n'), lineterm='', n=0) if d[:1] in '+-' and d[:3] not in ('+++', '---')))


def screen_strings(src):
    out = []
    for ln in src.split('\n'):
        if ln.strip().startswith('//'):
            continue
        out += re.findall(r'"([^"]*)"', ln.split('//')[0])
    return out


print('=== 3. the words')
ss = screen_strings(SNn)
check('no screen says "chance", "chances", "share" or "shares"',
      not [s for s in ss if re.search(r'\b(chances?|shares?)\b', s, re.I)])
check('no screen says ExhibitLab or SeizureLab', not [s for s in ss if re.search(r'ExhibitLab|SeizureLab', s, re.I)])
gn = set(c for s in ss for c in s if ord(c) > 126)
go = set(c for s in screen_strings(SOn) for c in s if ord(c) > 126)
check('no glyph that beta ver01 did not already show', gn <= go, sorted(gn - go))

print('=== 4. layout')
rep = OV.report()


def firm(f):
    out = set()
    for c in f['collisions']:
        if c['severity'] == 'overlap' and c['firm']:
            out.add(('overlap', c['a'].replace(NEWLINE, OLDLINE), c['b'].replace(NEWLINE, OLDLINE)))
    for x in f['straddles']:
        if x['firm']:
            out.add(('straddle', x['text'].replace(NEWLINE, OLDLINE), x['edge']))
    for x in f['overruns']:
        if x['firm']:
            out.add(('overrun', x['text'].replace(NEWLINE, OLDLINE)))
    return out


tn = [t for t in rep if 'ver02' in t]
to = [t for t in rep if 'ver01' in t]
fn = set().union(*[firm(rep[k]) for k in tn]) if tn else None
fo = set().union(*[firm(rep[k]) for k in to]) if to else None
check('text_overlap_v1 over the help pages: beta ver02 adds no firm overlap, straddle or overrun (beta ver01 %s, beta '
      'ver02 %s)' % (len(fo) if fo is not None else '?', len(fn) if fn is not None else '?'),
      fn is not None and fo is not None and not (fn - fo), sorted(fn - fo) if fn is not None and fo is not None else '')

print('=== 5. the monkey')
MONKEY = 'tools/monkey_v1b.py' if hasattr(__import__('signal'), 'SIGALRM') else 'verify/round95/monkey_win.py'
mk_run = subprocess.run([sys.executable, MONKEY, NEW, 'DATALOAD()', '--runs', str(RUNS), '--lists', '--writes', 'D,C',
                         '--seconds', '30'], capture_output=True, text=True, timeout=7200)
io.open(os.path.join('verify', 'round96', 'monkey_DataLoad_beta_ver02.txt'), 'w', encoding='utf-8').write(
    (mk_run.stdout + mk_run.stderr).replace(TMP, ''))
counts = dict((k, int(v)) for k, v in re.findall(r'^\s+([A-Z]+)\s+(\d+)\s*$', mk_run.stdout, re.M))
check('the monkey, %d random runs from DATALOAD(), writing the D and C lists: every run ends OK (%s)' % (RUNS, counts),
      mk_run.returncode == 0 and counts == {'OK': RUNS})

print('=== 6. the files\' checks')
g = io.open(os.path.join('verify', 'round96', 'gate_DataLoad_beta_ver02.txt'), encoding='utf-8').read()
check('the gate\'s record says PASS, with the kit\'s lint at 0 errors and no hard errors',
      'RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g and 'hard errors (E2/E3/E6/E8/E10/E11/E12): none' in g
      and 'GATE  DataLoad_beta_ver02.txt' in g)
cs_new = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', NEW], capture_output=True, text=True).stdout
cs_old = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', OLD], capture_output=True, text=True).stdout


def norm(s):
    s = re.sub(r'DataLoad_beta_ver0\d', 'X', s).replace(TMP, '').replace('programs', '')
    return s.replace('/', '').replace('\\', '')


check('case_scan_v3 says of beta ver02 what it says of beta ver01 (%s)' % cs_new.strip().split('\n')[-1],
      norm(cs_new) == norm(cs_old), (cs_new[-300:], cs_old[-300:]))
fl = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(
    os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')), capture_output=True, text=True).stdout
check('fleet_names_v2 over programs/: %s' % fl.strip().split('\n')[-1],
      '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl)
stx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', NEW], capture_output=True, text=True).stdout
check('screen_text_v1: %s' % stx.strip().split('\n')[-1], 'places against the rules: 0' in stx)

print('=== K. the checked file')
sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as HP  # noqa: E402
ckz = os.path.join('verify', 'round96', 'checked', NAME + '_checked.zip')
if os.path.exists(ckz):
    with zipfile.ZipFile(ckz) as z:
        names = z.namelist()
        raw = z.read(names[0]) if names else b''
    text, _, start, end = HP.read(raw)
    check('the file that the Virtual Calculator wrote back after Check (%s, %d bytes) holds this source and a compiled block'
          % (names, len(raw)), HP.normalize_source(text).rstrip() == HP.normalize_source(SN).rstrip()
          and HP.has_compiled_block(raw, start))
else:
    check('the checked file %s is here' % ckz, False)

print('\n%d passed, %d failed' % (NPASS[0], len(FAIL)))
for f in FAIL:
    print('  FAILED: ' + f)
sys.exit(1 if FAIL else 0)
