#!/usr/bin/env python3
"""verify_round68_caps_v1.py -- round 68 (7 Dec 2026): five candidates with caps that make their long jobs faster.

CorrLab beta ver02, DiceLab beta ver02, CoinLab beta ver02, FishLab beta ver03 and TippettLab beta ver03, each built from
the version before by verify/round68/make_round68.py.  Roger, 7 Dec 2026, 18:14: "keep in mind for all our programs that
these are demos for students and we can limit the values accepted ... you may need yo go back and apply some caps if it
will make calculations run faster".

What this script checks, in the PC harness (ppl_run_v3e with tools/prime_facts_v1.py; nothing here is device evidence):
  T1  each new file is its version before, read from git (main when round 68 began), with the build's replacements and nothing else
  T2  each changed form: Cancel changes nothing; the new largest and smallest numbers are taken; one more than the new
      largest, the old largest and one less than the smallest are refused with the sentence that names the new range,
      and nothing changes
  T3  the number at the start is the form's usual number, and the form's help line names the range that its check keeps
  T4  the long job's work, counted in PPL statements, at the usual number and at the largest: at most about 10 s on a G1
      at the usual number and about a minute at the largest (0.17 ms a statement, SpeedProbe), and each time that the
      file's note gives, within 20% of the count
  T5  the long job gives the same numbers in the old and the new file, with the same seed and settings that both allow
      (the box of progress that comes more often reads no random numbers)
  T6  every changed text of a screen is no wider than the text it replaces, and every changed message box takes at
      most five lines (tools/msgbox_fit_v1.py)
  T7  TippettLab: two lists of 500 values are taken, and a list of 501 or 1,000 is refused with the new sentence
  T8  an Esc pressed before the first run of each long job stops it after 20 runs (FishLab, which reads the keys
      every 100 ponds, after 100), and its page says so
  T9  each candidates/<name>_checked.zip holds the file that the Virtual Calculator wrote back after Check ("(stopped)", or "Stopped at plot 20 of 200.")
      (DiceLab beta ver01 threw away an Esc read before die 21; with its box every 5 dice that would lose an Esc)
"""
import os, sys, re, json, subprocess, importlib.util
from fractions import Fraction as Fr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'verify', 'round68'))
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import msgbox_fit_v1 as MF  # noqa: E402
import make_round68 as MK  # noqa: E402

GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
NPASS, FAIL = [0], []
G1, TOL = 0.00017, 0.20


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


class Counted(Harness):
    nst = 0

    def _stmt(self, s, frame):
        self.nst += 1
        return Harness._stmt(self, s, frame)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]


def fresh(path, init, seed=1, cls=Harness, **kw):
    h = cls(os.path.join('programs', path), idle_key=4, home_minus=True, seed=seed, **kw)
    h.max_screens = 100000
    if init: h.execute(init)
    return h


# ---------------------------------------------------------------- the five forms
# name: (file, init, form routine, fields of the form in order, the field changed, the global it sets, new smallest,
#        new largest, old largest, usual number, refusal sentence, help line)
FORMS = {
    'CorrLab': ('CorrLab_beta_ver02.txt', 'gqInit()', 'gqManySet()', 3, 2, 'gqKP', 20, 200, 2000, 100,
                'The plots must be a whole number from 20 to 200, so nothing was changed.', 'From 20 to 200; 100 is usual'),
    'DiceLab': ('DiceLab_beta_ver02.txt', 'dzInit()', 'dzManySet()', 3, 2, 'dzMR', 20, 100, 500, 50,
                'The dice of each kind must be a whole number from 20 to 100, so nothing was changed.',
                'Of each kind, from 20 to 100; 50 is usual'),
    'CoinLab': ('CoinLab_beta_ver02.txt', 'xqInit()', 'xqManySet()', 2, 1, 'xqMR', 20, 100, 500, 50,
                'The pairs must be a whole number from 20 to 100, so nothing was changed.', 'From 20 to 100; 50 is usual'),
    'FishLab': ('FishLab_beta_ver03.txt', 'fjInit()', 'fjManySet()', 2, 1, 'fjKP', 20, 1000, 2000, 200,
                'The ponds must be a whole number from 20 to 1,000, so nothing was changed.', 'From 20 to 1,000; 200 is usual'),
}

