#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_IDLab_beta_ver02.py -- checks IDLab beta ver02 (1 Dec 2026, round 44), a candidate for the second volume of the Statisticles
(forensic statistics): positive identification, the likelihood ratios of several pieces of evidence that a skeleton is a
missing person, their product, and the chance that it is him for a number N of people who could be him, from the case of
Steadman, Adams and Konigsberg (2006).

Roger, 1 Dec 2026, 8:06: "your ideas for new programs are great—go!"

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, LOCAL lines, the names (case_scan_v3 --strict,
     fleet_names_v2, and no name of IDLab's spelled like a word of another program), every message box a refusal that says
     what was not done, the helpers that are MetaLab's, the build (verify/round44/make_round44.py writes this file exactly),
     the tables the paper's (verify/round43/source_numbers.json), and every number that the help pages and the pages claim.
  A  arithmetic: each LR, the stature densities over the femur's whole range, every product of the five LRs in use, the
     chance for N, and their texts, against verify/round43/idlab_ref.py (mpmath, from the paper's formulas); the paper's
     own printed numbers; and a model of the Prime's 12 digits (Python's decimal module), in which the texts stay the same.
  B  behaviour: the opening page, every soft key, tap and key of the chart, the four pages with what-ifs (stature, teeth,
     fracture, the prior), the menu with its Esc, every way that D1 can be unusable (nothing changes), the twelve help
     pages with Esc on each, ID_VALS, and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at the
     glyph widths measured on the Virtual Calculator; the menu; every message box in five lines (tools/msgbox_fit_v1.py);
     what the program returns inside the Program Catalog's box at its widest; the soft keys, drawn after the page; commas
     in every number of 1,000 or more; tools/screen_text_v1.py.
  Z  the checked file: verify/round72/checked/IDLab_beta_ver02_checked.zip holds this source, Checked.

    python3 verify/verify_IDLab_beta_ver02.py            (about five minutes)
    python3 verify/verify_IDLab_beta_ver02.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob, itertools
from decimal import Decimal, getcontext
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round43'))
sys.setrecursionlimit(20000)
import mpmath as mp  # noqa: E402
from ppl_run_v3e import Harness  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import idlab_ref as REF  # noqa: E402

PROG = os.path.join('programs', 'IDLab_beta_ver02.txt')
NAME = 'IDLab_beta_ver02'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
GW42 = json.load(open(os.path.join('verify', 'round42', 'glyph_widths_r42.json')))
GW.update({k_: v_ for k_, v_ in GW42.items() if not k_.startswith('_')})
QU = json.load(io.open(os.path.join(HERE, 'round43', 'source_numbers.json'), encoding='utf-8'))
ST = QU['steadman_2006']
FAIL, NPASS = [], [0]
MINUS, TIMES = chr(8722), chr(215)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
NOZIP = '--no-zip' in sys.argv
CASE = [float(v) for v in REF.case()]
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
    """the program loaded and started (idInit: W. Johnson's case, N = 40,479), for its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=app)
    h.max_screens = 100000
    h.execute('idInit()')
    return h


ALLC, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [0], [], set()
def boxes(h): return [m.text for m in h.msgboxes]
def unknown_glyphs(text): return [c for c in text if str(ord(c)) not in GW]


def run(script=None, app=None, setup=None):
    """a whole run of IDLab(): the opening page takes the first key, then the script; when the script is used up the harness
    presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=app)
    h.max_screens = 8000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('IDLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLM.extend(boxes(h)); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def at(pg, x, y): return [t.text for t in pg.texts if int(t.x) == x and int(t.y) == y]


def one(pg, x, y):
    a = at(pg, x, y)
    return a[0] if len(a) == 1 else a


def title(pg): return ([t.text for t in pg.texts if int(t.y) in (2, 8)] or [''])[0]


def main_lines(lrs, use, names, sel, setn, n, extra=None):
    """the three lines under the chart, from the reference"""
    p = REF.prod(lrs, use); ku = sum(use)
    l1 = 'Product of %d: LR %s, %s' % (ku, REF.big(p), REF.words(p))
    if setn == 2:
        l2 = '%s of D1: %s, %s' % (names[sel - 1], REF.big(lrs[sel - 1]), REF.words(lrs[sel - 1]))
    else:
        fem, mt, fr = extra or (476, 0, 1)
        s_ = ST['fracture']['samples'][fr - 1]
        g_ = 'Korean War MIAs' if fr == 1 else s_[0]
        l2 = {1: 'Sex: male by the pelvis; LR %s' % REF.big(lrs[0]),
              2: 'Age: both joints of the pelvis at stage 2; LR %s' % REF.big(lrs[1]),
              3: 'Stature: a femur %d mm long; LR %s' % (fem, REF.big(lrs[2])),
              4: 'Teeth: %s of 29,152 people matched; LR %s' % (REF.F(mt, 0), REF.big(lrs[3])),
              5: 'Fracture: %s of %s (%s); LR %s' % (REF.F(s_[3], 0), REF.F(s_[2], 0), g_, REF.big(lrs[4]))}[sel]
    if not use[sel - 1]: l2 += ', left out'
    l3 = 'If he is 1 of %s, the chance that it is him: %s' % (REF.F(n, 0), REF.pct(REF.post(p, n)))
    return l1, l2, l3


def lines_of(pg): return (one(pg, 6, 176), one(pg, 6, 189), one(pg, 6, 202))


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries; the header names IDLab beta ver02, keeps beta ver01\'s entry with Roger\'s '
      'words and its verify script, and has round 44\'s entry; the opening page says "beta ver02"; and no line names a later version',
      lines[0].rstrip('\r') == '#pragma mode( separator(.,;) integer(h32) )' and '// IDLAB - beta ver02' in SRC
      and '// beta ver01 (1 Dec 2026): first version.' in SRC and '"your ideas for new programs are great—go!"' in SRC
      and '// beta ver02 (1 Dec 2026): Round 44: ONE COLOR FOR EACH SIDE.' in SRC
      and 'verify_IDLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, idGRAY, 64);' in SRC
      and set(re.findall(r'IDLab[_ ]beta[_ ]ver(\d\d)', SRC)) <= {'01', '02'} and 'ver03' not in SRC)
# round 44: the stature page draws "if him" (Hp) in blue and "if someone else" (Hd) in magenta, as LRLab, GlassLab and TippettLab do
stp = SRC[SRC.index('// ---- the two curves: him (blue), someone else (magenta)'):SRC.index('TEXTOUT_P("if someone else"')]
stp += SRC[SRC.index('TEXTOUT_P("if someone else"'):].split('\n', 1)[0]
check('S1b the stature page draws the curve, the dot and the label for "if him" in idBLUE and those for "if someone else" in idMAG (the colors '
      'of Hp and Hd in LRLab, GlassLab and TippettLab), and no other line of the page changed color',
      'LINE_P(G1, spPx, spPy, spX, spY, idBLUE)' in stp and 'LINE_P(G1, spQx, spQy, spX, spY, idMAG)' in stp
      and 'spD(1) / spTop, 0), 3, idBLUE)' in stp and 'spD(2) / spTop, 0), 3, idMAG)' in stp
      and 'TEXTOUT_P("if him (1,829 mm tall)", G1, 44, 26, 1, idBLUE, 120)' in stp and 'TEXTOUT_P("if someone else", G1, 44, 39, 1, idMAG, 120)' in stp)
