#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_round100_v1.py -- round 100 (21 Dec 2026): the labels of the forms, whole.

verify/round100/make_round100.py builds EpiStats beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03 from the
files at caf5942, in which each label of a form is 98 pixels or less (font 3, verify/round81/fit.py): a form shows
about 100 pixels of a label and cuts the rest to "..." (the usability check on the Virtual Calculator, 20-21 Dec 2026).
Each program's arithmetic and dialog checks are its last own script's, which ran on the same lines of code; this script
checks the round as a whole, in the manner of verify_round81_v1.py.

  T1  THE BUILD.  Each new file is make_round100.make() of its file at caf5942, character for character.  Read back
      (the header's new entry taken out, each replacement undone), it is the old file.  Every line that differs has
      the same code once the text inside its quotation marks is blanked, or is a comment, or is one of the build's
      CODE lines (BurrLab's label, which no longer glues the data's unit on).
  T2  THE FILES' CHECKS.  The gate's records (verify/round100/gate_*.txt) say PASS with the kit's lint at 0 errors;
      tools/case_scan_v3.py says of each new file what it says of the old one; tools/fleet_names_v2.py finds nothing
      in programs/; tools/screen_text_v1.py passes.
  T3  THE ROOM.  Each new label is 98 pixels or less and the new help line 290 or less (the build's FIT table), and
      every label written out in the new files' forms (INPUT's third argument, each text between quotation marks)
      is 98 pixels or less: no form of these three programs cuts a label now.
  T4  THE SAME KEYS.  tools/monkey_v1b.py's random keys run each seed on the old file and on the new one: every text
      drawn, message box, menu, form (title, labels, help lines, the names and their values, OK or Cancel), row of
      soft keys, the returned line and every Home variable at the end must be the same in both, once the old file's
      labels, help line and version are read as the new file's.  The changed forms that the runs opened are counted.
      On Windows, where there is no SIGALRM, a timer thread ends a run that takes too long (verify/round95/monkey_win.py).

    python3 verify/verify_round100_v1.py [--seeds N] [--only NAME[,NAME...]]       (N 40 by default)
"""
import _thread, difflib, io, json, os, random, re, signal, subprocess, sys, tempfile, threading, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round100')); sys.path.insert(0, os.path.join(HERE, 'round81'))
sys.setrecursionlimit(20000)
if not hasattr(signal, 'SIGALRM'):                       # Windows: as verify/round95/monkey_win.py
    signal.SIGALRM = signal.SIGINT
    _timer = [None]

    def _win_alarm(seconds):
        if _timer[0] is not None:
            _timer[0].cancel(); _timer[0] = None
        if seconds:
            _timer[0] = threading.Timer(seconds, _thread.interrupt_main, args=(signal.SIGINT,))
            _timer[0].daemon = True; _timer[0].start()
        return 0
    signal.alarm = _win_alarm
args = sys.argv[1:]
SEEDS = int(args[args.index('--seeds') + 1]) if '--seeds' in args else 40
ONLY = args[args.index('--only') + 1].split(',') if '--only' in args else None
argv0 = sys.argv; sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
sys.argv = argv0
import ppl_run_v3e as R  # noqa: E402
import make_round100 as B  # noqa: E402
from fit import width  # noqa: E402
os.chdir(ROOT)

NAMES = [n for n in B.PROGRAMS if not ONLY or n in ONLY]
FAILS, COUNT = [], [0]


def check(ok, label, detail=''):
    COUNT[0] += 1
    print('  %s  %s%s' % ('PASS' if ok else 'FAIL', label, ('  -- ' + str(detail)[:700]) if detail else ''), flush=True)
    if not ok:
        FAILS.append(label)
    return ok


def lf(s):
    return s.replace('\r\n', '\n')


OLD = {n: lf(B.old_source(B.PROGRAMS[n][0])) for n in NAMES}
NEW = {n: lf(io.open(os.path.join(ROOT, B.PROGRAMS[n][1]), encoding='utf-8', newline='').read()) for n in NAMES}
TMP = tempfile.mkdtemp(prefix='r100_')


def tmpfile(tag, text):
    p = os.path.join(TMP, tag + '.txt')
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
    return p


def blank(line):
    return re.sub(r'"[^"]*"', '""', line)


# ===================================================================== T1
print('T1  THE BUILD: each file is the build of its file at %s; read back, it is the old file' % B.BASE)
for n in NAMES:
    old, new, table, fit, code = B.PROGRAMS[n]
    check(lf(B.make(n, OLD[n])) == NEW[n], '%s: %s is make_round100.make() of %s at %s' % (n, new, old, B.BASE))
    ent = B.note_of(n)
    s = NEW[n]; ok = s.count(ent) == 1; s = s.replace(ent, '')
    for a, b, k in reversed(table[:-1]):
        ok = ok and s.count(b) == k
        s = s.replace(b, a)
    check(ok and s == OLD[n], "%s: read back (%d replacements, the header's entry of %d lines taken out), the new file is the old file"
          % (n, len(table) - 1, ent.count('\n')))
    l1 = OLD[n].split('\n'); l2 = NEW[n].split('\n')
    sm = difflib.SequenceMatcher(None, l1, l2, autojunk=False)
    bad, hunks, nq, ncode = [], [], 0, 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        hunks.append('%s old %d-%d new %d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))
        old_l, new_l = l1[i1:i2], l2[j1:j2]
        if tag == 'insert':
            if not all(l.lstrip().startswith('//') for l in new_l):
                bad.append(('insert', new_l[:2]))
        elif tag == 'replace':
            ol = [x for x in old_l if not x.lstrip().startswith('//')]
            nl = [x for x in new_l if not x.lstrip().startswith('//')]
            if len(ol) != len(nl):
                bad.append((old_l[:2], new_l[:2]))
            for x, y in zip(ol, nl):
                if blank(x) != blank(y):
                    if any(c in y for c in code):
                        ncode += 1
                    else:
                        bad.append((x[:80], y[:80]))
            nq += len(ol)
        else:
            bad.append((tag, old_l[:2]))
    print('      %s: %s' % (n, '; '.join(hunks)))
    check(not bad, '%s: every line that differs (%d lines of code) has the same code once the text inside its quotation marks is '
          'blanked, or is a comment%s' % (n, nq, (', but for %d line of the build\'s CODE table' % ncode) if code else ''), bad[:3])
    check(ncode == len(code), '%s: the CODE lines that changed are the %d that the build names' % (n, len(code)), ncode)

# ===================================================================== T2
print("\nT2  THE FILES' CHECKS")
for n in NAMES:
    f = os.path.splitext(os.path.basename(B.PROGRAMS[n][1]))[0]
    g = io.open(os.path.join(HERE, 'round100', 'gate_%s.txt' % f), encoding='utf-8').read()
    check('RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g and ' 0 collisions' in g,
          "%s: the gate says PASS, the kit's lint 0 errors, 0 name collisions" % f)
    c2 = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), B.PROGRAMS[n][1]], capture_output=True, text=True)
    c1 = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), tmpfile(os.path.basename(B.PROGRAMS[n][0])[:-4], OLD[n])],
                        capture_output=True, text=True)
    tail = lambda o: re.sub(r'\S*[/\\]', '', o.stdout.strip().split('\n')[-1])  # noqa: E731
    check(tail(c1) == tail(c2), '%s: tools/case_scan_v3.py says of the new file what it says of the old one: %s' % (f, tail(c2)), (tail(c1), tail(c2)))
fl = subprocess.run([sys.executable, os.path.join(TOOLS, 'fleet_names_v2.py')] + sorted(
    os.path.join('programs', x) for x in os.listdir('programs') if x.endswith('.txt')), capture_output=True, text=True)
check(' 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl.stdout, 'tools/fleet_names_v2.py over programs/: %s'
      % fl.stdout.strip().split('\n')[-1])
st = subprocess.run([sys.executable, os.path.join(TOOLS, 'screen_text_v1.py')] + [B.PROGRAMS[n][1] for n in NAMES], capture_output=True, text=True)
check('places against the rules: 0 in 0 programs' in st.stdout, 'tools/screen_text_v1.py: %s' % st.stdout.strip().split('\n')[-1])


# ===================================================================== T3
def input_labels(src):
    """every label written out in an INPUT's third argument: (line, text)"""
    out = []
    code = '\n'.join(l if not l.lstrip().startswith('//') else '' for l in src.split('\n'))
    for m in re.finditer(r'\bINPUT\s*\(', code):
        i, depth, arg, args_, inq = m.end(), 1, '', [], False
        while i < len(code) and depth:
            c = code[i]
            if c == '"':
                inq = not inq
            elif not inq and c in '({[':
                depth += 1
            elif not inq and c in ')}]':
                depth -= 1
            if depth == 1 and c == ',' and not inq:
                args_.append(arg); arg = ''
            elif depth:
                arg += c
            i += 1
        args_.append(arg)
        if len(args_) >= 3:
            line = code.count('\n', 0, m.start()) + 1
            out += [(line, t) for t in re.findall(r'"([^"]*)"', args_[2])]
    return out


print('\nT3  THE ROOM: each new label %d pixels or less, the new help line %d or less, at the font of a form (3)' % (B.ROOM_LABEL, B.ROOM_HELP))
for n in NAMES:
    fit = B.PROGRAMS[n][3]
    over = [(t, width(t, f), room) for t, f, room in fit if width(t, f) > room]
    least = min((room - width(t, f), t) for t, f, room in fit)
    check(not over, '%s: %d new texts measured, each inside its room; the least room left is %d pixels ("%s")'
          % (n, len(fit), least[0], least[1]), over)
    labs = input_labels(NEW[n])
    wide = [(l, t, width(t, 3)) for l, t in labs if width(t, 3) > B.ROOM_LABEL]
    olds = [(l, t, width(t, 3)) for l, t in input_labels(OLD[n]) if width(t, 3) > B.ROOM_LABEL]
    check(not wide, '%s: all %d labels written out in its forms are %d pixels or less (the old file had %d wider: %s)'
          % (n, len(labs), B.ROOM_LABEL, len(olds), ', '.join('"%s" %d' % (t, w) for l, t, w in olds)), wide)

# ===================================================================== T4
print('\nT4  THE SAME KEYS on the old file and the new one (%d seeds a program, 10000 and up)' % SEEDS)
CALLS = {'EpiStats': ['EpiStats()', 'EpiStats2x2(10,20,30,40)']}
CALL = {n: CALLS.get(n, [n + '()']) for n in NAMES}
EXPORTS = {}
for n in NAMES:
    ex = set()
    for m in re.finditer(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*,\s*[A-Za-z_][A-Za-z0-9_]*)*)\s*(?:;|:=)', NEW[n], re.M):
        ex.update(x.strip() for x in m.group(1).split(','))
    EXPORTS[n] = sorted(ex)