# ---------------------------------------------------------------- T1 the builds, read back
print('--- T1: each new file is the version before with the build\'s replacements and nothing else')
for nm, (old, new, reps) in MK.BUILDS.items():
    src = subprocess.run(['git', 'show', MK.BASE + ':candidates/' + old], capture_output=True, text=True).stdout
    if not src:
        src = open(os.path.join('candidates', old), encoding='utf-8').read() if os.path.exists(os.path.join('candidates', old)) else ''
    counts = [src.count(a) for a, b, n in reps]
    ok = bool(src) and all(c == n for c, (a, b, n) in zip(counts, reps))
    for a, b, n in reps:
        src = src.replace(a, b)
    now = open(os.path.join('programs', new), encoding='utf-8').read()
    check('T1 %s: %s is %s with its %d replacements, each found as often as the build says, and nothing else'
          % (nm, new, old, len(reps)), ok and src == now, 'counts %s' % counts)

# ---------------------------------------------------------------- T2, T3 the forms
print('--- T2: the forms take the new ends and refuse past them; T3: the start and the help line')
for nm, (path, init, form, nf, fi, glob, lo, hi, oldhi, usual, sentence, helpline) in FORMS.items():
    def ask(v):
        h = fresh(path, init)
        before = {k: v_ for k, v_ in h.globals_.items() if isinstance(v_, float)}
        if v == 'cancel':
            h.answer(CANCEL)
        else:
            ans = [None] * nf; ans[fi] = float(v); h.answer(ans)
        r = h.execute(form)
        after = {k: v_ for k, v_ in h.globals_.items() if isinstance(v_, float)}
        changed = sorted(k for k in after if before.get(k) != after[k])
        return h, r, changed
    h, r, ch = ask('cancel')
    check('T2 %s: Cancel on the form returns 0 and changes no number' % nm, r == 0 and not ch, (r, ch))
    for v in (lo, hi):
        h, r, ch = ask(v)
        check('T2 %s: %s = %s is taken (the form returns 1 and %s becomes %s), with no message' % (nm, glob, v, glob, v),
              r == 1 and G(h, glob) == v and not h.msgboxes, (r, G(h, glob), [m.text for m in h.msgboxes]))
    for v in (hi + 1, oldhi, lo - 1):
        h, r, ch = ask(v)
        msgs = [m.text for m in h.msgboxes]
        check('T2 %s: %s is refused with "%s", and no number changes' % (nm, v, sentence),
              r == 0 and msgs == [sentence] and not ch, (r, msgs, ch))
    h = fresh(path, init)
    src = open(os.path.join('programs', path), encoding='utf-8').read()
    check('T3 %s: at the start %s = %s, the usual number' % (nm, glob, usual), G(h, glob) == usual, G(h, glob))
    m = re.search(r'[Ff]rom (\d[\d,]*) to (\d[\d,]*); (\d[\d,]*) is usual', helpline)
    a, b, u = (int(x.replace(',', '')) for x in m.groups())
    check('T3 %s: the help line "%s" is in the file and names the range that the check keeps (%s to %s) and the usual '
          'number (%s)' % (nm, helpline, lo, hi, usual), ('"%s"' % helpline) in src and (a, b, u) == (lo, hi, usual))
    oldsrc = subprocess.run(['git', 'show', MK.BASE + ':candidates/' + MK.BUILDS[nm][0]], capture_output=True, text=True).stdout
    oldhelp = [x for x, y, n in MK.BUILDS[nm][2] if y == '"%s"' % helpline]
    check('T3 %s: the old help line %s was in the file before and is gone now' % (nm, oldhelp[0] if oldhelp else '?'),
          len(oldhelp) == 1 and oldhelp[0] in oldsrc and oldhelp[0] not in src)

# ---------------------------------------------------------------- T4 the work of the long jobs
print('--- T4: the long jobs\' work at the usual number and at the largest (G1 at 0.17 ms a statement)')


def cost(path, init, run, sets, seed=1, cls=Counted):
    h = Counted(os.path.join('programs', path), idle_key=None, home_minus=True, seed=seed)
    if init: h.execute(init)
    for k, v in sets.items():
        h.globals_[key(h, k)] = float(v)
    h.nst = 0
    h.execute(run)
    return h.nst * G1