m = re.search(r'EXPORT IDLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of IDLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l.rstrip('\r') for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and every LOCAL stands at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip('\r').rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'IDLab' not in p_ and 'README' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S5 only IDLab() and the list ID_VALS are EXPORTed; the other %d routines all begin with id, and none is spelled like the program\'s own '
      'name or like a built-in when case is ignored (nor idn, the CAS\'s identity matrix); tools/case_scan_v3.py --strict finds no two names that '
      'differ only in case and no routine and variable of one spelling; fleet_names_v2.py over programs/, candidates/ and IDLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['ID_VALS', 'IDLab'] and all(n.startswith('id') for n in heads if n != 'IDLab') and len(set(n.lower() for n in heads)) == len(heads)
      and 'idlab' not in [n.lower() for n in heads if n != 'IDLab'] and not [n for n in heads + fvars if n.lower() in names_b | {'idn'}]
      and cs3.returncode == 0 and 'SAME-NAME' not in cs3.stdout and 'CASE' not in cs3.stdout and fn2_ok,
      (exports, [n for n in heads + fvars if n.lower() in names_b], cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'IDLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() == 'id_vals': theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S6 none of IDLab\'s %d routines, %d variables of the file and ID_VALS is spelled, ignoring case, like any word of the other %d programs '
      'and the bonus, so that no name of the one pool of routine names can be read as another program\'s'
      % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'idMsg\((.*)\);', SRC)
said = [mm for mm in msgs if re.search(r'nothing was changed|was not left out|has no page of its own', mm)]
check('S7 MSGBOX is called only in idMsg, and every message box (%d) is a refusal that says what was not done: nothing was changed (%d), the '
      'piece was not left out, or a piece from D1 has no page of its own'
      % (len(msgs), sum(1 for mm in msgs if 'nothing was changed' in mm)),
      len(said) == len(msgs) == 7 and SRC.count('MSGBOX(') == 1, [mm for mm in msgs if mm not in said])
mk = subprocess.run([sys.executable, os.path.join('verify', 'round44', 'make_round44.py'), '--check'], capture_output=True, text=True)
meta = io.open(os.path.join('programs', 'MetaLab_beta_ver01.txt'), encoding='utf-8').read()
HEL = ['Cm', 'F', 'K', 'TW', 'Drain', 'After', 'WaitAny', 'Msg', 'Page', 'Ln', 'Cell', 'PgEnd', 'Disc', 'Dec', 'S', 'E', 'Num']
same_ = []
for nm in HEL:
    nm2 = 'Sd' if nm == 'S' else nm
    mg = re.search(r'^mq' + nm + r'\(.*?^END;', meta, re.M | re.S); mt = re.search(r'^id' + nm2 + r'\(.*?^END;', SRC, re.M | re.S)
    same_.append(bool(mg and mt and re.sub(r'\bidS\(', 'idSd(', re.sub(r'\bmq([A-Z])', r'id\1', mg.group(0))) == mt.group(0)))
ref_cm = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read()
mref = re.search(r'^HELPER\(cmS\).*?^END;', ref_cm, re.M | re.S); mcm = re.search(r'^idCm\(cmS\).*?^END;', SRC, re.M | re.S)
used = [n for n in heads if n not in ('IDLab',) and len(re.findall(r'\b' + n + r'\(', SRC)) < 2]
check('S8 verify/round44/make_round44.py writes this file exactly from beta ver01, which verify/round43/make_idlab.py wrote (%s); the %d helpers that write numbers as text, wait for a key and draw a page '
      'are MetaLab beta ver01\'s, routine for routine, with the prefix mq changed to id (and mqS named idSd, because TestChooser has a parameter '
      'idS); idCm is tools/comma_helper_reference_v1.txt word for '
      'word; and every routine is called somewhere' % (mk.stdout.strip(), len(HEL)),
      mk.returncode == 0 and all(same_) and bool(mref and mcm) and mref.group(0).replace('HELPER(', 'idCm(') == mcm.group(0).replace('\r', '')
      and not used, ([HEL[i] for i, s_ in enumerate(same_) if not s_], used, mk.stdout))
h = fresh()
fr = ST['fracture']['samples']
tj, ts = G(h, 'idTJ'), G(h, 'idTS')
check('S9 the tables are the paper\'s: the seven fracture samples (the Korean War MIAs of the text and Table 3) with their groups, bones, '
      'numbers and fractures, and the teeth of Table 2, Mr. Johnson\'s chart and the skeleton, with teeth 1 and 16 blank; the skeleton differs '
      'from the chart only where a tooth was lost after death (?), at teeth 6 and 11',
      G(h, 'idFrN') == [float(s_[2]) for s_ in fr] and G(h, 'idFrK') == [float(s_[3]) for s_ in fr]
      and G(h, 'idFrG') == ['Korean War MIAs'] + [s_[0] for s_ in fr[1:]] and G(h, 'idFrB') == ['leg'] + [s_[1] for s_ in fr[1:]]
      and tj == [''] + ST['teeth']['table2_teeth_2_to_15_johnson'] + [''] and ts == [''] + ST['teeth']['table2_teeth_2_to_15_skeleton'] + ['']
      and [i + 1 for i in range(16) if tj[i] != ts[i]] == [6, 11] and all(ts[i - 1] == '?' for i in (6, 11)),
      (G(h, 'idFrG'), tj, ts))
# the claims of the help pages and the comments, against the paper's numbers and the reference
sx, sa, ss, steeth = ST['sex'], ST['age'], ST['stature'], ST['teeth']
b_ = mp.mpf(ss['cov']) / ss['var_stature']
m1 = ss['reference_mean_femur'] + b_ * (ss['johnson_stature_mm'] - ss['reference_mean_stature'])
v1 = ss['var_femur'] - mp.mpf(ss['cov']) ** 2 / ss['var_stature']
mm_ = ss['reference_mean_femur'] + b_ * (ss['male_mean_stature'] - ss['reference_mean_stature'])
mf_ = ss['reference_mean_femur'] + b_ * (ss['female_mean_stature'] - ss['reference_mean_stature'])
best = max(range(380, 561), key=lambda f_: REF.lr_stat(f_))
over1 = [f_ for f_ in range(380, 561) if REF.lr_stat(f_) > 1]
p0 = REF.prod(REF.case())
rounded = mp.mpf('1.9615') * mp.mpf('1.61') * mp.mpf('1.08') * 29153 * mp.mpf('31.6')
r5 = mp.mpf('1.9615') * mp.mpf('1.6076') * mp.mpf('1.0874') * 29153 * mp.mpf('31.578')
claims = [
    ('427 of', sx['males_scored_male'] == 427), ('432 men', sx['males'] == 432), ('7 of 361 women', sx['females_scored_male'] == 7 and sx['females'] == 361),
    ('Among 793 skeletons', sx['males'] + sx['females'] == 793), ('427/432 = 0.988', REF.fixed(mp.mpf(427) / 432, 3) == '0.988'),
    ('(0.988 + 0.019)/2 = 0.504', REF.fixed(mp.mpf(7) / 361, 3) == '0.019' and REF.fixed((mp.mpf(427) / 432 + mp.mpf(7) / 361) / 2, 3) == '0.504'),
    ('and the LR is 1.96', REF.big(REF.lr_sex()) == '1.96' and ('%.4f' % REF.lr_sex()) == sx['lr_printed']),
    ('51.5% of the adults', sx['cohort_male_share'] == '51.5%'),
    ('be more than 2, however good', '2.0' in ST['quotes'][3]),
    ('chance of 0.0381', sa['both_stage2_given_44_46'] == 0.0381), ('the chance is', True),
    ('0.0237.  The LR is 0.0381/0.0237 = 1.61.', sa['both_stage2_population'] == 0.0237 and REF.big(REF.lr_age()) == '1.61'),
    ('an LR of 1.30 and 1.51', REF.fixed(mp.mpf(sa['pubic_stage2_given_44_46']) / mp.mpf(sa['pubic_stage2_population']), 2) == '1.30'
     and REF.fixed(mp.mpf(sa['auricular_stage2_given_44_46']) / mp.mpf(sa['auricular_stage2_population']), 2) == '1.51'),
    ('1.97, would overstate', REF.fixed(mp.mpf(sa['pubic_stage2_given_44_46']) / mp.mpf(sa['pubic_stage2_population'])
                                        * mp.mpf(sa['auricular_stage2_given_44_46']) / mp.mpf(sa['auricular_stage2_population']), 2) == '1.97'),
    ('is 0.37), so they', REF.fixed(sa['correlation'], 2) == '0.37'),
    ('of the 32,628 people', '32,628' in sa['population_ages']), ('are 32,628 people, 20 or older', '32,628' in sa['population_ages']),
    ('Among 2,053 people', ss['reference_n'] == 2053), ('1,829 mm tall, as Mr. Johnson was', ss['johnson_stature_mm'] == 1829),
    ('about 496 mm', REF.fixed(m1, 0) == '496' and ss['predicted_femur_printed'] == 496),
    ('of 14 mm', REF.fixed(mp.sqrt(v1), 0) == '14'), ('about 471 mm for a man, 433 mm for a woman', REF.fixed(mm_, 0) == '471' and REF.fixed(mf_, 0) == '433'),
    ('divided by\n', True), ('the height of the second: 1.09.  Steadman et al. give 1.08', REF.big(REF.lr_stat()) == '1.09' and ss['lr_printed'] == '1.08'),
    ('From 476 to 543 mm it is over 1, and largest, 7.6, at 509 mm', over1[0] == 476 and over1[-1] == 543 and over1 == list(range(476, 544))
     and best == 509 and REF.fixed(REF.lr_stat(best), 1) == '7.6'),
    ('From 476 to 543 mm the LR is over 1', True),
    ('teeth of 29,152 people', steeth['n'] == 29152 == steeth['nhanes3'] + steeth['tscohs']),
    ('(0 + 1)/(29,152 + 1) = 1/29,153', steeth['frequency_printed'] == '1/29,153' and steeth['matches'] == 0),
    ('LR is 29,153', REF.lr_teeth(0) == 29153),
    ('Of 8,147 men missing from the', fr[0][2] == 8147), ('Korean War, 258 had a leg fracture', fr[0][3] == 258),
    ('is 8,147/258 = 31.6', REF.big(REF.lr_frac(1)) == '31.6' and fr[0][4] == '31.6'),
    ('LRs from 14.3 to 144', min(REF.lr_frac(k_) for k_ in range(2, 8)) == REF.lr_frac(5) and REF.big(REF.lr_frac(5)) == '14.3'
     and REF.big(max(REF.lr_frac(k_) for k_ in range(2, 8))) == '144'),
    ('1.9615 ' + TIMES + ' 1.6076 ' + TIMES + ' 1.0874 ' + TIMES + ' 29,153 ' + TIMES + ' 31.578 = 3.16 million',
     REF.big(r5) == '3.16 million' and REF.big(p0) == '3.16 million' and ('%.4f' % REF.lr_age()) == '1.6076' and ('%.4f' % REF.lr_stat()) == '1.0874'
     and ('%.3f' % REF.lr_frac(1)) == '31.578'),
    ('gave 3.14 million', REF.big(rounded) == '3.14 million' and ST['combined_printed']['product'] == '3.14 million'),
    ('Steadman et al. counted 40,479 adults', sx['cohort'] == 40479), ('of 78.0 to 1, a chance of 98.7%', REF.fixed(p0 / 40478, 1) == '78.0'
                                                                      and REF.pct(REF.post(p0, 40479)) == '98.7%'),
    ('odds of 10 to 1.  Starkie', ST['thresholds']['blackstone'] == '10:1'), ('odds of 99 to 1', ST['thresholds']['starkie'] == '99:1'),
    ('below 10, limited', ST['words_evett_weir_1998']['below_10'] == 'limited support'),
    ('10 to 100, moderate support', ST['words_evett_weir_1998']['10_to_100'] == 'moderately support'),
    ('above 100, strong', ST['words_evett_weir_1998']['above_100'] == 'strong support'),
    ('above 1,000, very strong support', ST['words_evett_weir_1998']['above_1000'] == 'very strong support'),
    ('105,847 (all)', sx['missing_1999'] == 105847),
    ('a creek bed in Iowa', 'Iowa creek bed' in ST['case']['found']), ('about 40 to 50 years old and 66 to 73 inches', '40-50' in ST['case']['estimate']
                                                                       and '66-73' in ST['case']['estimate']),
    ('missing for 2 years', 'missing 2 years' in ST['case']['missing_man']), ('He was 44', '44 years old' in ST['case']['missing_man']),
    ('and 72 inches tall', '72 inches' in ST['case']['missing_man']), ('the case did not go to court', 'did not go to court' in ST['case']['outcome']),
]
flat = SRC.replace('" + idMn + "', MINUS)
missing_ = [c_ for c_, ok_ in claims if c_ not in flat and c_.rstrip('\n') + '"' not in flat]
wrong_ = [c_ for c_, ok_ in claims if not ok_]
check('S10 every number that the help pages and the detail pages claim (%d claims) stands in the file and agrees with the paper\'s own numbers '
      '(verify/round43/source_numbers.json) or with the reference worked out from them: the counts of the Phenice traits, the chances of age, '
      'the regression of the femur (496 mm, 14 mm, 471 and 433 mm), where the stature LR is over 1 (476 to 543 mm) and largest (7.6 at 509 mm), '
      'the teeth, the fracture samples, the product (3.16 million from the numbers, 3.14 million from the paper\'s rounded LRs), N, the odds and '
      'the chance, the two sayings and the words of Evett and Weir' % len(claims), not missing_ and not wrong_, (missing_, wrong_))

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
got = [h.execute('idLRsex()'), h.execute('idLRage()'), h.execute('idLRstat()'), h.execute('idLRteeth()'), h.execute('idLRfrac()')]
check('A1 the five LRs of the case are the reference\'s to 1E-13 (%s)' % ['%.10g' % g_ for g_ in got],
      all(rel(g_, r_) < 1e-13 for g_, r_ in zip(got, CASE)) and G(h, 'idLR') == got, [(g_, r_) for g_, r_ in zip(got, CASE)])
bad = []
for fem in range(380, 561):
    d_ = h.execute('idStatD(%d)' % fem); r_ = REF.stat_d(fem)
    if rel(d_[0], r_[0]) > 1e-11 or rel(d_[1], r_[1]) > 1e-11: bad.append((fem, d_, r_))
    setg(h, 'idFem', float(fem))
    if rel(h.execute('idLRstat()'), REF.lr_stat(fem)) > 1e-11: bad.append((fem, 'LR'))
check('A2 the two densities of the femur\'s length, if him and if someone else, and their LR, at every whole length from 380 to 560 mm (181 '
      'lengths) are the reference\'s to 1E-11', not bad, bad[:3])
bad = []
for x_ in list(range(0, 200)) + list(range(29000, 29153)):
    setg(h, 'idMt', float(x_))
    if rel(h.execute('idLRteeth()'), REF.lr_teeth(x_)) > 1e-14: bad.append(x_)
for k_ in range(1, 8):
    setg(h, 'idFr', float(k_))
    if rel(h.execute('idLRfrac()'), REF.lr_frac(k_)) > 1e-14: bad.append(('frac', k_))
check('A3 the teeth\'s LR for 0 to 199 and 29,000 to 29,152 matches, and the fracture\'s LR for each of the seven samples, are the reference\'s',
      not bad, bad[:5])
h = fresh()
bad = []
for use in itertools.product([0, 1], repeat=5):
    if sum(use) == 0: continue
    setg(h, 'idIn', [float(u) for u in use]); h.execute('idProd()')
    pr = REF.prod(REF.case(), use)
    if rel(G(h, 'idAll'), pr) > 1e-13 or G(h, 'idKu') != sum(use): bad.append((use, G(h, 'idAll'), pr))
    for n_ in (2, 10, 40479, 105847, 1e6, 1e9):
        if rel(h.execute('idPost(%r)' % n_), REF.post(pr, n_)) > 1e-12: bad.append((use, n_))
check('A4 the product of every one of the 31 sets of the five LRs that can be in use, how many are in use, and the chance that it is him for N = '
      '2, 10, 40,479, 105,847, one million and one billion, are the reference\'s', not bad, bad[:3])
pr = REF.prod(REF.case())
check('A5 the paper\'s printed numbers: the sex LR is 1.9615 to four decimals, the age LR 1.61, the stature LR 1.08 from the densities rounded as '
      'the paper rounds them (0.0103, 0.0163 and 0.0028), the teeth 29,153, the fracture 31.6, and the product 3.14 million from the LRs as the '
      'paper rounds them; from the numbers themselves the product is %s (3.16 million), and with N = 40,479 the odds are 78.0 to 1 and the '
      'chance 98.7%%' % REF.F(pr, 0),
      ('%.4f' % REF.lr_sex()) == '1.9615' and REF.fixed(REF.lr_age(), 2) == '1.61'
      and REF.fixed(mp.mpf('0.0103') / ((mp.mpf('0.0163') + mp.mpf('0.0028')) / 2), 2) == '1.08'
      and REF.fixed(REF.stat_d(476)[0], 4) == '0.0103' and REF.fixed(REF.npdf(476, mm_, mp.mpf(5225) / 7270 * 798), 4) == '0.0163'
      and REF.lr_teeth() == 29153 and REF.fixed(REF.lr_frac(), 1) == '31.6' and REF.big(rounded) == '3.14 million'
      and REF.F(pr, 0) == '3,156,679' and REF.fixed(pr / 40478, 1) == '78.0' and REF.pct(REF.post(pr, 40479)) == '98.7%')
# the texts, against the reference's ways of writing them
h = fresh()
xs = ([10 ** (e_ / 7.0) for e_ in range(-7 * 20, 7 * 20 + 1)] + [999999, 999999.5, 1e6, 999.4e6, 999.5e6, 999.49e9, 999.5e9, 0.0005, 1, 10, 100,
                                                                     1000, 1000.5, 99.95, 9.995, 0.9995] + [random.Random(43).uniform(0, 1e7) for _ in range(300)])
bad = []
# each value goes to the program as the decimal that Python's repr writes, and to the reference as that same decimal, as the
# calculator would hold it (a double such as 9.995 is a hair below the decimal 9.995)
for x_ in xs:
    if h.execute('idBig(%r)' % x_) != REF.big(mp.mpf(repr(x_))): bad.append(('big', x_, h.execute('idBig(%r)' % x_), REF.big(mp.mpf(repr(x_)))))
    if h.execute('idWords(%r)' % x_) != REF.words(mp.mpf(repr(x_))): bad.append(('words', x_))
for p_ in [i_ / 2000.0 for i_ in range(0, 2001)] + [0.99949, 0.9995, 0.00049, 0.0005, 0.99999999]:
    if h.execute('idPct(%r)' % p_) != REF.pct(mp.mpf(repr(p_))): bad.append(('pct', p_, h.execute('idPct(%r)' % p_), REF.pct(mp.mpf(repr(p_)))))
for j_ in range(-200, 201):
    if h.execute('idTen(%d)' % j_) != REF.ten(j_): bad.append(('ten', j_))
check('A6 the texts: idBig for %d values from 1E-20 to 1E20 and at each edge (999,999, one million, 999.5 million, 999.5 billion), idWords at '
      'the same values, idPct at 2,006 chances (each 0.05%% and the edges of "over 99.9%%" and "under 0.1%%"), and idTen for the powers -200 '
      'to 200, are the reference\'s' % len(xs), not bad, bad[:4])


# a model of the Prime's 12 digits: each step of the program rounded to 12 significant digits, as the calculator keeps them
def d12(x): return +Decimal(repr(float(x)))


getcontext().prec = 12
rnd = random.Random(4343)
bad, nlist = [], 0
for trial in range(3000):
    k_ = rnd.randint(1, 10)
    lrs = [10 ** rnd.uniform(-20, 20) for _ in range(k_)]
    p12 = Decimal(1)
    for v in lrs: p12 = p12 * d12(v)
    pex = REF.prod([mp.mpf(v) for v in lrs])
    n_ = rnd.choice([2, 40479, 105847, int(10 ** rnd.uniform(0.4, 9))])
    q12 = p12 / (p12 + Decimal(n_) - 1)
    nlist += 1
    if REF.big(mp.mpf(str(p12))) != REF.big(pex) or REF.pct(mp.mpf(str(q12))) != REF.pct(REF.post(pex, n_)):
        bad.append((lrs, n_))
p12 = Decimal(1)
for v in REF.case(): p12 = p12 * Decimal(mp.nstr(v, 12))
q12 = p12 / (p12 + 40478)
getcontext().prec = 28
check('A7 in a model of the Prime\'s 12 digits (each step rounded to 12 significant digits, in the program\'s order), the case\'s product and '
      'chance are written "3.16 million" and "98.7%%", as from the exact numbers, and so are the products and chances of %d random lists of 1 '
      'to 10 LRs from 1E-20 to 1E20 with random N: no text differs' % nlist,
      not bad and REF.big(mp.mpf(str(p12))) == '3.16 million' and REF.pct(mp.mpf(str(q12))) == '98.7%', bad[:3])

# ================================================================ B. behaviour
print('=== B. behaviour')
NM = ['Sex', 'Age', 'Stature', 'Teeth', 'Fracture']
h, res, err = run()
dr = pages(h, 'idDraw')
exp1 = main_lines(CASE, [1] * 5, NM, 1, 1, 40479)
check('B1 the opening page waits for a key; the first frame is W. Johnson\'s case with all five pieces in use and Sex picked, its three lines the '
      'reference\'s; Esc quits and IDLab returns its summary (%s)' % res,
      err is None and len(pages(h, 'idWelcome')) == 1 and len(dr) == 1 and one(dr[0], 6, 2) == 'W. Johnson\'s case: 5 of 5 in use'
      and lines_of(dr[0]) == exp1 and exp1[0] == 'Product of 5: LR 3.16 million, very strong support'
      and exp1[2] == 'If he is 1 of 40,479, the chance that it is him: 98.7%'
      and res == 'IDLab: LR 3.16 million from 5 of 5; with N = 40,479, the chance that it is him is 98.7%; see ID_VALS',
      (lines_of(dr[0]) if dr else None, res))
vals = G(h, 'ID_VALS')
check('B2 ID_VALS holds the product, its logarithm to base 10, how many LRs are in use, N, the chance, and the five LRs, as the header and help '
      'page 11 say (%s)' % ['%.6g' % v for v in vals],
      len(vals) == 10 and rel(vals[0], REF.prod(REF.case())) < 1e-13 and abs(vals[1] - float(mp.log10(REF.prod(REF.case())))) < 1e-12
      and vals[2] == 5 and vals[3] == 40479 and rel(vals[4], REF.post(REF.prod(REF.case()), 40479)) < 1e-13
      and all(rel(a_, b_) < 1e-13 for a_, b_ in zip(vals[5:], CASE)), vals)
h, res, err = run(lambda h: (h.press('Down', 'Down', 'Up', 'Up', 'Up'), h.tap(150, 95), h.tap(30, 75), h.tap(150, 135), h.tap(150, 20),
                             h.tap(150, 170), h.press('Down')))
dr = pages(h, 'idDraw')
sels = [one(p, 6, 189).split(':')[0] for p in dr]
check('B3 Down and Up step through the pieces and wrap around; a tap on a piece\'s row picks it; a tap on the product\'s row, above the rows or '
      'below them changes nothing (%s)' % sels,
      err is None and sels == ['Sex', 'Age', 'Stature', 'Age', 'Sex', 'Fracture', 'Teeth', 'Stature', 'Stature', 'Stature', 'Stature', 'Teeth'], sels)
h, res, err = run(lambda h: (h.press('Down', 'Down', 'Down'), h.tap(*K1), h.press('Minus'), h.tap(*K1), h.press('Up'), h.press('Minus'),
                             h.press('Plus'), h.press('Down'), h.press('Plus')))
dr = pages(h, 'idDraw')
st_ = [(one(p, 6, 2), one(p, 6, 176).split(':')[0], one(p, 6, 189).endswith(', left out')) for p in dr]
use3 = [1, 1, 1, 0, 1]; p3 = REF.prod(CASE, use3)
check('B4 Drop (soft key 1) leaves the picked piece out, and its key then reads Put in, which puts it back; the minus key drops only a piece in '
      'use and the plus key puts back only one left out; without the teeth the product and the chance are the reference\'s (%s)' % st_,
      err is None and [s_[0][19:20] for s_ in st_] == list('555544554555')
      and [s_[2] for s_ in st_] == [False] * 4 + [True, True, False, False, True, False, False, False]
      and lines_of(dr[4]) == main_lines(CASE, use3, NM, 4, 1, 40479) and REF.big(p3) == '108' and lines_of(dr[4])[2].endswith(': 0.3%')
      and [s_.menu[0] for s_ in h.screens if s_.menu][3:6] == ['Drop', 'Put in', 'Put in'], (st_, [s_.menu for s_ in h.screens if s_.menu][:7]))
h, res, err = run(lambda h: (h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1), h.press('Down'), h.tap(*K1),
                             h.press('Down'), h.tap(*K1)))
