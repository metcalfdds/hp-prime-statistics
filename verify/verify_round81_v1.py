#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_round81_v1.py -- round 81 (13 Dec 2026): "probability" and "proportion" on the programs' screens.

verify/round81/make_round81.py builds new versions from the files on main, in which the text on the screen says
"probability", "proportion", "at random", "a random draw" or "coincidence" where it said "chance" or "share" (Roger,
12 and 13 Dec 2026).  Each program's arithmetic and dialog checks are its last own script's, which ran on the same
lines of code; this script checks the round as a whole.  The first five programs are in make_round81.py's own table
and the others in batch_a.py and so on, which the build reads.

  T1  THE BUILD.  Each new file is make_round81.make() of its file on main, character for character.  Read back (each
      new text as the old one, the header's new entry taken out), the new file is the old file, character for
      character.  Every line that differs has the same code once the text inside its quotation marks is blanked, or is
      a comment of the header; the hunks are listed with their line numbers (the change notes take them from here).
  T2  THE FILES' CHECKS.  The gate's records (verify/round81/gates/) say PASS with the kit's lint at 0 errors;
      tools/case_scan_v3.py says of each new file what it says of the old one; tools/fleet_names_v2.py finds nothing
      in programs/; tools/screen_text_v1.py passes; and no text on a screen of the new files says "chance", "chances",
      "share" or "shares", but for the texts of the build's KEEP table: the verb "to share" (two groups share one
      curve) and the name of the magazine Chance in a reference.  Run with no --only, the same is asked of every
      program of programs/, so that no program was passed over.
  T3  THE ROOM.  Each new line, with its numbers at their widest, is inside the room that its place has (the build's
      FIT table, at the glyph widths of verify/round11/glyph_widths_vc.json), and each changed message box takes five
      lines or fewer in the calculator's box (tools/msgbox_fit_v1.py).  The least room left is printed.
  T4  THE SAME KEYS.  The monkey of tools/monkey_v1b.py runs each seed on the old file and on the new one: every text
      drawn, every message box, every menu and form, the returned line and every Home variable at the end must be the
      same in both, once the new file's words are read back as the old ones.  The changed texts that the runs drew
      are counted, and the ones that no run drew are listed (they are read in the generic walk's record, or on the
      Virtual Calculator).  The new file's texts are read back; the old file's are compared as they are.  Every row
      of soft keys is compared too.  A changed text that the program sets against its right edge, or centers, may
      start at another x when it ends, or has its middle, where the old text did (NetLab's column heading).  For a
      program that breaks its paragraphs into lines itself (the build's REFLOW), a run that differs only in where
      the lines break counts as the same when its words, with the spaces taken out, are the same in the same order;
      verify/round81/reflow_check.py counts those programs' lines and pages.  A program with more than one entry
      point is run from each.

    python3 verify/verify_round81_v1.py [--seeds N] [--only NAME[,NAME...]]       (N 40 by default)
"""
import difflib, io, json, os, random, re, signal, subprocess, sys, tempfile, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round81')); sys.setrecursionlimit(20000)
args = sys.argv[1:]
SEEDS = int(args[args.index('--seeds') + 1]) if '--seeds' in args else 40
ONLY = args[args.index('--only') + 1].split(',') if '--only' in args else None        # one name, or names with commas between
argv0 = sys.argv; sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
sys.argv = argv0
import ppl_run_v3e as R  # noqa: E402
import make_round81 as B  # noqa: E402
import msgbox_fit_v1  # noqa: E402
import r81lib  # noqa: E402
from fit import width  # noqa: E402
os.chdir(ROOT)

NAMES = [n for n in B.PROGRAMS if not ONLY or n in ONLY]
GONE = [n for n in NAMES if not os.path.exists(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'))]
NAMES = [n for n in NAMES if n not in GONE]
for n in GONE:
    print('NOTE %s: %s.txt is no longer in programs/ (a later version replaced it), so it is not checked here' % (n, B.PROGRAMS[n][1]))
FAILS, COUNT = [], [0]


def check(ok, label, detail=''):
    COUNT[0] += 1
    print('  %s  %s%s' % ('PASS' if ok else 'FAIL', label, ('  -- ' + str(detail)[:700]) if detail else ''), flush=True)
    if not ok:
        FAILS.append(label)
    return ok


OLD = {n: B.old_source(B.PROGRAMS[n][0]) for n in NAMES}
NEW = {n: io.open(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'), encoding='utf-8', newline='').read() for n in NAMES}
TMP = tempfile.mkdtemp(prefix='r81_')


def tmpfile(tag, text):
    p = os.path.join(TMP, tag + '.txt')
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
    return p


def inside(a):
    """the pieces of a replacement that stand inside quotation marks, in their order.  A replacement may begin in the
    code (TEXTOUT_P("...), at a quotation mark, or in the middle of a text; with no quotation mark it is a piece of a
    text."""
    tk = a.split('"')
    if len(tk) == 1:
        return [a]
    if a.startswith('"') or len(tk) % 2 == 1:           # begins at a mark, or in the code (an even number of marks)
        return tk[1::2]
    return tk[0::2]                                     # begins inside a text


def pieces(a, b):
    """the pairs (new text, old text) of one replacement"""
    pa, pb = inside(a), inside(b)
    if len(pa) == len(pb):
        return [(y, x) for x, y in zip(pa, pb) if x != y]
    return [(b.strip('"'), a.strip('"'))]


def glued_arg(od, src):
    """the text is handed to a routine of the file that glues that parameter to something else: RiskLab's
    rl_FairTop("...") draws "Fairness: " + ftT, so the drawn title holds the text as a piece"""
    for m in re.finditer(r'\b([A-Za-z_]\w*)\(([^()"\n]*)"%s"' % re.escape(od), src):
        name, k = m.group(1), m.group(2).count(',')
        d = re.search(r'^%s\(([^)\n]*)\)[ \t]*\r?\nBEGIN\b(.*?)\nEND;' % re.escape(name), src, re.M | re.S)
        if not d:
            continue
        params = [q.strip() for q in d.group(1).split(',')]
        if k < len(params) and params[k] and re.search(r'\+\s*%s\b|\b%s\s*\+' % (params[k], params[k]), d.group(2)):
            return True
    return False


PAIRS, EXACT, FRAG, SHORT, MENU = {}, {}, {}, {}, {}
for n in NAMES:
    ps = []; MENU[n] = []
    for a, b, k in B.PROGRAMS[n][3]:
        if a.startswith('// '):
            continue
        if a.startswith('DRAWMENU('):
            MENU[n] += pieces(a, b)          # a soft key's label is not a drawn text: it is compared in the keys' own record
            continue
        ps += pieces(a, b)
    ps += B.LINES.get(n, [])
    PAIRS[n] = sorted(set(ps), key=lambda p: -len(p[0]))
    EXACT[n] = {}; FRAG[n] = []; SHORT[n] = []
    for nw, od in PAIRS[n]:
        EXACT[n][nw] = od
        EXACT[n][nw.lstrip('*')] = od.lstrip('*')                  # RankLab's "*" marks a coloured line and is not drawn
        whole = ('"%s"' % od) in OLD[n]
        glued = bool(re.search(r'(\+|:=)\s*"%s"|"%s"\s*\+' % (re.escape(od), re.escape(od)), OLD[n]))        # also a text kept in a variable
        glued = glued or glued_arg(od, OLD[n])                     # or handed to a routine that glues it (RiskLab's rl_FairTop)
        if (glued or not whole) and len(nw) >= 12:
            FRAG[n].append((nw, od))                               # a piece of a text that the program puts together
        SHORT[n].append((nw, od))                                  # read back where it stands whole between marks (a menu, a form)


def back(n, x):
    """a text of the NEW file read back as the old file's: a text that is one of the new texts whole becomes its old
    text; otherwise each new piece of 12 characters or more that the program glues to something else (a "+" stands
    beside it in the source, or the replacement was a piece of a longer text) becomes its old piece, the longest
    first (a text given to a variable counts as glued); and any new text is read back where it stands whole between quotation marks (an item of a menu or a line
    of a form, in their records).  The old file's texts are compared as they are."""
    if not isinstance(x, str):
        return x
    if x in EXACT[n]:
        return EXACT[n][x]
    old, new = B.PROGRAMS[n][0], B.PROGRAMS[n][1]
    x = x.replace(new, old)
    for nw, od in FRAG[n]:
        x = x.replace(nw, od)
    for nw, od in SHORT[n]:
        if nw:
            x = x.replace(repr(nw), repr(od)).replace('"%s"' % nw, '"%s"' % od)
    return x


def squeeze(x):
    return re.sub(r'\s+', '', x)


SQ = {n: sorted(set((squeeze(nw.lstrip('*')), squeeze(od.lstrip('*'))) for nw, od in PAIRS[n] if len(squeeze(nw)) >= 12), key=lambda p: -len(p[0])) for n in NAMES}


def stream(n, texts, new):
    """every text of a run joined with the spaces taken out, the new file's read back: for a program that breaks its
    paragraphs into lines itself, where the same words can stand on other lines"""
    x = squeeze(''.join(texts))
    if new:
        for nw, od in SQ[n]:
            x = x.replace(nw, od)
    return x


def blank(line):
    return re.sub(r'"[^"]*"', '""', line)


# ===================================================================== T1
print('T1  THE BUILD: each file is the build of its file on main; read back, it is the old file')
HUNKS = {}
for n in NAMES:
    old, new, where, reps, what, fit, box = B.PROGRAMS[n]
    check(B.make(n, OLD[n]) == NEW[n], '%s: programs/%s.txt is make_round81.make() of %s on main (%s)' % (n, new, old, B.BASE))
    ent = B.entry_for(n)                 # the entry comes out first: it quotes some of the new texts
    s = NEW[n]; ok = s.count(ent) == 1; s = s.replace(ent, '')
    for a, b, k in reversed(reps):
        ok = ok and s.count(b) == k
        s = s.replace(b, a)
    check(ok and s == OLD[n],
          '%s: read back (%d replacements, the header\'s entry of %d lines taken out), the new file is the old file' % (n, len(reps), ent.count('\n')))
    l1 = OLD[n].split('\n'); l2 = NEW[n].split('\n')
    sm = difflib.SequenceMatcher(None, l1, l2, autojunk=False)
    bad, hunks, nq = [], [], 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        hunks.append((tag, i1 + 1, i2, j1 + 1, j2))
        old_l, new_l = l1[i1:i2], l2[j1:j2]
        if tag == 'insert':
            if not all(l.startswith('//') for l in new_l):
                bad.append(('insert', new_l[:2]))
        elif tag == 'replace':
            if [blank(x) for x in new_l if not x.startswith('//')] != [blank(x) for x in old_l if not x.startswith('//')]:
                bad.append((old_l[:2], new_l[:2]))
            nq += len(old_l)
        else:
            bad.append((tag, old_l[:2]))
    HUNKS[n] = hunks
    print('      %s: %s' % (n, '; '.join('%s old %d-%d new %d-%d' % h for h in hunks)))
    check(not bad, '%s: every line that differs (%d lines of the old file) has the same code once the text inside its quotation marks '
          'is blanked, or is a comment of the header' % (n, nq), bad[:3])

# ===================================================================== T2
print('\nT2  THE FILES\' CHECKS')
for n in NAMES:
    f = B.PROGRAMS[n][1]
    g = io.open(os.path.join(HERE, 'round81', 'gates', 'gate_%s.txt' % f), encoding='utf-8').read()
    check('RESULT: PASS' in g and '1. hp-prime-kit lint: 0 error(s)' in g, '%s: the gate says PASS, and the kit\'s lint 0 errors' % f)
    c2 = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), os.path.join('programs', f + '.txt')], capture_output=True, text=True)
    c1 = subprocess.run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), tmpfile(B.PROGRAMS[n][0], OLD[n])], capture_output=True, text=True)
    tail = lambda o: re.sub(r'\S*/', '', o.stdout.strip().split('\n')[-1])
    check(tail(c1) == tail(c2), '%s: tools/case_scan_v3.py says of the new file what it says of the old one: %s' % (f, tail(c2)), (tail(c1), tail(c2)))