# (name, file, init, run, settings, the time the note gives, at most) -- the note's times are claims, counted here
JOBS = [
    ('CorrLab', 'CorrLab_beta_ver02.txt', 'gqInit()', 'gqManyRun()', {'gqKP': 100}, 10, 12),
    ('CorrLab', 'CorrLab_beta_ver02.txt', 'gqInit()', 'gqManyRun()', {'gqKP': 200, 'gqKN': 100}, 65, 70),
    ('DiceLab', 'DiceLab_beta_ver02.txt', 'dzInit()', 'dzManyRun()', {'dzMR': 50}, 7, 12),
    ('DiceLab', 'DiceLab_beta_ver02.txt', 'dzInit()', 'dzManyRun()', {'dzMR': 100, 'dzMK': 300}, 67, 70),
    ('CoinLab', 'CoinLab_beta_ver02.txt', 'xqInit()', 'xqManyRun()', {'xqMR': 50}, 10, 12),
    ('CoinLab', 'CoinLab_beta_ver02.txt', 'xqInit()', 'xqManyRun()', {'xqMR': 100, 'xqMK': 400}, 42, 70),
    ('FishLab', 'FishLab_beta_ver03.txt', 'fjInit()', 'fjManyRun()', {'fjKP': 200}, 5, 12),
    ('FishLab', 'FishLab_beta_ver03.txt', 'fjInit()', 'fjManyRun()', {'fjKP': 1000, 'fjM': 50, 'fjC': 50, 'fjKN': 100}, 38, 70),
]
for nm, path, init, run, sets, claim, most in JOBS:
    t = cost(path, init, run, sets)
    check('T4 %s %s with %s: %.1f s on a G1, at most %d s, and the note\'s "about %d s" within 20%%'
          % (nm, run, sets, t, most, claim), t <= most and abs(t - claim) <= TOL * claim, '%.1f s' % t)

# the old numbers that the notes give, from the files before (counted the same way)
OLDJOBS = [
    ('CorrLab', 'CorrLab_beta_ver01.txt', 'gqInit()', 'gqManyRun()', {'gqKP': 500}, 50),
    ('DiceLab', 'DiceLab_beta_ver01.txt', 'dzInit()', 'dzManyRun()', {'dzMR': 200}, 28),
    ('CoinLab', 'CoinLab_beta_ver01.txt', 'xqInit()', 'xqManyRun()', {'xqMR': 100}, 21),
    ('FishLab', 'FishLab_beta_ver02.txt', 'fjInit()', 'fjManyRun()', {'fjKP': 500}, 13),
    ('FishLab', 'FishLab_beta_ver02.txt', 'fjInit()', 'fjManyRun()', {'fjKP': 2000, 'fjM': 50, 'fjC': 50, 'fjKN': 100}, 75),
]
OLDDIR = os.path.join('verify', 'round68', 'old')
os.makedirs(OLDDIR, exist_ok=True)


def oldfile(name):
    p = os.path.join(OLDDIR, name)
    if not os.path.exists(p):
        open(p, 'w', encoding='utf-8').write(
            subprocess.run(['git', 'show', MK.BASE + ':candidates/' + name], capture_output=True, text=True).stdout)
    return p


def cost_old(name, init, run, sets, seed=1):
    h = Counted(oldfile(name), idle_key=None, home_minus=True, seed=seed)
    if init: h.execute(init)
    for k, v in sets.items():
        h.globals_[key(h, k)] = float(v)
    h.nst = 0
    h.execute(run)
    return h.nst * G1


for nm, path, init, run, sets, claim in OLDJOBS:
    t = cost_old(path, init, run, sets)
    check('T4 %s, the version before, %s with %s: %.1f s on a G1, the note\'s "about %d s" within 20%%'
          % (nm, run, sets, t, claim), abs(t - claim) <= TOL * claim, '%.1f s' % t)
# the old largest, from smaller runs (the work grows with the number of runs): 20 runs, times the number allowed
for nm, path, init, run, sets, n, claim in [
        ('CorrLab', 'CorrLab_beta_ver01.txt', 'gqInit()', 'gqManyRun()', {'gqKP': 20, 'gqKN': 100}, 2000, 11 * 60),
        ('DiceLab', 'DiceLab_beta_ver01.txt', 'dzInit()', 'dzManyRun()', {'dzMR': 20, 'dzMK': 300}, 500, 5.6 * 60),
        ('CoinLab', 'CoinLab_beta_ver01.txt', 'xqInit()', 'xqManyRun()', {'xqMR': 20, 'xqMK': 400}, 500, 3.5 * 60)]:
    t = cost_old(path, init, run, sets) * n / 20
    check('T4 %s, the version before, at its largest (%d runs, from 20): about %.0f s on a G1, the note\'s %.1f minutes '
          'within 20%%' % (nm, n, t, claim / 60), abs(t - claim) <= TOL * claim, '%.0f s' % t)

# TippettLab: a change of the LRs (tpNew) and the best shift and stretch (tpFit), two lists of 500 and of 1,000
import random  # noqa: E402


