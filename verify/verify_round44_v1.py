#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_round44_v1.py -- round 44 (1 Dec 2026): the Handbook's year in six candidates, and IDLab's two colors.

verify/round44/make_round44.py builds seven candidates from their files on main: LRLab beta ver03 and GlassLab, NetLab,
ProfileLab, TippettLab and LineupLab beta ver02, whose citations of the Handbook of Forensic Statistics say 2021 now (its
copyright page says 2021; the files said 2020), and IDLab beta ver02, whose stature page draws "if him" (Hp) in blue and
"if someone else" (Hd) in magenta, as LRLab, GlassLab and TippettLab draw Hp and Hd.  IDLab beta ver02 has its own script,
verify_IDLab_beta_ver02.py (beta ver01's 47 checks on the new file, with two more for the colors); this one checks the
round as a whole.

  T1  THE BUILD.  Each file is make_round44.make() of its file on main, character for character; every line that differs
      is one of the build's replacements, which, read back (2021 as 2020, the new version as the old, and IDLab's colors
      swapped back), gives the old line exactly, or a line of the header's new entry; the hunks are listed with their
      line numbers (the change notes take them from here).
  T2  THE FILES' CHECKS.  The gate's records (verify/round44/gate_<file>.txt) say PASS with the kit's lint at 0 errors;
      tools/case_scan_v3.py --strict finds nothing in the seven files; tools/fleet_names_v2.py finds nothing in programs/
      and candidates/; tools/screen_text_v1.py passes the seven; no file cites the Handbook as 2020 any more.
  T3  THE HELP PAGES.  Each of the six programs is run in the PC harness (tools/ppl_run_v3e.py) to its Help, and every
      help page is drawn, in the old file and in the new: the texts differ exactly in the lines that the build changed,
      each changed line is drawn on a page, and each one fits the page at the Virtual Calculator's glyph widths
      (verify/round11/glyph_widths_vc.json).
  T4  THE SAME KEYS.  The monkey of tools/monkey_v1b.py runs each seed on the old file and on the new one: every text
      drawn, every message box, every menu and form, the returned line and every Home variable at the end must be the
      same in both, once the new file's changed words are read back as the old ones.

    python3 verify/verify_round44_v1.py [--seeds N] [--only NAME]       (N 60 by default)
"""
import difflib, io, json, os, random, re, signal, subprocess, sys, tempfile, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round44')); sys.setrecursionlimit(20000)
args = sys.argv[1:]
SEEDS = int(args[args.index('--seeds') + 1]) if '--seeds' in args else 60
ONLY = args[args.index('--only') + 1] if '--only' in args else None
argv0 = sys.argv; sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
sys.argv = argv0
import ppl_run_v3e as R  # noqa: E402
import make_round44 as B  # noqa: E402
os.chdir(ROOT)

NAMES = [n for n in B.PROGRAMS if not ONLY or n == ONLY]
# round 72: a program whose round-44 version is no longer the newest (TippettLab beta ver02, which round 68 replaced
# with beta ver03, checked by verify_round68_caps_v1.py) is left out, because its file is in git only
GONE = [n for n in NAMES if not os.path.exists(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'))]
NAMES = [n for n in NAMES if n not in GONE]
for n in GONE:
    print('NOTE %s: %s.txt is no longer in programs/ (a later version replaced it), so it is not checked here' % (n, B.PROGRAMS[n][1]))
CITERS = [n for n in NAMES if n != 'IDLab']
GW = json.load(open(os.path.join(HERE, 'round11', 'glyph_widths_vc.json')))
FAILS, COUNT = [], [0]


def check(ok, label, detail=''):
    COUNT[0] += 1
    print('  %s  %s%s' % ('PASS' if ok else 'FAIL', label, ('  -- ' + str(detail)[:600]) if detail else ''), flush=True)
    if not ok:
        FAILS.append(label)
    return ok


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


OLD = {n: B.old_source(B.PROGRAMS[n][0]) for n in NAMES}
NEW = {n: io.open(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'), encoding='utf-8', newline='').read() for n in NAMES}
TMP = tempfile.mkdtemp(prefix='r44_')


def tmpfile(tag, text):
    p = os.path.join(TMP, tag + '.txt')
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
    return p


def back(n, x):
    """a text of the new file read back as the old file's"""
    if not isinstance(x, str):
        return x
    old, new = B.PROGRAMS[n][0], B.PROGRAMS[n][1]
    x = x.replace(new, old).replace(new.replace('_', ' '), old.replace('_', ' ')).replace(new.split('_')[-1], old.split('_')[-1])
    x = x.replace('when Weir wrote (Weir, 2021).', 'in 2020 (Weir, 2020).').replace("the FBI's when Weir wrote", "the FBI's in 2020")
    x = x.replace('profiles when Weir wrote (Weir 2021', 'profiles in 2020 (Weir 2020').replace('2021', '2020')
    if n == 'IDLab':
        x = x.replace('idBLUE', '\0').replace('idMAG', 'idBLUE').replace('\0', 'idMAG')
        x = x.replace('him (blue), someone else (magenta), the colors', 'him (magenta), someone else (blue) ----')
    return x