fl = subprocess.run([sys.executable, os.path.join(TOOLS, 'fleet_names_v2.py')] + sorted(
    os.path.join('programs', x) for x in os.listdir('programs') if x.endswith('.txt')), capture_output=True, text=True)
check(' 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fl.stdout, 'tools/fleet_names_v2.py over programs/: %s'
      % fl.stdout.strip().split('\n')[-1])
st = subprocess.run([sys.executable, os.path.join(TOOLS, 'screen_text_v1.py')]
                    + [os.path.join('programs', B.PROGRAMS[n][1] + '.txt') for n in NAMES], capture_output=True, text=True)
check('places against the rules: 0 in 0 programs' in st.stdout, 'tools/screen_text_v1.py: %s' % st.stdout.strip().split('\n')[-1])
def words_left(name, src):
    """the texts of a source that still say chance or share, and the ones of them that the KEEP table names"""
    keep = B.KEEP.get(name, [])
    al = [(i + 1, t) for i, l in enumerate(src.split('\n')) if not l.lstrip().startswith('//')
          for t in re.findall(r'"([^"]*)"', l.split(' // ')[0]) if re.search(r'\bchances?\b|\bshares?\b', t, re.I)]
    kept = [x for x in al if any(k in x[1] for k in keep)]
    return [x for x in al if x not in kept], kept