def tp_cost(path, ns, nd, ms, md, sd):
    rng = random.Random(68)
    h = Counted(path, idle_key=None, home_minus=True, seed=1)
    h.execute('tpInit()')
    h.globals_['tpBs'] = [ms + sd * rng.gauss(0, 1) for _ in range(ns)]
    h.globals_['tpBd'] = [md + sd * rng.gauss(0, 1) for _ in range(nd)]
    for k, v in (('tpNs', ns), ('tpNd', nd), ('tpKind', 0), ('tpA', 0), ('tpB', 1)):
        h.globals_[k] = float(v)
    h.nst = 0; h.execute('tpNew()'); a = h.nst * G1
    h.globals_['tpFok'] = 0.0
    h.nst = 0; h.execute('tpFit()'); b = h.nst * G1
    return a, b


TPN = os.path.join('programs', 'TippettLab_beta_ver03.txt')
a5, b5 = tp_cost(TPN, 500, 500, 3, -3, 2.3)        # an overconfident method: the fit takes the most steps
a1, b1 = tp_cost(oldfile('TippettLab_beta_ver02.txt'), 1000, 1000, 3, -3, 2.3)
check('T4 TippettLab, two lists of 500: a change of the LRs %.1f s on a G1 (note: about 8 s), the best shift and stretch '
      '%.1f s (note: up to about 29 s)' % (a5, b5), abs(a5 - 8) <= TOL * 8 and abs(b5 - 29) <= TOL * 29 and a5 <= 12)
check('T4 TippettLab, the version before, two lists of 1,000: a change %.1f s (note: about 15 s), the best shift and '
      'stretch %.1f s (note: up to about 65 s)' % (a1, b1), abs(a1 - 15) <= TOL * 15 and abs(b1 - 65) <= TOL * 65)

# ---------------------------------------------------------------- T5 the same numbers, old and new
print('--- T5: the same seed and settings give the same numbers in the old and the new file')
for nm, old, new, init, run, sets in [
        ('CorrLab', 'CorrLab_beta_ver01.txt', 'CorrLab_beta_ver02.txt', 'gqInit()', 'gqManyRun()', {'gqKP': 60, 'gqSeed': 68}),
        ('DiceLab', 'DiceLab_beta_ver01.txt', 'DiceLab_beta_ver02.txt', 'dzInit()', 'dzManyRun()', {'dzMR': 30, 'dzSeed': 68}),
        ('CoinLab', 'CoinLab_beta_ver01.txt', 'CoinLab_beta_ver02.txt', 'xqInit()', 'xqManyRun()', {'xqMR': 30, 'xqSeed': 68}),
        ('FishLab', 'FishLab_beta_ver02.txt', 'FishLab_beta_ver03.txt', 'fjInit()', 'fjManyRun()', {'fjKP': 150, 'fjSeed': 68})]:
    res = []
    for p in (oldfile(old), os.path.join('programs', new)):
        h = Harness(p, idle_key=None, home_minus=True, seed=5)
        h.execute(init)
        for k, v in sets.items():
            h.globals_[key(h, k)] = float(v)
        h.execute(run)
        res.append({k: (list(v) if isinstance(v, list) else v) for k, v in h.globals_.items()
                    if isinstance(v, (float, list))})
    diff = sorted(k for k in res[0] if k in res[1] and res[0][k] != res[1][k])
    check('T5 %s %s with %s: every number and list of the file is the same after the old and the new run'
          % (nm, run, sets), not diff and len(res[0]) > 10, diff[:8])

# ---------------------------------------------------------------- T6 widths and message boxes
print('--- T6: the changed texts fit')
for nm, (old, new, reps) in MK.BUILDS.items():
    for a, b, n in reps:
        if '\n' in a or not ('"' in a):
            continue
        for sa, sb in zip(re.findall(r'"([^"]*)"', a), re.findall(r'"([^"]*)"', b)):
            if sa != sb:
                check('T6 %s: "%s" is %.0f px at font 1, no wider than the old "%s" (%.0f px)' % (nm, sb, px(sb), sa, px(sa)),
                      px(sb) <= px(sa))
for nm, f in FORMS.items():
    t = f[10]
    check('T6 %s: the refusal "%s" takes %d lines of a message box, at most 5' % (nm, t, MF.box_lines(t) if isinstance(MF.box_lines(t), int) else len(MF.box_lines(t))),
          (MF.box_lines(t) if isinstance(MF.box_lines(t), int) else len(MF.box_lines(t))) <= 5)
tpS = 'TippettLab takes at most 500 values in each list, so that it answers quickly.  Nothing was changed.'
nl = MF.box_lines(tpS); nl = nl if isinstance(nl, int) else len(nl)
check('T6 TippettLab: the refusal "%s" takes %d lines of a message box, at most 5' % (tpS, nl), nl <= 5)

