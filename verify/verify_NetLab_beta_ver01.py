#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_NetLab_beta_ver01.py -- checks NetLab beta ver01 (30 Nov 2026), the sixth and last program of the plan for
the second volume of Statisticles (forensic statistics), for its appendix: small Bayesian networks, drawn as boxes and
arrows, in which a tap says what is known and every box works out its chances again; the hit-and-run cab of the
Handbook of Forensic Statistics (Chapter 8, Example 8.1) and a reported DNA match with the chance of a laboratory
error (Aitken and Taroni, 2004, 13.11 and 14.5, after Thompson, Taroni and Aitken, 2003).

Roger, 30 Nov 2026, 15:05: "go ahead with another Statisticle".  NetLab is the last program of the plan.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no tail as
     "1 - CDF", the names (case_scan_v3 --strict, fleet_names_v2, and no name of NetLab's spelled like a name of any
     other program), every MSGBOX that refuses says that nothing was changed, the helpers that are GlassLab's word for
     word, the program built from its template and records, the sources (verify/round38/net_ref.py, run again), and
     every number and fact that the help pages and the comments claim.
  A  arithmetic: the tables against networks.json; every state of what can be known in both networks (the DNA
     network at each row of Table 13.8) against exact fractions: every chance before and now, the chance of what is
     known, the question's sums, odds and LR; the states that cannot happen refused, and only those; the steps in every
     order; 300 random sets of tables through the program's own form; A6, a model of the calculator's 12 digits
     (verify/round38/net12_model.py) in which every text NetLab writes is the exact number's text, but for near ties
     counted apart; and the texts of the drawn pages against the exact numbers' texts.
  B  behaviour: every soft key, tap and key on the network page, every page, every form with its Cancel and each of
     its refusals (nothing changes), every menu with its Esc, both networks, the eight rows of Table 13.8, the ten help
     pages, NW_VALS and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels, help lines and titles; every message box in five lines (tools/msgbox_fit_v1.py); what the program returns
     inside the Program Catalog's box; the soft keys' labels within their slots.

    python3 verify/verify_NetLab_beta_ver01.py            (about ten minutes)
    python3 verify/verify_NetLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, zipfile, subprocess, glob, itertools
from decimal import Decimal
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round38'))
sys.setrecursionlimit(20000)
import ppl_run_v3e as R  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import net_ref as REF  # noqa: E402
import net12_model as M12  # noqa: E402
import make_netlab_ver01 as MK  # noqa: E402

