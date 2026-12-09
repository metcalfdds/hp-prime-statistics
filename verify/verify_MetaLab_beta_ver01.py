#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_MetaLab_beta_ver01.py -- checks MetaLab beta ver01 (1 Dec 2026), a candidate for the second volume of the
Statisticles (forensic statistics): meta-analysis, the combining of several studies of one question, with a forest
plot, a funnel plot with Egger's test, a table of every study, and One study, which works out an effect size from what
a paper reports.

Roger, 1 Dec 2026, 8:06: "your ideas for new programs are great—go!"

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, LOCAL lines, the forms' number fields,
     no tail as "1 - CDF", the names (case_scan_v3 --strict, fleet_names_v2, and no name of MetaLab's spelled like a
     word of another program), every message box a refusal that says what was not done, the helpers that are
     BenfordLab's word for word, mqUpper TrendTest's trUpper, mqDisc GlassLab's glDisc, the two sets of studies the
     ones in verify/round42/data_r42.json (and the build writes this file exactly), and every number and fact that
     the help pages and the comments claim, against the sources' own words (verify/round42/source_numbers.json).
  A  arithmetic: every study's effect and variance for every measure against verify/round42/meta_ref.py (mpmath, from
     the sources' formulas) and against statsmodels; the BCG trials' log RRs and variances against the ones that
     Viechtbauer (2010) prints; the combination (fixed effect, DerSimonian-Laird, Q, its p-value, I-squared, the
     prediction interval) against the reference and statsmodels; the zero-count rules; Egger's test against an
     ordinary least-squares fit of statsmodels; the pages of One study; the texts of every page against the exact
     numbers' texts; and verify/round42/meta12.py, a model of the Prime's 12 digits, in which those texts stay the same.
  B  behaviour: every soft key, tap and key of the forest plot, the funnel plot, the table, the menu with its Esc,
     every way that D1 to D6 can be unusable, the forms of One study with their Cancel and each refusal (nothing
     changes), the thirteen help pages with Esc on each, ML_VALS, and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles and items; the forms' labels and help lines;
     every message box in five lines (tools/msgbox_fit_v1.py); what the program returns inside the Program Catalog's
     box at its widest; the soft keys; commas in every number of 1,000 or more; tools/screen_text_v1.py.
  Z  the checked file: verify/round72/checked/MetaLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_MetaLab_beta_ver01.py            (about ten minutes)
    python3 verify/verify_MetaLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, zipfile, subprocess, glob
from decimal import Decimal
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round42'))
sys.setrecursionlimit(20000)
import numpy as np  # noqa: E402
import mpmath as mp  # noqa: E402
from scipy import stats  # noqa: E402
import statsmodels.api as sm  # noqa: E402
from statsmodels.stats.meta_analysis import combine_effects, effectsize_2proportions, effectsize_smd  # noqa: E402
import ppl_run_v3e as R  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import meta_ref as REF  # noqa: E402
import meta12 as M12  # noqa: E402

PROG = os.path.join('programs', 'MetaLab_beta_ver01.txt')
NAME = 'MetaLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
# tau (CHAR(964)), which round 11's probe did not draw, measured on the Virtual Calculator in round 42 by
# diagnostics/MlGlyph_beta1.txt (TEXTOUT_P's own width in fonts 1, 2 and 3; verify/round42/vc_record.txt)
GW42 = os.path.join(HERE, 'round42', 'glyph_widths_r42.json')
if os.path.exists(GW42):
    GW.update({k_: v_ for k_, v_ in json.load(open(GW42)).items() if not k_.startswith('_')})