# ---------------------------------------------------------------- T7 TippettLab's lists
print('--- T7: TippettLab takes two lists of 500 values and refuses a list of 501 or 1,000')
for nd1, nd2, want in ((500, 500, 'taken'), (501, 20, 'refused'), (20, 501, 'refused'), (1000, 1000, 'refused')):
    lists = {'D1': [10.0 ** (1 + (i % 7) / 3.0) for i in range(nd1)], 'D2': [10.0 ** (-1 - (i % 5) / 3.0) for i in range(nd2)]}
    h = Harness(TPN, idle_key=4, home_minus=True, seed=1, app_data=lists)
    h.max_screens = 100000
    h.execute('tpInit()')
    ns0 = h.globals_['tpNs']
    h.choose(1); h.answer([1.0, 2.0])
    r = h.execute('tpForm2L()')
    msgs = [m.text for m in h.msgboxes]
    if want == 'taken':
        check('T7 TippettLab: D1 of %d LRs and D2 of %d are taken (Ns = %d, Nd = %d), with no message' % (nd1, nd2, nd1, nd2),
              r == 1 and h.globals_['tpNs'] == nd1 and h.globals_['tpNd'] == nd2 and not msgs, (r, msgs))
    else:
        check('T7 TippettLab: D1 of %d LRs and D2 of %d are refused with "%s", and the LRs stay as they were'
              % (nd1, nd2, tpS), r == 0 and msgs == [tpS] and h.globals_['tpNs'] == ns0, (r, msgs))

# ---------------------------------------------------------------- T8 Esc at the start of a long job
# The harness hands a key pressed before the job to the job's second read of the keys (plot 11, die 6, pair 11,
# pond 101); the job keeps it and stops at the first run past 20, or at once when that read comes later (FishLab reads
# the keys every 100 ponds, about 4 s on a G1).
print('--- T8: an Esc pressed at the start of each long job stops it after 20 runs (FishLab: 100), and the page says so')
for nm, path, init, run, draw, sets, done, want in [
        ('CorrLab', 'CorrLab_beta_ver02.txt', 'gqInit()', 'gqManyRun()', 'gqManyDraw()', {'gqKP': 200}, 'gqKD', 20),
        ('DiceLab', 'DiceLab_beta_ver02.txt', 'dzInit()', 'dzManyRun()', 'dzManyDraw()', {'dzMR': 100}, 'dzMP', 20),
        ('CoinLab', 'CoinLab_beta_ver02.txt', 'xqInit()', 'xqManyRun()', 'xqManyDraw()', {'xqMR': 100}, 'xqMP', 20),
        ('FishLab', 'FishLab_beta_ver03.txt', 'fjInit()', 'fjManyRun()', 'fjManyDraw()', {'fjKP': 1000}, 'fjKD', 100)]:
    h = Harness(os.path.join('programs', path), idle_key=None, home_minus=True, seed=3)
    h.max_screens = 100000
    h.execute(init)
    for k, v in sets.items():
        h.globals_[key(h, k)] = float(v)
    h.press('Esc', anytime=True)
    h.execute(run)
    n = G(h, done)
    h.execute(draw)
    tx = ' '.join(t.text for t in h.screens[-1].items if hasattr(t, 'text'))
    word = 'Stopped at plot 20 of 200.' if nm == 'CorrLab' else '(stopped)'
    check('T8 %s: Esc pressed before the first run stops %s after %d runs (%s = %s), and the page says "%s"'
          % (nm, run, want, done, n, word), n == want and word in tx, (n, tx[:300]))

# ---------------------------------------------------------------- T9 the checked files
print('--- T9: each checked zip holds its file as the Virtual Calculator wrote it back after Check')
import zipfile  # noqa: E402
sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as kitprog  # noqa: E402
for nm, (old, new, reps) in MK.BUILDS.items():
    stem = new[:-4]
    zp = os.path.join('verify', 'round72', 'checked', stem + '_checked.zip')
    ok = os.path.exists(zp)
    if ok:
        with zipfile.ZipFile(zp) as z:
            data = z.read(stem + '.hpprgm')
        text, _, start, end = kitprog.read(data)
        src = open(os.path.join('programs', new), encoding='utf-8').read()
        ok = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(src).rstrip() and kitprog.has_compiled_block(data, start)
    check('T9 %s holds the file that the Virtual Calculator wrote back after Check, collected before anything ran: its source is '
          '%s character for character, and it has a compiled block' % (zp, new), ok)

print()
print('%d passed, %d failed' % (NPASS[0], len(FAIL)))
for f in FAIL:
    print('FAILED: ' + f)