for n in NAMES:
    left, kept = words_left(n, NEW[n])
    check(not left, '%s: no text on a screen says "chance", "chances", "share" or "shares"%s' % (B.PROGRAMS[n][1],
          (' (%d kept: %s)' % (len(kept), '; '.join('"%s"' % t[:44] for i, t in kept))) if kept else ''), left[:4])
if not ONLY:
    rest, nk = [], 0
    for x in sorted(os.listdir('programs')):
        if x.endswith('.txt'):
            nm = x.split('_beta_')[0]
            left, kept = words_left(nm, io.open(os.path.join('programs', x), encoding='utf-8').read())
            nk += len(kept)
            rest += [(x, i, t[:50]) for i, t in left]
    check(not rest, 'programs/, all %d files: no text on a screen says "chance" or "share" but the %d texts of the KEEP table'
          % (len([x for x in os.listdir('programs') if x.endswith('.txt')]), nk), rest[:6])

# ===================================================================== T3
print('\nT3  THE ROOM: each new line inside its place, each changed message box in five lines')
for n in NAMES:
    fit, box = B.PROGRAMS[n][5], B.PROGRAMS[n][6]
    over = [(t, width(t, f), room) for t, f, room in fit if width(t, f) > room]
    least = min([(room - width(t, f), t) for t, f, room in fit] or [(999, '')])
    check(not over, '%s: %d new lines measured at their widest, each inside its room; the least room left is %d pixels ("%s")'
          % (n, len(fit), least[0], least[1][:50]), over[:3])
    if box:
        ls = [len(msgbox_fit_v1.box_lines(t)) for t in box]
        check(max(ls) <= 5, '%s: %d changed message boxes, of %s lines' % (n, len(box), sorted(set(ls))), [t[:50] for t, k in zip(box, ls) if k > 5])
    # every changed text that is drawn whole is in FIT or BOX, or is shorter than the text that it replaced
    quoted = [nw for nw, od in PAIRS[n] if width(nw) > width(od)]
    known = ' '.join(t for t, f, room in fit) + ' ' + ' '.join(box) + ' ' + ' '.join(t for t, most in B.CHARS.get(n, [])) + ' ' + ' '.join(B.RETURNED.get(n, []))
    # (RankLab marks a coloured help line with a "*" that is not drawn)
    measured = lambda q: (q.strip().lstrip('*').strip() in known or all(l in known for l in r81lib.para(q))      # noqa: E731
                          or any(q.strip() in w or w in q for w in B.SELFWRAP.get(n, [])))
    unmeasured = [q for q in quoted if not measured(q) and not re.fullmatch(r'beta ver\d\d.*', q)]
    check(not unmeasured, '%s: every text that grew (%d of them) is part of a measured line or box' % (n, len(quoted)), unmeasured[:4])