# the old file's words as the new file's: labels and help lines whole, the version as a piece of a text
WHOLE = {
    'EpiStats': {'Exposed+/Case:': 'Exp+/Case:', 'Exposed+/No Case:': 'Exp+/No Case:', 'Exposed-/Case:': 'Exp-/Case:',
                 'Exposed-/No Case:': 'Exp-/No Case:', 'Cases (exposed):': 'Cases (exp):', 'Cases (unexposed):': 'Cases (unexp):',
                 'Person-Time (exp):': 'Time (exp):', 'Person-Time (unexp):': 'Time (unexp):',
                 'Mean Difference (δ):': 'Mean Diff (δ):', 'Margin of Error (E):': 'Margin (E):'},
    'DNAMixLR': {'Third person typed?': 'Third person?', 'Victim contributes?': 'Victim?', 'Suspect contributes?': 'Suspect?',
                 'Third contributes?': 'Third person?', 'Unknown contributors:': 'Unknowns:', 'Alleles in the mixture:': 'Alleles seen:'},
    'BurrLab': {'Seed (0 = fresh random numbers)': 'Seed:',
                '0 to 9,999; a whole number repeats the same run': '0 = fresh numbers; 1 to 9,999 repeats a run'},
}
PIECE = {'EpiStats': [('EpiStats beta ver02', 'EpiStats beta ver03')], 'DNAMixLR': [],
         'BurrLab': [('BurrLab beta ver02', 'BurrLab beta ver03')]}