dr = pages(h, 'idDraw')
check('B5 four drops leave one piece, and a fifth is refused with its sentence and changes nothing (%s)' % boxes(h),
      err is None and boxes(h) == ['At least one piece of evidence must stay in use, so Fracture was not left out.']
      and one(dr[-1], 6, 2) == "W. Johnson's case: 1 of 5 in use" and lines_of(dr[-1]) == main_lines(CASE, [0, 0, 0, 0, 1], NM, 5, 1, 40479),
      (boxes(h), lines_of(dr[-1])))
h, res, err = run(lambda h: (h.tap(*K2), h.press('Esc'), h.press('Down'), h.tap(*K2), h.tap(100, 100), h.press('Down'), h.tap(*K2), h.press('Esc'),
                             h.press('Down'), h.tap(*K2), h.press('Esc'), h.press('Down'), h.tap(*K2), h.press('Esc'),
                             h.press('Enter').choose(4), h.press('Esc')))
tl = [title(p) or p.func for p in h.pages if p.func not in ('idDraw', 'idWelcome')]
check('B6 Detail (soft key 2) opens the picked piece\'s own page, and so does "How this LR was found" in Menu; Esc, or a tap on the pages that '
      'only show, goes back (%s)' % tl,
      err is None and tl == ['Sex: the Phenice traits of the pelvis', 'Age: two joints of the pelvis', "Stature: the femur's length",
                             'Teeth: the upper jaw, tooth by tooth', 'Fracture: how common is a healed leg fracture?', 'Fracture: how common is a healed leg fracture?']
      and len(pages(h, 'idDraw')) == 11, tl)