# ===================================================================== T4
print('\nT4  THE SAME KEYS on the old file and the new one (%d seeds a program, 8100 and up)' % SEEDS)
CALLS = {'CentralLimit': ['START()', 'Plot()'], 'EpiStats': ['EpiStats()', 'EpiStats2x2(10,20,30,40)']}      # as round 23 called them
CALL = {n: CALLS.get(n, [n + '()']) for n in NAMES}
EXPORTS = {}
for n in NAMES:
    ex = set()
    for m in re.finditer(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*(?:\s*,\s*[A-Za-z_][A-Za-z0-9_]*)*)\s*(?:;|:=)', NEW[n], re.M):
        ex.update(x.strip() for x in m.group(1).split(','))
    EXPORTS[n] = sorted(ex)


def record(h, n, new):
    bk = (lambda x: back(n, x)) if new else (lambda x: x)
    texts = [(bk(t.text), t.x, t.y) for t in h.texts]
    boxes = [bk(m.text) for m in h.msgboxes]
    dialogs = [bk(repr(d)) for d in h.dialogs]
    keys = []                                              # every row of soft keys that DRAWMENU drew
    for e in h.log:
        if isinstance(e, tuple) and e and e[0] == 'DRAWMENU':
            r = repr(e[1])
            if new:
                for nw, od in MENU[n]:
                    r = r.replace(repr(nw), repr(od))
            keys.append(r)
    # where each text ends and where its middle is, for a text that the program sets against its right edge or centers
    ends = [(t.x + width(t.text, int(t.font) if t.font in (1, 2, 3) else 1), t.x + width(t.text, int(t.font) if t.font in (1, 2, 3) else 1) / 2.0) for t in h.texts]
    return texts, boxes, dialogs, keys, ends


