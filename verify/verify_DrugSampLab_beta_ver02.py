#!/usr/bin/env python3
"""verify_DrugSampLab_beta_ver02.py -- checks DrugSampLab beta ver02 (20 Dec 2026, round 95): ExhibitLab beta ver01
under the name that Roger chose, DrugSampLab.  The program was SeizureLab until beta 1d (4 Nov 2026) and ExhibitLab from
then on; its arithmetic and dialog checks are its earlier scripts', which ran on code that this version does not touch.

  B  the build: verify/round95/make_drugsamplab_ver02.py, run on ExhibitLab beta ver01 (git), gives this file.
  1  the pages, as drawn: the title page's frame and the eight help pages' headers carry the new name, fit their room,
     and every other text of those nine pages is drawn as ExhibitLab beta ver01 drew it; the menu's title and the line
     returned to Home carry the new name.
  2  nothing else changed: the routines that differ (sz_Open, sz_Help, and the EXPORT under its new name), the code
     lines that differ (twelve, each the name or the menu's title), and the header (banner, Launch line, note, credit).
  3  the words: no screen says "chance" or "share" or the old name; no glyph is new.
  4  the layout: text_overlap_v1 over the title page and the help pages of both versions: no new firm finding.
  5  the monkey: 300 random runs of beta ver02 all end OK.
  6  the files' checks: the gate's record says PASS with the kit's lint at 0 errors; case_scan_v3 says of beta ver02
     what it says of ExhibitLab beta ver01; fleet_names_v2 finds nothing in programs/; screen_text_v1 passes.
  7  the menu's title: a CHOOSE title shows 31 characters (tools/prime_facts_v1.py, fact 4); the new title fits them
     for every N that the set-up form takes (2 to 10,000), where the old one lost its end from N = 1,000.
  K  the checked file: the one the Virtual Calculator wrote back after Check holds this source.
Run from the repository's root or from verify/.   python3 verify/verify_DrugSampLab_beta_ver02.py [RUNS=300]
(On Windows: python -X utf8, since the pages show p with a subscript 0.)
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
NAME, OLDNAME = 'DrugSampLab_beta_ver02', 'ExhibitLab_beta_ver01'
NEW = os.path.join('programs', NAME + '.txt')
SN = io.open(NEW, encoding='utf-8').read()
FAIL, NPASS = [], [0]
HEADERS = ['What the claim means', 'Frequentist or Bayesian?', 'Why N hardly matters', 'Random selection',
           'The total weight', 'Checking against ENFSI', 'Keys and Home', 'Sources']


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


TMP = tempfile.mkdtemp(prefix='r95_')
OLD = os.path.join(TMP, OLDNAME + '.txt')
SO = from_git('programs/%s.txt' % OLDNAME)
io.open(OLD, 'w', encoding='utf-8', newline='').write(SO)

print('=== B. the build')
r = subprocess.run([sys.executable, os.path.join('verify', 'round95', 'make_drugsamplab_ver02.py'), '--check'],
                   capture_output=True, text=True)
check('verify/round95/make_drugsamplab_ver02.py, run on ExhibitLab beta ver01, gives %s' % NEW, r.returncode == 0,
      r.stdout + r.stderr)

OV.install()


def texts(pg):
    return [(round(t.x), round(t.y), t.font, t.hex, t.text) for t in pg.texts]


def tour(path, main):
    """the title page and the menu from main(), then Quit; and the eight help pages from sz_Help"""
    h = Harness(path, strict=False, cas='fail', stall_limit=30000, idle_key=4)
    h.press(30)
    h.choose(10)
    ret = h.call(main)
    tp = [p for p in h.pages if any(t.text.endswith('how many units to test?') for t in p.texts)]
    title_pg = texts(tp[0]) if len(tp) == 1 else []
    menus = [d.title for d in h.dialogs if type(d).__name__ == 'Choose']
    h2 = Harness(path, strict=False, cas='fail', stall_limit=30000, idle_key=4)
    h2.call('sz_Init')
    h2.reset_records()
    h2.press(*([30] * 8))
    h2.call('sz_Help')
    return title_pg, [texts(p) for p in h2.pages], menus, str(ret), h2


tn, hn, mn, rn_, HN = tour(NEW, 'DrugSampLab')
to, ho, mo, ro_, HO = tour(OLD, 'ExhibitLab')

print('=== 1. the pages, as drawn')
fr_n = [t for t in tn if t[1] == 2 and t[2] == 2]
fr_o = [t for t in to if t[1] == 2 and t[2] == 2]
FR = 'DrugSampLab: how many units to test?'
check('the title page\'s frame (x 4, y 2, font 2) reads %r; ExhibitLab beta ver01\'s read %r, in the same colour'
      % (FR, fr_o[0][4] if fr_o else None),
      len(fr_n) == 1 and fr_n[0][4] == FR and len(fr_o) == 1 and fr_o[0][4] == FR.replace('DrugSampLab', 'ExhibitLab')
      and fr_n[0][3] == fr_o[0][3] and fr_n[0][0] == 4, (fr_n, fr_o))
check('the frame is %d px at font 2, inside the 312 px of its TEXTOUT_P' % width(FR, 2), width(FR, 2) <= 312)
rest_t = [(a, b) for a, b in zip(tn, to) if a != b and not (a[1] == 2 and a[2] == 2)]
check('every other text of the title page is drawn as ExhibitLab beta ver01 drew it (%d texts)' % len(to),
      len(tn) == len(to) > 10 and not rest_t, rest_t[:3])
check('both versions draw eight help pages (beta ver02 %d, ExhibitLab beta ver01 %d)' % (len(hn), len(ho)),
      len(hn) == len(ho) == 8)
bad_h, wid = [], []
for i in range(min(len(hn), len(ho), 8)):
    want = 'DrugSampLab help %d/8: %s' % (i + 1, HEADERS[i])
    a = [t for t in hn[i] if t[1] == 8 and t[2] == 2]
    b = [t for t in ho[i] if t[1] == 8 and t[2] == 2]
    wid.append(width(want, 2))
    if not (len(a) == 1 and a[0][4] == want and len(b) == 1 and b[0][4] == want.replace('DrugSampLab', 'ExhibitLab')
            and a[0][3] == b[0][3] and a[0][0] == b[0][0] == 12):
        bad_h.append((i + 1, a, b))
check('each help page\'s header (x 12, y 8, font 2) reads "DrugSampLab help n/8: ..." where ExhibitLab beta ver01 read '
      '"ExhibitLab help n/8: ...", in the same colour', not bad_h, bad_h[:2])
check('the widest header is %d px at font 2, inside the 296 px of its TEXTOUT_P' % max(wid), max(wid) <= 296)
rest_h = [(i + 1, a, b) for i in range(min(len(hn), len(ho))) for a, b in zip(hn[i], ho[i])
          if a != b and not (a[1] == 8 and a[2] == 2)]
check('every other text of the eight help pages is drawn as ExhibitLab beta ver01 drew it (%d texts)'
      % sum(len(p) for p in ho), not rest_h and [len(p) for p in hn] == [len(p) for p in ho], rest_h[:3])
check('the menu\'s title reads %r (ExhibitLab beta ver01: %r)' % (mn[0] if mn else None, mo[0] if mo else None),
      mn == ['DrugSampLab N=100, c=0.95'] and mo == ['ExhibitLab (N = 100, c = 0.95)'])
check('the line returned to Home begins "DrugSampLab: N = 100" and is otherwise ExhibitLab beta ver01\'s (%r)' % rn_,
      rn_.startswith('DrugSampLab: N = 100') and rn_.replace('DrugSampLab', 'ExhibitLab') == ro_, (rn_, ro_))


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
SNn, SOn = SN.replace('\r\n', '\n'), SO.replace('\r\n', '\n')
rn, ro = routines(SNn), routines(SOn)
diff_r = sorted(k for k in set(rn) | set(ro) if rn.get(k) != ro.get(k))
check('the routines that differ: %s (want sz_Open, sz_Help, and ExhibitLab as DrugSampLab); %d routines'
      % (diff_r, len(rn)), diff_r == ['DrugSampLab', 'ExhibitLab', 'sz_Help', 'sz_Open']
      and set(rn) - {'DrugSampLab'} == set(ro) - {'ExhibitLab'})
code = lambda src: [ln for ln in src.split('\n') if ln.strip() and not ln.strip().startswith('//')]
co, cn = code(SOn), code(SNn)
pairs = [(a, b) for a, b in zip(co, cn) if a != b]
minus, plus = [a for a, b in pairs], [b for a, b in pairs]
cm = pairs if len(co) == len(cn) else ['the two versions have %d and %d code lines' % (len(co), len(cn))]
CH_O = '    CHOOSE(mnI, "ExhibitLab (N = " + sz_Cm(sz_I(szN)) + ", c = " + sz_G(szC, 2) + ")", {'
CH_N = '    CHOOSE(mnI, "DrugSampLab N=" + sz_Cm(sz_I(szN)) + ", c=" + sz_G(szC, 2), {'
odd = [(a, b) for a, b in zip(minus, plus) if not (b.replace('DrugSampLab', 'ExhibitLab') == a or (a, b) == (CH_O, CH_N))]
check('the code lines that changed: %d, each the name or the menu\'s title (want 12: the frame, eight headers, the '
      'EXPORT, the menu, the Home line; the code lines paired one for one)' % len(plus),
      len(co) == len(cn) and len(plus) == 12 and not odd, odd or cm)
check('the header: banner, Launch line, the ver02 note, the credit to December, and the provenance line without a name',
      '// DRUGSAMPLAB - beta ver02  (20 Dec 2026)\n' in SNn and '// Launch: DrugSampLab() from the Program Catalog' in SNn
      and '// beta ver02 (20 Dec 2026): Round 95: THE NAME.' in SNn and 'Claude Opus 5.5 (Anthropic), October to\n// December 2026.' in SNn
      and '; this program was then written new in PPL,' in SNn and '// EXHIBITLAB' not in SNn)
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
check('no glyph that ExhibitLab beta ver01 did not already show', gn <= go, sorted(gn - go))

print('=== 4. layout')
rep = OV.report()


def firm(f):
    out = set()
    for c in f['collisions']:
        if c['severity'] == 'overlap' and c['firm']:
            out.add(('overlap', c['a'].replace('DrugSampLab', 'ExhibitLab'), c['b'].replace('DrugSampLab', 'ExhibitLab')))
    for x in f['straddles']:
        if x['firm']:
            out.add(('straddle', x['text'].replace('DrugSampLab', 'ExhibitLab'), x['edge']))
    for x in f['overruns']:
        if x['firm']:
            out.add(('overrun', x['text'].replace('DrugSampLab', 'ExhibitLab')))
    return out


kn = [t for t in rep if 'DrugSampLab' in t]
ko = [t for t in rep if 'ExhibitLab' in t]
fn = set().union(*[firm(rep[k]) for k in kn]) if kn else None
fo = set().union(*[firm(rep[k]) for k in ko]) if ko else None
check('text_overlap_v1 over the title page and the help pages: beta ver02 adds no firm overlap, straddle or overrun '
      '(ExhibitLab beta ver01 %s, beta ver02 %s)' % (len(fo) if fo is not None else '?', len(fn) if fn is not None else '?'),
      fn is not None and fo is not None and not (fn - fo), sorted(fn - fo) if fn is not None and fo is not None else '')

print('=== 5. the monkey')
MONKEY = 'tools/monkey_v1b.py' if hasattr(__import__('signal'), 'SIGALRM') else 'verify/round95/monkey_win.py'
mk_run = subprocess.run([sys.executable, MONKEY, NEW, 'DrugSampLab()', '--runs', str(RUNS), '--lists',
                         '--seconds', '120'], capture_output=True, text=True, timeout=7200)
io.open(os.path.join('verify', 'round95', 'monkey_DrugSampLab_beta_ver02.txt'), 'w', encoding='utf-8').write(
    (mk_run.stdout + mk_run.stderr).replace(TMP, ''))
counts = dict((k, int(v)) for k, v in re.findall(r'^\s+([A-Z]+)\s+(\d+)\s*$', mk_run.stdout, re.M))
check('the monkey, %d random runs from DrugSampLab(): every run ends OK (%s)' % (RUNS, counts),
      mk_run.returncode == 0 and counts == {'OK': RUNS})

print('=== 6. the files\' checks')
g = io.open(os.path.join('verify', 'round95', 'gate_DrugSampLab_beta_ver02.txt'), encoding='utf-8').read()
check('the gate\'s record says PASS, with the kit\'s lint at 0 errors and no hard errors',
      'RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g and 'hard errors (E2/E3/E6/E8/E10/E11/E12): none' in g
      and 'GATE  DrugSampLab_beta_ver02.txt' in g)
cs_new = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', NEW], capture_output=True, text=True).stdout
cs_old = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', OLD], capture_output=True, text=True).stdout


def norm(s):
    s = re.sub(r'(DrugSampLab|ExhibitLab)_beta_ver0\d', 'X', s).replace(TMP, '').replace('programs', '')
    return re.sub(r'DrugSampLab|ExhibitLab', 'Y', s).replace('/', '').replace('\\', '')


check('case_scan_v3 says of beta ver02 what it says of ExhibitLab beta ver01 (%s)' % cs_new.strip().split('\n')[-1],
      norm(cs_new) == norm(cs_old), (cs_new[-300:], cs_old[-300:]))
fl = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(
    os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')), capture_output=True, text=True).stdout
check('fleet_names_v2 over programs/: %s' % fl.strip().split('\n')[-1],
      '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl)
stx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', NEW], capture_output=True, text=True).stdout
check('screen_text_v1: %s' % stx.strip().split('\n')[-1], 'places against the rules: 0' in stx)

print('=== 7. the menu\'s title')
cut = [c for c in Harness.cut_titles if 'DrugSampLab' in c[3]]
check('no CHOOSE title of beta ver02 was cut in this run (%d shown)' % len(Harness.shown_titles.get(NAME + '.txt', ())),
      not cut, cut)
check('the set-up form takes N from 2 to 10,000', 'IF suN < 1 OR suN > 10000 THEN' in SNn)
cm_ = lambda n: HN.call('sz_Cm', HN.call('sz_I', n))
t_new = ['DrugSampLab N=%s, c=%s' % (cm_(n), HN.call('sz_G', c, 2)) for n in (2, 999, 1000, 9999, 10000) for c in (0.8, 0.95, 0.999)]
t_old = ['ExhibitLab (N = %s, c = %s)' % (cm_(n), HN.call('sz_G', c, 2)) for n in (1000, 10000) for c in (0.95,)]
check('the new title is at most %d characters for N = 2 to 10,000 and c = 0.8 to 0.999 (longest %r)'
      % (prime_facts_v1.TITLE_MAX, max(t_new, key=len)), max(len(t) for t in t_new) <= prime_facts_v1.TITLE_MAX, t_new)
check('the old title lost its end from N = 1,000 (%s characters at N = 1,000 and 10,000)' % [len(t) for t in t_old],
      min(len(t) for t in t_old) > prime_facts_v1.TITLE_MAX)

print('=== K. the checked file')
sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as HP  # noqa: E402
ckz = os.path.join('verify', 'round95', 'checked', NAME + '_checked.zip')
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