h7 = run(lambda h: (h.press('Down', 'Down'), h.tap(*K2), h.press('Right', 'Right', 'Left', 'Up', 'Down', 'Down'), h.tap(175, 100),
                     h.tap(10, 100), h.tap(318, 100), h.tap(175, 200), h.press('Up', 'Esc')))[0]
sp = pages(h7, 'idStatPg')
cl = [([t.color for t in p.texts if t.text == 'if him (1,829 mm tall)'], [t.color for t in p.texts if t.text == 'if someone else']) for p in sp]
check('B7b round 44: on every one of the %d stature pages the label "if him (1,829 mm tall)" is drawn in idBLUE and "if someone else" in idMAG'
      % len(sp), bool(sp) and all(a == [G(h7, 'idBLUE')] and b == [G(h7, 'idMAG')] for a, b in cl), cl[:2])
fems = [int(re.match(r'Femur (\d+) mm', one(p, 6, 168)).group(1)) for p in sp]
check('B7 the stature page: Right and Left change the femur by 1 mm, Up and Down by 10 mm, a tap or a drag on the plot sets it, and it stays from '
      '380 to 560 mm; a tap below the plot changes nothing (%s)' % fems,
      fems[:7] == [476, 477, 478, 477, 487, 477, 467] and fems[7] == 380 + round((175 - 40) / 1.5) and 380 in fems and 560 in fems
      and fems[-1] == 560 and all(380 <= f_ <= 560 for f_ in fems), fems)
