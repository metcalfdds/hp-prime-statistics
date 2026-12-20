#!/usr/bin/env python3
"""verify_ErrorRate_beta_ver03.py -- checks ErrorRate beta ver03 (19 Dec 2026, round 93): the last line of help page 10,
"Three engines", names the G1, where beta ver02 said only "It has run on the Virtual Calculator."  Beta 1j ran on
Roger's G1 on 18 Nov 2026 after the Prime Loader v2g sent it by cable (prime-loader/usb/logs/
PrimeLoader_v2g_G1_Edge_2026-11-18_1659.txt).  The program's arithmetic and dialog checks are its earlier scripts', which
ran on the code that no version since beta 1k has touched (round 81's check, verify/verify_round81_v1.py, showed that
beta ver02 changed only text inside quotation marks).

  B  the build: verify/round93/make_errorrate_ver03.py, run on beta ver02 (git), gives this file byte for byte.
  1  the ten help pages, as drawn: page 10's last line reads the new sentence, at its place and in its colour, and fits
     its 296 px; every other line of the ten pages is drawn as beta ver02 drew it.
  2  nothing else changed: the routines that differ (erlHelp only), the code lines that differ (one string), and the
     header (label, note, status sentence, credit).
  3  the words: no screen says "chance" or "share"; no glyph is new.
  4  the layout: text_overlap_v1 over the help pages of both versions: no new firm finding.
  5  the monkey: 300 random runs of beta ver03 all end OK.
  6  the files' checks: the gate's record says PASS with the kit's lint at 0 errors; case_scan_v3 says of beta ver03 what
     it says of beta ver02; fleet_names_v2 finds nothing in programs/; screen_text_v1 passes.
  7  the G1 run: the log of 18 Nov 2026 sent ErrorRate with 115,298 characters, the size of beta 1j at 98b4b7d less its
     last newline; usb/README.md records that it ran; and beta 1k, ver01 and ver02 changed one statement (the Home
     settings) and words only.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source.
Run from the repository's root or from verify/.   python3 verify/verify_ErrorRate_beta_ver03.py [RUNS=300]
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
NAME, OLDNAME = 'ErrorRate_beta_ver03', 'ErrorRate_beta_ver02'
NEW = os.path.join('programs', NAME + '.txt')
SN = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]
NEWLINE = 'It has run on the Virtual Calculator and on an HP Prime G1.'
OLDLINE = 'It has run on the Virtual Calculator.'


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


TMP = tempfile.mkdtemp(prefix='r93_')
OLD = os.path.join(TMP, OLDNAME + '.txt')
SO = from_git('programs/%s.txt' % OLDNAME)
io.open(OLD, 'w', encoding='utf-8', newline='').write(SO)

print('=== B. the build')
r = subprocess.run([sys.executable, os.path.join('verify', 'round93', 'make_errorrate_ver03.py'), '--check'],
                   capture_output=True, text=True)
check('verify/round93/make_errorrate_ver03.py, run on beta ver02, gives %s byte for byte' % NEW, r.returncode == 0,
      r.stdout + r.stderr)

OV.install()


def help_pages(path):
    h = Harness(path, strict=False, cas='fail', stall_limit=30000, idle_key=4)
    h.call('erlInit')
    h.reset_records()
    h.press(*([30] * 10))
    h.call('erlHelp')
    return [[(round(t.x), round(t.y), t.font, t.hex, t.text) for t in pg.texts] for pg in h.pages]


pn, po = help_pages(NEW), help_pages(OLD)
print('=== 1. the help pages, as drawn')
check('both versions draw ten help pages (beta ver03 %d, beta ver02 %d)' % (len(pn), len(po)), len(pn) == len(po) == 10)
last_n = [t for t in pn[9] if t[1] == 171]
last_o = [t for t in po[9] if t[1] == 171]
check('page 10, line 12 (x 12, y 171, font 1) reads %r' % NEWLINE,
      len(last_n) == 1 and last_n[0][4] == NEWLINE and last_n[0][0] == 12 and last_n[0][2] == 1, last_n)
check('beta ver02 drew %r there, in the same colour' % OLDLINE,
      len(last_o) == 1 and last_o[0][4] == OLDLINE and last_o[0][3] == last_n[0][3], last_o)
check('the new line is %d px at font 1, inside the 296 px of its TEXTOUT_P' % width(NEWLINE), width(NEWLINE) <= 296)
rest = [(i + 1, a, b) for i in range(10) for a, b in zip(pn[i], po[i]) if a != b and not (i == 9 and a[1] == 171)]
check('every other line of the ten pages is drawn as beta ver02 drew it (%d texts)' % sum(len(p) for p in po),
      not rest and [len(p) for p in pn] == [len(p) for p in po], rest[:3])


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


print('=== 2. nothing else changed')
rn, ro = routines(SN), routines(SO)
diff_r = sorted(k for k in set(rn) | set(ro) if rn.get(k) != ro.get(k))
check('the routines that differ from beta ver02: %s (want erlHelp only); %d routines' % (diff_r, len(rn)),
      diff_r == ['erlHelp'] and set(rn) == set(ro))
cm = [d for d in difflib.unified_diff(SO.split('\n'), SN.split('\n'), lineterm='', n=0)
      if d[:1] in '+-' and d[:3] not in ('+++', '---') and not d[1:].strip().startswith('//')]
want = ['-    "%s"},' % OLDLINE, '+    "%s"},' % NEWLINE]
check('every line that changed but the help line is a comment', sorted(x.rstrip() for x in cm) == sorted(want), cm)
check('the header names beta ver03 and has its note, the status sentence and the credit',
      '// ERRORRATE LAB - beta ver03\n' in SN.replace('\r\n', '\n') and '// beta ver03 (19 Dec 2026): Round 93:' in SN and
      'nothing had run on a G1 or G2 then' in SN and 'Claude Opus 5.5 (Anthropic), October to' in SN and
      'nothing has run on a G1 or G2' not in SN)
print('     (%d lines differ in all, comments included)' % sum(
    1 for d in difflib.unified_diff(SO.split('\n'), SN.split('\n'), lineterm='', n=0) if d[:1] in '+-' and d[:3] not in ('+++', '---')))


def screen_strings(src):
    out = []
    for ln in src.split('\n'):
        if ln.strip().startswith('//'):
            continue
        out += re.findall(r'"([^"]*)"', ln.split('//')[0])
    return out


print('=== 3. the words')
ss = screen_strings(SN)
check('no screen says "chance", "chances", "share" or "shares"',
      not [s for s in ss if re.search(r'\b(chances?|shares?)\b', s, re.I)])
gn = set(c for s in ss for c in s if ord(c) > 126)
go = set(c for s in screen_strings(SO) for c in s if ord(c) > 126)
check('no glyph that beta ver02 did not already show', gn <= go, sorted(gn - go))

print('=== 4. layout')
rep = OV.report()


def firm(f):
    out = set()
    for c in f['collisions']:
        if c['severity'] == 'overlap' and c['firm']:
            out.add(('overlap', c['a'], c['b']))
    for x in f['straddles']:
        if x['firm']:
            out.add(('straddle', x['text'], x['edge']))
    for x in f['overruns']:
        if x['firm']:
            out.add(('overrun', x['text']))
    return out


tn = [t for t in rep if 'ver03' in t]
to = [t for t in rep if 'ver02' in t]
fn = firm(rep[tn[0]]) if tn else None
fo = firm(rep[to[0]]) if to else None
check('text_overlap_v1 over the help pages: beta ver03 adds no firm overlap, straddle or overrun (beta ver02 %s, beta '
      'ver03 %s)' % (len(fo) if fo is not None else '?', len(fn) if fn is not None else '?'),
      fn is not None and fo is not None and not (fn - fo), sorted(fn - fo) if fn is not None else '')

print('=== 5. the monkey')
mk_run = subprocess.run([sys.executable, 'tools/monkey_v1b.py', NEW, 'ErrorRate()', '--runs', str(RUNS), '--lists',
                         '--seconds', '120'], capture_output=True, text=True, timeout=7200)
io.open(os.path.join('verify', 'round93', 'monkey_ErrorRate_beta_ver03.txt'), 'w', encoding='utf-8').write(
    mk_run.stdout + mk_run.stderr)
counts = dict((k, int(v)) for k, v in re.findall(r'^\s+([A-Z]+)\s+(\d+)\s*$', mk_run.stdout, re.M))
check('the monkey, %d random runs from ErrorRate(): every run ends OK (%s)' % (RUNS, counts),
      mk_run.returncode == 0 and counts == {'OK': RUNS})

print('=== 6. the files\' checks')
g = io.open(os.path.join('verify', 'round93', 'gate_ErrorRate_beta_ver03.txt'), encoding='utf-8').read()
check('the gate\'s record says PASS, with the kit\'s lint at 0 errors and no hard errors',
      'RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g and 'hard errors (E2/E3/E6/E8/E10/E11/E12): none' in g
      and 'GATE  ErrorRate_beta_ver03.txt' in g)
cs_new = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', NEW], capture_output=True, text=True).stdout
cs_old = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', OLD], capture_output=True, text=True).stdout
norm = lambda s: re.sub(r'ErrorRate_beta_ver0\d', 'X', s).replace(TMP, '').replace('programs/', '').replace('/', '')
check('case_scan_v3 says of beta ver03 what it says of beta ver02 (%s)' % cs_new.strip().split('\n')[-1],
      norm(cs_new) == norm(cs_old), (cs_new[-300:], cs_old[-300:]))
fl = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(
    os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')), capture_output=True, text=True).stdout
check('fleet_names_v2 over programs/: %s' % fl.strip().split('\n')[-1],
      '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl)
stx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', NEW], capture_output=True, text=True).stdout
check('screen_text_v1: %s' % stx.strip().split('\n')[-1], 'places against the rules: 0' in stx)

print('=== 7. the G1 run')
log = io.open(os.path.join('prime-loader', 'usb', 'logs', 'PrimeLoader_v2g_G1_Edge_2026-11-18_1659.txt'), encoding='utf-8').read()
m = re.search(r'ErrorRate: ([\d,]+) characters', log)
b1j = from_git('programs/ErrorRate_beta1j.txt', '98b4b7d')
check('the log of 18 Nov 2026 (HP Prime G1, Loader v2g) sent ErrorRate with %s characters, the length of beta 1j at '
      '98b4b7d less its last newline (%d)' % (m.group(1) if m else None, len(b1j.rstrip('\n'))),
      bool(m) and 'Device: HP Prime G1' in log and int(m.group(1).replace(',', '')) == len(b1j.rstrip('\n')))
ur = io.open(os.path.join('prime-loader', 'usb', 'README.md'), encoding='utf-8').read()
check('prime-loader/usb/README.md records that ErrorRate ran on the G1 at 16:59',
      re.search(r'\| G1, 16:59 \| ErrorRate \| 115,298 \|[^\n]*\| Ran \|', ur) is not None)
b1k = from_git('programs/ErrorRate_beta1k.txt', 'ef4acf4')
cj = [l.split('//')[0].rstrip() for l in b1j.split('\n') if not l.strip().startswith('//')]
ck_ = [l.split('//')[0].rstrip() for l in b1k.split('\n') if not l.strip().startswith('//')]
dk = [d for d in difflib.unified_diff(cj, ck_, lineterm='', n=0) if d[:1] in '+-' and d[:3] not in ('+++', '---')]
check('beta 1k changed one line of code after beta 1j: the four Home settings (%s)' % dk,
      len(dk) == 1 and 'HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;' in dk[0] and dk[0].startswith('+'))

print('=== K. the checked file')
sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as HP  # noqa: E402
ckz = os.path.join('verify', 'round93', 'checked', NAME + '_checked.zip')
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