PROG = os.path.join('candidates', 'NetLab_beta_ver01.txt')
NAME = 'NetLab_beta_ver01'          # the program's name in the Program Catalog, which its returned box shows first
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
REC = json.load(open(os.path.join(HERE, 'round38', 'networks.json'), encoding='utf-8'))
QU = json.load(open(os.path.join(HERE, 'round38', 'source_quotes.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS, TIMES = chr(8722), chr(215)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
BOXES = {1: [(4, 72), (117, 72), (230, 30), (230, 110)], 2: [(4, 72), (117, 72), (230, 72)]}


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def L(h, name): return [float(v) for v in G(h, name)]


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def rel(a, b):
    a, b = float(a), float(b)
    if b == 0: return abs(a)
    return abs(a - b) / abs(b)


def fresh():
    """the program loaded and started (nwInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 100000
    h.execute('nwInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0):
    """a whole run of NetLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('NetLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def last(h, func):
    p = pages(h, func)
    return p[-1] if p else None
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def alltext(pg): return [t.text for t in pg.texts]
def ys(pg, y): return [t.text for t in pg.texts if t.y == y]


def box_lines(name, res, width=26):
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


def tap_state(net, b, s):
    x, y = BOXES[net][b - 1]
    return (x + 40, y + (20 if s == 1 else 40))


def set_net(h, net, row=None):
    h.execute('nwNet(%d)' % net)
    if row is not None:
        h.execute('nwSet13(%d)' % row); h.execute('nwStart()')


def know(h, kn, order):
    """what is known, made known in the order given through nwKnow; False when the program refused a step"""
    h.execute('nwForget()')
    for b in order:
        if h.execute('nwKnow(%d, %d)' % (b, kn[b - 1])) != 1:
            return False
    return True


def nets_all():
    """every network a student can open as it opens: the cab, and the DNA network at each row of Table 13.8"""
    out = [(1, None, REF.net('cab'))]
    for r in range(1, 9):
        out.append((2, r, REF.net('dna', row=r)))
    return out


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries; the header names NetLab beta ver01, its date, Roger\'s words and its verify '
      'script; the welcome page says "beta ver01"; and no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// NETLAB - beta ver01' in SRC
      and '// beta ver01 (30 Nov 2026): first version.' in SRC and '"go ahead with another Statisticle"' in SRC
      and 'verify_NetLab_beta_ver01.py checks every number' in SRC
      and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, nwGRAY, 64);' in SRC and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT NetLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of NetLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields), and the forms write into the locals fmA and fmZ, never '
      'into a routine\'s own parameters' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 2 and sum(f.count('[0]') for f in fields) == 3 and all(re.fullmatch(r'(\{[A-Za-z0-9]+,\[0\]\},?)+', f) for f in fields)
      and set(re.findall(r'\{(\w+),\[0\]\}', ' '.join(fields))) == {'fmA', 'fmZ'}, fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - (\w+(?:\(\w+\))?)', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>"); the only "1 - x" in the code are the chance of a box\'s second state, 1 minus '
      'the table\'s chance of its first (rpC, nwTa(tbB), nwTb(tbB), evT), and the decimals of a text, sxD - 1 - sxK (%s)' % ones,
      not bad and set(ones) == {'rpC', 'nwTa(tbB)', 'nwTb(tbB)', 'evT', 'sxK'}, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'NetLab' not in p_ and 'README' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S7 only NetLab() and the list NW_VALS are EXPORTed; the other %d routines all begin with nw, and none is spelled like the program\'s own name or '
      'like a built-in when case is ignored; tools/case_scan_v3.py --strict finds no two names of the program that differ only in case and no routine '
      'and variable of one spelling (rule 67); fleet_names_v2.py over programs/, candidates/ and NetLab finds no clash (%s)' % (len(heads), fn2.stdout.strip()[-90:]),
      exports == ['NW_VALS', 'NetLab'] and all(n.startswith('nw') for n in heads if n != 'NetLab') and len(set(n.lower() for n in heads)) == len(heads)
      and 'netlab' not in [n.lower() for n in heads if n != 'NetLab'] and not [n for n in heads if n.lower() in names_b]
      and cs3.returncode == 0 and 'SAME-NAME' not in cs3.stdout and 'CASE' not in cs3.stdout and fn2_ok,
      (exports, [n for n in heads if n.lower() in names_b], cs3.stdout[-300:], fn2.stdout[-300:]))
# no name of NetLab's is spelled like any name of another program: the prefix nw was chosen because nl and nt, the
# first choices, are the first letters of locals of RankLab and others (nlCm, nlK, ntK), which the helpers' names
# nlCm, nlK and ntK would have matched; whether the calculator would mix them up is not known, so they are kept apart
mine = set(n.lower() for n in heads + fvars if n != 'NetLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', io.open(p_, encoding='utf-8', errors='ignore').read())):
        if w_.lower() in mine: theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S8 none of NetLab\'s %d routines and %d variables of the file is spelled, ignoring case, like any word of the other %d programs and the bonus '
      '(routines, variables and locals alike), so that no name of the one pool of routine names can be read as another program\'s'
      % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
msgs = re.findall(r'nwMsg\((.*)\);', SRC)
refusals = [mm for mm in msgs if 'nothing was changed' in mm.lower()]
check('S9 every nwMsg says that nothing was changed (%d of %d), because each one is a refusal' % (len(refusals), len(msgs)),
      len(refusals) == len(msgs) and len(msgs) == 4, [mm for mm in msgs if mm not in refusals])
hp = MK.helpers()
BUILT = io.open(os.path.join(HERE, 'round38', 'NetLab_template.txt'), encoding='utf-8').read().replace(
    '// ------------------------------------------------------------\n@@HELPERS@@', hp).replace('@@NETS@@', MK.nets()).replace(
    '@@T13@@', MK.t13()).replace('@@HELP@@', MK.helppages())
glass = io.open(MK.GLASS, encoding='utf-8').read()
same_ = []
for nm in MK.KEEP:
    nw_ = 'nw' + nm[2:]
    mg = re.search(r'^' + nm + r'\(.*?^END;', glass, re.M | re.S); mt = re.search(r'^' + nw_ + r'\(.*?^END;', SRC, re.M | re.S)
    same_.append(bool(mg and mt and re.sub(r'\bgl([A-Z])', r'nw\1', mg.group(0)) == mt.group(0)))
used = [n for n in heads if n not in ('NetLab',) and len(re.findall(r'\b' + n + r'\(', SRC)) < 2]
check('S10 the %d helpers that write numbers as text and wait for a key are GlassLab beta ver01\'s, routine for routine, with the prefix gl changed to nw '
      '(make_netlab_ver01.py builds them, the two networks, the rows of Table 13.8 and the help pages; the program holds exactly what it builds); and '
      'every routine is called somewhere' % len(MK.KEEP),
      all(same_) and hp in SRC and SRC == BUILT and not used, ([MK.KEEP[i] for i, s_ in enumerate(same_) if not s_], used))
_o = sys.stdout; sys.stdout = io.StringIO()
try:
    ref_fails = REF.main()
finally:
    sys.stdout = _o
check('S11 the sources: net_ref.py, run again here, works every number that the two books print from their tables again with exact fractions and finds '
      'each one (%d failed): the Handbook\'s Figures 8.3, 8.7 and 8.8 (pp. 170, 174 and 175), its equations 8.5 to 8.7 and Table 8.3 (p. 171), and the '
      'eight rows of Aitken and Taroni\'s Table 13.8 (p. 426), each within 1%% of the odds that the book prints' % len(ref_fails), not ref_fails, ref_fails)
# the claims of the help pages and the comments
cab = REF.net('cab'); HB, AT, LU = QU['handbook'], QU['aitken_taroni'], QU['lucy']
c0 = REF.chances(cab, [0, 0, 0, 0]); cw = REF.chances(cab, [0, 0, 2, 0]); c2 = REF.chances(cab, [0, 0, 2, 2])
qw = REF.question(cab, [0, 0, 2, 0]); qww = REF.question(cab, [0, 0, 1, 0]); q2 = REF.question(cab, [0, 0, 2, 2])
eq = REF.net('cab', tables={1: ('1/2', 0)}); ceq = REF.chances(eq, [0, 0, 0, 0]); cweq = REF.chances(eq, [0, 0, 2, 0])
H = SRC
def has(s): return s in H.replace('" + nwQt + "', '"')
claims = []
claims.append(('help 2: 62% white and 38% blue; the witness right 80% and 70% of the time; an elderly witness; p. 168',
               c0[1] == (Fr(62, 100), Fr(38, 100)) and '62%' in HB['p168_cabs'] and '38%' in HB['p168_cabs'] and '80%' in HB['p168_white_right']
               and '70%' in HB['p168_blue_right'] and 'elderly' in HB['p168_witness'] and has('the cabs are white and 38% are blue.  An')
               and has('elderly eyewitness') and has('80% of the time and a blue') and has('70% of the time (Handbook, p.~168)'.replace('~', ' '))))
claims.append(('help 2: the flake blue for 10% of the white cabs and 90% of the blue ones, from the cab, p. 172',
               cab['a'][3] == Fr(9, 10) and cab['b'][3] == Fr(1, 10) and 'offending cab' in HB['p172_flake'] and 'blue areas' in HB['p172_areas']
               and has('blue for 10% of the white cabs and for 90% of the') and has('blue ones (p. 172).')))
claims.append(('help 2: WHITE 80%, BLUE 20%, 70% of each fleet\'s cabs its own color (pp. 173 and 174), so 0.8 x 0.7 + 0.2 x 0.3 = 0.62',
               cab['a'][0] == Fr(4, 5) and cab['a'][1] == Fr(7, 10) and cab['b'][1] == Fr(3, 10) and Fr(8, 10) * Fr(7, 10) + Fr(2, 10) * Fr(3, 10) == Fr(62, 100)
               and '20%' in HB['p173_fleets'] and '70%' in HB['p174_named'] and has('0.8 " + CHAR(215) + " 0.7 + 0.2 " + CHAR(215) + " 0.3 = 0.62')))
claims.append(('help 4: the witness\'s LR 0.7 / 0.2 = 3.5 (p. 171); 0.38 / 0.62 = 0.6129 to 1, which is 1 to 1.6316; times 3.5, 2.1452 to 1; '
               '2.1452 / 3.1452 = 68.2% (Figure 8.3, p. 170); a witness who says white: 0.3 / 0.8 = 0.375',
               qw['lr'] == Fr(7, 2) and '3.5' in HB['p171_lr'] and round(0.38 / 0.62, 4) == 0.6129 and M12.six(Decimal(1) / (Decimal('0.38') / Decimal('0.62')), 5) == '1.6316'
               and M12.six(M12.exact(Fr(38, 62) * Fr(7, 2)), 5) == '2.1452' and round(Decimal('0.6129') * Decimal('3.5'), 4) == Decimal('2.1452')
               and M12.pct_exact(Decimal('2.1452') / Decimal('3.1452')) == '68.2%' and M12.pct_exact(M12.exact(cw[1][1])) == '68.2%'
               and qww['lr'] == Fr(3, 8) and has('0.38 / 0.62 = 0.6129 to 1') and has('as 1 to 1.6316') and has('2.1452 to 1, a chance of') and has('2.1452 / 3.1452 = 68.2% (Figure 8.3, p. 170).')
               and has('0.3 / 0.8 = 0.375') and has('0.7 / 0.2 = 3.5')))
claims.append(('help 5: no arrow joins the witness and the flake (p. 172); 3.5 x 9 = 31.5; blue 95.08% (Figures 8.6 and 8.8); WHITE 64.50%, which the text '
               '(p. 174) rounds to 65%',
               q2['lr'] == Fr(63, 2) and REF.pct(c2[1][1]) == '95.08' and REF.pct(c2[0][0]) == '64.50' and 'absence of any arrow' in HB['p172_no_arrow']
               and '65%' in HB['p174_65'] and '95.08' in HB['fig88_p175'] and '64.50' in HB['fig88_p175'] and has('3.5 " + CHAR(215) + " 9 = 31.5')
               and has('rises to 95.08%') and has('64.50%') and has('the text on p. 174 rounds') and has('that chance to 65%).')))
claims.append(('help 5: "in this network a piece has the same LR in any order" (net_ref: every set of what is known, every order)', 'in any order' in SRC
               and not [x for x in ref_fails if 'same LR' in x]))
claims.append(('help 6: with the fleet WHITE at 0.5 each color is 0.5 (Table 8.3), and the witness\'s blue gives 77.8% (the Handbook\'s 0.78, p. 171) '
               'instead of 68.2%; the LR is stable and the chance after is not (p. 171)',
               ceq[1] == (Fr(1, 2), Fr(1, 2)) and M12.pct_exact(M12.exact(cweq[1][1])) == '77.8%' and '0.78' in HB['p171_equal_after']
               and 'volatile' in HB['p171_volatile'] and has('the witness\'s blue gives 77.8% (the') and has('Handbook\'s 0.78) instead of 68.2%.')))
claims.append(('help 6: a network of two boxes is Bayes\' theorem itself (Lucy, 2005, section 17.1, p. 194)',
               'two nodes' in LU['p194_two_nodes'] and 'Bayes' in LU['p194_two_nodes'] and has('Bayes\' theorem itself (Lucy, 2005, section 17.1).')))
lrf = all(REF.question(REF.net('dna', row=r), [0, 0, 1])['lr'] == 1 / (Fr(t['rmp']) + Fr(t['fpp']) * (1 - Fr(t['rmp'])))
          for r, t in enumerate(REC['dna']['table13_8_p426'], 1))
claims.append(('help 7: the LR of a reported match is 1 / [RMP + FPP x (1 - RMP)] (p. 426) in all eight rows; the RMP and the FPP named on p. 426; '
               'the chain of Figure 14.6 (p. 443); pp. 424 to 426',
               lrf and 'random match probability' in AT['p426_rmp'] and 'false positive probability' in AT['p426_fpp'] and 'S → M → R' in AT['p443_serial']
               and has('1 / [RMP + FPP " + CHAR(215) + " (1 " + nwMn + " RMP)] (p. 426).') and has('(their Figure 14.6, p. 443)') and has('pp. 424 to 426')))
dna2 = REF.net('dna', row=2)
claims.append(('help 7: once the profiles are known, the report adds nothing (its factor is 1, row 2)',
               REF.steps(dna2, [2, 3], [0, 1, 1])[2]['factor'] == 1 and has('the report adds nothing more,')))
r1, r2 = REF.question(REF.net('dna', row=1), [0, 0, 1]), REF.question(dna2, [0, 0, 1])
claims.append(('help 8: with odds 2 to 1 and an RMP of 1 in 1,000,000,000, odds after of 2,000,000,000 to 1 with no mistakes and about 20,000 to 1 with '
               'an FPP of 1 in 10,000 (Table 13.8, p. 426, from Thompson, Taroni and Aitken, 2003)',
               r1['odds'] == 2000000000 and abs(float(r2['odds']) - 20000) < 1 and 'Thompson' in AT['p426_from'] and has('2,000,000,000 to 1 if the laboratory makes no')
               and has('about 20,000 to 1 with an FPP of 1 in 10,000.')))
lr_cap = all(REF.question(REF.net('dna', tables={2: (1, Fr(1, 10 ** k)), 3: (1, Fr(1, 10 ** j))}), [0, 0, 1])['lr'] <= 10 ** j
             for k in range(0, 13) for j in range(1, 13))
claims.append(('help 8: "the LR can never be larger than 1 / FPP" (every RMP from 1 to 1E-12 with every FPP from 0.1 to 1E-12)',
               lr_cap and has('because the LR can never be larger than 1 / FPP.')))
claims.append(('help 1 and 10: the Handbook\'s Chapter 8 is Dawid and Mortera\'s, pp. 165 to 197; help 10: Thompson, Taroni and Aitken, Journal of '
               'Forensic Sciences 48, 2003, pp. 47 to 54; Aitken and Taroni, 2nd edition, 2004, 13.11 and Chapter 14; Lucy 2005, 17.1',
               HB['ch8_authors_p165'] == 'A. Philip Dawid and Julia Mortera' and HB['ch8_last_page'] == '197' and '48, 47–54' in AT['ref_thompson_2003']
               and '2nd edition' in AT['book'] and '2004' in AT['book'] and '17.1' in LU['p192_section'] and has('pp. 165 to 197.')
               and has('Journal of Forensic Sciences 48, 2003, pp. 47 to 54.') and has('2nd edition, 2004:') and has('section 13.11 and Chapter 14.')))
claims.append(('help 9 and the header: the chain rule (Aitken and Taroni, p. 434); three kinds of connection (p. 432)',
               'Chain rule' in AT['p434_chain'] and has('(the chain rule; Aitken and Taroni, p. 434).') and '(the chain rule, Aitken and Taroni, p. 434)' in SRC))
claims.append(('the header: "95.08% (Figure 8.8, p. 175)", "0.7 / 0.2 = 3.5 (p. 171)", "1 / (RMP + FPP x (1 - RMP)) (p. 426)"',
               '31.5, and the cab is blue with a chance of 95.08% (Figure 8.8,' in SRC and 'is 0.7 / 0.2 = 3.5 (p. 171)' in SRC
               and 'match is 1 / (RMP + FPP x (1 - RMP)) (p. 426)' in SRC))
check('S12 every number and fact that the help pages and the comments claim is counted or found here (the books\' against source_quotes.json, typed '
      'from their pages; the numbers against net_ref.py\'s exact fractions): %d claims' % len(claims), all(c[1] for c in claims), [c[0] for c in claims if not c[1]])
import tempfile
g = tempfile.mkdtemp(prefix='netlab_s13_')
bad_src = SRC.replace('nwInN(nnV)', 'nwInN(inV)').replace('IF nnV <= 0 THEN RETURN "0"; END;', 'IF inV <= 0 THEN RETURN "0"; END;')
io.open(os.path.join(g, 'NetLab_s13.txt'), 'w', encoding='utf-8').write(bad_src)
pc = subprocess.run([sys.executable, os.path.join('tools', 'ppl_check_v5.py'), os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), os.path.join(g, 'NetLab_s13.txt')],
                    capture_output=True, text=True)