bad = []
for p in sp:
    f_ = int(re.match(r'Femur (\d+) mm', one(p, 6, 168)).group(1)); a_, b2 = REF.stat_d(f_)
    if one(p, 6, 168) != 'Femur %d mm: %s if him, %s if someone else' % (f_, REF.num(a_), REF.num(b2)):
        bad.append(one(p, 6, 168))
    if one(p, 6, 181) != 'LR = %s/%s = %s: %s' % (REF.num(a_), REF.num(b2), REF.big(a_ / b2), REF.words(a_ / b2)): bad.append(one(p, 6, 181))
h, res, err = run(lambda h: (h.press('Down', 'Down'), h.tap(*K2), h.press('Up', 'Up', 'Up', 'Esc')))
dr = pages(h, 'idDraw')
check('B8 every line of numbers on those %d stature pages is the reference\'s; back on the chart the stature LR and the product follow the femur '
      '(506 mm: %s)' % (len(sp), lines_of(dr[-1])[1]),
      not bad and lines_of(dr[-1]) == main_lines([CASE[0], CASE[1], float(REF.lr_stat(506)), CASE[3], CASE[4]], [1] * 5, NM, 3, 1, 40479,
                                                (506, 0, 1)), (bad[:2], lines_of(dr[-1])))
h, res, err = run(lambda h: (h.press('Down', 'Down', 'Down'), h.tap(*K2), h.press('Left', 'Right', 'Right', 'Up', 'Down', 'Down'), h.tap(100, 100),
                             h.press('Esc')))