# ===================================================================== T1
print('T1  THE BUILD: each file is the build of its file on main, and every changed line belongs to the build')
HUNKS = {}
for n in NAMES:
    check(B.make(n, OLD[n]) == NEW[n], '%s: candidates/%s.txt is make_round44.make() of %s on main (%s)' % (
        n, B.PROGRAMS[n][1], B.PROGRAMS[n][0], B.BASE))
    l1 = OLD[n].split('\n'); l2 = NEW[n].split('\n')
    sm = difflib.SequenceMatcher(None, l1, l2, autojunk=False)
    bad, hunks = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        hunks.append((tag, i1 + 1, i2, j1 + 1, j2))
        old_l, new_l = l1[i1:i2], l2[j1:j2]
        if tag == 'insert':
            if not all(l.startswith('//') for l in new_l):
                bad.append(('insert', new_l[:2]))
        elif tag == 'replace':
            # read back, and leave out the comment lines that the old hunk does not have (the header's new entry, and the
            # second line of IDLab's comment over its curves)
            nb = [back(n, x) for x in new_l]
            nb = [x for x in nb if x in old_l or not x.lstrip().startswith('//')]
            if nb != old_l:
                bad.append((old_l[:2], new_l[:2]))
        else:
            bad.append((tag, old_l[:2]))
    HUNKS[n] = hunks
    print('      %s: %s' % (n, '; '.join('%s old %d-%d new %d-%d' % h for h in hunks)))
    check(not bad, '%s: every line that differs is a replacement of the build, which read back gives the old line, or a line of the '
          'header\'s new entry' % n, bad[:3])

# ===================================================================== T2
print('\nT2  THE FILES\' CHECKS')
for n in NAMES:
    f = B.PROGRAMS[n][1]
    g = io.open(os.path.join(HERE, 'round44', 'gate_%s.txt' % f), encoding='utf-8').read()
    check('RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g, '%s: the gate says PASS, and the kit\'s lint 0 errors' % f)
    cs = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), '--strict', os.path.join('programs', f + '.txt')],
                        capture_output=True, text=True)
    check(cs.returncode == 0, '%s: tools/case_scan_v3.py --strict finds nothing' % f, cs.stdout[-300:])
fl = subprocess.run([sys.executable, os.path.join(TOOLS, 'fleet_names_v2.py')] + sorted(
    [os.path.join('programs', x) for x in os.listdir('programs') if x.endswith('.txt')]
    + [os.path.join('candidates', x) for x in os.listdir('candidates') if x.endswith('.txt') and x != 'README.txt']),
    capture_output=True, text=True)
check(' 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl.stdout, 'tools/fleet_names_v2.py over programs/ and '
      'candidates/: %s' % fl.stdout.strip().split('\n')[-1])
st = subprocess.run([sys.executable, os.path.join(TOOLS, 'screen_text_v1.py')]
                    + [os.path.join('programs', B.PROGRAMS[n][1] + '.txt') for n in NAMES], capture_output=True, text=True)
check('places against the rules: 0 in 0 programs' in st.stdout, 'tools/screen_text_v1.py: %s' % st.stdout.strip().split('\n')[-1])
left = [(n, i + 1) for n in CITERS for i, l in enumerate(NEW[n].split('\n'))
        if re.search(r'(Handbook|Weir|Sjerps|Aitken and Taroni|Tackett|Mortera).{0,60}2020|2020.{0,40}Chapter', l)
        and 'Round 44' not in l and 'was cited as' not in l and '"in 2020"' not in l]