check('S13 the first build\'s fault, which the gate found before any calculator saw it (ppl_check_v5\'s E11), is found again on a copy: a parameter '
      'inV, "the value in", is the built-in INV when case is ignored; NetLab\'s is nnV', "E11  parameter 'inV' matches built-in 'inv'" in pc.stdout
      and 'nwInN(nnV)' in SRC, pc.stdout[-300:])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h0 = fresh()
ok_t = []
for net, row, N in nets_all():
    set_net(h0, net, row)
    ok_t.append(L(h0, 'nwTa') == [float(v) for v in N['a']] and L(h0, 'nwTb') == [float(v) for v in N['b']]
                and [int(v) for v in G(h0, 'nwUp')] == N['up'] and list(G(h0, 'nwNm')) == N['names']
                and list(G(h0, 'nwSa')) == N['sa'] and list(G(h0, 'nwSb')) == N['sb'] and int(G(h0, 'nwQb')) == N['qb'] and int(G(h0, 'nwQs')) == N['qs'])
t13 = [list(r_) for r_ in G(h0, 'nwT13')]
want13 = [[t['odds'][0], t['odds'][1], float(Fr(t['rmp'])), float(Fr(t['fpp'])), MK.commas(t['printed'])] for t in REC['dna']['table13_8_p426']]
check('A1 the tables in the program are those of networks.json, box for box, in both networks and at each of the eight rows of Table 13.8; and the rows '
      'of Table 13.8 are the book\'s, with the odds it prints written with the fleet\'s commas (%s)' % [r_[4] for r_ in want13],
      all(ok_t) and [[float(x) for x in r_[:4]] + [r_[4]] for r_ in t13] == [[float(x) for x in r_[:4]] + [r_[4]] for r_ in want13], (ok_t, t13))
# every state of what can be known, in both networks, at every row
n_states, n_bad, n_imp, n_ref, worst = 0, [], 0, [], 0.0
for net, row, N in nets_all():
    set_net(h0, net, row)
    e0 = M12.exact_all(N, [0] * N['n'])
    for kn in itertools.product([0, 1, 2], repeat=N['n']):
        kn = list(kn); order = [b + 1 for b in range(N['n']) if kn[b]]
        feas = REF.chances(N, kn) is not None
        # a state that cannot happen must be refused at some step, and the program must refuse nothing that can happen
        done = know(h0, kn, order)
        prefix_ok = all(REF.chances(N, [kn[b] if (b + 1) in order[:i + 1] else 0 for b in range(N['n'])]) is not None for i in range(len(order)))
        if done != prefix_ok:
            n_ref.append((net, row, kn, done, prefix_ok))
        if not feas:
            n_imp += 1
            continue
        if not done: continue
        n_states += 1
        E = M12.exact_all(N, kn)
        got = {'c1': L(h0, 'nwA1'), 'c2': L(h0, 'nwA2'), 'b1': L(h0, 'nwB1'), 'b2': L(h0, 'nwB2')}
        errs = [rel(got[k][b], E[k][b]) for k in got for b in range(N['n'])]
        for k in ('pe', 'for', 'against', 'fb', 'ab'):
            errs.append(rel(G(h0, {'pe': 'nwPe', 'for': 'nwFor', 'against': 'nwAga', 'fb': 'nwFb', 'ab': 'nwAb'}[k]), E[k]))
        lr, od = float(G(h0, 'nwLR')), float(G(h0, 'nwOdd'))
        lr_ok = (lr == -1) if E['lr'] is None else rel(lr, E['lr']) < 1e-12
        od_ok = (od == -1) if E['odds'] is None else rel(od, E['odds']) < 1e-12
        worst = max(worst, max(errs))
        if max(errs) > 1e-12 or not lr_ok or not od_ok:
            n_bad.append((net, row, kn, max(errs), lr, E['lr'], od, E['odds']))