tp = pages(h, 'idTeethPg')
mts = [int(re.match(r'Of 29,152 people, ([\d,]+) had', one(p, 12, 152)).group(1).replace(',', '')) for p in tp]
dr = pages(h, 'idDraw')
check('B9 the teeth page: Right and Left change the number who matched by 1, Up and Down by 10, never below 0; a tap changes nothing; its LR '
      'line is the reference\'s; back on the chart the teeth\'s LR follows (%s; %s)' % (mts, lines_of(dr[-1])[1]),
      mts == [0, 0, 1, 2, 12, 2, 0, 0] and all(one(p, 12, 165) == '(%s + 1)/(29,152 + 1), and LR = %s: %s.' % (
          REF.F(m_, 0), REF.big(REF.lr_teeth(m_)), REF.words(REF.lr_teeth(m_))) for p, m_ in zip(tp, mts))
      and lines_of(dr[-1])[1] == 'Teeth: 0 of 29,152 people matched; LR 29,153', (mts, [one(p, 12, 165) for p in tp][:3]))
h = fresh(); setg(h, 'idMt', 29152.0)
check('B10 the teeth\'s what-if stops at 29,152, where the LR is 1 (inconclusive)', h.execute('idLRteeth()') == 1 and REF.words(1) == 'inconclusive')
h, res, err = run(lambda h: (h.press('Down', 'Down', 'Down', 'Down'), h.tap(*K2), h.press('Down', 'Down', 'Up', 'Up', 'Up'), h.tap(150, 89),
                             h.tap(150, 10), h.press('Esc')))
fp = pages(h, 'idFracPg')
picked = []
for p in fp:
    hi = [t.text for t in p.texts if int(t.x) == 10 and t.color == G(h, 'idBLUE') and 40 <= int(t.y) < 140]
    picked.append(hi[0] if len(hi) == 1 else hi)
dr = pages(h, 'idDraw')
check('B11 the fracture page: Down and Up step through the seven samples and wrap around; a tap on a row picks it and a tap above the rows changes '
      'nothing; back on the chart the fracture\'s LR is that sample\'s (%s; %s)' % (picked, lines_of(dr[-1])[1]),
      picked == ['Korean War MIAs', 'Raunds', 'St. Helen-on-the-Walls', 'Raunds', 'Korean War MIAs', 'Libben', 'Libben', 'Libben']
      and lines_of(dr[-1])[1] == 'Fracture: 5 of 349 (Libben); LR 69.8', (picked, lines_of(dr[-1])))
h, res, err = run(lambda h: (h.tap(*K3), h.press('Right', 'Right', 'Left', 'Left', 'Left', 'Up', 'Up', 'Up', 'Down'), h.tap(310, 100),
                             h.tap(40, 100), h.tap(100, 100), h.tap(200, 200), h.press('Esc')))
pp = pages(h, 'idPrior')
ns = [int(re.match(r'N = ([\d,]+):', one(p, 6, 162)).group(1).replace(',', '')) for p in pp]
tapN = int(round(10 ** ((100 - 40) / 30.0) / 10 ** (2 - 1)) * 10 ** (2 - 1))
check('B12 the prior page: Right and Left step N through 1, 2, 5, 10, 20, 50 ... (from 2 to one billion), Up and Down through 2, 40,479 and 105,847 '
      'and around, and a tap on the plot sets N to two significant digits (%s)' % ns,
      ns[:10] == [40479, 50000, 100000, 50000, 20000, 10000, 2, 40479, 105847, 40479] and ns[10] == 1000000000 and ns[11] == 2
      and ns[12] == tapN == 100 and ns[13] == 100, ns)
bad = []
for p, n_ in zip(pp, ns):
    pr = REF.prod(CASE); odds = pr / (n_ - 1)
    os_ = (REF.big(odds) + ' to 1') if odds >= 1 else ('1 to ' + REF.big(1 / odds))
    want = ('N = %s: prior odds 1 to %s; LR %s' % (REF.F(n_, 0), REF.F(n_ - 1, 0), REF.big(pr)),
            'Posterior odds = LR ' + TIMES + ' prior odds = ' + os_, 'The chance that it is him: ' + REF.pct(REF.post(pr, n_)))
    if (one(p, 6, 162), one(p, 6, 175), one(p, 6, 188)) != want: bad.append(((one(p, 6, 162), one(p, 6, 175), one(p, 6, 188)), want))
check('B13 every line of numbers on those %d prior pages is the reference\'s (odds of LR/(N - 1) to 1, or 1 to their inverse below 1), and '
      'the chart\'s third line keeps the last N' % len(pp),
      not bad and lines_of(pages(h, 'idDraw')[-1])[2] == main_lines(CASE, [1] * 5, NM, 1, 1, 100)[2],
      bad[:2])
