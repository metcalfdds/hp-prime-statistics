#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_round23_labels_v1.py -- Round 23 (28 Nov 2026): THE LABEL.  One script for the 31 programs and the bonus.

Roger, 28 Nov 2026: "we need to now label our programs as '_beta' with a version number so we can start keeping up with
them"; "show the _beta label in the catalog so they know what they've got".  Every program is now <Name>_beta_ver01:
the same code as the version before under a new label (verify/round23/make_round23.py).  What this script checks:

  B   verify/round23/make_round23.py --check: each new file is, byte for byte, what the build makes from the version
      before (read from git at the commit before this round).
  T1  the names: programs/ holds exactly 31 files, each <Name>_beta_ver01.txt, and extras/sudoku/ one, the bonus.
  T2  between the old file and the new one, the lines of CODE that differ are the lines that show a version on the
      screen and no others (ten lines in nine programs), and in each of them only the text inside one pair of
      quotation marks differs; every other difference is a comment line.
  T3  the header: the first line is still the pragma line, the title line (where there is one) names beta ver01, and
      the first entry of the "what changed" block is this round's and says which version this was.
  T4  EVERY NEW TEXT IS SEEN ON A SCREEN OF THE NEW VERSION, AND FITS: the program is started in the PC harness, the
      text is found on a screen it drew, and its width, by the Virtual Calculator's own glyph widths
      (verify/round11/tools11/hp11.py), is inside its width argument and the screen; nothing else on that screen
      collides with it (tools/text_overlap_v1's rule); the old text is on no screen.  EpiStats' menu title is counted
      (25 characters, as before: a menu's title shows 31).
  G   tools/ppl_gate_v1e.py, each new version against its old one: PASS.
  S   the PC harness, each program's start routine with Esc at every wait, old and new: the same ending, and no more
      warnings than before.
  M   the monkey (tools/monkey_v1b.py with tools/prime_facts_v1.py), 20 seeds on the old and the new version of each
      of the nine programs whose screen text changed: the same session, screen for screen and box for box, once the
      old version's text is read as the new one.
  TG  tools/make_tlg1_v7.py builds TTestLabG_beta_ver01 from TTestLab_beta_ver01 byte for byte: the general version is
      still built from the advanced one.
  N   tools/fleet_names_v2.py and tools/screen_text_v1.py over programs/: clean.
  P   the starter pack: 30 programs, the app and the bonus under their labeled names, each with its compiled block,
      each holding its programs/ source; and the front README links to that pack (it linked to v28 while v29 was
      the pack in the folder: found in this round).

Run from anywhere:   python3 verify/verify_round23_labels_v1.py       (HPKIT: hp-prime-kit, default /tmp/kit/...)
Nothing here ran on a calculator.  What was done on the Virtual Calculator is in verify/round23/vc_record.txt.
"""
import os, sys, io, re, glob, json, shutil, subprocess, tempfile, signal, random, zipfile

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO); os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(HERE, 'round23')); sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(HERE, 'round11', 'tools11')); sys.setrecursionlimit(20000)
import make_round23 as R  # noqa: E402     (the build's own tables: BASE, SCREEN, EXTRA, old_files, build)

fails, lines = [], []


def say(code, name, ok, text=''):
    lines.append('%-2s %-12s %s  %s' % (code, name, 'OK  ' if ok else 'FAIL', text)); print(lines[-1], flush=True)
    if not ok:
        fails.append((code, name))


# ------------------------------------------------------------------ B, the build made again
r = subprocess.run([sys.executable, os.path.join(HERE, 'round23', 'make_round23.py'), '--check'], capture_output=True, text=True)
tail = [l for l in r.stdout.strip().split('\n') if l.strip()][-1] if r.stdout.strip() else r.stderr.strip()[-200:]
say('B', 'the build', r.returncode == 0 and tail.startswith('32 programs checked'), tail[:120])

OLDF = R.old_files()                                    # (old path, folder, name, old tag)
NAMES = [t[2] for t in OLDF]
old, new, newpath = {}, {}, {}
for path, folder, name, tag in OLDF:
    old[name] = R.git('show', R.BASE + ':' + path).stdout
    newpath[name] = os.path.join(REPO, folder, name + '_beta_ver01.txt')
    new[name] = io.open(newpath[name], encoding='utf-8').read()

# ------------------------------------------------------------------ T1, the names
have = sorted(os.path.basename(p) for p in glob.glob('programs/*.txt'))
want = sorted(n + '_beta_ver01.txt' for n in NAMES if n != 'Sudoku')
say('T1', 'programs/', have == want and len(have) == 31, '%d files, each <Name>_beta_ver01.txt' % len(have))
bon = sorted(os.path.basename(p) for p in glob.glob('extras/sudoku/Sudoku_*.txt'))
say('T1', 'the bonus', bon == ['Sudoku_beta_ver01.txt'], ', '.join(bon))

# ------------------------------------------------------------------ T2, what differs
ncode = 0
for name in NAMES:
    a, b = old[name].split('\n'), new[name].split('\n')
    pairs = R.SCREEN.get(name, [])
    # the new file with this round's comment entry taken out again is the old file line for line (B showed where)
    src, built, did, nins, app, at = R.build([t for t in OLDF if t[2] == name][0][0], None, name, [t for t in OLDF if t[2] == name][0][3])
    rest = b[:at] + b[at + nins:]
    ins = b[at:at + nins]
    diff = [k for k in range(len(a)) if a[k] != rest[k]]
    code = [k for k in diff if not a[k].lstrip().startswith('//')]
    ok = len(rest) == len(a) and all(l.startswith('//') for l in ins) and len(code) == len(pairs)
    for k in code:
        hit = [(x, y) for x, y in pairs if x in a[k] and a[k].replace(x, y) == rest[k]]
        ok = ok and len(hit) == 1 and hit[0][0][0] in '"{' and hit[0][0].count('"') == hit[0][1].count('"')
    ncode += len(code)
    pl = lambda n, w: '%d %s%s' % (n, w, '' if n == 1 else 's')
    say('T2', name, ok, '%d comment lines put in, %s and %s changed%s' % (
        nins, pl(len(diff) - len(code), 'comment line'), pl(len(code), 'line') + ' of code', '' if not code else ' (only inside quotation marks: line%s %s)' % (
            '' if len(code) == 1 else 's', ', '.join(str(k + 1 + (nins if k >= at else 0)) for k in code))))
say('T2', 'in all', ncode == 10 and sum(1 for n in NAMES if R.SCREEN.get(n)) == 9, '%d lines of code changed, in %d programs' % (ncode, sum(1 for n in NAMES if R.SCREEN.get(n))))

# ------------------------------------------------------------------ T3, the header
for name in NAMES:
    L = new[name].split('\n')
    pragma = bool(re.match(r'#pragma mode\(\s*separator\(\.,;\) integer\(h32\)\s*\)$', L[0]))
    head = '\n'.join(L[:60])
    title = name == 'SampDist' or bool(re.search(r'^//.*beta ver01', '\n'.join(l for l in L[:60] if 'Round 23' not in l), re.M))
    ent = [i for i, l in enumerate(L[:400]) if re.match(r'^//\s*beta ver01 \(28 Nov 2026\): Round 23: THE LABEL, AND NOTHING ELSE\.', l)]
    was = [t for t in OLDF if t[2] == name][0][3]
    waswords = R.written(was)
    body = ' '.join(l.lstrip('/').strip() for l in L[ent[0]:ent[0] + 8]) if ent else ''
    say('T3', name, pragma and title and len(ent) == 1 and ('This program is %s %s under its new label' % (name, waswords)) in body,
        'pragma line, title, and the entry "This program is %s %s under its new label"' % (name, waswords))

# ------------------------------------------------------------------ G, the gate
tmp = tempfile.mkdtemp(prefix='r23ver_'); w = os.path.join(tmp, 'w'); os.makedirs(w); olddir = os.path.join(tmp, 'old'); os.makedirs(olddir)
shutil.copytree('tools', os.path.join(w, 'tools'))
os.makedirs(os.path.join(w, 'Community_Library', 'github'))
kit = os.environ['HPKIT'].rstrip('/')
shutil.make_archive(os.path.join(w, 'Community_Library', 'github', 'JordiRigau__hp-prime-kit'), 'zip', os.path.dirname(kit), os.path.basename(kit))
os.makedirs(os.path.join(HERE, 'round23', 'gates'), exist_ok=True)
oldpath = {}
for path, folder, name, tag in OLDF:
    oldpath[name] = os.path.join(olddir, os.path.basename(path))
    io.open(oldpath[name], 'w', encoding='utf-8', newline='').write(old[name])
    r = subprocess.run([sys.executable, 'ppl_gate_v1e.py', newpath[name], oldpath[name]], cwd=os.path.join(w, 'tools'), capture_output=True, text=True)
    io.open(os.path.join(HERE, 'round23', 'gates', name + '_beta_ver01.txt'), 'w', encoding='utf-8').write(r.stdout.replace(tmp, '.').replace(REPO, '.'))
    say('G', name, 'RESULT: PASS' in r.stdout, 'the gate against %s' % R.written(tag))

# ------------------------------------------------------------------ S and T4, in the harness
from ppl_run_v3e import Harness  # noqa: E402
import hp11  # noqa: E402          (the glyph widths GlyphProbe_v1 measured on the Virtual Calculator)
import text_overlap_v1 as OV  # noqa: E402
CALLS = {'PowerViz': ['POWERVIZ()'], 'TTestLab': ['TTESTLAB()'], 'TTestLabG': ['TTESTLABG()'], 'DataLoad': ['DATALOAD()'],
         'NormExplorer': ['NormExp()'], 'Norm3': ['Norm3(100,15,130)'], 'EpiStats': ['EpiStats()', 'EpiStats2x2(10,20,30,40)'],
         'CentralLimit': ['START()', 'Plot()']}


class TO(Exception):
    pass


def alarm(*a):
    raise TO()


signal.signal(signal.SIGALRM, alarm)


def run(f, call):
    try:
        signal.alarm(180)
        h = Harness(f, idle_key=4, on_unverified='warn')
        try:
            h.execute(call); err = ''
        except TO:
            err = 'timeout'
        except Exception as e:
            err = type(e).__name__ + ': ' + str(e)[:70]
        signal.alarm(0)
        return len(h.warnings), err, h
    except Exception as e:
        signal.alarm(0)
        return -1, 'load: ' + str(e)[:70], None


def gw(t, f):
    f = int(f or 2)
    return sum(hp11.GW[ord(ch)][f - 1] if ord(ch) in hp11.GW and 1 <= f <= 3 else 8 for ch in t)


RUNS = {}
for name in NAMES:
    for call in CALLS.get(name, [name + '()']):
        wn, en, hn = run(newpath[name], call); wo, eo, ho = run(oldpath[name], call)
        RUNS[(name, call)] = (hn, ho)
        say('S', name, en == eo and wn <= wo and wn >= 0, '%s: warnings %d (old %d)%s' % (call, wn, wo, ('; ends ' + en) if en else ''))

# T4: where each new text is drawn.  On the opening page of eight programs, which the start routine draws first; and in
# EpiStats on the first help page (es_Help_About) and as the title of the main menu.
for name in NAMES:
    for a, b in R.SCREEN.get(name, []):
        ta, tb = a.strip('{",'), b.strip('{",')
        if name == 'EpiStats' and a.startswith('"EpiStats v1.7o ═'):
            dl = [d for d in RUNS[(name, 'EpiStats()')][0].dialogs if getattr(d, 'title', None) == tb]
            say('T4', name, len(tb) == len(ta) == 25 and len(tb) <= 31 and len(dl) >= 1,
                'the main menu\'s title "%s": %d characters, as before (a title shows 31), and the menu opened under it %d time%s' % (tb, len(tb), len(dl), '' if len(dl) == 1 else 's'))
            continue
        if name == 'EpiStats':
            wn, en, hn = run(newpath[name], 'es_Help_About()'); wo, eo, ho = run(oldpath[name], 'es_Help_About()')
        else:
            hn, ho = RUNS[(name, name + '()')]
        seen, bad, stale, tight = 0, [], 0, None
        for h, isnew in ((hn, True), (ho, False)):
            for scr in (h.screens if h is not None else []):
                texts = [t for t in scr.items if t.__class__.__name__ == 'Text']
                if isnew and any(t.text == ta for t in texts):
                    stale += 1
                if not isnew:
                    continue
                for t in [t for t in texts if t.text == tb]:
                    seen += 1
                    f = OV._font(t.font); x = float(t.x)
                    lim = 318 - x if t.width is None else min(318 - x, float(t.width))
                    ww = gw(tb, f)
                    if ww > lim:
                        bad.append('%d px against %d' % (ww, lim))
                    if tight is None or lim - ww < tight[0]:
                        tight = (lim - ww, ww, lim, f)
                    coll, strad, over, ghosts = OV.analyse_screen(OV.digest_screen(scr))
                    bad += ['collides with %r' % (c[4] if c[0] == tb else c[0])[:40] for c in coll if c[8] and tb in (c[0], c[4])]
                    bad += ['past the screen'] if any(o[0] == tb and o[4] for o in over) else []
        say('T4', name, seen > 0 and not bad and not stale,
            '"%s": on %d screen%s of the new version%s%s%s' % (tb, seen, '' if seen == 1 else 's',
                                                           '' if tight is None else '; font %d, %d px of %d, %d to spare' % (tight[3], tight[1], tight[2], tight[0]),
                                                           '' if not bad else ' -- ' + '; '.join(bad[:3]), '' if not stale else ' -- THE OLD TEXT IS STILL SHOWN'))

# ------------------------------------------------------------------ M, the monkey on the nine
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
_argv = sys.argv; sys.argv = ['monkey_v1b.py']
import monkey_v1b as MK  # noqa: E402
sys.argv = _argv


def one(path, call, seed, name, isnew):
    rng = random.Random(seed)
    app, kind = MK.random_lists(rng)
    hh = MK.Monkey(path, rng, app, 150)
    for q in range(10):
        hh.globals_.setdefault('M%d' % q, MK.R.interp.Matrix([[0.0]]))
    m1, mk = MK.random_matrix(seed)
    if m1 is not None:
        hh.globals_['M1'] = m1
    verdict = 'OK'
    signal.signal(signal.SIGALRM, MK._alarm); signal.alarm(60)
    try:
        hh.execute(call)
    except MK.TimeUp:
        verdict = 'FREEZE'
    except Exception as e:
        verdict = 'END ' + type(e).__name__
    finally:
        signal.alarm(0)

    def f(t):
        t = str(t)
        if not isnew:
            for a, b in R.SCREEN.get(name, []):
                t = t.replace(a.strip('{",'), b.strip('{",'))
        return t
    scr = [tuple(f(t.text) for t in s.texts) for s in hh.screens]
    dia = [(f(d.title), tuple(f(x) for x in d.items)) if hasattr(d, 'items') else
           (f(d.title), tuple(f(x) for x in (d.labels or [])), tuple(f(x) for x in (d.helps or []))) for d in hh.dialogs]
    return verdict, scr, [f(m.text) for m in hh.msgboxes], dia, f(hh.result)


for name in NAMES:
    if not R.SCREEN.get(name):
        continue
    diffs, verd, nscr, shown = [], {}, 0, 0
    newt = [b.strip('{",') for a, b in R.SCREEN[name]]
    for sd in range(2300, 2320):
        a = one(oldpath[name], name + '()', sd, name, False); b = one(newpath[name], name + '()', sd, name, True)
        nscr += len(b[1]); verd[b[0]] = verd.get(b[0], 0) + 1
        shown += sum(1 for s in b[1] for t in s if t in newt) + sum(1 for d in b[3] if d[0] in newt)
        if a != b:
            diffs.append(sd)
    signal.signal(signal.SIGALRM, alarm)
    say('M', name, not diffs and set(verd) <= {'OK'}, '20 seeds, %d screens: the old version and the new one give the same session%s; the new text was shown %d times; %s' % (
        nscr, '' if not diffs else ' -- NOT for seeds %s' % diffs[:5], shown, ', '.join('%s %d' % kv for kv in sorted(verd.items()))))

# ------------------------------------------------------------------ TG, the general version is still built from the advanced one
tg = os.path.join(tmp, 'tlg'); os.makedirs(tg)
r = subprocess.run([sys.executable, 'tools/make_tlg1_v7.py', 'programs/TTestLab_beta_ver01.txt', tg], capture_output=True, text=True)
built = os.path.join(tg, 'TTestLabG_beta_ver01.txt')
say('TG', 'TTestLabG', r.returncode == 0 and os.path.exists(built) and io.open(built, encoding='utf-8', newline='').read() == io.open(newpath['TTestLabG'], encoding='utf-8', newline='').read(),
    'tools/make_tlg1_v7.py builds TTestLabG_beta_ver01 from TTestLab_beta_ver01, byte for byte the file in programs/ (%s)' % (r.stdout.strip() or r.stderr.strip())[-70:])

# ------------------------------------------------------------------ N, names and screen text
r = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(glob.glob('programs/*.txt')), capture_output=True, text=True)
tail = [l for l in r.stdout.strip().split('\n') if l.strip()][-1] if r.stdout.strip() else ''
say('N', 'fleet names', r.returncode == 0 and 'COLLISION' not in r.stdout, tail[:110])
r = subprocess.run([sys.executable, 'tools/screen_text_v1.py'] + sorted(glob.glob('programs/*.txt')), capture_output=True, text=True)
tail = [l for l in r.stdout.strip().split('\n') if l.strip()][-1] if r.stdout.strip() else ''
say('N', 'screen text', r.returncode == 0, tail[:110])

# ------------------------------------------------------------------ P, the pack
sys.path.insert(0, kit)
from hpkit import program as kitprog  # noqa: E402
packs = sorted(glob.glob('starter-pack/HP_Prime_Statistics_Starter_Pack_v*.zip'))
say('P', 'one pack', len(packs) == 1, ', '.join(os.path.basename(p) for p in packs))
if packs:
    z = zipfile.ZipFile(packs[0]); zn = z.namelist()
    top = sorted(set(n.split('/')[1] for n in zn if n.startswith('Copy these into Prime/') and len(n.split('/')) > 1 and n.split('/')[1]))
    wantp = sorted(n + '_beta_ver01' + ('.hpappdir' if n == 'CentralLimit' else '.hpprgm') for n in NAMES if n != 'Sudoku')
    say('P', 'its names', top == wantp and 'Bonus (optional)/Sudoku_beta_ver01.hpprgm' in zn, '%d programs and the app under their labeled names, and the bonus in its own folder' % (len(top) - 1))
    badp = []
    for name in NAMES:
        fn = ('Bonus (optional)/' if name == 'Sudoku' else 'Copy these into Prime/') + name + '_beta_ver01' + (
            '.hpappdir/%s_beta_ver01.hpappprgm' % name if name == 'CentralLimit' else '.hpprgm')
        try:
            data = z.read(fn)
            text, _, start, end = kitprog.read(data)
            if kitprog.normalize_source(text).rstrip() != kitprog.normalize_source(new[name]).rstrip():
                badp.append(name + ': another source')
            elif not kitprog.has_compiled_block(data, start):
                badp.append(name + ': not checked')
        except Exception as e:
            badp.append('%s: %s' % (name, str(e)[:50]))
    link = re.findall(r'starter-pack/(HP_Prime_Statistics_Starter_Pack_v\d+\.zip)', io.open('README.md', encoding='utf-8').read())
    say('P', 'the link', link == [os.path.basename(packs[0])], 'the front README links to %s, the pack that is in starter-pack/' % (', '.join(link) or 'no pack'))
    say('P', 'its files', not badp, 'each of the 32 holds its source of programs/ (or extras/sudoku/) and a compiled block%s' % ('' if not badp else ' -- ' + '; '.join(badp[:4])))

shutil.rmtree(tmp, ignore_errors=True)
lines.append('')
lines.append('%d checks, %d failed%s' % (len([l for l in lines if l[:1] in 'BTGSMNP']), len(fails), (': ' + ', '.join('%s %s' % f for f in fails)) if fails else ''))
print(lines[-1])
io.open(os.path.join(HERE, 'verify_round23_labels_v1_output.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
sys.exit(1 if fails else 0)