check('A2 every state of what can be known that can happen (%d: the cab\'s 81 and the DNA network\'s 27 at each of the eight rows, less those that cannot '
      'happen) gives, after nwKnow, the exact chances before and now of every state of every box, the chance of what is known, the question\'s sums for '
      'and against, its odds now and the LR of what is known (or -1 where they do not exist), all within 1E-12 (the largest difference %.1E)' % (n_states, worst),
      not n_bad and n_states > 200, n_bad[:3])
check('A3 the states that cannot happen (%d) are refused at the first step after which their chance is 0, and nwKnow refuses nothing that can happen '
      '(every state, made known box by box in the order of the boxes)' % n_imp, not n_ref and n_imp > 0, n_ref[:4])
# the steps, in every order
n_st, st_bad, st_tie = 0, [], 0
for net, row, N in nets_all():
    set_net(h0, net, row)
    for kn in itertools.product([0, 1, 2], repeat=N['n']):
        kn = list(kn)
        if REF.chances(N, kn) is None or kn[N['qb'] - 1]: continue
        known = [b + 1 for b in range(N['n']) if kn[b]]
        for order in itertools.permutations(known):
            if not know(h0, kn, list(order)): continue
            h0.reset_records() if hasattr(h0, 'reset_records') else None
            h0.execute('nwSteps()')
            pg = [p for p in h0.pages if p.func == 'nwPgEnd'][-1]
            tex, _ = M12.texts(N, kn, list(order), False)
            ex = REF.steps(N, list(order), kn)
            for i in range(len(order) + 1):
                y = 46 + 30 * i
                n_st += 1
                gp = one(pg, 218, y + 12); wp = tex['step%d.p' % i]
                lrs = [t.text for t in pg.texts if t.y == y and t.text.startswith(('LR ', 'makes'))]
                # what the step should say on the right: its LR when the odds before and after it exist; that it makes the
                # question certain or impossible when the odds before it exist and its own do not; and nothing after that
                want = []
                if i > 0 and ex[i - 1]['odds'] is not None:
                    if ex[i]['odds'] is not None: want = ['LR ' + tex['step%d.lr' % i]]
                    elif ex[i]['g'] == 0: want = ['makes it certain']
                    elif ex[i]['f'] == 0: want = ['makes it impossible']
                if gp != wp or lrs != want:
                    keyp = 'step%d.p' % i if gp != wp else 'step%d.lr' % i
                    if keyp in tex and (keyp.endswith('.p') or ex[i]['factor'] is not None) and M12.near_tie(N, kn, list(order), keyp): st_tie += 1
                    else: st_bad.append((net, row, kn, order, i, gp, wp, lrs, want))
check('A4 Steps, for every state that can happen with the question\'s own box unknown, in every order in which its boxes can be made known (%d steps): '
      'each step\'s chance and the LR by which it multiplies the odds are the texts of the exact numbers (%d near ties counted apart), and a step that '
      'settles the question says so' % (n_st, st_tie), not st_bad and n_st > 400, st_bad[:3])
# random tables through the program's own form
random.seed(38)
rnd_bad, rnd_n, rnd_states = [], 0, 0
def rv():
    c_ = random.random()
    if c_ < 0.08: return Fr(0)
    if c_ < 0.16: return Fr(1)
    if c_ < 0.3: return Fr(1, 10 ** random.randint(1, 30))
    return Fr(random.randint(1, 999999), 1000000)
for t in range(300):
    net = random.choice([1, 2]); N = REF.net('cab' if net == 1 else 'dna')
    set_net(h0, net)
    for b in range(1, N['n'] + 1):
        a_, z_ = rv(), rv()
        N['a'][b - 1] = a_
        if N['up'][b - 1]: N['b'][b - 1] = z_
        h0.answer({'fmA': float(a_), 'fmZ': float(z_)} if N['up'][b - 1] else {'fmA': float(a_)})
        h0.execute('nwForm(%d)' % b)
    if REF.sums(N, [0] * N['n'])[0] == 0:
        continue
    rnd_n += 1
    if not (L(h0, 'nwTa') == [float(v) for v in N['a']] and [float(v) for v in L(h0, 'nwTb')][1:] == [float(v) for v in N['b']][1:]):
        rnd_bad.append(('tables', t)); continue
    for kn in random.sample(list(itertools.product([0, 1, 2], repeat=N['n'])), 6):
        kn = list(kn)
        if REF.chances(N, kn) is None: continue
        if not know(h0, kn, [b + 1 for b in range(N['n']) if kn[b]]): rnd_bad.append(('refused', t, kn)); continue
        rnd_states += 1
        E = M12.exact_all(N, kn)
        # a chance kept just below 1 (nwUnder1, 0.99999999999) is right when the exact chance is above it and below 1
        capped = lambda g_, e_: g_ == 0.99999999999 and Fr(99999999999, 100000000000) <= e_ < 1
        e_ = max([0.0 if capped(L(h0, 'nwA1')[b], E['c1'][b]) else rel(L(h0, 'nwA1')[b], E['c1'][b]) for b in range(N['n'])]
                 + [0.0 if capped(L(h0, 'nwA2')[b], E['c2'][b]) else rel(L(h0, 'nwA2')[b], E['c2'][b]) for b in range(N['n'])])
        lr = float(G(h0, 'nwLR'))
        lr_ok = (lr == -1) if E['lr'] is None else rel(lr, E['lr']) < 1e-11
        if e_ > 1e-11 or not lr_ok: rnd_bad.append((t, kn, e_, lr, E['lr']))
check('A5 300 random sets of tables, each number typed into the program\'s own form (chances from 0 to 1, with six decimals, 0, 1 or 1E-1 to 1E-30), '
      'of which %d can happen: the tables are kept as typed, and in %d states of what is known each chance now and the LR are the exact ones within 1E-11, '
      'and a chance that the PC\'s 16 digits round to 1 while the other state can happen is kept at 0.99999999999 (nwUnder1)'
      % (rnd_n, rnd_states), not rnd_bad and rnd_n > 200 and rnd_states > 800, rnd_bad[:3])
# the model of the calculator's 12 digits
m_bad, m_tie, m_n = [], 0, 0
for net, row, N in nets_all():
    for kn in itertools.product([0, 1, 2], repeat=N['n']):
        kn = list(kn)
        if REF.chances(N, kn) is None: continue
        order = None if kn[N['qb'] - 1] else [b + 1 for b in range(N['n']) if kn[b]]
        t12, _ = M12.texts(N, kn, order, True); tex, _ = M12.texts(N, kn, order, False)
        for k in set(t12) | set(tex):
            m_n += 1
            if t12.get(k) != tex.get(k):
                if M12.near_tie(N, kn, order, k): m_tie += 1
                else: m_bad.append((net, row, kn, k, t12.get(k), tex.get(k)))
random.seed(5)
r_bad, r_tie, r_n, worst12, r_on = [], 0, 0, {}, 0
def ulp_err(v12, ex):
    ex = Fr(ex)
    if ex == 0: return 0.0 if v12 == 0 else 99.0
    e = M12.exact(ex); u = Decimal(10) ** (e.adjusted() - 11)
    return float(abs(Fr(v12) - ex) / Fr(u))