check(not left, 'no line of the six cites the Handbook or one of its chapters as 2020 (the header\'s new entry names the old year)', left)

# ===================================================================== T3
print('\nT3  THE HELP PAGES, drawn in the harness in the old file and the new one')
CALL = {n: n + '()' for n in NAMES}


def help_texts(path, n):
    h = R.Harness(path, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 4000
    h.press('Enter')                 # the opening page takes a key
    h.press('Enter')                 # Enter opens the menu
    h.choose('Help')
    h.press(*(['Enter'] * 20))
    try:
        h.execute(CALL[n]); err = None
    except Exception as e:           # noqa: B902
        err = '%s: %s' % (type(e).__name__, str(e)[:200])
    out = [(t.text, round(t.x), round(t.y), getattr(t, 'font', 1)) for t in h.texts]
    return out, err


for n in CITERS:
    o, e1 = help_texts(tmpfile('old_' + n, OLD[n]), n)
    w, e2 = help_texts(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'), n)
    so = set(t for t, x, y, f in o); sw = set(t for t, x, y, f in w)
    gone = sorted(so - sw); came = sorted(sw - so)
    want = sorted(set(back(n, t) for t in came))
    helps = [t for t in sw if re.match(r'\w+ help \d+/\d+', t)]
    fits = [(t, x, f, round(x + px(t, f))) for t, x, y, f in w if t in came and x + px(t, f) > 318]
    print('      %s: %d help pages drawn; changed lines: %s' % (n, len(set(helps)), came))
    check(e1 is None and e2 is None and len(set(helps)) >= 5, '%s: Help draws its pages in both files with no error' % n, (e1, e2))
    check(bool(came) and gone == want and all(t in sw for t in came),
          '%s: the drawn texts differ exactly in the changed lines, and each new line read back is the old one' % n, (gone, came))
    check(not fits, '%s: each changed line fits the screen (318 px) at the Virtual Calculator\'s glyph widths' % n, fits)

# ===================================================================== T4
print('\nT4  THE SAME KEYS on the old file and the new one (%d seeds a program, 4400 and up)' % SEEDS)
EXPORTS = {}
for n in NAMES:
    ex = set()
    for m in re.finditer(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*,\s*[A-Za-z_][A-Za-z0-9_]*)*)\s*(?:;|:=)', NEW[n], re.M):
        ex.update(x.strip() for x in m.group(1).split(','))
    EXPORTS[n] = sorted(ex)


def record(h, n):
    texts = [(back(n, t.text), t.x, t.y) for t in h.texts]
    boxes = [back(n, m.text) for m in h.msgboxes]
    dialogs = [back(n, repr(d)) for d in h.dialogs]
    return texts, boxes, dialogs


def run(path, seed, n, seconds=60):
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
        h.execute(CALL[n])
    except BaseException as e:      # noqa: B902
        err = type(e).__name__
    finally:
        signal.alarm(0)
    home = {k: repr(h.globals_.get(k)) for k in EXPORTS[n]}
    return back(n, h.result), record(h, n), home, err


for n in NAMES:
    p1 = tmpfile('old_' + n, OLD[n]); p2 = os.path.join('programs', B.PROGRAMS[n][1] + '.txt')
    same, diff_runs, errs, helpseen = 0, [], 0, 0
    t0 = time.time()
    for s in range(4400, 4400 + SEEDS):
        a = run(p1, s, n); b = run(p2, s, n)
        if a[3] or b[3]:
            errs += 1
        if a != b:
            diff_runs.append(s)
            continue
        same += 1
        if any(re.match(r'\w+ help \d+/\d+', t[0]) for t in b[1][0]):
            helpseen += 1
    print('      %s: %d seeds in %.0f s; %d the same in both, %d not; %d showed a help page; %d stopped (the same in both)' % (
        n, SEEDS, time.time() - t0, same, len(diff_runs), helpseen, errs))
    check(not diff_runs, '%s: every seed drew the same texts, boxes, menus and forms, returned the same line and left the same Home '
          'variables (%d names) in both' % (n, len(EXPORTS[n])), 'seeds %s' % diff_runs[:8] if diff_runs else '')

print('\n%d checks, %d failed%s' % (COUNT[0], len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