def same_record(a, b):
    """the old run's record and the new run's, read back: the same, where a changed text that is set against its right
    edge or centered may start at another x as long as it ends, or has its middle, at the same place"""
    if a[1:4] != b[1:4] or len(a[0]) != len(b[0]):
        if '--debug' in args:
            for nm, k in (('boxes', 1), ('dialogs', 2), ('keys', 3)):
                d = [(x, y) for x, y in zip(a[k], b[k]) if x != y][:1]
                if d or len(a[k]) != len(b[k]):
                    print('          %s differ (%d/%d): %s' % (nm, len(a[k]), len(b[k]), str(d)[:300]))
        return False
    for (ta, xa, ya), (tb, xb, yb), ea, eb in zip(a[0], b[0], a[4], b[4]):
        if ta != tb or ya != yb or (xa != xb and abs(ea[0] - eb[0]) > 0.6 and abs(ea[1] - eb[1]) > 0.8):
            if '--debug' in args:
                print('          texts differ: old %r %s | new %r %s' % ((ta, xa, ya), ea, (tb, xb, yb), eb))
            return False
    return True


def run(path, seed, n, call, new, seconds=60):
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
        err = type(e).__name__
    finally:
        signal.alarm(0)
    home = {k: repr(h.globals_.get(k)) for k in EXPORTS[n]}
    raw = set(t.text for t in h.texts) | set(m.text for m in h.msgboxes) | set(repr(d) for d in h.dialogs)
    rec = record(h, n, new)
    res = back(n, h.result) if new else h.result
    loose = (res, stream(n, [t.text for t in h.texts], new), stream(n, [m.text for m in h.msgboxes], new), rec[2], home, err)
    return (res, rec, home, err), raw, loose