for t in range(300):
    N = REF.net(random.choice(['cab', 'dna']))
    for b in range(N['n']):
        N['a'][b] = rv(); N['b'][b] = rv() if N['up'][b] else Fr(0)
    if REF.sums(N, [0] * N['n'])[0] == 0: continue
    for kn in itertools.product([0, 1, 2], repeat=N['n']):
        kn = list(kn)
        if REF.chances(N, kn) is None: continue
        order = [b + 1 for b in range(N['n']) if kn[b] and b + 1 != N['qb']]
        random.shuffle(order)
        if kn[N['qb'] - 1]: order = None
        t12, w12 = M12.texts(N, kn, order, True); tex, wex = M12.texts(N, kn, order, False)
        for k in ('pe', 'for', 'against', 'fb', 'ab', 'odds', 'lr'):
            if w12.get(k) is not None and wex.get(k) is not None:
                worst12[k] = max(worst12.get(k, 0.0), ulp_err(w12[k], wex[k]))
        for k in set(t12) | set(tex):
            r_n += 1
            if t12.get(k) != tex.get(k):
                if M12.near_tie(N, kn, order, k):
                    r_tie += 1
                    if M12.near_tie(N, kn, order, k, ulps=1e-6): r_on += 1        # exactly on the place where the text changes
                else: r_bad.append((N['name'], kn, k, t12.get(k), tex.get(k)))
check('A6 a model of the calculator\'s 12 digits (net12_model.py: each step in NetLab\'s order, rounding half away from zero): every text that NetLab '
      'writes of a number, in every state of what can be known of both networks at every row (%d texts), is the exact number\'s text (%d near ties); and '
      'over 300 random sets of tables (%d texts), every text is the exact one\'s but for %d near ties (%.2f%%), texts whose exact number lies within '
      'one unit of its 12th digit of a place where the text changes, as the fleet\'s rule 62 counts them (%d of them exactly on it, a half-way point '
      'that typed chances with few decimals give), although the model\'s numbers were off by up to %s units of their 12th digit '
      '(a chance kept just below 1 because 12 digits had made it 1, nwUnder1, is the model\'s and the program\'s own)'
      % (m_n, m_tie, r_n, r_tie, 100.0 * r_tie / max(1, r_n), r_on, {k: round(v, 1) for k, v in sorted(worst12.items())}),
      not m_bad and m_tie == 0 and not r_bad and r_tie / max(1, r_n) < 0.005 and max(worst12.values()) < 10, (m_bad[:3], r_bad[:3]))
# the texts of the drawn network page, against the exact numbers' texts
d_bad, d_n = [], 0
for net, row, N in nets_all():
    set_net(h0, net, row)
    for kn in itertools.product([0, 1, 2], repeat=N['n']):
        kn = list(kn)
        if REF.chances(N, kn) is None: continue
        if not know(h0, kn, [b + 1 for b in range(N['n']) if kn[b]]): continue
        h0.execute('nwDraw()')
        pg = [p for p in h0.pages if p.func == 'nwDraw'][-1]
        tex, w = M12.texts(N, kn, None, False)
        for b in range(1, N['n'] + 1):
            x, y = BOXES[net][b - 1]
            for s, yy in ((1, y + 15), (2, y + 34)):
                d_n += 1
                got = [t.text for t in pg.texts if t.y == yy and x + 30 < t.x <= x + 83]
                want = tex['box%d.%d' % (b, s)]
                if got != [want]: d_bad.append((net, row, kn, b, s, got, want))
        q = N['qb'] - 1; qs = N['qs']
        before = M12.pct_exact(M12.exact(w['b1' if qs == 1 else 'b2'][q])); now = M12.pct_exact(M12.exact(w['c1' if qs == 1 else 'c2'][q]))
        l1, l2 = one(pg, 6, 170), one(pg, 6, 182)
        qq = REC['cab' if net == 1 else 'dna']['question']['text']
        if kn[q]:
            want1 = qq + '  It is known: ' + (N['sa'] if kn[q] == 1 else N['sb'])[q] + '.'
            want2 = 'The other boxes show what that makes likely.'
        else:
            want1 = qq + '  Before ' + before + ', now ' + now
            if not any(kn): want2 = 'Nothing is known yet: the odds are ' + tex['odds'] + '.'
            elif w['against'] == 0: want2 = 'What is known makes it certain.'
            elif w['for'] == 0: want2 = 'What is known makes it impossible.'
            else:
                want2 = 'Odds now ' + tex['odds'] + '; the LR of what is known: ' + tex['lr']
                if px(want2) > 302: want2 = 'Odds now ' + tex['odds'] + '; LR ' + tex['lr']
        d_n += 2
        if l1 != want1 or l2 != want2: d_bad.append((net, row, kn, l1, want1, l2, want2))
check('A7 the network page, drawn for every state of what can be known of both networks at every row: each box\'s two chances and the two lines of the '
      'question are the texts of the exact numbers (%d texts)' % d_n, not d_bad and d_n > 1500, d_bad[:3])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run()
pw = last(h, 'nwWelcome'); p1 = last(h, 'nwDraw')
check('B1 the opening page names NetLab and beta ver01, says what a Bayesian network is, names the two networks and that Menu has ten help pages; any '
      'key goes on to the cab\'s network page, whose boxes show the Handbook\'s chances before anything is known (Figure 8.7: 80.0 and 20.0, 62.0 and '
      '38.0, 61.0 and 39.0, 59.6 and 40.4) and whose soft keys are Forget, Steps, Tables, Every, Help and Menu; Esc ends the program; it returns "%s"' % res,
      pw is not None and one(pw, 14, 10) == 'NetLab' and one(pw, 244, 14) == 'beta ver01' and 'ten help pages.' in alltext(pw)
      and [one(p1, x_, y_) for x_, y_ in ((60, 87), (60, 106), (173, 87), (173, 106), (286, 45), (286, 64), (286, 125), (286, 144))]
      == ['80.0%', '20.0%', '62.0%', '38.0%', '61.0%', '39.0%', '59.6%', '40.4%']
      and ('Forget', 'Steps', 'Tables', 'Every', 'Help', 'Menu') in MENUS
      and res == 'NetLab: nothing is known, blue 38.0%; see NW_VALS', res)
h, res, err = run(lambda h: (h.tap(*tap_state(1, 3, 2)), h.tap(*tap_state(1, 4, 2))))
pgs = pages(h, 'nwDraw')
check('B2 a tap on "blue" in Eye witness says makes it known: the cab is blue 68.2%% (Figure 8.3) and the line says odds 2.1452 to 1 and an LR of 3.5; a '
      'tap on blue in Paint flake as well: blue 95.1%%, the fleet WHITE 64.5%%, odds 19.306 to 1, LR 31.5; and the program returns "%s"' % res,
      one(pgs[1], 173, 106) == '68.2%' and one(pgs[1], 6, 182) == 'Odds now 2.1452 to 1; the LR of what is known: 3.5'
      and one(pgs[2], 173, 106) == '95.1%' and one(pgs[2], 60, 87) == '64.5%' and one(pgs[2], 6, 182) == 'Odds now 19.306 to 1; the LR of what is known: 31.5'
      and res == 'NetLab: blue 95.1% now, 38.0% before, LR 31.5; see NW_VALS', [one(p_, 6, 182) for p_ in pgs])
h, res, err = run(lambda h: (h.tap(*tap_state(1, 3, 2)), h.tap(*tap_state(1, 3, 2)), h.tap(270, 15), h.tap(160, 100 - 22), h.tap(10, 200)))
pgs = pages(h, 'nwDraw')
check('B3 the same tap again forgets it, and the chances go back to those before; a tap on the title or outside the boxes changes nothing known and the '
      'note says to tap a state inside a box; a tap on a box\'s name chooses it (red frame) and makes nothing known',
      one(pgs[2], 173, 106) == '38.0%' and one(pgs[3], 6, 194) == 'Tap a state inside a box, such as blue, to say that it' and one(pgs[3], 6, 206) == 'is known.'
      and [int(v) for v in G(h, 'nwKn')] == [0, 0, 0, 0] and int(G(h, 'nwSel')) == 2, [one(p_, 6, 194) for p_ in pgs])
