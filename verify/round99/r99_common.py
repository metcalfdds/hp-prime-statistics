#!/usr/bin/env python3
"""verify/round99/r99_common.py -- what the checks of round 99's programs share: the harness, the build's and the files' checks, the monkey, the checked file."""
import difflib, io, os, re, subprocess, sys, tempfile, warnings, zipfile

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
from ppl_run_v3e import Harness, ACCEPT, CANCEL  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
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


def code_diff(so, sn):
    return [d for d in difflib.unified_diff(so.split('\n'), sn.split('\n'), lineterm='', n=0)
            if d[:1] in '+-' and d[:3] not in ('+++', '---') and not d[1:].strip().startswith('//')]


def screen_strings(src):
    out = []
    for ln in src.split('\n'):
        if ln.strip().startswith('//'):
            continue
        out += re.findall(r'"([^"]*)"', ln.split('//')[0])
    return out


def screens(h):
    return [tuple(s.lines()) for s in h.screens]


def files_checks(NAME, NEW, OLD, TMP, rnd, call, extra=()):
    print('=== 5. the monkey')
    monkey = 'tools/monkey_v1b.py' if hasattr(__import__('signal'), 'SIGALRM') else 'verify/round95/monkey_win.py'
    mk = subprocess.run([sys.executable, monkey, NEW, call, '--runs', str(RUNS), '--lists', '--seconds', '60'] + list(extra),
                        capture_output=True, text=True, timeout=7200)
    io.open(os.path.join('verify', rnd, 'monkey_%s.txt' % NAME), 'w', encoding='utf-8').write(
        (mk.stdout + mk.stderr).replace(TMP, ''))
    counts = dict((k, int(v)) for k, v in re.findall(r'^\s+([A-Z]+)\s+(\d+)\s*$', mk.stdout, re.M))
    check('the monkey, %d random runs from %s: every run ends OK (%s)' % (RUNS, call, counts),
          mk.returncode == 0 and counts == {'OK': RUNS})
    print("=== 6. the files' checks")
    g = io.open(os.path.join('verify', rnd, 'gate_%s.txt' % NAME), encoding='utf-8').read()
    check("the gate's record says PASS, with the kit's lint at 0 errors and no hard errors",
          'RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g and
          'hard errors (E2/E3/E6/E8/E10/E11/E12): none' in g and 'GATE  %s.txt' % NAME in g)
    cs_new = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', NEW], capture_output=True, text=True).stdout
    cs_old = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', OLD], capture_output=True, text=True).stdout

    def norm(s):
        s = re.sub(r'_beta_ver0\d', '_X', s).replace(TMP, '').replace('programs', '')
        return s.replace('/', '').replace('\\', '')
    check('case_scan_v3 says of beta ver02 what it says of beta ver01 (%s)' % cs_new.strip().split('\n')[-1],
          norm(cs_new) == norm(cs_old), (cs_new[-300:], cs_old[-300:]))
    fl = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(
        os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')), capture_output=True, text=True).stdout
    check('fleet_names_v2 over programs/: %s' % fl.strip().split('\n')[-1],
          '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl)
    stx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', NEW], capture_output=True, text=True).stdout
    check('screen_text_v1: %s' % stx.strip().split('\n')[-1], 'places against the rules: 0' in stx)


def checked_file(NAME, SN, rnd):
    print('=== K. the checked file')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as HP  # noqa: E402
    ckz = os.path.join('verify', rnd, 'checked', NAME + '_checked.zip')
    if os.path.exists(ckz):
        with zipfile.ZipFile(ckz) as z:
            names = z.namelist()
            raw = z.read(names[0]) if names else b''
        text, _, start, end = HP.read(raw)
        check('the file that the Virtual Calculator wrote back after Check (%s, %d bytes) holds this source and a compiled '
              'block' % (names, len(raw)), HP.normalize_source(text).rstrip() == HP.normalize_source(SN).rstrip()
              and HP.has_compiled_block(raw, start))
    else:
        check('the checked file %s is here' % ckz, False)


def finish():
    print('\n%d passed, %d failed' % (NPASS[0], len(FAIL)))
    for f in FAIL:
        print('  FAILED: ' + f)
    sys.exit(1 if FAIL else 0)