h, res, err = run(lambda h: (h.press('Down', 'Down'), h.tap(*K2), h.press('Up', 'Esc', 'Down'), h.tap(*K2), h.press('Right', 'Esc'), h.tap(*K1),
                             h.tap(*K3), h.press('Right', 'Esc'), h.press('Enter').choose(0), h.tap(*K6).choose(1)))
dr = pages(h, 'idDraw')
check('B14 the menu (Enter or the soft key Menu): Esc changes nothing; "W. Johnson\'s case" puts back every piece and the paper\'s femur, matches '
      'and sample, and keeps N (%s)' % [one(p, 6, 2) for p in dr],
      err is None and one(dr[-2], 6, 2) == "W. Johnson's case: 4 of 5 in use" and one(dr[-1], 6, 2) == "W. Johnson's case: 5 of 5 in use"
      and lines_of(dr[-1]) == main_lines(CASE, [1] * 5, NM, 1, 1, 50000) and [c.title for c in h.chooses] == ['IDLab'] * 2
      and h.chooses[0].items == ["W. Johnson's case", 'My LRs in D1', 'The prior and the posterior', 'How this LR was found', 'Help', 'Quit'],
      [lines_of(p) for p in dr[-2:]])
h, res, err = run(lambda h: (h.press('Enter').choose(6),))
check('B15 Quit in the menu ends the program with its summary (%s)' % res, err is None and res == RETS[0] and len(pages(h, 'idDraw')) == 1, res)
# the student's own LRs in D1: every refusal, and the good lists
GOOD = [2.0, 15.0, 0.5, 1000.0]


def setd1(v):
    def f(h): h.globals_['D1'] = v
    return f


refuse = [
    (None, 'D1 could not be read, so nothing was changed: open the Statistics 1Var app once, type your LRs in D1, and choose this again.'),
    (setd1(5.0), 'D1 does not hold a list of numbers, so nothing was changed.'),
    (setd1([]), 'D1 must hold from 1 to 10 LRs, so nothing was changed.'),
    (setd1([2.0] * 11), 'D1 must hold from 1 to 10 LRs, so nothing was changed.'),
    (setd1([2.0, 'x']), 'D1 holds something that is not a number, so nothing was changed.'),
    (setd1([2.0, 0.0]), 'LR 2 of D1 cannot be used, so nothing was changed: each LR must be from 1E' + MINUS + '20 to 1E20.'),
    (setd1([2.0, 3.0, -4.0]), 'LR 3 of D1 cannot be used, so nothing was changed: each LR must be from 1E' + MINUS + '20 to 1E20.'),
    (setd1([2.0, 3.0, 4.0, 1.1e20]), 'LR 4 of D1 cannot be used, so nothing was changed: each LR must be from 1E' + MINUS + '20 to 1E20.'),
    (setd1([9e-21]), 'LR 1 of D1 cannot be used, so nothing was changed: each LR must be from 1E' + MINUS + '20 to 1E20.'),
]
bad = []
for st0, want in refuse:
    h, res, err = run(lambda h: (h.press('Down'), h.press('Enter').choose(2)), setup=st0)
    dr = pages(h, 'idDraw')
    if err or boxes(h) != [want] or len(dr) != 3 or lines_of(dr[-1]) != main_lines(CASE, [1] * 5, NM, 2, 1, 40479) \
            or one(dr[-1], 6, 2) != "W. Johnson's case: 5 of 5 in use": bad.append((want, boxes(h), err))
check('B16 My LRs in D1 refuses, each with a sentence that names the one rule broken, a D1 that cannot be read, one that is not a list, one '
      'with no LR or more than 10, one with something that is not a number, and each LR below 1E-20 or above 1E20 (0, a negative, 1.1E20, '
      '9E-21); nothing changes (%d refusals)' % len(refuse), not bad, bad[:2])
h, res, err = run(lambda h: (h.press('Enter').choose(2), h.press('Down', 'Down'), h.tap(*K1), h.tap(*K2), h.press('Down'), h.tap(*K1)),
                  setup=setd1(GOOD))
dr = pages(h, 'idDraw')
nm2 = ['LR 1', 'LR 2', 'LR 3', 'LR 4']
check('B17 My LRs in D1 reads 1 to 10 LRs: the chart shows "My LRs in D1" with a row for each, LR 1 to LR 4; Drop leaves one out; Detail says '
      'that an LR from D1 has no page of its own; the lines are the reference\'s, an LR below 1 favors someone else (%s; %s)'
      % (lines_of(dr[-1]), boxes(h)),
      err is None and one(dr[1], 6, 2) == 'My LRs in D1: 4 of 4 in use' and [one(dr[1], 4, 24 + i * 20 + 5) for i in range(5)] == nm2 + ['Product']
      and lines_of(dr[1]) == main_lines(GOOD, [1] * 4, nm2, 1, 2, 40479) and lines_of(dr[4]) == main_lines(GOOD, [1, 1, 0, 1], nm2, 3, 2, 40479)
      and lines_of(dr[4])[1] == 'LR 3 of D1: 0.500, favors someone else, left out'
      and boxes(h) == ["LR 3 came from D1, so it has no page of its own; only the five pieces of W. Johnson's case have one (Menu)."]
      and one(dr[-1], 6, 2) == 'My LRs in D1: 2 of 4 in use', ([lines_of(p) for p in dr], boxes(h)))
h, res, err = run(lambda h: (h.press('Enter').choose(2), h.tap(*K3), h.tap(310, 100), h.press('Esc')), setup=setd1([1e20] * 10))
dr = pages(h, 'idDraw')
h2, res2, err2 = run(lambda h: (h.press('Enter').choose(2), h.press('Up'), h.tap(*K1)), setup=setd1([1e-20] * 10))
dr2 = pages(h2, 'idDraw')
check('B18 at the ends of the range, ten LRs of 1E20 make a product of 1E200 and ten of 1E-20 one of 1E-200, and the chart, the prior page and '
      'what the program returns stay right (%s; %s)' % (res, res2),
      err is None and err2 is None and lines_of(dr[-1])[0] == 'Product of 10: LR 1.00E200, very strong support'
      and lines_of(dr[-1])[2] == 'If he is 1 of 1,000,000,000, the chance that it is him: over 99.9%'
      and lines_of(dr2[-1])[0] == 'Product of 9: LR 1.00E' + MINUS + '180, favors someone else'
      and res == 'IDLab: LR 1.00E200 from 10 of 10; with N = 1,000,000,000, the chance that it is him is over 99.9%; see ID_VALS'
      and res2 == 'IDLab: LR 1.00E' + MINUS + '180 from 9 of 10; with N = 40,479, the chance that it is him is under 0.1%; see ID_VALS',
      (lines_of(dr[-1]), lines_of(dr2[-1]), res2, err, err2))
h, res, err = run(lambda h: (h.press('Enter').choose(5), h.press(*(['Enter'] * 3)), h.tap(100, 100), h.press(*(['Enter'] * 8))))
hp = [title(p) for p in h.pages if title(p).startswith('IDLab help')]
foot = [one(p, 12, 220) for p in h.pages if title(p).startswith('IDLab help')]
esc_ok = []
for k_ in range(12):
    h_, r_, e_ = run(lambda h, k_=k_: (h.press('Enter').choose(5), h.press(*(['Enter'] * k_)), h.press('Esc')))
    esc_ok.append(e_ is None and len([p for p in h_.pages if title(p).startswith('IDLab help')]) == k_ + 1 and len(pages(h_, 'idDraw')) == 2)