h, res, err = run(lambda h: h.press('Right', 'Right', 'Down', 'Right', 'Down', 'Left', 'Left', 'Left', 'Up', 'Right', 'Right', 'Up'))
h2, _, _ = run(lambda h: h.press('Right', 'Right', 'Down', 'Up', 'Up'))
h3, _, _ = run(lambda h: h.press('Left'))
check('B4 the keys: Right and Left move the red frame from box to box, and Left from the first box goes to the last; Down makes the lower state known '
      'and Up the upper one (the witness blue, the flake blue, the fleet WHITE, and then Up on the witness makes white known in place of blue); the '
      'same key again on its known state forgets it',
      [int(v) for v in G(h, 'nwKn')] == [1, 0, 1, 2] and int(G(h, 'nwSel')) == 3 and [int(v) for v in G(h2, 'nwKn')] == [0, 0, 0, 0]
      and int(G(h3, 'nwSel')) == 4, ([int(v) for v in G(h, 'nwKn')], [int(v) for v in G(h2, 'nwKn')], G(h3, 'nwSel')))
h, res, err = run(lambda h: (h.tap(*tap_state(1, 3, 2)), h.tap(*K1)))
pg = last(h, 'nwDraw')
check('B5 Forget, soft key 1, forgets everything and says so in a note; Menu\'s "Forget what is known" does the same',
      [int(v) for v in G(h, 'nwKn')] == [0, 0, 0, 0] and one(pg, 6, 194) == 'Nothing is known now, so every box shows its chances'
      and run(lambda h: (h.tap(*tap_state(1, 3, 2)), h.tap(*K6).choose(6)))[0].globals_[key(h, 'nwKn')] == [0, 0, 0, 0])
h, res, err = run(lambda h: (h.tap(*tap_state(1, 1, 2)), h.tap(*tap_state(1, 3, 2)), h.tap(*tap_state(1, 4, 2)), h.tap(*K2)))
ps = [p for p in h.pages if p.func == 'nwPgEnd'][-1]
f_fleet = REF.steps(cab, [1, 3, 4], [2, 0, 2, 2])
check('B6 Steps, soft key 2, shows the question\'s chance before anything is known and after each piece, in the order made known, with each piece\'s LR '
      '(fleet BLUE %s, witness 3.5, flake 9) and the note that given the cab\'s color the LRs multiply in any order' % M12.six(M12.exact(f_fleet[1]['factor']), 5),
      [one(ps, 218, 46 + 30 * i + 12) for i in range(4)] == ['38.0%', M12.pct_exact(M12.exact(f_fleet[1]['p'])), M12.pct_exact(M12.exact(f_fleet[2]['p'])), M12.pct_exact(M12.exact(f_fleet[3]['p']))]
      and [t.text for t in ps.texts if t.text.startswith('LR ')] == ['LR ' + M12.six(M12.exact(f_fleet[1]['factor']), 5), 'LR 3.5', 'LR 9']
      and 'LRs multiply.' in alltext(ps), alltext(ps))
h, res, err = run(lambda h: (h.tap(*tap_state(1, 2, 1)), h.tap(*K2)))
ps = [p for p in h.pages if p.func == 'nwPgEnd'][-1]
h2, _, _ = run(lambda h: h.tap(*K2))
ps2 = [p for p in h2.pages if p.func == 'nwPgEnd'][-1]
check('B7 Steps with the question\'s own box known says that its chance is set and how to see the steps; with nothing known, it shows the chance before and '
      'says to make states known',
      'The question\'s own box is known, so its chance is set.' in alltext(ps) and 'one adds a step here.' in alltext(ps2), (alltext(ps), alltext(ps2)))
# the DNA network and Table 13.8
outs = []
for r in range(1, 9):
    hr_, res_, err_ = run(lambda h, r=r: h.tap(*K6).choose(2, r))
    pg = last(hr_, 'nwDraw'); t = REC['dna']['table13_8_p426'][r - 1]
    N = REF.net('dna', row=r); qd = REF.question(N, [0, 0, 1])
    outs.append((r, one(pg, 6, 182), one(pg, 6, 46), one(pg, 6, 194), one(pg, 6, 206), [int(v) for v in G(hr_, 'nwKn')], res_,
                 M12.odds(M12.exact(qd['odds']), False), MK.commas(t['printed'])))
okr = all(o[1].startswith('Odds now ' + o[7]) and o[2] == 'With a match reported, the book prints %s to 1.' % o[8] and o[5] == [0, 0, 1]
          and o[4] == 'prints odds of %s to 1, and NetLab\'s are above.' % o[8] for o in outs)
check('B8 Menu\'s "A row of Table 13.8 (DNA)" opens the DNA network at each of the eight rows with a match reported, as the table supposes; the page '
      'gives the odds that the book prints beside NetLab\'s: %s' % ['%s / %s' % (o[1].split(';')[0][9:], o[8]) for o in outs], okr, outs[:2])
h, res, err = run(lambda h: (h.tap(*K6).choose(2, 2), h.tap(*tap_state(2, 2, 1)), h.tap(*K2)))
ps = [p for p in h.pages if p.func == 'nwPgEnd'][-1]
h2, res2, _ = run(lambda h: (h.tap(*K6).choose(2, 2), h.tap(*tap_state(2, 3, 1)), h.tap(*tap_state(2, 2, 1)), h.tap(*tap_state(2, 3, 1)), h.tap(*K2)))
ps2 = [p for p in h2.pages if p.func == 'nwPgEnd'][-1]
check('B9 in a chain the order matters and the product does not: with the report known first, the profiles add an LR of 100,000 to the report\'s 9,999.9; '
      'with the profiles first (the report then made known again), the report adds an LR of 1; the program returns "%s"' % res2,
      [t.text for t in ps.texts if t.text.startswith('LR ')] == ['LR 9,999.9', 'LR 100,000']
      and [t.text for t in ps2.texts if t.text.startswith('LR ')] == ['LR 1,000,000,000', 'LR 1']
      and res2 == 'NetLab: suspect over 99.9% now, 66.7% before, LR 1,000,000,000; see NW_VALS',
      ([t.text for t in ps.texts if t.text.startswith('LR ')], [t.text for t in ps2.texts if t.text.startswith('LR ')]))
h, res, err = run(lambda h: (h.tap(*K6).choose(2, 1), h.tap(*tap_state(2, 2, 2))))
h2, res2, _ = run(lambda h: (h.tap(*K6).choose(1, 2), h.tap(*tap_state(2, 2, 2)), h.tap(*tap_state(2, 1, 1))))
check('B10 a state that cannot happen with what is known is refused with a sentence and nothing changes: row 1 (an FPP of 0) with a match reported '
      'cannot have profiles that differ; nor can the suspect be the source when the profiles differ',
      boxes(h) == ['With these tables, that cannot happen together with what is already known, because its chance is 0, so nothing was changed.']
      and [int(v) for v in G(h, 'nwKn')] == [0, 0, 1] and len(boxes(h2)) == 1 and [int(v) for v in G(h2, 'nwKn')] == [0, 2, 0], (boxes(h), boxes(h2)))
h, res, err = run(lambda h: (h.tap(*K6).choose(1, 0), h.tap(*K6).choose(1, 1), h.tap(*K6).choose(0), h.press('Enter').choose(2, 0)))
check('B11 Menu\'s "Another network" chooses the cab or the DNA match; Esc at that menu, at the Menu itself and at the rows of Table 13.8 changes nothing',
      int(G(h, 'nwNt')) == 1 and [c_.title for c_ in h.chooses] == ['NetLab', 'Which network?', 'NetLab', 'Which network?', 'NetLab', 'NetLab', 'A row of Table 13.8']
      and run(lambda h: h.tap(*K6).choose(1, 2))[0].globals_[key(h, 'nwNt')] == 2, [c_.title for c_ in h.chooses])