PATTERN = {'BurrLab': [(re.compile(r'^Observation x \(.*\)$'), 'Observation x:')]}
NEWSET = {n: set(WHOLE[n].values()) | set(v for p, v in PATTERN.get(n, [])) for n in NAMES}


def as_new(n, x, whole=False):
    if not isinstance(x, str):
        return x
    if whole:
        if x in WHOLE[n]:
            return WHOLE[n][x]
        for p, v in PATTERN.get(n, []):
            if p.match(x):
                return v
    for a, b in PIECE[n]:
        x = x.replace(a, b)
    return x


def record(h, n, old):
    f = (lambda x, w=False: as_new(n, x, w)) if old else (lambda x, w=False: x)
    texts = [(f(t.text), t.x, t.y) for t in h.texts]
    boxes = [f(m.text) for m in h.msgboxes]
    dialogs = []
    for d in h.dialogs:
        if isinstance(d, R.Input):
            dialogs.append(('I', f(d.title), tuple(f(x, True) for x in d.labels), tuple(f(x, True) for x in d.helps),
                            tuple(d.names), repr(sorted(d.after.items())), d.accepted))
        else:
            dialogs.append(('C', f(d.title), tuple(f(x) for x in d.items), d.index))
    keys = [repr(e[1]) for e in h.log if isinstance(e, tuple) and e and e[0] == 'DRAWMENU']
    return texts, boxes, dialogs, keys