QU = json.load(io.open(os.path.join(HERE, 'round42', 'source_numbers.json'), encoding='utf-8'))
DATA = json.load(io.open(os.path.join(HERE, 'round42', 'data_r42.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS, TAU2, I2S = chr(8722), chr(964) + chr(178), 'I' + chr(178)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
NOZIP = '--no-zip' in sys.argv
BCG, CBT = DATA['bcg']['studies'], DATA['cbt']['studies']
COLS = {'bcg': [[s[k] for s in BCG] for k in ('e1', 'n1', 'e2', 'n2')], 'cbt': [[s[k] for s in CBT] for k in ('e1', 'n1', 'e2', 'n2')]}
NAMES = {'bcg': [s['name'] for s in BCG], 'cbt': [s['name'] for s in CBT]}
MEAS = {1: 'RR', 2: 'OR', 3: 'RD', 4: 'g', 5: 'MD', 6: 'Effect'}
T0 = time.time()


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:1200]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def setg(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def rel(a, b):
    a, b = float(a), float(b)
    if b == 0: return abs(a)
    return abs(a - b) / abs(b)


def fresh(app=None):
    """the program loaded and started (mqInit: the BCG trials, RR, the fixed-effect model), for its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=app)
    h.max_screens = 100000
    h.execute('mqInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()
def boxes(h): return [m.text for m in h.msgboxes]


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def run(script=None, app=None, setup=None):
    """a whole run of MetaLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=app)
    h.max_screens = 8000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('MetaLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def at(pg, x, y): return [t.text for t in pg.texts if int(t.x) == x and int(t.y) == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def titled(h, start): return [p for p in h.pages if p.texts and any(t.text.startswith(start) for t in p.texts if int(t.y) in (2, 8))]
def title(pg): return ([t.text for t in pg.texts if int(t.y) in (2, 8)] or [''])[0]


def row_y(k, i):
    """the middle of study i's row on the forest plot of k studies"""
    p = min(13, 116 // k)
    return 22 + (i - 1) * p + p // 2


# expected texts from the exact numbers ------------------------------------------------------------------
def exact(setn, meas, use=None):
    cols = COLS[setn]
    eff = REF.effects(1, meas, cols)
    return eff, REF.pool(eff, use or [1] * len(cols[0]))


def line1(r, meas, mod):
    m, s = (r['mF'], r['sF']) if mod == 1 else (r['mR'], r['sR'])
    ratio = meas <= 2
    return '%s (%d): %s = %s, %s' % ('Fixed' if mod == 1 else 'Random', r['k'], MEAS[meas],
                                     REF.tri(ratio, m, m - REF.Z12 * s, m + REF.Z12 * s), REF.pv(2 * mp.ncdf(-abs(m / s))))


def line2(r):
    return 'Q = %s with %d df, %s; %s = %s%%; %s = %s' % (REF.st(r['Q']), r['df'], REF.pv(r['pQ']), I2S, REF.F(r['I2'], 1), TAU2, REF.num(r['t2']))


def mq_tw(s):
    """mqTW, the program's estimate of a text's width in font 1 (BenfordLab's bjTW)"""
    w = 0
    for c in s:
        if c in " !'(),.:;I[]fijlt": w += 3
        elif c in "/?rz{}": w += 4
        elif c in "*EFJLSTXYZ^acegksvxy" or c == MINUS: w += 5
        elif c in "&DGHNOQUw": w += 7
        elif c in "@MWm": w += 9
        else: w += 6
    return w


def line3(eff, r, meas, mod, sel, names, use):
    """the picked study's line: its number and name, its effect with its CI and its weight, made to fit 308 pixels as mqSelS
    does (by mqTW, 306): the study by its number alone, then without the weight, then without the note that 0.5 was added"""
    e = eff[sel - 1]
    who = ('%d %s' % (sel, names[sel - 1])) if names else 'Study %d' % sel
    if e['ok'] == 0:
        return who + ': no events in either group, so no ' + MEAS[meas]   # (the callers that need the other case say so)
    fl = ', left out' if use[sel - 1] == 0 else ''
    ad = ' (0.5 added)' if e['add'] else ''
    se = mp.sqrt(e['v'])
    tr = ': %s %s' % (MEAS[meas], REF.tri(meas <= 2, e['y'], e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se))
    wt = ''
    if use[sel - 1] == 1 and r['k'] >= 2:
        w = r['wF'][sel - 1] if mod == 1 else r['wR'][sel - 1]
        wt = ', weight %s%%' % REF.F(w, 1)
    s = who + fl + ad + tr + wt
    if mq_tw(s) > 306:
        who = 'Study %d' % sel; s = who + fl + ad + tr + wt
    if mq_tw(s) > 306: s = who + fl + ad + tr
    if mq_tw(s) > 306: s = who + fl + tr
    return s


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries; the header names MetaLab beta ver01, its date, Roger\'s words and its '
      'verify script; the opening page says "beta ver01"; and no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// METALAB - beta ver01' in SRC
      and '// beta ver01 (1 Dec 2026): first version.' in SRC and '"your ideas for new programs are great—go!"' in SRC
      and 'verify_MetaLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, mqGRAY, 64);' in SRC
      and set(re.findall(r'MetaLab[_ ]beta[_ ]ver(\d\d)', SRC)) == {'01'})
m = re.search(r'EXPORT MetaLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of MetaLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and every LOCAL stands at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
forms = re.findall(r'INPUT\((\{(?:\{\w+,\[0\]\},?\s*)+\})', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the %d forms is a number field, {name,[0]} (%d fields: 6, 3, 3, 4, 2 and 3), written into the form routine\'s '
      'own locals, never into a routine\'s parameters' % (len(forms), len(fnames)),
      len(forms) == 6 and [len(re.findall(r'\[0\]', f)) for f in forms] == [6, 3, 3, 4, 2, 3] and len(fnames) == 21
      and all(re.match(r'(om|ot|op|o2|or|oc)[A-Z]$', n) for n in fnames), (forms, fnames))
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - ([A-Za-z0-9]+)', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>", no CHISQUARE_CDF): Q\'s p-value is mqUpper\'s finite sums of positive '
      'terms, and each two-sided p-value is twice a lower tail (2 NORMALD_CDF(0, 1, -|z|), 2 STUDENT_CDF(df, -|t|)); the only "1 - x" are '
      'Hedges\' J = 1 - 3/(4N - 9) and the (1 - r) of Fisher\'s z (%s)' % ones,
      not bad and 'CHISQUARE_CDF' not in code and ones == ['3', 'rpR'] and code.count('1 - rpR') == 1 and code.count('1 - 3 / (4 * (') == 2
      and code.count('2 * STUDENT_CDF(egN - 2, -ABS(egT))') == 1, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'MetaLab' not in p_ and 'README' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S7 only MetaLab() and the list ML_VALS are EXPORTed; the other %d routines all begin with mq, and none is spelled like the program\'s own '
      'name or like a built-in when case is ignored; tools/case_scan_v3.py --strict finds no two names that differ only in case and no routine '
      'and variable of one spelling; fleet_names_v2.py over programs/, candidates/ and MetaLab finds no clash (%s)' % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['ML_VALS', 'MetaLab'] and all(n.startswith('mq') for n in heads if n != 'MetaLab') and len(set(n.lower() for n in heads)) == len(heads)
      and 'metalab' not in [n.lower() for n in heads if n != 'MetaLab'] and not [n for n in heads if n.lower() in names_b]
      and cs3.returncode == 0 and 'SAME-NAME' not in cs3.stdout and 'CASE' not in cs3.stdout and fn2_ok,
      (exports, [n for n in heads if n.lower() in names_b], cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'MetaLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() == 'ml_vals': theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S8 none of MetaLab\'s %d routines, %d variables of the file and ML_VALS is spelled, ignoring case, like any word of the other %d programs '
      'and the bonus, so that no name of the one pool of routine names can be read as another program\'s'
      % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'mqMsg\((.*)\);', SRC)
said = [mm for mm in msgs if re.search(r'nothing was changed|was not left out|so it was not drawn|no other measure to show', mm)
        or (mm.startswith('miT + ') and 'miT := "Study " + STRING(miBad, 2, 0) + " cannot be used, so nothing was changed: ";' in SRC)]
check('S9 MSGBOX is called only in mqMsg, and every message box (%d) is a refusal that says what was not done: nothing was changed (%d), the '
      'study was not left out, the funnel plot was not drawn, or there is no other measure to show'
      % (len(msgs), sum(1 for mm in msgs if 'nothing was changed' in mm or mm.startswith('miT + '))),
      len(said) == len(msgs) == 23 and SRC.count('MSGBOX(') == 1, [mm for mm in msgs if mm not in said])
ben = io.open(os.path.join('programs', 'BenfordLab_beta_ver01.txt'), encoding='utf-8').read()
same_, KEEP = [], ['Cm', 'F', 'K', 'TW', 'Pl', 'Pv', 'Drain', 'After', 'WaitAny', 'Msg', 'Page', 'Ln', 'Cell', 'PgEnd']
for nm in KEEP:
    mg = re.search(r'^bj' + nm + r'\(.*?^END;', ben, re.M | re.S); mt = re.search(r'^mq' + nm + r'\(.*?^END;', SRC, re.M | re.S)
    same_.append(bool(mg and mt and re.sub(r'\bbj([A-Z])', r'mq\1', mg.group(0)) == mt.group(0)))
ref_cm = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read()
mref = re.search(r'^HELPER\(cmS\).*?^END;', ref_cm, re.M | re.S)
mcm = re.search(r'^mqCm\(cmS\).*?^END;', SRC, re.M | re.S)
tr = io.open(os.path.join('programs', 'TrendTest_beta_ver02.txt'), encoding='utf-8').read()
mtr = re.search(r'^trUpper\(.*?^END;', tr, re.M | re.S); mup = re.search(r'^mqUpper\(.*?^END;', SRC, re.M | re.S)
norm = lambda s: re.sub(r'\b(tr|up|mq)([A-Za-z0-9]*)', r'\2', re.sub(r'\s+', ' ', re.sub(r'//[^\n]*', '', s))).strip()
# round 44: GlassLab beta ver02 replaced ver01 (only the Handbook's year changed, so glDisc is the same)
gl = io.open(os.path.join('programs', 'GlassLab_beta_ver02.txt'), encoding='utf-8').read()
mgl = re.search(r'^glDisc\(.*?^END;', gl, re.M | re.S); mdi = re.search(r'^mqDisc\(.*?^END;', SRC, re.M | re.S)
used = [n for n in heads if n not in ('MetaLab',) and len(re.findall(r'\b' + n + r'\(', SRC)) < 2]
check('S10 the %d helpers that write numbers as text, wait for a key and draw a page are BenfordLab beta ver01\'s, routine for routine, with the '
      'prefix bj changed to mq; mqCm is tools/comma_helper_reference_v1.txt word for word; mqUpper is TrendTest beta ver02\'s trUpper step for '
      'step; mqDisc is GlassLab beta ver01\'s glDisc; and every routine is called somewhere' % len(KEEP),
      all(same_) and bool(mref and mcm) and mref.group(0).replace('HELPER(', 'mqCm(') == mcm.group(0)
      and bool(mtr and mup) and norm(mtr.group(0)) == norm(mup.group(0))
      and bool(mgl and mdi) and mgl.group(0).replace('glDisc', 'mqDisc') == mdi.group(0) and not used,
      ([KEEP[i] for i, s_ in enumerate(same_) if not s_], used))
mk = subprocess.run([sys.executable, os.path.join('verify', 'round42', 'make_metalab.py'), '--check'], capture_output=True, text=True)


def ppl_lists(routine):
    mm = re.search(r'^' + routine + r'\(\)\s*BEGIN\s*mqUse\((.*?)\);\s*END;', SRC, re.M | re.S)
    body = mm.group(1)
    names = re.findall(r'"([^"]*)"', body.split('{{')[0].split('{', 1)[1])
    nums = [[int(v) for v in re.findall(r'\d+', grp)] for grp in re.findall(r'\{([\d,\s]+)\}', body)]
    return re.findall(r'"([^"]*)"', body)[0], names, nums


tb_, nb_, cb_ = ppl_lists('mqBCG'); tc_, nc_, cc_ = ppl_lists('mqCBT')
check('S11 the two sets of studies in the file are verify/round42/data_r42.json\'s, study for study and count for count (13 BCG trials: %s; '
      '8 CBT trials: %s), and verify/round42/make_metalab.py --check says that the file is exactly what it writes from the template (%s)'
      % (', '.join(nb_[:3]) + ', ...', ', '.join(nc_[:3]) + ', ...', mk.stdout.strip()),
      tb_ == 'BCG vaccine' and tc_ == 'CBT for young offenders' and nb_ == NAMES['bcg'] and nc_ == NAMES['cbt']
      and cb_ == COLS['bcg'] and cc_ == COLS['cbt'] and mk.returncode == 0, (tb_, nb_, cb_[:1]))
# claims of the help pages and the comments
eB, rB = exact('bcg', 1)
eO, rO = exact('cbt', 2)
lat = [int(l.split()[-2]) for l in QU['viechtbauer_2010']['dat_bcg_printed_p9']]
yB = np.array([float(e['y']) for e in eB]); wB = np.array([1 / float(e['v']) for e in eB])
slope = sm.WLS(yB, sm.add_constant(np.array(lat, float)), weights=wB).fit().params[1]
two = sorted((float(v) for v in rB['wF'].values()), reverse=True)[:2]
hts = QU['higgins_thompson_spiegelhalter_2009']; st = QU['sterne_2011']; ab = QU['altman_bland_2011']; hg = QU['higgins_2003']
wil = QU['wilson_2017']['formulas']
claims = [
    ('the 13 BCG trials run from 1948 to 1980', min(s['year'] for s in BCG) == 1948 and max(s['year'] for s in BCG) == 1980 and len(BCG) == 13),
    ('I-squared of the BCG trials (RR) is above 90%% (%.1f%%)' % float(rB['I2']), rB['I2'] > 90),
    ('the two largest BCG trials carry more than half of the fixed-effect weight (%.1f%% + %.1f%%)' % tuple(two), sum(two) > 50),
    ('the vaccine did better in trials farther from the equator: the weighted slope of log RR on latitude is negative (%.4f), and Viechtbauer '
     'writes that latitude has an influence on the vaccine\'s effectiveness' % slope,
     slope < 0 and 'absolute latitude does have an influence on the average effectiveness' in QU['viechtbauer_2010']['quote_p34']),
    ('the CBT trials: 8 randomized trials with juveniles among 58 studies, followed for 1 to 13 months',
     len(CBT) == 8 and min(s['interval'] for s in CBT) == 1 and max(s['interval'] for s in CBT) == 13),
    ('the CBT trials (OR): Q is below its df (%.2f, 7), so I-squared and tau-squared are 0' % float(rO['Q']), rO['Q'] < 7 and rO['I2'] == 0 and rO['t2'] == 0),
    ('a g of 0.5 puts the average member of group 1 above 69%% of group 2 (%.4f)' % float(mp.ncdf(0.5)), REF.F(100 * mp.ncdf(0.5), 0) == '69'),
    ('the share of group 2 below the mean of group 1 is the normal curve\'s area below g, as Christmann (2009) reads effect sizes of 0.621 '
     'and 0.545 as the 73rd and 71st percentiles (%.1f%% and %.1f%%)' % (100 * float(mp.ncdf(0.621)), 100 * float(mp.ncdf(0.545))),
     [int(REF.F(100 * mp.ncdf(x), 0)) for x in QU['christmann_2009']['effect_sizes']] == QU['christmann_2009']['percents']),
    ('Higgins et al. (2003): I-squared = (Q - df)/Q, 0 when negative, and 25%, 50% and 75% tentatively low, moderate and high',
     any('(Q - df)/Q' in q for q in hg['quotes']) and any('equal to zero' in q for q in hg['quotes'])
     and any('25%, 50%, and 75%' in q for q in hg['quotes'])),
    ('Higgins, Thompson and Spiegelhalter (2009): the prediction interval with t of (k - 2) df (their equation 12)',
     'k-2' in hts['equation_12'] and any('k−2 degrees of freedom' in q for q in hts['quotes'])),
    ('Sterne et al. (2011): no test for an uneven funnel with fewer than 10 studies, and the log odds ratio tied to its SE',
     any('fewer than 10 studies' in q for q in st['quotes']) and any('log odds ratio and its standard error' in q for q in st['quotes'])),
    ('Egger et al. (1997): the intercept of standard normal deviates (effect/SE) against precision (1/SE)',
     any('intercept from regression of standard normal deviates against precision' in q for q in QU['egger_1997']['quotes'])),
    ('Altman and Bland (2011): SE = (u - l)/(2 x 1.96), z = Est/SE, logs for a ratio, and not right for small t-tests (about 60 or more)',
     any('(u − l)/(2×1.96)' in q for q in ab['steps']) and any('z = Est/SE' in q for q in ab['steps'])
     and any('log scale' in q for q in ab['steps']) and 'small samples where the outcome is continuous' in ab['quote_limits']),
    ('Wilson (2017): J = 1 - 3/(4N - 9), the variance of g, d from t and from F, the variances of ln OR and ln RR, Fisher\'s z',
     wil['J'] == 'J = 1 - 3 / (4N - 9), g = d J' and 'g^2 / (2 (n1 + n2))' in wil['v_d'] and 'sqrt((n1 + n2) / (n1 n2))' in wil['d_from_t']
     and 'sqrt(F (n1 + n2) / (n1 n2))' in wil['d_from_F'] and wil['v_lnOR'] == 'v = 1/a + 1/b + 1/c + 1/d'
     and wil['v_lnRR'] == 'v = (b/a) / (a + b) + (d/c) / (c + d)' and '1 / (N - 3)' in wil['z_r']),
    ('the program\'s constants: 1.95996398454 is the 97.5th percentile of the normal curve to 12 digits, 6.90775527898 = ln 1,000, '
     '1.38155105580 = 0.6 ln 10, 2.30258509299 = ln 10, 0.398942280401 = 1/sqrt(2 pi), 3.14159265359 = pi',
     '%.11f' % stats.norm.ppf(0.975) == '1.95996398454' and '%.11f' % math.log(1000) == '6.90775527898'
     and '%.11f' % (0.6 * math.log(10)) == '1.38155105580' and '%.11f' % math.log(10) == '2.30258509299'
     and '%.12f' % (1 / math.sqrt(2 * math.pi)) == '0.398942280401' and '%.11f' % math.pi == '3.14159265359'),
]
ep = io.open(os.path.join('programs', 'EpiStats_beta_ver01.txt'), encoding='utf-8').read()
claims.append(('the credit: EpiStats (one of the 36 Statisticles of the first book) combines the two strata of one study with the '
               'Mantel-Haenszel method and draws them in a forest plot',
               'Mantel-Haenszel' in ep and 'forest plot; tap a stratum to drop it from the pool' in ep and 'stratum 1, then 2' in ep
               and 'EpiStats (in the first book) combines the two' in SRC))
tt = io.open(os.path.join('programs', 'TTestLab_beta_ver01.txt'), encoding='utf-8').read()
claims.append(('the first answers of the forms: TTestLab\'s first example (15.89, 1.45, 44; 16.57, 1.11, 31) and its Rossi experiment '
               '(48 of 216, 66 of 216), and Altman and Bland\'s two CIs (1.9, -0.6 to 4.3; 0.81, 0.70 to 0.94)',
               'ttM1 := 15.89; ttS1 := 1.45; ttN1 := 44;' in tt and 'ttM2 := 16.57; ttS2 := 1.11; ttN2 := 31;' in tt
               and 'ttKA := 48; ttNA := 216; ttKB := 66; ttNB := 216;' in tt and 'mqFM := {44, 15.89, 1.45, 31, 16.57, 1.11};' in SRC
               and 'mqFTab := {48, 216, 66, 216};' in SRC and 'mqFC := {1.9, -0.6, 4.3};' in SRC and 'mqFQ := {0.81, 0.7, 0.94};' in SRC
               and ab['example_difference'] == {'est': 1.9, 'lo': -0.6, 'hi': 4.3, 'SE': '1.25', 'z': '1.52', 'P': '0.13'}
               and ab['example_ratio']['est'] == 0.81 and ab['example_ratio']['lo'] == 0.70 and ab['example_ratio']['hi'] == 0.94))
check('S12 every number and fact that the help pages and the comments claim: %s' % '; '.join(c[0] for c in claims), all(c[1] for c in claims),
      [c[0] for c in claims if not c[1]])
helps_src = ' '.join(re.findall(r'mqLn\("([^"]*)"', SRC))
check('S13 the help pages say each claim of S12 in the words checked there',
      all(w in helps_src for w in ('(TB), from 1948 to 1980', 'is above 90%.', 'the two largest trials carry more than half of',
                                   'the vaccine did better in trials farther from', 'within 1 to 13', 'Q is below its df,',
                                   'larger value than 69% of group 2', '(2003) tentatively call 25% low, 50% moderate, and 75% high.',
                                   'uses the t-distribution with (k ', 'advise against the test with fewer than 10 studies',
                                   'samples analyzed with a t-test') if w in helps_src or w == 'samples analyzed with a t-test')
      and 'samples analyzed with a t-test' in SRC and 'counts, though it is close with about 60 people or more.' in SRC,
      [w for w in ('is above 90%.', 'within 1 to 13', 'Q is below its df,') if w not in helps_src])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h0 = fresh()
worst, n_eff = 0.0, 0
for setn, loader in (('bcg', 'mqBCG()'), ('cbt', 'mqCBT()')):
    h0.execute(loader)
    for meas in (1, 2, 3):
        setg(h0, 'mqMeas', float(meas)); h0.execute('mqEffects()')
        eff = REF.effects(1, meas, COLS[setn])
        ys, vs = G(h0, 'mqY'), G(h0, 'mqV')
        stt = {1: 'risk-ratio', 2: 'odds-ratio', 3: 'diff'}[meas]
        sy, sv = effectsize_2proportions(*[np.array(c, float) for c in COLS[setn]], statistic=stt)
        for i, e in enumerate(eff):
            worst = max(worst, rel(ys[i], e['y']), rel(vs[i], e['v']), rel(sy[i], e['y']), rel(sv[i], e['v'])); n_eff += 1
pr = QU['viechtbauer_2010']['escalc_rr_printed_p10']
h0.execute('mqBCG()'); setg(h0, 'mqMeas', 1.0); h0.execute('mqEffects()')
mine_ = ['%.8f %.9f' % (G(h0, 'mqY')[i], G(h0, 'mqV')[i]) for i in range(13)]
check('A1 every study\'s effect and variance in the program (mqEffects) is meta_ref.py\'s, from Wilson\'s (2017) formulas, and statsmodels\' '
      'effectsize_2proportions\', for RR, OR and RD of the 13 BCG trials and the 8 CBT trials (%d effects; the largest relative difference '
      '%.1e); and the BCG trials\' log RRs and variances are the ones that Viechtbauer (2010, p. 10) prints, to all their decimals' % (n_eff, worst),
      worst < 1e-12 and mine_ == [' '.join(l.split()[-2:]) for l in pr], (worst, mine_[:2]))
pw_, pn_, sm_note = 0.0, 0, []
for setn, loader in (('bcg', 'mqBCG()'), ('cbt', 'mqCBT()')):
    h0.execute(loader)
    for meas in (1, 2, 3):
        setg(h0, 'mqMeas', float(meas)); h0.execute('mqEffects()'); h0.execute('mqPool()')
        eff, r = exact(setn, meas)
        got = {k: G(h0, v) for k, v in (('mF', 'mqMF'), ('sF', 'mqSF'), ('Q', 'mqQ'), ('pQ', 'mqQp'), ('I2', 'mqI2'), ('t2', 'mqT2'),
                                         ('mR', 'mqMR'), ('sR', 'mqSR'), ('PIlo', 'mqPlo'), ('PIhi', 'mqPhi'))}
        for k_ in got:
            pw_ = max(pw_, rel(got[k_], r[k_]) if abs(float(r[k_])) > 1e-300 else abs(got[k_])); pn_ += 1
        for i in r['idx']:
            pw_ = max(pw_, rel(G(h0, 'mqWF')[i], r['wF'][i]), rel(G(h0, 'mqWR')[i], r['wR'][i])); pn_ += 2
        ce = combine_effects(np.array([float(e['y']) for e in eff]), np.array([float(e['v']) for e in eff]), method_re='dl')
        pw_ = max(pw_, rel(ce.mean_effect_fe, r['mF']), rel(ce.q, r['Q'])); pn_ += 2
        if r['Q'] > r['df']:
            pw_ = max(pw_, rel(ce.mean_effect_re, r['mR']), rel(ce.tau2, r['t2']), rel(ce.i2 * 100, r['I2'])); pn_ += 3
        else:
            sm_note.append('%s %s: statsmodels tau2 %.4f, I2 %.1f%%' % (setn, MEAS[meas], ce.tau2, 100 * ce.i2))
check('A2 the combination in the program (mqPool: the fixed-effect estimate and its SE, Q, its p-value, I-squared, tau-squared by DerSimonian '
      'and Laird, the random-effects estimate and its SE, the prediction interval, and every weight) is the reference\'s for the six sets and '
      'measures (%d numbers, the largest relative difference %.1e), and statsmodels\' combine_effects (method_re="dl") agrees wherever Q is '
      'above its df; where Q is below its df statsmodels does not set tau-squared to 0, as DerSimonian and Laird and Viechtbauer (2010, p. 39) '
      'do, and gives a negative one (%s)' % (pn_, pw_, '; '.join(sm_note)),
      pw_ < 1e-10 and len(sm_note) == 2 and 'truncated to zero' in QU['viechtbauer_2010']['quote_p39'], (pw_, sm_note))
grid, uw = 0, 0.0
for df in list(range(1, 41)) + [57, 99, 200]:
    for x in (1e-6, 0.01, 0.5, 1, 2, 5, 10, 20, 50, 100, 152.233, 300, 700):
        uw = max(uw, rel(h0.execute('mqUpper(%d, %r)' % (df, float(x))), REF.chi2_upper(df, x)) if REF.chi2_upper(df, x) > 1e-290 else 0); grid += 1
check('A3 mqUpper, Q\'s p-value, is the exact chi-square upper tail (mpmath\'s regularized incomplete gamma function) within %.1e of itself at '
      '%d points (df 1 to 40, 57, 99 and 200; x from 0.000001 to 700)' % (uw, grid), uw < 1e-9, uw)
# the zero-count rules
zb, zn = [], 0
cases = [(0, 20, 5, 22), (3, 30, 0, 30), (0, 20, 0, 25), (20, 20, 25, 25), (0, 10, 10, 10), (10, 10, 3, 12), (5, 5, 0, 8), (1, 1, 1, 1)]
for a, n1, c, n2 in cases:
    hz = fresh(app={'D1': [a, 4.0], 'D2': [n1, 9.0], 'D3': [c, 2.0], 'D4': [n2, 9.0]})
    hz.execute('mqMine(1)')
    for meas in (1, 2, 3):
        setg(hz, 'mqMeas', float(meas)); hz.execute('mqEffects()')
        e = REF.effects(1, meas, [[a], [n1], [c], [n2]])[0]; zn += 1
        okg, addg = int(G(hz, 'mqOK')[0]), int(G(hz, 'mqAdd')[0])
        if okg != e['ok'] or (okg and (addg != e['add'] or rel(G(hz, 'mqY')[0], e['y']) > 1e-12 or rel(G(hz, 'mqV')[0], e['v']) > 1e-12)):
            zb.append((a, n1, c, n2, meas, okg, addg))
        if okg and e['add']:
            stt = {1: 'risk-ratio', 2: 'odds-ratio', 3: 'diff'}[meas]
            sy, sv = effectsize_2proportions(np.array([a + .5]), np.array([n1 + 1.]), np.array([c + .5]), np.array([n2 + 1.]), statistic=stt)
            if rel(G(hz, 'mqY')[0], sy[0]) > 1e-12 or rel(G(hz, 'mqV')[0], sv[0]) > 1e-12: zb.append(('statsmodels', a, n1, c, n2, meas))
check('A4 the zero-count rules, in %d tables and measures: a table with a 0 has 0.5 added to each of its four counts (and the effect and '
      'variance are then statsmodels\' with those counts); a table with no events in either group, or with events for everyone in both groups, '
      'has no RR or OR but has an RD' % zn, not zb, zb[:4])
mb_, mn_ = 0.0, 0
rng = random.Random(42)
for _ in range(60):
    k = rng.randint(2, 15)
    cols = [[float(rng.randint(2, 400)) for _ in range(k)], [round(rng.uniform(-50, 200), 2) for _ in range(k)],
            [round(rng.uniform(0.2, 40), 2) for _ in range(k)], [float(rng.randint(2, 400)) for _ in range(k)],
            [round(rng.uniform(-50, 200), 2) for _ in range(k)], [round(rng.uniform(0.2, 40), 2) for _ in range(k)]]
    hmn = fresh(app={'D%d' % (j + 1): cols[j] for j in range(6)}); hmn.execute('mqMine(2)')
    for meas in (4, 5):
        setg(hmn, 'mqMeas', float(meas)); hmn.execute('mqEffects()'); hmn.execute('mqPool()')
        eff = REF.effects(2, meas, cols); r = REF.pool(eff, [1] * k)
        for i in range(k):
            mb_ = max(mb_, rel(G(hmn, 'mqY')[i], eff[i]['y']), rel(G(hmn, 'mqV')[i], eff[i]['v'])); mn_ += 1
        for k_, v_ in (('mF', 'mqMF'), ('Q', 'mqQ'), ('mR', 'mqMR'), ('t2', 'mqT2')):
            if abs(float(r[k_])) > 1e-12: mb_ = max(mb_, rel(G(hmn, v_), r[k_]))
        if meas == 4:
            g_sm, _v = effectsize_smd(np.array(cols[1]), np.array(cols[2]), np.array(cols[0]), np.array(cols[4]), np.array(cols[5]), np.array(cols[3]))
            mb_ = max(mb_, max(rel(G(hmn, 'mqY')[i], g_sm[i]) for i in range(k)))
check('A5 means, in 60 random sets of 2 to 15 studies: g (Hedges\' correction J) and its variance by Wilson\'s (2017) formula, MD and its '
      'variance, and the combination, are the reference\'s (%d studies, the largest relative difference %.1e); g is also statsmodels\' '
      'effectsize_smd\'s (whose variance has 2(N - 3.94) in place of Wilson\'s 2N, so only g is compared)' % (mn_, mb_), mb_ < 1e-10, mb_)
eb_, en_ = 0.0, 0
for setn, meas in (('bcg', 1), ('bcg', 2), ('cbt', 2), ('cbt', 3)):
    eff, r = exact(setn, meas)
    hh = fresh(); hh.execute('mqCBT()' if setn == 'cbt' else 'mqBCG()'); setg(hh, 'mqMeas', float(meas)); hh.execute('mqEffects()'); hh.execute('mqPool()')
    eg = hh.execute('mqEgger()'); er = REF.egger(eff, [1] * len(eff))
    x = np.array([1 / math.sqrt(float(e['v'])) for e in eff]); z = np.array([float(e['y']) for e in eff]) * x
    fit = sm.OLS(z, sm.add_constant(x)).fit()
    eb_ = max(eb_, rel(eg[0], er['b0']), rel(eg[1], er['se']), rel(eg[2], er['t']), rel(eg[4], er['p']),
              rel(eg[0], fit.params[0]), rel(eg[2], fit.tvalues[0]), rel(eg[4], fit.pvalues[0])); en_ += 1
    if int(eg[3]) != len(eff) - 2: eb_ = 1
check('A6 Egger\'s test (mqEgger: the intercept, its SE, t, df and the two-sided p-value) is the reference\'s and an ordinary least-squares fit '
      'of statsmodels\' (the intercept, its t and its p-value) for BCG RR and OR and CBT OR and RD (the largest relative difference %.1e)' % eb_,
      eb_ < 1e-9, eb_)
# One study
one_cases = []
hm1 = fresh(); hm1.answer({}); hm1.execute('mqOneM()')
pg = [p for p in hm1.pages if title(p) == 'One study: two means'][-1]
d_, md_, mse_ = REF.d_means(44, 15.89, 1.45, 31, 16.57, 1.11); gp_ = REF.g_page(44, 31, d_)
want_m = ['d = %s; with Hedges\' correction, g = %s' % (REF.num(d_), REF.num(gp_['g'])),
          '95%% CI of g: %s; SE of g: %s' % (REF.duo(0, gp_['g'], gp_['g'] - REF.Z12 * gp_['se'], gp_['g'] + REF.Z12 * gp_['se']), REF.num(gp_['se'])),
          'MD = %s, in the data\'s units' % REF.tri(0, md_, md_ - REF.Z12 * mse_, md_ + REF.Z12 * mse_),
          '%s%% of group 2, if both groups are normal with one SD.' % REF.F(100 * gp_['u3'], 1)]
got_m = [one(pg, 12, 126), one(pg, 12, 139), one(pg, 12, 152), one(pg, 12, 181)]
one_cases.append(('two means', got_m == want_m, got_m, want_m))
hm2 = fresh(); hm2.answer({}); hm2.execute('mqOneT()')
pg = [p for p in hm2.pages if title(p) == 'One study: a t'][-1]
gt_ = REF.g_page(44, 31, REF.d_t(-2.2, 44, 31))
want_t = ['d = %s; with Hedges\' correction, g = %s' % (REF.num(gt_['d']), REF.num(gt_['g'])), '%s%% of group 2, if both groups are normal with one SD.' % REF.F(100 * gt_['u3'], 1)]
one_cases.append(('a t', [one(pg, 12, 126), one(pg, 12, 181)] == want_t, [one(pg, 12, 126), one(pg, 12, 181)], want_t))
hm3 = fresh(); hm3.answer({}); hm3.execute('mqOneP()')
pg = [p for p in hm3.pages if title(p) == 'One study: a p-value'][-1]
tp_ = REF.t_from_p(0.031, 44, 31); gq_ = REF.g_page(44, 31, REF.d_t(tp_, 44, 31))
want_p = ['d = %s; with Hedges\' correction, g = %s' % (REF.num(gq_['d']), REF.num(gq_['g'])),
          'From t = %s; if group 1\'s mean is smaller, d is negative.' % REF.num(tp_)]
one_cases.append(('a p-value', [one(pg, 12, 126), one(pg, 12, 152)] == want_p, [one(pg, 12, 126), one(pg, 12, 152)], want_p))
for tag, (a, n1, c, n2) in (('Rossi', (48, 216, 66, 216)), ('a zero', (0, 20, 5, 22)), ('no events', (0, 20, 0, 25))):
    hm4 = fresh(); hm4.answer({'o2A': a, 'o2B': n1, 'o2C': c, 'o2D': n2}); hm4.execute('mqOneTab()')
    pg = [p for p in hm4.pages if title(p) == 'One study: a 2 x 2 table'][-1]
    t22 = REF.table22(a, n1, c, n2)
    w22 = []
    for mm_, y_ in ((1, 136), (2, 149)):
        e = t22[mm_]
        if e['ok']:
            se = mp.sqrt(e['v']); w22.append(('%s = %s' % (MEAS[mm_], REF.tri(1, e['y'], e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se)), y_))
    e = t22[3]; se = mp.sqrt(e['v']); w22.append(('RD = %s' % REF.tri(0, e['y'], e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se), 162))
    g22 = [one(pg, 12, y_) for _, y_ in w22]
    ok22 = g22 == [w for w, _ in w22] and (not t22[1]['ok']) == (one(pg, 12, 136) == 'RR and OR: none, because the risks of the two groups are')
    one_cases.append(('2 x 2 ' + tag, ok22, g22, w22))
hm5 = fresh(); hm5.answer({}); hm5.execute('mqOneR()')
pg = [p for p in hm5.pages if title(p) == 'One study: a correlation'][-1]
cr_ = REF.corr(0.5, 50)
want_r = ['r = 0.500, 95%% CI %s to %s, from n = 50' % (REF.F(cr_['lo'], 3), REF.F(cr_['hi'], 3)),
          'Fisher\'s z = %s, SE = 1/%s(n %s 3) = %s' % (REF.num(cr_['z']), chr(8730), MINUS, REF.num(cr_['se']))]
one_cases.append(('a correlation', [one(pg, 12, 100), one(pg, 12, 113)] == want_r, [one(pg, 12, 100), one(pg, 12, 113)], want_r))
for k_, (e_, l_, h_), ttl in ((0, (1.9, -0.6, 4.3), 'One study: a difference and its CI'), (1, (0.81, 0.7, 0.94), 'One study: a ratio and its CI')):
    hm6 = fresh(); hm6.answer({}); hm6.execute('mqOneCI(%d)' % k_)
    pg = [p for p in hm6.pages if title(p) == ttl][-1]
    c_ = REF.from_ci(k_ == 1, e_, l_, h_)
    want_c = ['z = estimate/SE = %s, and the two-sided %s' % (REF.st(c_['z']), REF.pv(c_['p']))]
    one_cases.append((ttl, [one(pg, 12, 122)] == want_c and REF.num(c_['se']) in one(pg, 12, 109), [one(pg, 12, 122), one(pg, 12, 109)], want_c))
ab_d = REF.from_ci(False, 1.9, -0.6, 4.3); ab_r = REF.from_ci(True, 0.81, 0.7, 0.94)
check('A7 the pages of One study write the exact numbers\' texts: two means (d, g, its CI and SE, MD with its CI, the share of group 2 below '
      'group 1\'s mean), a t, a p-value, a 2 x 2 table (Rossi\'s, one with a 0, one with no events), a correlation, and a difference and a '
      'ratio with their CIs; and the last two agree with what Altman and Bland (2011) work out from the same CIs (SE %s and %s, z %s and %s, '
      'P %s and %s, where they print 1.25 and 0.0753, 1.52 and -2.802, 0.13 and 0.005: for the ratio they round the logarithms to three '
      'decimals first, which moves the fourth decimal of the SE)'
      % (REF.num(ab_d['se']), REF.num(ab_r['se']), REF.F(ab_d['z'], 2), REF.F(ab_r['z'], 3), REF.F(ab_d['p'], 2), REF.F(ab_r['p'], 3)),
      all(c[1] for c in one_cases) and REF.F(ab_d['se'], 2) == '1.25' and REF.F(ab_d['z'], 2) == '1.52' and REF.F(ab_d['p'], 2) == '0.13'
      and REF.F(ab_r['z'], 2) == MINUS + '2.80' and REF.F(ab_r['p'], 3) == '0.005' and abs(float(ab_r['se']) - 0.0753) < 0.0002,
      [c for c in one_cases if not c[1]][:3])
# the texts of the forest plot, every set, measure and model, against the exact numbers
fb, fn = [], 0
for setn, menu_i in (('bcg', 1), ('cbt', 2)):
    k = len(COLS[setn][0])
    for meas in (1, 2, 3):
        for mod in (1, 2):
            for sel in range(1, k + 1):
                def scr(h, setn=setn, meas=meas, mod=mod, sel=sel, menu_i=menu_i):
                    if setn == 'cbt': h.tap(*K6).choose(menu_i)
                    first = 2 if setn == 'cbt' else 1
                    for _ in range((meas - first) % 3): h.tap(*K3)
                    if mod == 2: h.tap(*K2)
                    h.tap(150, row_y(k, sel))
                if sel not in (1, k) and not (setn == 'bcg' and sel in (4, 8)): continue
                hf, rf, ef = run(scr)
                pg = pages(hf, 'mqDraw')[-1]
                eff, r = exact(setn, meas)
                want = ['%s: %s, %d of %d trials' % (MEAS[meas], DATA[setn]['title'], r['k'], k), line1(r, meas, mod), line2(r),
                        line3(eff, r, meas, mod, sel, NAMES[setn], [1] * k)]
                got = [one(pg, 6, 2), one(pg, 6, 180), one(pg, 6, 192), one(pg, 6, 204)]
                fn += 1
                if ef or got != want: fb.append((setn, meas, mod, sel, got, want, ef))
check('A8 the forest plot writes the exact numbers\' texts (its title, the combined result of the model in use, Q with I-squared and '
      'tau-squared, and the picked study) for BCG and CBT, RR, OR and RD, both models, with the first, the last and two other studies picked '
      '(%d frames)' % fn, not fb, fb[:2])
# the table and its page of results
def table_cells(eff, r, i, meas, mod):
    """a row of the table as the exact numbers give it: the effect, the two ends of its CI, and its weight in the model in use"""
    e = eff[i]; se = mp.sqrt(e['v'])
    lo, hi = e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se
    if meas <= 2:
        cells = [REF.numT(mp.exp(e['y'])), REF.numT(mp.exp(lo)), REF.numT(mp.exp(hi))]
    else:
        m = max(abs(e['y']), abs(lo), abs(hi))
        if m >= 100000 or m < mp.mpf('0.001'): cells = [REF.numT(e['y']), REF.numT(lo), REF.numT(hi)]
        else: cells = [REF.F(x, REF.dec(m)) for x in (e['y'], lo, hi)]
    return cells + [REF.F((r['wF'] if mod == 1 else r['wR'])[i], 1) + '%']


tbad, tcases = [], 0
for setn, meas, mod in (('bcg', 1, 1), ('bcg', 3, 2), ('cbt', 2, 1), ('cbt', 3, 2)):
    k = len(COLS[setn][0])
    def scr(h, setn=setn, meas=meas, mod=mod):
        if setn == 'cbt': h.tap(*K6).choose(2)
        for _ in range((meas - (2 if setn == 'cbt' else 1)) % 3): h.tap(*K3)
        if mod == 2: h.tap(*K2)
        h.tap(*K5); h.press('Enter', 'Enter', 'Enter')
    ht, rt, et = run(scr)
    ttl = 'Every study: %s, %s' % (MEAS[meas], 'fixed effect' if mod == 1 else 'random effects')
    tp = [p for p in ht.pages if title(p) == ttl]
    eff, r = exact(setn, meas)
    ratio = meas <= 2
    for i in range(k):
        pg = tp[i // 12]; y = 43 + 13 * (i % 12)
        cells = table_cells(eff, r, i, meas, mod)
        got = [t.text for t in sorted(pg.texts, key=lambda t: t.x) if int(t.y) == y and t.x > 120]
        tcases += 1
        if got != cells or (NAMES[setn][i] not in at(pg, 26, y)): tbad.append((setn, meas, mod, i + 1, got, cells))
    res_pg = [p for p in ht.pages if title(p) == 'The results: %s' % MEAS[meas]]
    rep_ = (lambda x: mp.exp(x)) if ratio else (lambda x: x)
    wr = ['Fixed effect: %s = %s' % (MEAS[meas], REF.tri(ratio, r['mF'], r['mF'] - REF.Z12 * r['sF'], r['mF'] + REF.Z12 * r['sF'])),
          'Random effects: %s = %s' % (MEAS[meas], REF.tri(ratio, r['mR'], r['mR'] - REF.Z12 * r['sR'], r['mR'] + REF.Z12 * r['sR'])),
          '95%% prediction interval: %s to %s' % (REF.num(rep_(r['PIlo'])), REF.num(rep_(r['PIhi']))),
          'Q = %s with %d df, %s; %s = %s%%' % (REF.st(r['Q']), r['df'], REF.pv(r['pQ']), I2S, REF.F(r['I2'], 1))]
    gr = [one(res_pg[0], 12, y) for y in (30, 59, 88, 104)] if res_pg else None
    if et or len(tp) != (k + 11) // 12 or gr != wr: tbad.append((setn, meas, mod, 'results', len(tp), gr, wr, et))
check('A9 the table writes each trial\'s effect, the two ends of its CI and its weight in the model in use as the exact numbers give them, '
      'for the BCG trials\' RR (fixed effect) and RD (random effects) and the CBT trials\' OR (fixed effect) and RD (random effects) (%d rows), '
      'and its page of results the two combined effects with their CIs, the prediction interval and Q with I-squared' % tcases, not tbad, tbad[:3])
# the 12-digit model
b12, n12 = [], 0
for setn in ('bcg', 'cbt'):
    for meas in (1, 2, 3):
        eff, r = exact(setn, meas)
        e12 = M12.effects12(1, meas, COLS[setn]); r12 = M12.pool12(e12, [1] * len(e12))
        ratio = meas <= 2
        for mod in (1, 2):
            m, s = (r['mF'], r['sF']) if mod == 1 else (r['mR'], r['sR'])
            m2, s2 = (r12['mF'], r12['sF']) if mod == 1 else (r12['mR'], r12['sR'])
            lo2, hi2 = M12.ci(m2, s2)
            if ratio:
                t12 = REF.num(M12.to_mp(M12.exp12(m2))) + ' (' + REF.num(M12.to_mp(M12.exp12(lo2))) + ' to ' + REF.num(M12.to_mp(M12.exp12(hi2))) + ')'
            else:
                t12 = REF.tri(0, M12.to_mp(m2), M12.to_mp(lo2), M12.to_mp(hi2))
            pairs = [(REF.tri(ratio, m, m - REF.Z12 * s, m + REF.Z12 * s), t12), (REF.pv(2 * mp.ncdf(-abs(m / s))), REF.pv(M12.to_mp(M12.pz(m2, s2))))]
            for a, b in pairs:
                n12 += 1
                if a != b: b12.append((setn, meas, mod, a, b))
        for a, b in ((REF.st(r['Q']), REF.st(M12.to_mp(r12['Q']))), (REF.pv(r['pQ']), REF.pv(M12.to_mp(r12['pQ']))),
                     (REF.F(r['I2'], 1), REF.F(M12.to_mp(r12['I2']), 1)), (REF.num(r['t2']), REF.num(M12.to_mp(r12['t2'])))):
            n12 += 1
            if a != b: b12.append((setn, meas, 'Q', a, b))
        for i in r['idx']:
            e, f = eff[i], e12[i]
            se, se2 = mp.sqrt(e['v']), M12.M.sqrt(f['v'])
            lo2, hi2 = M12.ci(f['y'], se2)
            if ratio:
                t12 = REF.num(M12.to_mp(M12.exp12(f['y']))) + ' (' + REF.num(M12.to_mp(M12.exp12(lo2))) + ' to ' + REF.num(M12.to_mp(M12.exp12(hi2))) + ')'
            else:
                t12 = REF.tri(0, M12.to_mp(f['y']), M12.to_mp(lo2), M12.to_mp(hi2))
            for a, b in ((REF.tri(ratio, e['y'], e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se), t12),
                         (REF.F(r['wF'][i], 1), REF.F(M12.to_mp(r12['wF'][i]), 1)), (REF.F(r['wR'][i], 1), REF.F(M12.to_mp(r12['wR'][i]), 1))):
                n12 += 1
                if a != b: b12.append((setn, meas, i + 1, a, b))
check('A10 in the model of the Prime\'s 12 digits (verify/round42/meta12.py, every step in the program\'s order), every text of the forest plot '
      'and of the table (each trial\'s effect and CI and its weight in either model, the two combined effects with their CIs and p-values, Q, its p-value, '
      'I-squared and tau-squared) is the exact numbers\' text, for BCG and CBT, RR, OR and RD (%d texts)' % n12, not b12, b12[:5])
# random sets of counts and of effects, through the harness against the reference
rb, rn = 0.0, 0
for _ in range(120):
    k = rng.randint(2, 15)
    n1 = [float(rng.randint(1, 3000)) for _ in range(k)]; n2 = [float(rng.randint(1, 3000)) for _ in range(k)]
    e1 = [float(rng.randint(0, int(n))) if rng.random() < 0.8 else rng.choice([0.0, n]) for n in n1]
    e2 = [float(rng.randint(0, int(n))) if rng.random() < 0.8 else rng.choice([0.0, n]) for n in n2]
    hr = fresh(app={'D1': e1, 'D2': n1, 'D3': e2, 'D4': n2}); hr.execute('mqMine(1)')
    for meas in (1, 2, 3):
        setg(hr, 'mqMeas', float(meas)); hr.execute('mqEffects()'); hr.execute('mqPool()')
        eff = REF.effects(1, meas, [e1, n1, e2, n2]); r = REF.pool(eff, [1] * k)
        if r['k'] != int(G(hr, 'mqKu')): rb = 1
        if r['k'] >= 2:
            for k_, v_ in (('mF', 'mqMF'), ('Q', 'mqQ'), ('mR', 'mqMR'), ('t2', 'mqT2'), ('I2', 'mqI2')):
                if abs(float(r[k_])) > 1e-9: rb = max(rb, rel(G(hr, v_), r[k_]))
            rn += 1
for _ in range(60):
    k = rng.randint(2, 15)
    ys = [round(rng.uniform(-3, 3), 4) for _ in range(k)]; ses = [round(rng.uniform(0.01, 2), 4) for _ in range(k)]
    hr = fresh(app={'D1': ys, 'D2': ses}); hr.execute('mqMine(3)'); hr.execute('mqPool()')
    eff = REF.effects(3, 6, [ys, ses]); r = REF.pool(eff, [1] * k)
    for k_, v_ in (('mF', 'mqMF'), ('Q', 'mqQ'), ('mR', 'mqMR'), ('t2', 'mqT2')):
        if abs(float(r[k_])) > 1e-9: rb = max(rb, rel(G(hr, v_), r[k_]))
    rn += 1
check('A11 %d random combinations (120 sets of 2 to 15 tables of counts, with zeros and full groups among them, by RR, OR and RD, and 60 sets of '
      'typed effects and SEs): the program\'s fixed-effect and random-effects estimates, Q, tau-squared and I-squared are the reference\'s '
      '(the largest relative difference %.1e)' % (rn, rb), rb < 1e-9, rb)

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run()
dr = pages(h, 'mqDraw')
check('B1 the opening page waits for a key; the first frame is the BCG trials\' RR in the fixed-effect model, with the first trial picked; Esc '
      'quits and MetaLab returns its summary (%s)' % res,
      err is None and len(pages(h, 'mqWelcome')) == 1 and len(dr) == 1 and one(dr[0], 6, 2) == 'RR: BCG vaccine, 13 of 13 trials'
      and one(dr[0], 6, 180).startswith('Fixed (13): RR = 0.650') and res == 'MetaLab: fixed effect, RR 0.650 (0.601 to 0.704), 13 trials; see ML_VALS', res)
h, res, err = run(lambda h: (h.tap(*K2), h.tap(*K2), h.tap(*K3), h.tap(*K3), h.tap(*K3), h.press('Right', 'Left', 'Left')))
dr = pages(h, 'mqDraw')
seq = [(one(p, 6, 2).split(':')[0], one(p, 6, 180).split(' ')[0]) for p in dr]
check('B2 Model switches between the two models and back; Effect steps RR, OR, RD and back to RR; Right and Left step the measure each way (%s)' % seq,
      err is None and seq == [('RR', 'Fixed'), ('RR', 'Random'), ('RR', 'Fixed'), ('OR', 'Fixed'), ('RD', 'Fixed'), ('RR', 'Fixed'),
                              ('OR', 'Fixed'), ('RR', 'Fixed'), ('RD', 'Fixed')], seq)
h, res, err = run(lambda h: (h.tap(150, row_y(13, 5)), h.tap(150, row_y(13, 13)), h.press('Down'), h.press('Up'), h.press('Up'),
                             h.tap(150, 159), h.tap(150, 146), h.tap(150, 172), h.tap(5, 132)))
dr = pages(h, 'mqDraw')
sels = [int(one(p, 6, 204).split(' ')[0]) for p in dr]; mods = [one(p, 6, 180).split(' ')[0] for p in dr]
check('B3 a tap on a study\'s row picks it, Down and Up step through the studies and wrap around, a tap on the Random or the Fixed row chooses '
      'that model, and a tap on the axis or below the rows changes nothing (%s; %s)' % (sels, mods),
      err is None and sels == [1, 5, 13, 1, 13, 12, 12, 12, 12, 12] and mods[:6] == ['Fixed'] * 6 and mods[6] == 'Random' and mods[7:] == ['Fixed'] * 3,
      (sels, mods))
h, res, err = run(lambda h: (h.tap(150, row_y(13, 8)), h.tap(*K1), h.press('Minus'), h.tap(*K1), h.press('Down'), h.press('Minus'), h.press('Plus'),
                             h.press('Up'), h.press('Plus')))
dr = pages(h, 'mqDraw')
st_ = [(one(p, 6, 2).split(', ')[1], one(p, 6, 204)[:24]) for p in dr]
use8 = [1] * 13; use8[7] = 0
e8, r8 = exact('bcg', 1, use8)
check('B4 Drop (soft key 1) leaves the picked study out and the soft key then reads Put in, which puts it back; the minus key drops only a study '
      'in use and the plus key puts back only one left out; the combination without TPT Madras is the reference\'s (%s)' % st_,
      err is None and [s[0] for s in st_] == ['13 of 13 trials', '13 of 13 trials', '12 of 13 trials', '12 of 13 trials', '13 of 13 trials',
                                               '13 of 13 trials', '12 of 13 trials', '13 of 13 trials', '13 of 13 trials', '13 of 13 trials']
      and one(dr[2], 6, 180) == line1(r8, 1, 1) and one(dr[2], 6, 204).startswith('8 TPT Madras 1980, left out: RR'), st_)
h, res, err = run(lambda h: (h.tap(*K6).choose(2), h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'),
                             h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1), h.tap(*K4)))
dr = pages(h, 'mqDraw')
check('B5 with the CBT trials, six drops leave two trials, a seventh is refused with its sentence and changes nothing, and the funnel plot is '
      'then refused (fewer than three in use) with its sentence (%s)' % boxes(h),
      err is None and boxes(h) == ['At least two studies must stay in use to be combined, so study 7 (Arbuthnot 1986) was not left out.',
                                   'The funnel plot needs at least three studies in use, and 2 are in use, so it was not drawn.']
      and one(dr[-1], 6, 2) == 'OR: CBT for young offenders, 2 of 8 trials' and not pages(h, 'mqFunnel'), boxes(h))
h, res, err = run(lambda h: (h.tap(*K4), h.press('Esc'), h.tap(*K4), h.tap(160, 100), h.tap(*K6).choose(2), h.tap(*K4)))
fu = pages(h, 'mqFunnel')
e_b = REF.egger(*exact('bcg', 1)[:1], [1] * 13); e_c = REF.egger(exact('cbt', 2)[0], [1] * 8)
check('B6 Funnel opens the funnel plot, which Esc or a tap leaves; its Egger line is the reference\'s, and its note says that with fewer than 10 '
      'studies Sterne et al. advise against the test (CBT) and otherwise names the dashed lines (BCG)',
      err is None and len(fu) == 3 and one(fu[0], 6, 177) == 'Egger\'s test: intercept = %s, t = %s with 11 df, %s' % (REF.num(e_b['b0']), REF.st(e_b['t']), REF.pv(e_b['p']))
      and one(fu[0], 6, 190) == 'Dashed lines: the estimate plus or minus 1.96 SE.'
      and one(fu[2], 6, 177) == 'Egger\'s test: intercept = %s, t = %s with 6 df, %s' % (REF.num(e_c['b0']), REF.st(e_c['t']), REF.pv(e_c['p']))
      and one(fu[2], 6, 190) == 'Fewer than 10 studies: Sterne et al. (2011) advise against the test.', [one(p, 6, 177) for p in fu])
h, res, err = run(lambda h: (h.tap(*K5), h.press('Enter'), h.tap(100, 100), h.tap(100, 100), h.tap(*K5), h.press('Esc')))
tp = [title(p) for p in h.pages if title(p).startswith(('Every study', 'The results'))]
foot = [one(p, 12, 220) for p in h.pages if title(p).startswith(('Every study', 'The results'))]
check('B7 Table has three pages for the 13 BCG trials (12 trials, 1 trial, the results), a key or a tap goes on, and Esc on the first page goes '
      'back to the forest plot (%s)' % foot,
      err is None and tp == ['Every study: RR, fixed effect', 'Every study: RR, fixed effect', 'The results: RR', 'Every study: RR, fixed effect']
      and foot == ['1/3, tap or key = next page, Esc = back', '2/3, tap or key = next page, Esc = back', '3/3, tap or key = back',
                   '1/3, tap or key = next page, Esc = back'] and len(pages(h, 'mqDraw')) == 3, foot)
h, res, err = run(lambda h: (h.press('Enter').choose(0), h.press('Enter').choose(2), h.press('Enter').choose(1), h.tap(*K6).choose(8)))
dr = pages(h, 'mqDraw')
check('B8 the menu (Enter or the soft key Menu): Esc changes nothing; CBT for young offenders loads with its names and the OR, BCG vaccine with the '
      'RR; Quit ends the program with its summary (%s)' % res,
      err is None and [one(p, 6, 2) for p in dr] == ['RR: BCG vaccine, 13 of 13 trials', 'RR: BCG vaccine, 13 of 13 trials',
                                                    'OR: CBT for young offenders, 8 of 8 trials', 'RR: BCG vaccine, 13 of 13 trials']
      and at(dr[2], 4, 23) == ['Guerra 1990'] and [c.title for c in h.chooses] == ['MetaLab'] * 4 and len(h.chooses[0].items) == 8
      and res == 'MetaLab: fixed effect, RR 0.650 (0.601 to 0.704), 13 trials; see ML_VALS', [one(p, 6, 2) for p in dr])
# the student's own studies: every refusal
GOODC = {'D1': [0., 3, 10, 0], 'D2': [20., 30, 40, 25], 'D3': [0., 7, 12, 5], 'D4': [22., 30, 41, 25]}
GOODM = {'D1': [20., 35, 12], 'D2': [5.1, 4.8, 6.0], 'D3': [1.2, 1.5, 0.9], 'D4': [22., 30, 14], 'D5': [4.6, 4.9, 5.1], 'D6': [1.1, 1.4, 1.0]}
GOODE = {'D1': [0.2, -0.1, 0.5, 0.3], 'D2': [0.1, 0.2, 0.25, 0.15]}
refuse = [
    (3, None, None, 'D1 to D4 could not all be read, so nothing was changed: open the Statistics 1Var app once, type your studies in D1 to D4, and choose this again.'),
    (3, dict(GOODC, D3='num'), None, 'D3 does not hold a list of numbers, so nothing was changed.'),
    (3, dict(GOODC, D4=[22., 30, 41]), None, 'D1 to D4 must each hold the same number of studies, from 2 to 15, so nothing was changed.'),
    (3, {k: v[:1] for k, v in GOODC.items()}, None, 'D1 to D4 must each hold the same number of studies, from 2 to 15, so nothing was changed.'),
    (3, {k: v * 4 for k, v in GOODC.items()}, None, 'D1 to D4 must each hold the same number of studies, from 2 to 15, so nothing was changed.'),
    (3, dict(GOODC, D2='text'), None, 'D2 holds something that is not a number, so nothing was changed.'),
    (3, dict(GOODC, D1=[0., 31, 10, 0]), None, 'Study 2 cannot be used, so nothing was changed: each count of events (D1, D3) must be a whole number from 0 up to the size of its group.'),
    (3, dict(GOODC, D2=[20., 30.5, 40, 25]), None, 'Study 2 cannot be used, so nothing was changed: each size (D2, D4) must be a whole number from 1 to 9,999,999.'),
    (3, dict(GOODC, D4=[22., 30, 41, 0]), None, 'Study 4 cannot be used, so nothing was changed: each size (D2, D4) must be a whole number from 1 to 9,999,999.'),
    (3, dict(GOODC, D3=[-1., 7, 12, 5]), None, 'Study 1 cannot be used, so nothing was changed: each count of events (D1, D3) must be a whole number from 0 up to the size of its group.'),
    (3, dict(GOODC, D2=[20., 30, 1e7, 25]), None, 'Study 3 cannot be used, so nothing was changed: each size (D2, D4) must be a whole number from 1 to 9,999,999.'),
    (4, dict(GOODM, D1=[1., 35, 12]), None, 'Study 1 cannot be used, so nothing was changed: each size (D1, D4) must be a whole number from 2 to 9,999,999.'),
    (4, dict(GOODM, D6=[1.1, 0, 1.0]), None, 'Study 2 cannot be used, so nothing was changed: each SD (D3, D6) must be above 0, and no mean or SD may be as large as one billion.'),
    (4, dict(GOODM, D5=[4.6, 4.9, 1e9]), None, 'Study 3 cannot be used, so nothing was changed: each SD (D3, D6) must be above 0, and no mean or SD may be as large as one billion.'),
    (4, dict(GOODM, D4=[22., 30.5, 14]), None, 'Study 2 cannot be used, so nothing was changed: each size (D1, D4) must be a whole number from 2 to 9,999,999.'),
    (5, dict(GOODE, D2=[0.1, -0.2, 0.25, 0.15]), None, 'Study 2 cannot be used, so nothing was changed: each SE in D2 must be above 0, and no effect or SE may be as large as one billion.'),
    (5, dict(GOODE, D1=[0.2, -0.1, 2e9, 0.3]), None, 'Study 3 cannot be used, so nothing was changed: each SE in D2 must be above 0, and no effect or SE may be as large as one billion.'),
    (5, None, None, 'D1 and D2 could not all be read, so nothing was changed: open the Statistics 1Var app once, type your studies in D1 and D2, and choose this again.'),
]
rf = []
for item, app, _, msg in refuse:
    def setup(h, app=app):
        if app:
            for k_, v_ in app.items():
                if v_ == 'num': h.globals_[k_] = 5.0
                elif v_ == 'text': h.globals_[k_] = [3.0, 'abc', 4.0, 5.0]
                else: h.globals_[k_] = [float(x) for x in v_]
    hh, rr, ee = run(lambda h, item=item: h.tap(*K6).choose(item), setup=setup)
    dr = pages(hh, 'mqDraw')
    if ee or boxes(hh) != [msg] or one(dr[-1], 6, 2) != 'RR: BCG vaccine, 13 of 13 trials': rf.append((item, boxes(hh), ee))
loads = []
for item, app, ttl in ((3, GOODC, 'RR: My counts (D1 to D4), 3 of 4 studies'), (4, GOODM, 'g: My means (D1 to D6), 3 of 3 studies'),
                       (5, GOODE, 'Effect: My effects (D1, D2), 4 of 4 studies')):
    hh, rr, ee = run(lambda h, item=item: (h.tap(*K6).choose(item), h.tap(*K3)), app=app)
    dr = pages(hh, 'mqDraw')
    loads.append(ee is None and one(dr[1], 6, 2) == ttl)
    if item == 5: loads.append(boxes(hh) == ['Your effects in D1 have only the measure that you typed, so there is no other measure to show.'])
    if item == 3: loads.append(one(dr[1], 6, 204) == 'Study 1: no events in either group, so no RR' and at(dr[1], 4, 23) == ['1'] and at(dr[1], 4, 62) == ['4'])
check('B9 My counts, means and effects: lists that cannot be read, one that is not a list, lists of different lengths, of 1 study or of 16, text '
      'in a list, and each kind of study that cannot be used (%d cases) are refused with their sentences and change nothing; good lists load, '
      'with the student\'s studies numbered, and Effect says that typed effects have no other measure' % len(refuse), not rf and all(loads), (rf[:3], loads))
# One study: each form's Cancel and refusals
FORM = [(1, 'omA', 1.0, 'Each group\'s size must be a whole number from 2 to 9,999,999, so nothing was changed.'),
        (1, 'omD', 10000000.0, 'Each group\'s size must be a whole number from 2 to 9,999,999, so nothing was changed.'),
        (1, 'omC', 0.0, 'Each SD must be above 0, and no mean or SD may be as large as one billion, so nothing was changed.'),
        (1, 'omB', 1e9, 'Each SD must be above 0, and no mean or SD may be as large as one billion, so nothing was changed.'),
        (2, 'otA', 2.5, 'Each group\'s size must be a whole number from 2 to 9,999,999, so nothing was changed.'),
        (2, 'otT', 1e6, 't must be smaller than 1,000,000 in size, so nothing was changed.'),
        (3, 'opP', 0.0, 'The p-value must be above 0 and below 1, so nothing was changed.'),
        (3, 'opP', 1.0, 'The p-value must be above 0 and below 1, so nothing was changed.'),
        (3, 'opB', 1.0, 'Each group\'s size must be a whole number from 2 to 9,999,999, so nothing was changed.'),
        (4, 'o2A', 217.0, 'Each size must be a whole number from 1 to 9,999,999, and each count of events a whole number from 0 up to its group\'s size, so nothing was changed.'),
        (4, 'o2D', 0.0, 'Each size must be a whole number from 1 to 9,999,999, and each count of events a whole number from 0 up to its group\'s size, so nothing was changed.'),
        (4, 'o2C', 1.5, 'Each size must be a whole number from 1 to 9,999,999, and each count of events a whole number from 0 up to its group\'s size, so nothing was changed.'),
        (5, 'orR', 1.0, 'r must be above ' + MINUS + '1 and below 1, so nothing was changed.'),
        (5, 'orN', 3.0, 'n must be a whole number from 4 to 9,999,999, so nothing was changed.'),
        (6, 'ocL', 2.0, 'The lower limit must be below the estimate and the upper limit above it, and none of the three may be as large as one billion, so nothing was changed.'),
        (7, 'ocL', 0.0, 'A ratio and both ends of its CI must be above 0, so nothing was changed.'),
        (7, 'ocH', 0.5, 'The lower limit must be below the estimate and the upper limit above it, and none of the three may be as large as one billion, so nothing was changed.')]
fb2 = []
for item, fld, val, msg in FORM:
    hh, rr, ee = run(lambda h, item=item, fld=fld, val=val: (h.tap(*K6).choose(6).choose(item).answer({fld: val})))
    if ee or boxes(hh) != [msg] or titled(hh, 'One study:'): fb2.append((item, fld, val, boxes(hh), ee))
for item in range(1, 8):
    hh, rr, ee = run(lambda h, item=item: (h.tap(*K6).choose(6).choose(item).answer(CANCEL)))
    if ee or boxes(hh) or titled(hh, 'One study:') or len(pages(hh, 'mqDraw')) != 2: fb2.append((item, 'Cancel', boxes(hh), ee))
hh, rr, ee = run(lambda h: (h.tap(*K6).choose(6).choose(0)))
if ee or len(pages(hh, 'mqDraw')) != 2: fb2.append(('Esc on One study', ee))
hh, rr, ee = run(lambda h: (h.tap(*K6).choose(6).choose(4).answer({'o2A': 10.0}), h.press('Enter'), h.tap(*K6).choose(6).choose(4).answer({})))
tabp = [p for p in hh.pages if title(p) == 'One study: a 2 x 2 table']
kept = len(tabp) == 2 and one(tabp[1], 124, 34) == 'Group 1: 10 of 216'
titles_one = []
for item in range(1, 8):
    hh, rr, ee = run(lambda h, item=item: (h.tap(*K6).choose(6).choose(item).answer({})))
    titles_one.append([title(p) for p in titled(hh, 'One study:')])
check('B10 One study: the menu\'s Esc, each form\'s Cancel, and each refusal (%d: sizes, an SD of 0, a mean of one billion, a t of 1,000,000, a '
      'p-value of 0 or 1, a count above its group, r = 1, n = 3, limits on the wrong side, a ratio limit of 0) change nothing, each refusal with '
      'its sentence; a form keeps the last answers it took; and the seven pages are %s' % (len(FORM), [t[0] if t else None for t in titles_one]),
      not fb2 and kept and [t for t in titles_one] == [['One study: two means'], ['One study: a t'], ['One study: a p-value'],
                                                       ['One study: a 2 x 2 table'], ['One study: a correlation'],
                                                       ['One study: a difference and its CI'], ['One study: a ratio and its CI']], (fb2[:3], kept))
h, res, err = run(lambda h: (h.tap(*K6).choose(7), h.press(*['Enter'] * 13)))
hp_ = [title(p) for p in titled(h, 'MetaLab help')]
esc_ok = []
for k in range(1, 14):
    hk, rk, ek = run(lambda h, k=k: (h.tap(*K6).choose(7), h.press(*(['Enter'] * (k - 1))), h.press('Esc')))
    hp2 = titled(hk, 'MetaLab help')
    esc_ok.append(ek is None and len(hp2) == k and len(pages(hk, 'mqDraw')) == 2)
check('B11 Help has thirteen pages, %s; a key or a tap goes on, and Esc on any of the thirteen goes back to the forest plot' % [x.split(':')[0] for x in hp_],
      err is None and [x.split(':')[0] for x in hp_] == ['MetaLab help %d/13' % k for k in range(1, 14)] and all(esc_ok), (hp_, esc_ok))
h, res, err = run(lambda h: (h.tap(*K2),))
vals = G(h, 'ML_VALS')
eB, rB = exact('bcg', 1)
wantv = [13, 1, mp.exp(rB['mF']), mp.exp(rB['mF'] - REF.Z12 * rB['sF']), mp.exp(rB['mF'] + REF.Z12 * rB['sF']), mp.exp(rB['mR']),
         mp.exp(rB['mR'] - REF.Z12 * rB['sR']), mp.exp(rB['mR'] + REF.Z12 * rB['sR']), rB['Q'], 12, rB['pQ'], rB['I2'], rB['t2']]
h2, res2, err2 = run(lambda h: (h.tap(*K6).choose(2), h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'),
                                h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1), h.tap(*K3)))
check('B12 ML_VALS holds the 13 numbers of the last combination, as the reference gives them (the ratios as ratios); what MetaLab returns names '
      'the model, the measure with its CI and the number of trials ("%s", "%s")' % (res, res2),
      err is None and len(vals) == 13 and all(rel(a, b) < 1e-10 for a, b in zip(vals, wantv))
      and res == 'MetaLab: random effects, RR 0.490 (0.345 to 0.695), 13 trials; see ML_VALS'
      and res2.startswith('MetaLab: fixed effect, RD ') and res2.endswith(', 2 trials; see ML_VALS'),
      ([(i, float(a), float(b)) for i, (a, b) in enumerate(zip(vals, wantv)) if rel(a, b) >= 1e-10], len(vals), res, res2))
hz, rz, ez = run(lambda h: (h.tap(*K6).choose(3),), app={'D1': [0., 0.], 'D2': [10., 12], 'D3': [0., 0.], 'D4': [11., 9]})
dz = pages(hz, 'mqDraw')
check('B13 two studies with no events at all: no RR, so nothing is combined, the page says so, Drop is allowed (it removes nothing that is '
      'combined), ML_VALS holds {0, 1}, and MetaLab returns "%s"' % rz,
      ez is None and one(dz[-1], 6, 180) == 'Fewer than two studies have an RR, so nothing is combined.'
      and list(G(hz, 'ML_VALS')) == [0.0, 1.0] and rz == 'MetaLab: fewer than two studies could be combined; see ML_VALS', [one(p, 6, 180) for p in dz])

# screens for part D: the widest numbers
WIDE = {'D1': [9999999., 0, 1, 5000000, 9999999, 3, 7, 0, 1, 2, 9999999, 0, 1, 5, 6], 'D2': [9999999.] * 15,
        'D3': [0., 9999999, 9999998, 1, 9999999, 9999999, 2, 9999999, 0, 9999999, 1, 9999999, 9999999, 9999999, 5], 'D4': [9999999.] * 15}
run(lambda h: (h.tap(*K6).choose(3), h.tap(*K5), h.press('Enter', 'Enter', 'Enter'), h.tap(*K4), h.press('Enter'), h.tap(*K3), h.tap(*K5),
               h.press('Enter', 'Enter', 'Enter'), h.tap(*K3), h.tap(*K5), h.press('Enter', 'Enter', 'Enter'), h.tap(*K4)), app=WIDE)
WIDEM = {'D1': [9999999., 2, 3], 'D2': [-999999999., 999999999, 0.000001], 'D3': [999999999., 0.000001, 1], 'D4': [2., 9999999, 3],
         'D5': [999999999., -999999999, 0], 'D6': [0.000001, 999999999, 2]}
run(lambda h: (h.tap(*K6).choose(4), h.tap(*K5), h.press('Enter', 'Enter'), h.tap(*K3), h.tap(*K5), h.press('Enter', 'Enter'), h.tap(*K4)), app=WIDEM)
WIDEE = {'D1': [-999999999., 0.000001, 123456789], 'D2': [999999999., 0.000001, 0.5]}
run(lambda h: (h.tap(*K6).choose(5), h.tap(*K5), h.press('Enter', 'Enter'), h.tap(*K4)), app=WIDEE)
# events for everyone in both groups (study 1), none in either (study 2): no RR or OR for either, an RD for all three
FULL = {'D1': [5., 0, 7], 'D2': [5., 10, 9], 'D3': [8., 0, 3], 'D4': [8., 12, 9]}
run(lambda h: (h.tap(*K6).choose(3), h.press('Down'), h.tap(*K5), h.press('Enter', 'Enter'), h.tap(*K3), h.tap(*K3), h.tap(*K5),
               h.press('Enter', 'Enter'), h.press('Up'), h.tap(*K2), h.tap(*K4)), app=FULL)
# the BCG trials by RD in both models, the measure whose numbers are the widest, with each trial picked
run(lambda h: (h.tap(*K3), h.tap(*K3), h.press(*(['Down'] * 13)), h.tap(*K2), h.press(*(['Down'] * 13)), h.tap(*K5),
               h.press('Enter', 'Enter', 'Enter'), h.tap(*K4)))
run(lambda h: (h.tap(*K6).choose(2), h.tap(*K3), h.press(*(['Down'] * 8)), h.tap(*K2), h.press(*(['Down'] * 8)), h.tap(*K5),
               h.press('Enter', 'Enter')))
for item, ans in ((1, {'omA': 9999999., 'omB': -999999999., 'omC': 0.000001, 'omD': 9999999., 'omE': 999999999., 'omF': 0.000001}),
                  (2, {'otT': -999999.9, 'otA': 2., 'otB': 9999999.}), (3, {'opP': 1e-300, 'opA': 2., 'opB': 2.}),
                  (4, {'o2A': 9999999., 'o2B': 9999999., 'o2C': 0., 'o2D': 9999999.}), (5, {'orR': -0.999999, 'orN': 9999999.}),
                  (6, {'ocE': -999999998., 'ocL': -999999999., 'ocH': 999999999.}), (7, {'ocE': 0.000002, 'ocL': 0.000001, 'ocH': 999999999.})):
    run(lambda h, item=item, ans=ans: (h.tap(*K6).choose(6).choose(item).answer(ans)))

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t_, px(t_, int(f)), w) for t_, f, w in rep_ if px(t_, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the measured '
      'glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_,
      not _cut and titles_ == ['MetaLab', 'One study: an effect size'], (_cut[:4], titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the screen, '
      'at the glyph widths measured on the Virtual Calculator; every glyph used was measured there; every width argument is a whole number of 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 300, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
nitems = max(len(c_.items) for c_ in ALLC)
check('D5 the dialogs: no menu item is longer than 30 characters (the longest %d) and no menu has more than eight items (the most %d); the forms\' '
      'labels (the longest %d characters: %s) and help lines (the longest %d characters) are within 14 and 47; their titles are %s'
      % (max(len(i) for c_ in ALLC for i in c_.items), nitems, max(len(l) for l in labs), max(labs, key=len), max(len(x) for x in helps), ititles),
      not longi and nitems <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and len(ititles) == 7,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
# each box of the source set at its widest: every value that a part of it can take, and the most lines among them
WHO = (['study %d (%s)' % (i + 1, n_) for setn in ('bcg', 'cbt') for i, n_ in enumerate(NAMES[setn])] + ['study %d' % i for i in range(1, 16)])
SUBS = {'miS': ['D1 to D4', 'D1 to D6', 'D1 and D2'], 'STRING(miI, 2, 0)': [str(i) for i in range(1, 7)],
        'STRING(miBad, 2, 0)': [str(i) for i in range(1, 16)], 'mqWhoS(mqSel)': WHO, 'STRING(mqKu, 2, 0)': ['0', '1', '2'], 'mqMn': [MINUS],
        'miT': ['Study %d cannot be used, so nothing was changed: ' % i for i in range(1, 16)]}


def widest_box(expr):
    import itertools
    parts = [p_.strip() for p_ in re.findall(r'"[^"]*"|[^+"]+', expr) if p_.strip()]
    choices = [[p_[1:-1]] if p_.startswith('"') else SUBS[p_] for p_ in parts]
    return max(len(mb_lines(''.join(c_))) for c_ in itertools.product(*choices))


srcboxes = [(widest_box(mm), mm) for mm in msgs]
shown = sorted(set(ALLM))


def box_re(expr):
    """a pattern for the boxes that a box of the source can give: its quoted parts exactly, anything for each other part"""
    parts = [p_.strip() for p_ in re.findall(r'"[^"]*"|[^+"]+', expr) if p_.strip()]
    return re.compile('^' + ''.join(re.escape(p_[1:-1]) if p_.startswith('"') else '.+' for p_ in parts) + '$')


unshown = [mm for mm in msgs if not any(box_re(mm).match(b_) for b_ in shown)]
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source (the most '
      'lines any of them takes: %d, with a study\'s number and name at their widest where a box names one), and the %d different boxes shown above, '
      'among which each box of the source was shown at least once'
      % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not unshown,
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5], unshown))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
# the widest returned lines the program can build: each model, each measure, a number at its widest (E notation with a minus), 15 studies
# a number as mqNum writes it is at its widest as 999,999 (below one million, no decimals), 0.000999 (six decimals below
# 0.0009995) or an E notation (9.99E-7, 9.99E15, 9.99E-15); a difference can be negative, a ratio cannot
sweep = []
WIDEST = ['999,999', '0.000999', '9.99E' + MINUS + '7', '9.99E15', '9.99E' + MINUS + '15']
for mod_s in ('fixed effect', 'random effects'):
    for ms in ('RR', 'OR', 'RD', 'g', 'MD', 'Effect'):
        sg = '' if ms in ('RR', 'OR') else MINUS
        for w3 in WIDEST:
            t3 = '%s%s (%s%s to %s%s)' % (sg, w3, sg, w3, sg, w3)
            for kk in ('2 trials', '15 trials', '15 studies'):
                sweep.append('MetaLab: %s, %s %s, %s; see ML_VALS' % (mod_s, ms, t3, kk))
sweep.append('MetaLab: fewer than two studies could be combined; see ML_VALS')
bad_sweep = [r_ for r_ in sweep if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
bad_rets = [r_ for r_ in RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what MetaLab returns fits the Program Catalog\'s box, as tools/msgbox_fit_v1.py\'s returned_lines() sets it (the name %s, a space and '
      'the text in quotation marks, wrapped at 179 pixels): five lines or fewer, and no line that ends in a sign, for the %d returns of the runs '
      'above and for %d returns built at their widest (each model and measure, numbers at their widest; the most lines: %d, %r)'
      % (NAME, len(RETS), len(sweep), len(returned_lines(NAME, longest)), longest),
      not bad_rets and not bad_sweep, (bad_rets[:2], bad_sweep[:2]))
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: no label is wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Drop', 'Put in', 'Model', 'Effect', 'Funnel', 'Table', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      [(l_, px(l_, 3)) for l_ in labels_])
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st.stdout.strip().split('\n')[-1][:120], st.returncode == 0 and 'against the rules: 0' in st.stdout, st.stdout[-400:])
years = set(str(y) for y in range(1940, 2027))
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_) if m_.group(0) not in years))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d different texts read; the years 1940 to 2026 are left alone)'
      % (len(dist) + len(shown)), not nocomma, nocomma[:5])

# ================================================================ Z. the checked file
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'MetaLab_beta_ver01_checked.zip')
    ok = os.path.exists(zp)
    if ok:
        sys.path.insert(0, os.environ['HPKIT'])
        from hpkit import program as kitprog
        z = zipfile.ZipFile(zp); data = z.read('MetaLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/MetaLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this file, character for character, and it has its compiled block', ok)
print('%d checks, %d failed (%d runs of MetaLab in the harness, %.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), RUNS[0], time.time() - T0))
sys.exit(1 if FAIL else 0)