# the tables and their forms
h, res, err = run(lambda h: (h.tap(*K3), h.tap(100, 32).answer({'fmA': 0.5}), h.press('Esc'), h.tap(*tap_state(1, 3, 2))))
pt = [p for p in h.pages if p.func == 'nwPgEnd']
pg = last(h, 'nwDraw')
check('B12 Tables, soft key 3, shows every box\'s table (the Handbook\'s Tables 8.5, 8.6, 8.2 and 8.4), one line for each state of the box above; a '
      'tap on the fleet\'s table opens its form, and with WHITE at 0.5 each color has a chance of 0.5 and the witness\'s blue gives 77.8%, the '
      'Handbook\'s 0.78 (p. 171)',
      'Fleet:  WHITE 0.8,  BLUE 0.2' in alltext(pt[0]) and 'Cab color, given Fleet:' in alltext(pt[0]) and 'if WHITE:  white 0.7,  blue 0.3' in alltext(pt[0])
      and 'if blue:  white 0.1,  blue 0.9' in alltext(pt[0]) and 'Fleet:  WHITE 0.5,  BLUE 0.5' in alltext(pt[1])
      and h.inputs[0].title == 'The table of Fleet' and one(pg, 173, 106) == '77.8%', (alltext(pt[0])[:6], one(pg, 173, 106)))
# every refusal of the form, and Cancel
forms = []
for ans, why in (({'fmA': 1.5}, 'above 1'), ({'fmA': -0.1}, 'below 0'), ({'fmZ': 2}, 'above 1'), ({'fmA': 1e-50}, 'below 1E-40'), (CANCEL, 'cancel')):
    hf, _, _ = run(lambda h, ans=ans: (h.tap(*K3), h.tap(100, 60).answer(ans)))
    forms.append((why, boxes(hf), L(hf, 'nwTa'), L(hf, 'nwTb')))
hf, _, _ = run(lambda h: (h.tap(*K6).choose(2, 2), h.tap(*tap_state(2, 2, 2)), h.tap(*K3), h.tap(100, 100).answer({'fmZ': 0})))
hf2, _, _ = run(lambda h: (h.tap(*K6).choose(2, 2), h.tap(*K3), h.tap(100, 60).answer({'fmZ': 0.000001})))
ok_f = (forms[0][1] == forms[1][1] == forms[2][1] == ['A chance must be from 0 to 1, so nothing was changed.']
        and forms[3][1][0].startswith('A chance above 0 must be at least 1E' + MINUS + '40, because') and forms[4][1] == []
        and all(f[2] == [0.8, 0.7, 0.8, 0.9] and f[3] == [0, 0.3, 0.3, 0.1] for f in forms)
        and boxes(hf) == ['With these numbers, what is known now could not happen, because its chance would be 0, so nothing was changed.']
        and L(hf, 'nwTb')[2] == 0.0001 and L(hf2, 'nwTb')[1] == 0.000001 and int(G(hf2, 'nwRow')) == 0)
check('B13 the form refuses a chance above 1 or below 0 in either field, and one above 0 but below 1E-40, with a sentence, and nothing changes; Cancel '
      'changes nothing; a number with which what is known could not happen is refused (the DNA network with a match reported and profiles that differ, '
      'and an FPP of 0); a number that is kept makes the DNA network\'s numbers "your own" (no row of Table 13.8)', ok_f, forms)
hd, _, _ = run(lambda h: (h.tap(*K6).choose(2, 2), h.tap(*K3), h.tap(100, 60).answer({'fmZ': 0.000001})))
pd = last(hd, 'nwDraw')
check('B14 after a change of the DNA network\'s tables the page says "Your own numbers", and the RMP and the FPP lines give the new numbers as 1 in N',
      one(pd, 6, 34) == 'Your own numbers: Tables shows them and changes them.' and one(pd, 6, 134) == 'Random match probability (RMP): 1 in 1,000,000'
      and one(pd, 6, 146) == 'False positive probability (FPP): 1 in 10,000', alltext(pd))
# every number
h, res, err = run(lambda h: (h.tap(*tap_state(1, 3, 2)), h.tap(*tap_state(1, 4, 2)), h.tap(*K4), h.press('Enter', 'Enter')))
pe_ = [p for p in h.pages if p.func == 'nwPgEnd']
rows_in = [[t.text for t in p_.texts if t.x == 262 and t.y >= 73] for p_ in pe_[:2]]
check('B15 Every, soft key 4: the 16 rows of the cab on two pages, each row\'s chance (row 1: 0.8 x 0.7 x 0.8 x 0.9 = 0.4032) and whether it agrees with '
      'what is known; four rows are in; the third page adds them up: 0.2518, the cab blue 0.2394 / 0.2518 gives 95.1%, and the LR (0.2394 / 0.38) / '
      '(0.0124 / 0.62) = 31.5',
      len(pe_) == 3 and one(pe_[0], 12, 43) == 'row 1: 0.8 ' + TIMES + ' 0.7 ' + TIMES + ' 0.8 ' + TIMES + ' 0.9 = 0.4032'
      and sum(r_.count('in') for r_ in rows_in) == 4 and 'The 4 rows marked in add up to 0.2518, the chance' in alltext(pe_[2])
      and '    blue 0.2394 / 0.2518 gives 95.1%' in alltext(pe_[2]) and 'LR = (0.2394 / 0.38) / (0.0124 / 0.62)' in alltext(pe_[2])
      and '    = 31.5.  Odds now = 0.2394 / 0.0124' in alltext(pe_[2]), [alltext(p_)[:4] for p_ in pe_])
h, res, err = run(lambda h: (h.tap(*K4), h.press('Esc')))
check('B16 Esc on the first page of Every goes back to the network', len([p for p in h.pages if p.func == 'nwPgEnd']) == 1 and len(pages(h, 'nwDraw')) == 2)
h, res, err = run(lambda h: (h.tap(*K5), h.press(*(['Enter'] * 9))))
hp_ = [p for p in h.pages if p.func == 'nwPgEnd']
h2, res2, err2 = run(lambda h: (h.tap(*K5), h.press('Enter', 'Enter', 'Esc')))
check('B17 Help shows ten pages, 1/10 to 10/10, and Esc on any of them goes back to the network (on page 3 here)',
      len(hp_) == 10 and all(one(p, 12, 8).startswith('NetLab help %d/10: ' % k) for k, p in enumerate(hp_, 1))
      and len([p for p in h2.pages if p.func == 'nwPgEnd']) == 3, [one(p, 12, 8) for p in hp_])
ms = [run(lambda h, i=i: h.tap(*K6).choose(i)) for i in range(0, 9)]
check('B18 the Menu: Another network and A row of Table 13.8 open their menus; Step by step, The tables of chances, Every number and Help open their '
      'pages; Forget what is known forgets; Quit ends the program; Esc at the menu changes nothing; Enter opens the menu too',
      ms[1][0].chooses[1].title == 'Which network?' and ms[2][0].chooses[1].title == 'A row of Table 13.8'
      and 'Step by step' in [one(p, 12, 8) for p in ms[3][0].pages if p.func == 'nwPgEnd'] and 'The tables of chances' in [one(p, 12, 8) for p in ms[4][0].pages if p.func == 'nwPgEnd']
      and 'Every number 1/3: the rows' in [one(p, 12, 8) for p in ms[5][0].pages if p.func == 'nwPgEnd']
      and 'NetLab help 1/10: Boxes and arrows' in [one(p, 12, 8) for p in ms[7][0].pages if p.func == 'nwPgEnd']
      and len(pages(ms[8][0], 'nwDraw')) == 1 and ms[8][1] == ms[0][1] and len(pages(ms[0][0], 'nwDraw')) == 2
      and run(lambda h: h.press('Enter').choose(8))[1] == ms[0][1], [len(pages(x[0], 'nwDraw')) for x in ms])