def run(path, seed, n, call, old, seconds=60):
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
        h.execute(call)
    except BaseException as e:      # noqa: B902
        err = type(e).__name__ + ': ' + str(e)[:120]
    finally:
        signal.alarm(0)
    home = {k: repr(h.globals_.get(k)) for k in EXPORTS[n]}
    rec = record(h, n, old)
    seen = set(x for d in h.dialogs if isinstance(d, R.Input) for x in list(d.labels) + list(d.helps) if x in NEWSET[n])
    return (h.result, rec, home, err), seen


for n in NAMES:
    p1 = tmpfile('old_' + n, OLD[n]); p2 = B.PROGRAMS[n][1]
    same, diff_runs, errs, timed, seen = 0, [], 0, 0, set()
    kinds = {}
    t0 = time.time()
    for s in range(10000, 10000 + SEEDS):
        call = CALL[n][(s - 10000) % len(CALL[n])]
        a, sa = run(p1, s, n, call, True)
        b, sb = run(p2, s, n, call, False)
        if any(str(x).startswith(('TimeUp', 'KeyboardInterrupt')) for x in (a[3], b[3])):
            timed += 1              # this computer's clock ended the run, at a place that differs from run to run
            continue
        if a[3] or b[3]:
            errs += 1
            k = ('at a CAS(...) call, which this computer cannot run (the harness needs Giac, not installed here)'
                 if 'needs Giac' in str(a[3]) + str(b[3]) else str(a[3]) + ' / ' + str(b[3]))
            kinds[k] = kinds.get(k, 0) + 1
        if a == b:
            same += 1; seen |= sb
        else:
            diff_runs.append(s)
            if '--debug' in args:
                for nm, xa, xb in (('texts', a[1][0], b[1][0]), ('boxes', a[1][1], b[1][1]), ('dialogs', a[1][2], b[1][2]), ('keys', a[1][3], b[1][3])):
                    k = next((i for i in range(min(len(xa), len(xb))) if xa[i] != xb[i]), None)
                    if k is not None or len(xa) != len(xb):
                        print('          seed %d %s %s of %d/%d: old %r | new %r' % (s, nm, k, len(xa), len(xb),
                              xa[k] if k is not None else None, xb[k] if k is not None else None))
    unseen = sorted(NEWSET[n] - seen)
    print('      %s: %d seeds in %.0f s; %d the same in both, %d not; %d stopped by an error (the same in both); %d ended by the '
          '60-second clock (not compared); the runs opened forms with %d of the %d new labels and help lines'
          % (n, SEEDS, time.time() - t0, same, len(diff_runs), errs, timed, len(seen), len(NEWSET[n])))
    for k in sorted(kinds, key=lambda x: -kinds[x]):
        print('          stopped %d times %s' % (kinds[k], k))
    if unseen:
        print('          not opened by these runs: %s' % '; '.join(unseen))
    check(not diff_runs and same > 0, '%s: every seed drew the same texts, boxes, menus and forms, returned the same line and left the '
          'same Home variables (%d names) in both' % (n, len(EXPORTS[n])), 'seeds %s' % diff_runs[:8] if diff_runs else '')

print('\n%d checks, %d failed%s' % (COUNT[0], len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