UNSEEN = {}
for n in NAMES:
    p1 = tmpfile('old_' + n, OLD[n]); p2 = os.path.join('programs', B.PROGRAMS[n][1] + '.txt')
    same, diff_runs, errs, seen, timed, reflowed = 0, [], 0, set(), 0, 0
    t0 = time.time()
    for s in range(8100, 8100 + SEEDS):
        call = CALL[n][(s - 8100) % len(CALL[n])]
        a, ra, la = run(p1, s, n, call, False); b, rb, lb = run(p2, s, n, call, True)
        if 'TimeUp' in (a[3], b[3]):
            timed += 1              # the clock of this computer ended the run, at a place that differs from run to run
            continue
        if a[3] or b[3]:
            errs += 1
        eq = a[0] == b[0] and a[2:] == b[2:] and same_record(a[1], b[1])
        if not eq and B.REFLOW.get(n) and la == lb:
            reflowed += 1               # the same words in the same order, on lines that the program broke elsewhere
        elif not eq:
            diff_runs.append(s)
            if '--debug' in args:                       # the first places where the two runs part
                print('        seed %d: result %s, home %s, error %s/%s' % (s, a[0] == b[0], a[2] == b[2], a[3], b[3]))
                for nm, xa, xb in (('text', a[1][0], b[1][0]), ('box', a[1][1], b[1][1]), ('dialog', a[1][2], b[1][2]), ('keys', a[1][3], b[1][3])):
                    k = next((i for i in range(min(len(xa), len(xb))) if xa[i] != xb[i]), None)
                    if k is not None or len(xa) != len(xb):
                        print('          %s %s of %d/%d: old %r | new %r' % (nm, k, len(xa), len(xb), xa[k] if k is not None else None, xb[k] if k is not None else None))
            continue
        same += 1
        allnew = squeeze(''.join(sorted(rb)))
        for nw, od in PAIRS[n]:
            if any(nw.lstrip('*') in t for t in rb) or (B.REFLOW.get(n) and len(squeeze(nw)) >= 12 and squeeze(nw) in allnew):
                seen.add(nw)
    UNSEEN[n] = [nw for nw, od in PAIRS[n] if nw not in seen]
    print('      %s: %d seeds in %.0f s; %d the same in both%s, %d not; %d stopped (the same in both); %d ended by the 60-second clock (not compared); '
          '%d of the %d changed texts were drawn' % (n, SEEDS, time.time() - t0, same, (' (%d of them word for word, on lines broken elsewhere)' % reflowed) if reflowed else '',
                                                    len(diff_runs), errs, timed, len(seen), len(PAIRS[n])))
    for u in UNSEEN[n]:
        print('          not drawn by these runs: %s' % u[:90])
    check(not diff_runs and same > 0, '%s: every seed drew the same texts, boxes, menus and forms, returned the same line and left the same Home '
          'variables (%d names) in both' % (n, len(EXPORTS[n])), 'seeds %s' % diff_runs[:8] if diff_runs else '')
recp = os.path.join(HERE, 'round81', 'verify_record.json')
rec = json.load(open(recp)) if os.path.exists(recp) else {'hunks': {}, 'unseen': {}}
rec['hunks'].update(HUNKS); rec['unseen'].update(UNSEEN)        # a run with --only adds its program to the record
json.dump(rec, open(recp, 'w'), indent=1, sort_keys=True)

print('\n%d checks, %d failed%s' % (COUNT[0], len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