h, res, err = run(lambda h: (h.tap(*tap_state(1, 3, 2)), h.tap(*tap_state(1, 4, 2))))
vals = [float(v) for v in G(h, 'NW_VALS')]
E = M12.exact_all(cab, [0, 0, 2, 2])
want_v = [1, E['b2'][1], E['c2'][1], E['lr'], E['odds'], E['pe']] + [E['c1'][b] for b in range(4)]
check('B19 NW_VALS stays in Home: {the network, the question\'s chance before and now, the LR, the odds, the chance of what is known, each box\'s chance '
      'of its first state}; for the witness and the flake: %s' % ['%.6g' % float(v) for v in want_v],
      len(vals) == 10 and all(rel(a, b) < 1e-12 for a, b in zip(vals, want_v)), (vals, want_v))
rets = [run(lambda h: h.tap(*tap_state(1, 2, 1)))[1], run(lambda h: (h.tap(*K6).choose(1, 2), h.tap(*tap_state(2, 2, 2))))[1]]
check('B20 what NetLab returns for the other endings: the question\'s own box known ("%s"), and a state that makes the question impossible ("%s")' % tuple(rets),
      rets == ['NetLab: Cab color is known, white; see NW_VALS',
               'NetLab: suspect 0% now, 66.7% before; see NW_VALS'], rets)
# screens for part D: both networks, all pages, the widest numbers that a student can type
for net in (1, 2):
    run(lambda h, net=net: (h.tap(*K6).choose(1, net), h.tap(*K2), h.press('Enter'), h.tap(*K3), h.press('Enter'), h.tap(*K4), h.press('Enter', 'Enter', 'Enter'),
                            h.tap(*tap_state(net, 2, 1)), h.tap(*K2), h.press('Enter'), h.tap(*K4), h.press('Enter', 'Enter', 'Enter')))
WIDE = lambda h: (h.tap(*K6).choose(1, 2), h.tap(*K3), h.tap(100, 32).answer({'fmA': 0.999999999999}), h.tap(100, 60).answer({'fmA': 0.1234567891, 'fmZ': 1e-40}),
                  h.tap(100, 103).answer({'fmA': 0.9876543211, 'fmZ': 1e-40}), h.press('Esc'), h.tap(*tap_state(2, 3, 1)), h.tap(*K2), h.press('Enter'),
                  h.tap(*K4), h.press('Enter', 'Enter', 'Enter'), h.tap(*K3), h.press('Esc'))
hw, resw, errw = run(WIDE)
WIDE2 = lambda h: (h.tap(*K3), h.tap(100, 32).answer({'fmA': 1e-40}), h.tap(100, 60).answer({'fmA': 0.1234567891, 'fmZ': 0.9876543211}),
                   h.tap(100, 103).answer({'fmA': 0.1111111111, 'fmZ': 0.2222222222}), h.tap(100, 145).answer({'fmA': 0.3333333333, 'fmZ': 1e-30}),
                   h.press('Esc'), h.tap(*tap_state(1, 3, 2)), h.tap(*tap_state(1, 4, 1)), h.tap(*K4), h.press('Enter', 'Enter', 'Enter'), h.tap(*K2), h.press('Enter'))
hw2, resw2, errw2 = run(WIDE2)
check('B21 the widest numbers a student can type run with no error and give texts that fit (part D measures them): chances of 1E-40 and of ten '
      'significant digits in every table of both networks; the program returns "%s"' % resw, errw is None and errw2 is None, (errw, errw2))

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t_) for t_ in titles_)), not _cut and len(titles_) == 3 and max(len(t_) for t_ in titles_) <= 31, (_cut[:4], titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the screen, '
      'at the glyph widths measured on the Virtual Calculator; every glyph used was measured there; every width argument is a whole number of 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 400, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
nitems = max(len(c_.items) for c_ in ALLC)
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d) and no menu has more than eight items (the most, %d); '
      'no form label is longer than 14 characters (%d labels) and no help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 '
      '(%d different titles)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), nitems, len(labs), len(helps), max(len(x) for x in helps), len(ititles)),
      not longi and nitems <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t_) for t_ in ititles) <= 31 and len(ititles) == 7,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
srcboxes = []
for mm in msgs:
    txt = mm.replace('" + nwMn + "', MINUS).replace('"', '')
    srcboxes.append((len(mb_lines(txt)), txt))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source (the most '
      'lines any of them takes: %d), and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) == 4 and not any('+' in t_ or 'nw' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5 or '+' in t_], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
longest = max(RETS, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
# the widest returned lines the program can build, from its own routines: each network's question in each state, its
# chance now and before at each form nwPctW writes (0, under 0.1%, one decimal, over 99.9%, 100%), and the LR at the
# widest texts nwSix writes (digits are the widest glyphs: 9,999,900,000 just below 1E10, and the forms with a power of
# ten above and below)
hm = Harness(PROG, idle_key=4, home_minus=True, seed=1); hm.execute('nwInit()')
pct_t = [hm.execute('nwPctW(%r)' % v) for v in (0, 0.00001, 0.555, 0.99991, 1)]
lr_t = [hm.execute('nwSix(%r, 5)' % v) for v in (9999900000, 9.9999e38, 9.9999e-38, 0.00099999, 99999)]
sweep = ['NetLab: %s %s now, %s before, LR %s; see NW_VALS' % (q_, a_, b_, l_) for q_ in ('white', 'blue', 'suspect', 'other')
         for a_ in pct_t for b_ in pct_t for l_ in lr_t]
sweep += ['NetLab: nothing is known, %s %s; see NW_VALS' % (q_, a_) for q_ in ('white', 'blue', 'suspect', 'other') for a_ in pct_t]
sweep += ["NetLab: Cab color is known, white; see NW_VALS", "NetLab: Stain's source is known, suspect; see NW_VALS"]
bad_sweep = [r_ for r_ in sweep if len(returned_lines(NAME, r_)) > 5 or any(l_[-1:] in '<>' for l_ in returned_lines(NAME, r_))]
bad_rets = [r_ for r_ in RETS if len(returned_lines(NAME, r_)) > 5 or any(l_[-1:] in '<>' for l_ in returned_lines(NAME, r_))]
first = 'NetLab (A reported DNA match): suspect > 99.9% now, 66.7% before, LR 1,000,000,000; see NW_VALS'
check('D8 what NetLab returns fits the Program Catalog\'s box, as tools/msgbox_fit_v1.py\'s returned_lines() sets it (the name %s, a space and '
      'the text in quotation marks, wrapped at 179 pixels, the widest line that twelve returned boxes of the tours showed whole): five lines or '
      'fewer, and no line that ends in a sign without its number, for the %d returns of the runs above (the most lines: %r, %d) and for %d '
      'returns built from the program\'s own routines at their widest; and the first file\'s return, which the Virtual Calculator set in six '
      'lines and showed in five, losing "NW_VALS" (verify/round38/vc_first_file/vc/quit_returned.png), takes six lines in the model too'
      % (NAME, len(RETS), longest, len(returned_lines(NAME, longest)), len(sweep)),
      not bad_rets and not bad_sweep and len(returned_lines(NAME, first)) == 6 and pct_t[1] == 'under 0.1%' and pct_t[3] == 'over 99.9%'
      and lr_t[0] == '9,999,900,000', (bad_rets[:3], bad_sweep[:3], pct_t, lr_t, returned_lines(NAME, first)))
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: no label is wider than "Chance" at the menu\'s glyph widths (font 3: %s; "Chances", 52, was cut on '
      'the Virtual Calculator, Lessons Learned v7zzl)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), [(l_, px(l_, 3)) for l_ in labels_ if px(l_, 3) > px('Chance', 3)])
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st.stdout.strip().split('\n')[-1][:120], st.returncode == 0, st.stdout[-400:])
if not NOZIP:
    zp = os.path.join('candidates', 'NetLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('NetLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/NetLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