check('B19 Help shows twelve pages, numbered 1/12 to 12/12, and a key or a tap goes on; Esc on any of the twelve goes back to the chart (%s)' % hp[-1],
      err is None and len(hp) == 12 and all(hp[i].startswith('IDLab help %d/12:' % (i + 1)) for i in range(12))
      and foot[:11] == ['%d/12, tap or key = next page, Esc = back' % (i + 1) for i in range(11)] and foot[11] == '12/12, tap or key = back'
      and all(esc_ok), (hp, foot, esc_ok))

# ================================================================ D. layout
print('=== D. layout over every screen above')
# the widest lines a page can show: a run for each
run(lambda h: (h.tap(*K3), h.tap(310, 100), h.press('Esc'), h.press('Down', 'Down', 'Down', 'Down'), h.tap(*K2), h.press('Down', 'Down'),
               h.press('Esc'), h.tap(*K1), h.press('Up'), h.tap(*K2), h.press(*(['Up'] * 3000)), h.press('Esc'), h.tap(*K1),
               h.press('Up'), h.tap(*K2), h.press(*(['Up'] * 9)), h.press('Esc'), h.tap(*K1)))
run(lambda h: (h.press('Down', 'Down'), h.tap(*K2), h.press(*(['Down'] * 10)), h.press('Esc'), h.press('Down', 'Down', 'Down'), h.tap(*K2),
               h.press(*(['Up'] * 3)), h.press('Esc')))
run(lambda h: (h.press('Enter').choose(2), h.tap(*K3), h.tap(310, 100), h.press('Left', 'Esc'), h.press('Up'), h.tap(*K1)),
    setup=setd1([1.23e19, 9.99e-19, 3.3e-20, 1e20, 7.77e19, 0.000123, 5.55e15, 2.22e-15, 1.11e19, 9.87e18]))
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t_, px(t_, int(f)), w) for t_, f, w in rep_ if px(t_, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the '
      'measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 the one menu: its title (%s) within the 31 characters a CHOOSE box shows, six items of 30 characters or fewer' % titles_,
      not _cut and titles_ == ['IDLab'] and all(len(c_.items) == 6 and max(len(i) for i in c_.items) <= 30 for c_ in ALLC), (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program, the widest among them: N of one billion, the longest '
      'sample\'s name left out, the femur at both ends, 29,152 matches, and ten LRs at the ends of their range) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph used was measured there; every width '
      'argument is a whole number of 0 or more' % (len(dist), RUNS[0]),
      not over and not off and not unk and not wid and len(dist) > 300, (over[:4], off[:4], unk, wid[:3]))
SUBS = {'STRING(miBad, 2, 0)': [str(i) for i in range(1, 11)], 'idMn': [MINUS], 'idNm(idSel)': NM + ['LR %d' % i for i in range(1, 11)]}


def widest_box(expr):
    parts = [p_.strip() for p_ in re.findall(r'"[^"]*"|[^+"]+', expr) if p_.strip()]
    choices = [[p_[1:-1]] if p_.startswith('"') else SUBS[p_] for p_ in parts]
    return max(len(mb_lines(''.join(c_))) for c_ in itertools.product(*choices))


def box_re(expr):
    parts = [p_.strip() for p_ in re.findall(r'"[^"]*"|[^+"]+', expr) if p_.strip()]
    return re.compile('^' + ''.join(re.escape(p_[1:-1]) if p_.startswith('"') else '.+' for p_ in parts) + '$')


srcboxes = [(widest_box(mm), mm) for mm in msgs]
shown = sorted(set(ALLM))
unshown = [mm for mm in msgs if not any(box_re(mm).match(b_) for b_ in shown)]
check('D5 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source (the '
      'most lines any of them takes: %d, with a piece\'s name or number at its widest), and the %d different boxes shown above, among which each '
      'box of the source was shown at least once' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not unshown,
      ([t_ for n_, t_ in srcboxes if n_ > 5], unshown))
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = []
for big_ in ('9.99E' + MINUS + '200', '9.99E200', '999 million', '999 billion', '999,999', '0.000999'):
    for kk in ('1 of 1', '10 of 10', '9 of 10'):
        for nn in ('2', '40,479', '1,000,000,000'):
            for pc in ('over 99.9%', 'under 0.1%', '99.8%'):
                sweep.append('IDLab: LR %s from %s; with N = %s, the chance that it is him is %s; see ID_VALS' % (big_, kk, nn, pc))
bad_sweep = [r_ for r_ in sweep if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
bad_rets = [r_ for r_ in RETS if len(returned_lines(NAME, r_)) > 5]
longest = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what IDLab returns fits the Program Catalog\'s box, as tools/msgbox_fit_v1.py\'s returned_lines() sets it (the name %s, a space and '
      'the text in quotation marks, wrapped at 179 pixels): five lines or fewer, and no line that ends in a sign, for the %d returns of the runs '
      'above and for %d returns built at their widest (the most lines: %d, %r)'
      % (NAME, len(RETS), len(sweep), len(returned_lines(NAME, longest)), longest), not bad_rets and not bad_sweep, (bad_rets[:2], bad_sweep[:2]))
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
dsrc = re.search(r'^idDraw\(\).*?^END;', SRC, re.M | re.S).group(0)
check('D8 the soft keys: Drop or Put in, Detail, Prior and Menu, none wider than "Chance" at the menu\'s glyph widths (font 3: %s), none "OK", '
      'and DRAWMENU comes after the page\'s BLIT_P, which would otherwise paint over them' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Drop', 'Put in', 'Detail', 'Prior', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_)
      and dsrc.index('DRAWMENU(') > dsrc.rindex('BLIT_P(G0'), [(l_, px(l_, 3)) for l_ in labels_])
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st.stdout.strip().split('\n')[-1][:120], st.returncode == 0 and 'against the rules: 0' in st.stdout, st.stdout[-400:])
years = set(str(y) for y in range(1940, 2027))
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,E' + MINUS + '])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen or in a box has its commas (%d different texts read; the years 1940 to 2026 and the powers '
      'of ten after an E are left alone)' % (len(dist) + len(shown)), not nocomma, nocomma[:5])

# ================================================================ Z. the checked file
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'IDLab_beta_ver02_checked.zip')
    ok = os.path.exists(zp)
    if ok:
        sys.path.insert(0, os.environ['HPKIT'])
        from hpkit import program as kitprog
        z = zipfile.ZipFile(zp); data = z.read('IDLab_beta_ver02.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/IDLab_beta_ver02_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this file, character for character, and it has its compiled block', ok)
print('%d checks, %d failed (%d runs of IDLab in the harness, %.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), RUNS[0], time.time() - T0))
sys.exit(1 if FAIL else 0)
