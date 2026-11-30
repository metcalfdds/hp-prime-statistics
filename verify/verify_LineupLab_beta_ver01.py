#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_LineupLab_beta_ver01.py -- checks LineupLab beta ver01 (30 Nov 2026), the fifth program for the second
volume of Statisticles (forensic statistics): is a sure witness a right one?  ROC curves for police lineups, and how
often a witness who chose the suspect was right at each level of confidence, for two published lineup studies and
for the student's own counts.

Roger, 30 Nov 2026, 11:45: "go ahead with any program you want to work on, don't wait for me!"  LineupLab is the next
program of the plan for the second volume.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no tail as
     "1 - CDF", the names (case_scan_v3 --strict and fleet_names_v2), every MSGBOX that refuses says that nothing was
     changed, the helpers that are GlassLab's word for word, the counts of the two studies against their sources
     (verify/round37/read_sources.py, run again here), and every number that the help pages and the comments claim.
  A  arithmetic: the rates at every level of both studies, the ratios, the areas under the curves and where they end,
     the chart's steps and tops, the curve's height at every column of pixels of the shading, the share right in
     every group at the study's own share of guilty suspects and at every share that Up, Down and the form can set,
     all against exact fractions (verify/round37/lineup_ref.py); 300 random sets of the student's own counts through
     the program's own forms; and A9, a model of the calculator's 12 digits (verify/round37/lineup12_model.py), in
     which every text that LineupLab writes of these numbers is the exact number's text.
  B  behaviour: every soft key, tap and key on the two pages, every form with its Cancel and each of its refusals
     (nothing changes), every menu with its Esc, the two studies, the student's own counts with one kind of lineup and
     two, the eight help pages, the pages of every number, LU_VALS and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels, help lines and titles; every message box in five lines (tools/msgbox_fit_v1.py), with its numbers at their
     widest; what the program returns inside the Program Catalog's box; the soft keys' labels within their slots.

    python3 verify/verify_LineupLab_beta_ver01.py            (about five minutes)
    python3 verify/verify_LineupLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, zipfile, subprocess, glob, hashlib
from decimal import Decimal
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round37'))
sys.setrecursionlimit(20000)
import ppl_run_v3e as R  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines  # noqa: E402
import lineup_ref as REF  # noqa: E402
import lineup12_model as M12  # noqa: E402
import read_sources as RS  # noqa: E402
G12 = M12.G12

PROG = os.path.join('candidates', 'LineupLab_beta_ver01.txt')
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
ST = REF.studies()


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


def fresh(lists=None):
    """the program loaded and started (luInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=lists)
    h.max_screens = 6000
    h.execute('luInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0, lists=None):
    """a whole run of LineupLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=lists)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('LineupLab()'); err = None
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
def menu_of(h, func):
    """the soft keys of the last page that func drew: DRAWMENU comes after the blit, so they are on the next wait"""
    idx = [i for i, s_ in enumerate(h.screens) if s_.reason == 'blit' and s_.func == func]
    if not idx: return None
    for s_ in h.screens[idx[-1] + 1:]:
        if s_.menu: return s_.menu
    return None
def panel1(pg): return [one(pg, 206, y) for y in (28, 40, 56, 68, 80, 92, 104, 120, 132, 144, 156, 168)]
def panel2(pg): return [one(pg, 206, y) for y in (28, 40, 56, 68, 84, 96, 108, 120, 136, 148, 160, 172)]


def box_lines(name, res, width=26):
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


# ---- the texts that the panels should show, from the exact numbers ----
def pctx(fr): return M12.pct_exact(M12.exact(Fr(fr)))
def sigx(fr): return M12.sig3(M12.exact(Fr(fr)))
def lvt(v): return G12.commas(str(int(v))) if float(v) == int(v) else str(v)
def inn(f, m): return G12.fixed(M12.exact(Fr(f, m)), 1) if m > 1 else G12.commas(str(f))


def want1(S, j0):
    """page 1's panel for a study at level index j0 (0 = the lowest level)"""
    out = ['Confidence of', lvt(S['levels'][j0]) + ' or more:']
    q = REF.q_of(S['procs'])
    for p in S['procs']:
        hr, far, dr = REF.rates(p, j0)
        out += [p['name'], 'culprit ' + pctx(hr), 'innocent ' + pctx(far), ('ratio ' + sigx(dr)) if far > 0 else 'none: no false IDs',
                'area ' + sigx(REF.area(REF.roc(p), q))]
    return out + [[]] * (12 - len(out))


def want2(S, g, each=False, br=None):
    """page 2's panel for group index g (0-based) of a study; br is None for the study's own share"""
    gs = REF.groups(S['levels'], each)[g]
    lo, hi = S['levels'][gs[0]], S['levels'][gs[-1]]
    out = ['Guilty suspects:', 'as in the study' if br is None else '%s%% of them' % lvt(br * 100) if float(br * 100) == int(br * 100) else None,
           'Confidence', (lvt(lo) if lo == hi else lvt(lo) + ' to ' + lvt(hi)) + ':']
    for p in S['procs']:
        v = REF.share_right(p, gs, None if br is None else Fr(br).limit_denominator(1000))
        c, i = REF.group_counts(p, gs)
        out += [p['name'], 'no suspect chosen' if v is None else pctx(v) + ' right', G12.commas(str(c)) + ' culprit',
                inn(sum(p['f'][j] for j in gs), p['m']) + ' innocent']
    return out + [[]] * (12 - len(out))


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries; the header names LineupLab beta ver01, its date, Roger\'s words and its '
      'verify script; the welcome page says "beta ver01"; and no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// LINEUPLAB - beta ver01' in SRC
      and '// beta ver01 (30 Nov 2026): first version.' in SRC and '"go ahead with any program you want to work on, don\'t wait for' in SRC
      and 'verify_LineupLab_beta_ver01.py checks every number' in SRC
      and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, luGRAY, 64);' in SRC and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT LineupLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of LineupLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields), and no form writes into a routine\'s own parameters' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 3 and sum(f.count('[0]') for f in fields) == 7 and all(re.fullmatch(r'(\{[A-Za-z0-9]+,\[0\]\},?)+', f) for f in fields)
      and 'luFormK(fkT, fkV)' in SRC, fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - [A-Za-z0-9.]+', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>"); the only "1 - x" in the code are the share of innocent suspects (1 - luBr), the '
      'switches of the shading and of the levels (1 - luAr, 1 - luEach) and the steps of a count of decimals (%s)' % ones,
      not bad and set(ones) <= {'1 - luBr', '1 - luAr', '1 - luEach', '1 - luK'}, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'LineupLab' not in p_ and 'README' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S7 only LineupLab() and the list LU_VALS are EXPORTed; the other %d routines all begin with lu, and none is spelled like the program\'s own '
      'name or like a built-in when case is ignored; tools/case_scan_v3.py --strict finds no two names of the program that differ only in case '
      'and no routine and variable of one spelling (rule 67: it found luK and luOf in the first build, before any calculator saw it); '
      'fleet_names_v2.py over programs/, candidates/ and LineupLab finds no clash (%s)' % (len(heads), fn2.stdout.strip()[-90:]),
      exports == ['LU_VALS', 'LineupLab'] and all(n.startswith('lu') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'lineuplab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b]
      and cs3.returncode == 0 and 'SAME-NAME' not in cs3.stdout and 'CASE' not in cs3.stdout and fn2_ok,
      (exports, [n for n in heads if n.lower() in names_b], cs3.stdout[-300:], fn2.stdout[-300:]))
msgs = re.findall(r'luMsg\((.*)\);', SRC)
refusals = [mm for mm in msgs if 'nothing was changed' in mm.lower()]
check('S8 every luMsg says that nothing was changed (%d of %d), because each one is a refusal' % (len(refusals), len(msgs)),
      len(refusals) == len(msgs) and len(msgs) >= 13, [mm for mm in msgs if mm not in refusals])
import make_lineuplab_ver01 as MK  # noqa: E402
hp = MK.helpers()
BUILT = io.open(os.path.join(HERE, 'round37', 'LineupLab_template.txt'), encoding='utf-8').read().replace(
    '// ------------------------------------------------------------\n@@HELPERS@@', hp).replace('@@STUDIES@@', MK.studies())
glass = io.open(MK.GLASS, encoding='utf-8').read()
same_ = []
for nm in MK.KEEP:
    lu_ = 'lu' + nm[2:]
    mg = re.search(r'^' + nm + r'\(.*?^END;', glass, re.M | re.S); mt = re.search(r'^' + lu_ + r'\(.*?^END;', SRC, re.M | re.S)
    same_.append(bool(mg and mt and re.sub(r'\bgl([A-Z])', r'lu\1', mg.group(0)) == mt.group(0)))
used = [n for n in heads if n not in ('LineupLab',) and len(re.findall(r'\b' + n + r'\(', SRC)) < 2]
check('S9 the %d helpers that write numbers as text and wait for a key are GlassLab beta ver01\'s, routine for routine, with the prefix gl changed '
      'to lu (make_lineuplab_ver01.py builds them and the two studies\' counts; the program holds exactly what it builds); and every routine is '
      'called somewhere' % len(MK.KEEP),
      all(same_) and hp in SRC and SRC == BUILT and not used, ([MK.KEEP[i] for i, s_ in enumerate(same_) if not s_], used))
# the sources, read again
RS.FAILS.clear()
_o = sys.stdout; sys.stdout = io.StringIO()
try:
    a_ = RS.scm2016(); b_ = RS.mfw2012()
finally:
    sys.stdout = _o
xml_sha = hashlib.sha256(open(RS.XML, 'rb').read()).hexdigest()
rec_a = json.load(open(os.path.join(HERE, 'round37', 'scm2016_table1.json'))); rec_b = json.load(open(os.path.join(HERE, 'round37', 'mfw2012_exp2.json')))
check('S10 the counts of the two studies come from their sources: read_sources.py, run again here, finds every check of its own passing (%d failed): '
      'Table 1 of Seale-Carlisle and Mickes (2016), read cell by cell from the article\'s XML (sha256 %s...), adds up to the 571, 554, 577 and 503 '
      'lineups of its text and gives back all 92 rates of its Table 2; and the counts of Mickes, Flowe and Wixted (2012), Experiment 2, are the only '
      'whole numbers, with 135, 141, 132 and 148 lineups, that give back the 40 rates and 20 ratios of its Table 3 and add up to 556; the records '
      'that the build reads are those that the script writes' % (len(RS.FAILS), xml_sha[:12]),
      not RS.FAILS and a_ == rec_a and b_ == rec_b and xml_sha == '7690dfc53d95148800bc660615f960a8141fbb5b1aefe76f148c21de595284ba', RS.FAILS)
# the claims of the help pages and the comments
HQ = json.load(open(os.path.join(HERE, 'round37', 'handbook_quotes.json'), encoding='utf-8'))
s1, s2 = ST[1], ST[2]
us, uk = s1['procs']; si, se = s2['procs']
hi1 = REF.groups(s1['levels'], False)[-1]; hi2 = REF.groups(s2['levels'], False)[-1]
claims = []
claims.append(('help 3: "25 choices with confidence of 90 or more in US lineups count as 25 / 6 = 4.2"',
               sum(us['f'][j] for j in hi1) == 25 and inn(25, 6) == '4.2' and 'count as 25 / 6 = 4.2 choices of an innocent suspect.' in SRC))
claims.append(('help 3 and a comment: "all 40 of its rates", "its 556 witnesses", "(135 + 141 + 132 + 148)"',
               135 + 141 + 132 + 148 == 556 and 2 * 2 * 10 == 40 and '(135 + 141 + 132 + 148)' in SRC and 'all 40 of its rates' in SRC))
dr_max2 = max(REF.rates(p, j)[2] for p in s2['procs'] for j in range(10))
claims.append(('help 5: with the look-alike "every ratio is below 3" (the largest is %.3f)' % dr_max2, dr_max2 < 3 and 'every ratio is' in SRC))
sh2 = [REF.share_right(p, hi2) for p in s2['procs']]
claims.append(('help 6: with the look-alike "even the surest witnesses were right only about three times in four" (%.1f%% and %.1f%%)' % tuple(100 * v for v in sh2),
               all(0.70 <= v <= 0.78 for v in sh2) and 'only about three times in four.' in SRC))
claims.append(('help 6: "In both studies the surer witnesses were right more often" (the shares rise from group to group in all four kinds)',
               all(REF.share_right(p, g1) < REF.share_right(p, g2) for S in (s1, s2) for p in S['procs']
                   for g1, g2 in zip(REF.groups(S['levels'], False), REF.groups(S['levels'], False)[1:]))))
v12, v14 = REF.share_right(us, hi1, Fr(1, 2)), REF.share_right(us, hi1, Fr(1, 4))
claims.append(('help 7: "right 90.4%% of the time when half of the suspects were guilty, and 75.9%% ... when a quarter" (%s and %s)' % (pctx(v12), pctx(v14)),
               pctx(v12) == '90.4%' and pctx(v14) == '75.9%' and 'who chose the suspect was right 90.4% of the time when half' in SRC and 'and 75.9% of the time when a' in SRC))
xs_ = [Fr(i, 1000) * REF.q_of(s1['procs']) for i in range(1, 1001)]
claims.append(('help 5: "The US curve is higher" (above the UK curve at 1,000 false ID rates up to where both end, and a larger area)',
               all(REF.y_at(REF.roc(us), x) > REF.y_at(REF.roc(uk), x) for x in xs_) and REF.area(REF.roc(us), REF.q_of(s1['procs'])) > REF.area(REF.roc(uk), REF.q_of(s1['procs']))))
claims.append(('help 2: "In about half of the lineups the suspect is the culprit" (the shares with the culprit, %s)'
               % ['%.3f' % (p['ntp'] / (p['ntp'] + p['nta'])) for S in (s1, s2) for p in S['procs']],
               all(0.45 <= p['ntp'] / (p['ntp'] + p['nta']) <= 0.55 for S in (s1, s2) for p in S['procs'])))
body = ' '.join(''.join(__import__('xml.etree.ElementTree', fromlist=['x']).parse(RS.XML).getroot().find('.//body').itertext()).split())
claims.append(('help 5: "US lineups showed six photographs at once, and UK lineups showed nine short videos one after another, twice" (the article\'s method)',
               'photographs of the front view of six line-up members' in body and 'videos of nine line-up members were presented in sequential order that lapped through twice' in body
               and 'showed nine short videos one after another, twice.' in SRC))
claims.append(('help 3: "6 in a US lineup and 9 in a UK one" and the article\'s "now standard" estimate (filler IDs divided by the number of line-up members)',
               'six for the US line-up and nine for the UK line-up' in body and 'now standard' in body and 'in a US lineup and 9 in a UK one' in SRC))
claims.append(('help 7 and the article: "In the real world, the base rate of target-present line-ups is unknown"',
               'the base rate of target-present line-ups is unknown' in body and 'real cases no one knows how often the police\'s suspect is' in SRC))
claims.append(('the 2012 article calls its Experiment 2 lineup "an unfair lineup" (the header quotes it)', '"an\n//      unfair lineup"' in SRC))
hb = [('pp. 499 and 500: attacked in 1984; "I think this is the guy."; Cotton the only person in both lineups; "absolutely sure"; cleared by DNA in 1995 after 10 years',
       '1984' in HQ['p499_attack'] and HQ['p500_first'] == 'I think this is the guy' and 'only repeated person' in HQ['p500_second'] and HQ['p500_sure'] == 'absolutely sure'
       and 'In 1995, after 10 years in prison' in HQ['p500_cleared'] and 'DNA' in HQ['p500_cleared'] and '2020, Chapter 21, pp. 499 and 500).' in SRC),
      ('p. 507: the ratio, equation 21.1, and Bayes\' theorem', '(21.1)' in HQ['p507_dr'] and 'Bayes' in HQ['p507_bayes'] and '(Handbook, equation 21.1, p. 507)' in SRC and 'theorem (Handbook, p. 507).' in SRC),
      ('p. 508: the ratio grows even when discriminability is constant', 'increase even if discriminability is constant' in HQ['p508_dr_grows'] and '(Handbook, p. 508)' in SRC),
      ('p. 509: the diagonal on which accuracy equals confidence; the ROC curve from the 1950s and radar',
       'accuracy is equal to confidence' in HQ['p509_calibration'] and '1950s' in HQ['p509_roc'] and 'radar' in HQ['p509_radar'] and 'radar in the 1950s (Handbook, p. 509)' in SRC),
      ('p. 510: only confidence recorded right after the identification', 'immediately after the identification' in HQ['p510_footnote'] and 'should be used (p. 510).' in SRC),
      ('p. 511: the partial area, pAUC', 'pAUC' in HQ['p511_pauc'] and 'curve (pAUC,", 74' in SRC and '"Handbook, p. 511), shaded up to' in SRC)]
claims += hb
check('S11 every number and fact that the help pages and the comments claim is counted or found here (the Handbook\'s against handbook_quotes.json, '
      'typed from its pp. 499 to 511; the articles\' against their records): %d claims' % len(claims), all(c[1] for c in claims), [c[0] for c in claims if not c[1]])
clash = SRC.replace('LOCAL luLv, luNL, luNP, luSrc, luJ, luGi;', 'LOCAL luLv, luK, luNP, luSrc, luJ, luGi;')
try:
    Harness(None, idle_key=4).load_text(clash); clash_ok = False; clash_msg = 'loaded'
except R.PPLError as e_:
    clash_ok = 'luK is both a variable of the file and a routine' in str(e_); clash_msg = str(e_)[:120]
check('S12 the first build\'s fault, which tools/case_scan_v3.py --strict found before any calculator saw it, is one that the harness refuses too (fact '
      '13): with LOCAL luK, its first name for the number of levels, beside the routine luK, the harness will not load the file', clash_ok and 'luNL' in SRC, clash_msg)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
rel = lambda a, b: abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)
h0 = fresh()
ok_l, ok_r, ok_a, ok_c, rows = [], [], [], [], []
for n, S in ST.items():
    h0.execute('luStudy(%d)' % n)
    A, B = S['procs']
    ok_l.append(L(h0, 'luLv') == S['levels'] and L(h0, 'luCa') == A['c'] and L(h0, 'luFa') == A['f'] and L(h0, 'luCb') == B['c'] and L(h0, 'luFb') == B['f']
                and [G(h0, k_) for k_ in ('luPa', 'luAa', 'luMa', 'luPb', 'luAb', 'luMb')] == [A['ntp'], A['nta'], A['m'], B['ntp'], B['nta'], B['m']])
    K = len(S['levels'])
    err_r = max(max(rel(L(h0, hk)[j], REF.rates(P, j)[0]), rel(L(h0, rk)[j], REF.rates(P, j)[1]) if REF.rates(P, j)[1] > 0 else abs(L(h0, rk)[j]))
                for j in range(K) for P, hk, rk in ((A, 'luHa', 'luRa'), (B, 'luHb', 'luRb')))
    ok_r.append(err_r < 1e-12)
    q = REF.q_of(S['procs'])
    ea, eb = REF.area(REF.roc(A), q), REF.area(REF.roc(B), q)
    ok_a.append(rel(G(h0, 'luQ'), q) < 1e-12 and rel(G(h0, 'luUa'), ea) < 1e-12 and rel(G(h0, 'luUb'), eb) < 1e-12)
    xs_, xt_ = REF.chart_top(max(REF.roc(p)[-1][0] for p in S['procs'])); ys_, yt_ = REF.chart_top(max(REF.roc(p)[-1][1] for p in S['procs']))
    ok_c.append(rel(G(h0, 'luXs'), xs_) < 1e-12 and rel(G(h0, 'luXm'), xt_) < 1e-12 and rel(G(h0, 'luYs'), ys_) < 1e-12 and rel(G(h0, 'luYm'), yt_) < 1e-12)
    rows.append((n, float(q), float(ea), float(eb), float(xt_), float(yt_)))
check('A1 luStudy holds the counts of the records for both studies: the levels, the culprit choices, the other choices, the numbers of lineups and the '
      'lineup sizes (US 6, UK 9, a named innocent suspect 1)', all(ok_l), ok_l)
check('A2 the correct ID rate and the false ID rate at every level and above, for the four kinds of lineup, against exact fractions (relative difference '
      'below 1E-12)', all(ok_r), ok_r)
check('A3 where the areas end (the smaller of the two last false ID rates) and the areas under the curves, by trapezoids, against exact fractions: %s'
      % ['study %d: to %.5f, %.6f and %.6f' % r[:4] for r in rows], all(ok_a), (rows, ok_a))
check('A4 the ROC chart\'s steps and tops: across, a step of %s and a top of %s for study 1 and a top of %s for study 2; up, tops of %s and %s'
      % (REF.chart_top(REF.q_of(s1['procs']) * 0 + max(REF.roc(p)[-1][0] for p in s1['procs']))[0], rows[0][4], rows[1][4], rows[0][5], rows[1][5]),
      all(ok_c), ok_c)
# the curve's height at every column of the shading
yat_bad = []
for n, S in ST.items():
    h0.execute('luStudy(%d)' % n)
    xm = Fr(G(h0, 'luXm')).limit_denominator(10 ** 6)
    for hk, rk, P in (('luHa', 'luRa', S['procs'][0]), ('luHb', 'luRb', S['procs'][1])):
        for col in range(35, int(34 + float(REF.q_of(S['procs']) / xm) * 164 + 0.5) + 1):
            x = Fr(col - 34, 164) * xm
            got = h0.execute('luYat(%s, %s, %r)' % (hk, rk, float(x)))
            want = REF.y_at(REF.roc(P), x)
            if abs(float(got) - float(want)) > 1e-12: yat_bad.append((n, hk, col, float(got), float(want)))
check('A5 the height of each curve at every column of pixels of the shading (luYat), against the straight lines between the exact points, for the four '
      'kinds of lineup, where the second study has points with the same false ID rate (a part that goes straight up)', not yat_bad, yat_bad[:4])
# the shares right
sh_bad, n_sh = [], 0
for n, S in ST.items():
    h0.execute('luStudy(%d)' % n)
    for each in (0, 1):
        h0.globals_[key(h0, 'luEach')] = each; h0.execute('luGroups()')
        gs = REF.groups(S['levels'], each == 1)
        ga, gb = L(h0, 'luGa'), L(h0, 'luGb')
        if [(int(a) - 1, int(b) - 1) for a, b in zip(ga, gb)] != [(g[0], g[-1]) for g in gs]: sh_bad.append(('groups', n, each, ga, gb))
        for br in [None] + [Fr(k, 100) for k in range(5, 100, 5)] + [Fr(1, 100), Fr(37, 100), Fr(99, 100)]:
            h0.globals_[key(h0, 'luBr')] = -1 if br is None else float(br)
            for gi, g in enumerate(gs):
                for w, P in ((1, S['procs'][0]), (2, S['procs'][1])):
                    got = h0.execute('luSh(%d, %d)' % (w, gi + 1)); want = REF.share_right(P, g, br); n_sh += 1
                    if (want is None and got != -1) or (want is not None and rel(got, want) > 1e-12): sh_bad.append((n, each, br, gi, w, got, want))
    h0.globals_[key(h0, 'luBr')] = -1; h0.globals_[key(h0, 'luEach')] = 0
check('A6 the groups (the 2016 article\'s three, 0 to 60, 70 to 80 and 90 to 100, and each level alone) and the share right in every group of both '
      'studies, at the study\'s own share of guilty suspects and at 22 shares from 1%% to 99%% (Bayes\' theorem), against exact fractions: %d shares' % n_sh,
      not sh_bad, sh_bad[:4])
# Up and Down, and the typed share
h0.execute('luStudy(1)')
steps = []
h0.globals_[key(h0, 'luBr')] = -1
for d in [1] * 12:
    h0.execute('luStepB(%d)' % d); steps.append(round(G(h0, 'luBr'), 9))
h0.globals_[key(h0, 'luBr')] = -1
for d in [-1] * 12:
    h0.execute('luStepB(%d)' % d); steps.append(round(G(h0, 'luBr'), 9))
check('A7 Up and Down: from the study\'s own share the first step goes to 55%% or 45%%, then 5%% at a time, and stop at 95%% and 5%% (%s ... %s)'
      % (steps[:3], steps[12:15]), steps[:10] == [0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.95] and steps[12:22] == [0.45, 0.4, 0.35, 0.3, 0.25, 0.2, 0.15, 0.1, 0.05, 0.05], steps)
# random counts of the student's own, through the program's own forms
rng = random.Random(37)
own_bad, own_n = [], 0
for trial in range(300):
    K = rng.randint(2, 11)
    lv = sorted(rng.sample(range(0, 101), K))
    two = rng.random() < 0.6
    procs = []
    for w in range(2 if two else 1):
        ntp, nta, m = rng.randint(1, 3000), rng.randint(1, 3000), rng.choice([1, 1, 6, 8, 9, rng.randint(2, 20)])
        c = [rng.randint(0, ntp // K) for _ in range(K)]; f = [rng.randint(0, nta // K) for _ in range(K)]
        if sum(c) == 0: c[-1] = 1
        if sum(f) == 0: f[0] = 1
        procs.append({'name': 'Lineup ' + 'AB'[w], 'c': c, 'f': f, 'ntp': ntp, 'nta': nta, 'm': m})
    S = {'levels': lv, 'procs': procs}
    lists = {'D1': [float(v) for v in lv], 'D2': [float(v) for v in procs[0]['c']], 'D3': [float(v) for v in procs[0]['f']]}
    if two: lists.update({'D4': [float(v) for v in procs[1]['c']], 'D5': [float(v) for v in procs[1]['f']]})
    h = Harness(PROG, idle_key=4, home_minus=True, seed=trial, app_data=lists); h.max_screens = 600
    h.execute('luInit()')
    h.choose(2 if two else 1)
    h.answer({'foI': 1}, {'fkI': 2, 'fkJ': 3, 'fkP': procs[0]['ntp'], 'fkA': procs[0]['nta'], 'fkM': procs[0]['m']})
    if two: h.answer({'fkI': 4, 'fkJ': 5, 'fkP': procs[1]['ntp'], 'fkA': procs[1]['nta'], 'fkM': procs[1]['m']})
    try: r_ = h.execute('luFormOwn()')
    except Exception as e: own_bad.append((trial, 'error', str(e)[:200])); continue
    if r_ != 1 or h.msgboxes: own_bad.append((trial, 'refused', r_, boxes(h))); continue
    q = REF.q_of(procs)
    probs = []
    if G(h, 'luNP') != len(procs): probs.append('NP')
    for w, P in enumerate(procs):
        hk, rk, uk_ = ('luHa', 'luRa', 'luUa') if w == 0 else ('luHb', 'luRb', 'luUb')
        for j in range(K):
            hr, far, dr = REF.rates(P, j)
            if rel(L(h, hk)[j], hr) > 1e-12 or (far > 0 and rel(L(h, rk)[j], far) > 1e-12) or (far == 0 and L(h, rk)[j] != 0): probs.append(('rate', w, j))
        if rel(G(h, uk_), REF.area(REF.roc(P), q)) > 1e-12 and not (REF.area(REF.roc(P), q) == 0 and G(h, uk_) == 0): probs.append(('area', w))
        for gi, g in enumerate(REF.groups(lv, False)):
            got = h.execute('luSh(%d, %d)' % (w + 1, gi + 1)); want = REF.share_right(P, g)
            if (want is None and got != -1) or (want is not None and rel(got, want) > 1e-12): probs.append(('share', w, gi))
    xs_, xt_ = REF.chart_top(max(REF.roc(p)[-1][0] for p in procs)); ys_, yt_ = REF.chart_top(max(REF.roc(p)[-1][1] for p in procs))
    if rel(G(h, 'luXm'), xt_) > 1e-12 or rel(G(h, 'luYm'), yt_) > 1e-12: probs.append(('chart', float(xt_), G(h, 'luXm'), float(yt_), G(h, 'luYm')))
    if rel(G(h, 'luQ'), q) > 1e-12: probs.append('q')
    own_n += 1
    if probs: own_bad.append((trial, probs[:3]))
check('A8 300 random sets of the student\'s own counts (2 to 11 levels from 0 to 100, one kind of lineup or two, lineup sizes from 1 to 20), loaded '
      'through the program\'s own forms: every rate, area, share right, chart top and the end of the areas against exact fractions (%d loaded)' % own_n,
      not own_bad and own_n == 300, own_bad[:4])
t12 = M12.texts(1) + M12.texts(2)
diff12 = [t for t in t12 if t[1] != t[2]]
check('A9 a model of the calculator\'s 12 digits (lineup12_model.py: each step in LineupLab\'s order, at 12 digits, a tie away from zero): every text '
      'that LineupLab writes of a rate, a ratio, an area, a count of innocent-suspect choices and a share right, at every level, in every group and '
      'at every share of guilty suspects that Up, Down and the form above can set, is the exact number\'s text (%d texts for the two studies)' % len(t12),
      not diff12 and len(t12) > 1300, diff12[:5])
# the texts of the panels in the harness, against the exact numbers
tx_bad = []
for n, S in ST.items():
    for j0 in range(len(S['levels'])):
        h, res, err = run(lambda h, n=n, j0=j0: (h.tap(*K1).choose(n), h.press(*(['Left'] * j0))))
        pg = last(h, 'luDraw1')
        if panel1(pg) != want1(S, j0): tx_bad.append((n, j0, panel1(pg), want1(S, j0)))
check('A10 page 1\'s panel at every level of both studies is the text of the exact numbers: "Confidence of / 70 or more:", then for each kind its '
      'correct ID rate, false ID rate, ratio and area (%d levels)' % sum(len(S['levels']) for S in ST.values()), not tx_bad, tx_bad[:2])
tx2_bad = []
for n, S in ST.items():
    for each in (False, True):
        gs = REF.groups(S['levels'], each)
        for gi in range(len(gs)):
            back = len(gs) - 1 - gi
            h, res, err = run(lambda h, n=n, each=each, back=back: (h.tap(*K1).choose(n), h.tap(*K2), h.tap(*K3) if each else None, h.press(*(['Left'] * back))))
            pg = last(h, 'luDraw2')
            if panel2(pg) != want2(S, gi, each): tx2_bad.append((n, each, gi, panel2(pg), want2(S, gi, each)))
check('A11 page 2\'s panel in every group, of the three and of each level, of both studies, at the study\'s own share of guilty suspects: the share '
      'right, the culprit choices and the innocent-suspect choices of each kind (%d groups)' % sum(len(REF.groups(S['levels'], e)) for S in ST.values() for e in (False, True)),
      not tx2_bad, tx2_bad[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run()
pw = last(h, 'luWelcome'); pg = last(h, 'luDraw1')
check('B1 a run with no keys: the opening page ("LineupLab", "beta ver01", the case of Jennifer Thompson and Ronald Cotton, a line of the disclaimer), '
      'then the ROC curve of the US and UK study at its lowest level, with the soft keys Data, Sure, Area, Every, Help and Menu; the idle Esc quits and '
      'the program returns "%s"' % res,
      one(pw, 14, 10) == 'LineupLab' and one(pw, 244, 14) == 'beta ver01' and 'Jennifer Thompson' in ' '.join(alltext(pw))
      and one(pw, 14, 194) == 'A teaching aid: not validated for forensic use.' and panel1(pg) == want1(s1, 0)
      and menu_of(h, 'luDraw1') == ['Data', 'Sure', 'Area', 'Every', 'Help', 'Menu'] and err is None
      and res == 'LineupLab, 0 or more: US lineups 38.5% and 9.1%, UK lineups 19.9% and 7.8%; see LU_VALS', (panel1(pg), res, err))
h, res, err = run(lambda h: h.press('Left', 'Left', 'Left', 'Right'))
h2, res2, err2 = run(lambda h: h.press(*(['Left'] * 20)))
h3, res3, err3 = run(lambda h: h.press(*(['Left'] * 3 + ['Right'] * 20)))
check('B2 Left moves the red rings left along the curves, to a higher level of confidence, and Right moves them back: three Lefts and a Right stand at '
      '20; twenty Lefts stop at 100, the highest level; twenty Rights stop at 0, the lowest',
      G(h, 'luJ') == 3 and panel1(last(h, 'luDraw1')) == want1(s1, 2) and G(h2, 'luJ') == 11 and panel1(last(h2, 'luDraw1')) == want1(s1, 10)
      and G(h3, 'luJ') == 1, (G(h, 'luJ'), G(h2, 'luJ'), G(h3, 'luJ')))
xm, ym = 0.1, 0.4
def P1(fx, fy): return (int(34 + max(0, min(1, fx / xm)) * 164 + 0.5), int(150 - max(0, min(1, fy / ym)) * 108 + 0.5))
hr90, far90, _ = REF.rates(us, 9); hr70k, far70k, _ = REF.rates(uk, 7)
t90 = P1(float(far90), float(hr90)); t70 = P1(float(far70k), float(hr70k))
h, res, err = run(lambda h: h.tap(t90[0] + 1, t90[1] - 1))
h2, res2, err2 = run(lambda h: h.tap(t70[0], t70[1] + 2))
check('B3 a tap on the chart chooses the point nearest to the finger, of either curve: a tap beside the US point of 90 or more puts the rings at 90, and '
      'one beside the UK point of 70 or more at 70', G(h, 'luJ') == 10 and G(h2, 'luJ') == 8 and one(last(h, 'luDraw1'), 206, 40) == '90 or more:',
      (G(h, 'luJ'), G(h2, 'luJ'), t90, t70))
def fills(h_):
    pg_ = last(h_, 'luDraw1')
    return sum(1 for s_ in pg_.shapes if s_.cmd == 'LINE_P' and s_.args and int(s_.args[-1]) in (0xDCE6FF, 0xFADCFA))
h, res, err = run(lambda h: h.tap(*K3))
h2, res2, err2 = run(lambda h: h.tap(*K3).tap(*K3))
nf0 = fills(run()[0])
check('B4 Area turns the shading of the areas off, with a note, and on again, with another: %d lines of light blue and light magenta at the start, %d after '
      'one tap and %d after two' % (nf0, fills(h), fills(h2)),
      G(h, 'luAr') == 0 and G(h2, 'luAr') == 1 and nf0 > 200 and fills(h) == 0 and fills(h2) == nf0
      and [one(last(h, 'luDraw1'), 6, 193), one(last(h, 'luDraw1'), 6, 205)] == ['The shading of the areas is off; Area turns it', 'back on.']
      and [one(last(h2, 'luDraw1'), 6, 193), one(last(h2, 'luDraw1'), 6, 205)] == ['The areas under the curves are shaded, up to the', 'end of the shorter curve.'],
      (fills(h), fills(h2), nf0))
h, res, err = run(lambda h: h.tap(*K2))
h2, res2, err2 = run(lambda h: h.tap(*K2).press('Esc'))
pg = last(h, 'luDraw2')
check('B5 Sure opens page 2, how often a witness who chose the suspect was right, in the highest of the three groups, with the soft keys Data, ROC, Each, '
      'Guilty, Every and Menu; Esc there goes back to the ROC curve, and Esc again quits',
      panel2(pg) == want2(s1, 2) and menu_of(h, 'luDraw2') == ['Data', 'ROC', 'Each', 'Guilty', 'Every', 'Menu']
      and len(pages(h2, 'luDraw1')) == 2 and len(pages(h2, 'luDraw2')) == 1 and res2 == res, (panel2(pg), menu_of(h, 'luDraw2')))
h, res, err = run(lambda h: h.tap(*K2).press('Left'))
h2, res2, err2 = run(lambda h: h.tap(*K2).press('Left', 'Left', 'Left', 'Left'))
h3, res3, err3 = run(lambda h: h.tap(*K2).press('Left', 'Left', 'Right', 'Right', 'Right', 'Right'))
h4, res4, err4 = run(lambda h: h.tap(*K2).tap(int(34 + 0.30 * 164 + 0.5), 100))
check('B6 on page 2, Left and Right choose a group and stop at the ends (the middle group after one Left, the lowest after four, the highest after two '
      'Lefts and four Rights); a tap on the chart chooses the group nearest across (a tap at a confidence of 30 chooses 0 to 60)',
      G(h, 'luGi') == 2 and panel2(last(h, 'luDraw2')) == want2(s1, 1) and G(h2, 'luGi') == 1 and G(h3, 'luGi') == 3 and G(h4, 'luGi') == 1,
      (G(h, 'luGi'), G(h2, 'luGi'), G(h3, 'luGi'), G(h4, 'luGi')))
h, res, err = run(lambda h: h.tap(*K2).press('Up'))
h2, res2, err2 = run(lambda h: h.tap(*K2).press(*(['Down'] * 30)))
check('B7 on page 2, Up and Down change the share of guilty suspects: one Up from the study\'s own share gives 55%, and its panel the shares at 55%; thirty '
      'Downs stop at 5%', abs(G(h, 'luBr') - 0.55) < 1e-12 and panel2(last(h, 'luDraw2')) == want2(s1, 2, False, Fr(55, 100))
      and abs(G(h2, 'luBr') - 0.05) < 1e-12 and one(last(h2, 'luDraw2'), 206, 40) == '5% of them', (G(h, 'luBr'), panel2(last(h, 'luDraw2'))))
h, res, err = run(lambda h: h.tap(*K2).tap(*K3))
h2, res2, err2 = run(lambda h: h.tap(*K2).tap(*K3).tap(*K3))
check('B8 Each shows every level as a group of its own (11 for the US and UK study, the highest chosen, the soft key now reading Groups); Groups goes back to '
      'the three', G(h, 'luEach') == 1 and len(G(h, 'luGa')) == 11 and G(h, 'luGi') == 11 and panel2(last(h, 'luDraw2')) == want2(s1, 10, True)
      and menu_of(h, 'luDraw2')[2] == 'Groups' and G(h2, 'luEach') == 0 and len(G(h2, 'luGa')) == 3 and menu_of(h2, 'luDraw2')[2] == 'Each',
      (G(h, 'luEach'), G(h, 'luGa'), menu_of(h, 'luDraw2')))
hs = [run(lambda h, a=a: h.tap(*K2).tap(*K4).choose(*a[0]).answer(*a[1])) for a in
      [((0,), ()), ((2,), ({'gyV': 37},)), ((2,), (CANCEL,)), ((2,), ({'gyV': 0},)), ((2,), ({'gyV': 100},)), ((2,), ({'gyV': 0.5},)),
       ((2,), ({'gyV': 99.5},)), ((2,), ({'gyV': 1},)), ((2,), ({'gyV': 99},))]]
h9, res9, err9 = run(lambda h: h.tap(*K2).press('Up').tap(*K4).choose(1))
h10, res10, err10 = run(lambda h: h.tap(*K2).tap(230, 30).choose(2).answer({'gyV': 20}))
refused = ['The share of guilty suspects must be from 1 to 99 (%), so nothing was changed.']
check('B9 Guilty (soft key 4 on page 2), or a tap on the top of the panel: Esc at its menu changes nothing; Type a share takes 37 (37%), 1 and 99, and its '
      'Cancel changes nothing; 0, 100, 0.5 and 99.5 are refused with a sentence and nothing changes; As in the study puts the study\'s own share back, '
      'with a note',
      G(hs[0][0], 'luBr') == -1 and not boxes(hs[0][0]) and abs(G(hs[1][0], 'luBr') - 0.37) < 1e-12 and one(last(hs[1][0], 'luDraw2'), 206, 40) == '37% of them'
      and G(hs[2][0], 'luBr') == -1 and all(G(x[0], 'luBr') == -1 and boxes(x[0]) == refused for x in hs[3:7])
      and abs(G(hs[7][0], 'luBr') - 0.01) < 1e-12 and abs(G(hs[8][0], 'luBr') - 0.99) < 1e-12
      and G(h9, 'luBr') == -1 and one(last(h9, 'luDraw2'), 6, 193) == 'As in the study: each kind of lineup has its own share'
      and abs(G(h10, 'luBr') - 0.2) < 1e-12 and hs[1][0].inputs[0].helps == ['A share of the suspects, from 1 to 99 (%)'],
      ([G(x[0], 'luBr') for x in hs], [boxes(x[0]) for x in hs[3:7]], G(h9, 'luBr'), G(h10, 'luBr')))
h, res, err = run(lambda h: h.tap(*K1).choose(0))
h2, res2, err2 = run(lambda h: h.tap(*K1).choose(2))
h3, res3, err3 = run(lambda h: h.tap(*K1).choose(2).tap(*K1).choose(1))
pg2 = last(h2, 'luDraw1')
check('B10 Data: Esc at its menu changes nothing; A look-alike suspect (2012) loads the second study (its source line, Simultaneous and Sequential, the rings '
      'at 10, its lowest level); US and UK lineups (2016) loads the first again',
      G(h, 'luSt') == 1 and G(h2, 'luSt') == 2 and one(pg2, 6, 15) == 'Mickes, Flowe and Wixted (2012): a look-alike suspect' and panel1(pg2) == want1(s2, 0)
      and G(h3, 'luSt') == 1 and panel1(last(h3, 'luDraw1')) == want1(s1, 0), (G(h2, 'luSt'), panel1(pg2)))
# the student's own counts
LISTS = {'D1': [0.0, 20.0, 40.0, 60.0, 80.0, 100.0], 'D2': [1.0, 2.0, 3.0, 4.0, 5.0, 6.0], 'D3': [3.0, 3.0, 2.0, 2.0, 1.0, 1.0],
         'D4': [2.0, 2.0, 3.0, 3.0, 4.0, 4.0], 'D5': [5.0, 4.0, 3.0, 2.0, 1.0, 0.0], 'D6': [10.0, 20.0], 'D7': [],
         'D8': [100.0, 50.0, 0.0], 'D9': [1.5, 2.0, 3.0, 4.0, 5.0, 6.0], 'D0': [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]}
def own(k, lv, fa, fb=None, more=None):
    def go(h):
        h.tap(*K1).choose(3).choose(k).answer(lv)
        if fa is not None: h.answer(fa)
        if fb is not None: h.answer(fb)
        if more: more(h)
    return go
FA = {'fkI': 2, 'fkJ': 3, 'fkP': 50, 'fkA': 60, 'fkM': 6}
FB = {'fkI': 4, 'fkJ': 5, 'fkP': 40, 'fkA': 45, 'fkM': 1}
OWN1 = {'levels': LISTS['D1'], 'procs': [{'name': 'Lineup A', 'c': [1, 2, 3, 4, 5, 6], 'f': [3, 3, 2, 2, 1, 1], 'ntp': 50, 'nta': 60, 'm': 6}]}
OWN2 = {'levels': LISTS['D1'], 'procs': OWN1['procs'] + [{'name': 'Lineup B', 'c': [2, 2, 3, 3, 4, 4], 'f': [5, 4, 3, 2, 1, 0], 'ntp': 40, 'nta': 45, 'm': 1}]}
OWN1['levels'] = [int(v) for v in OWN1['levels']]; OWN2['levels'] = OWN1['levels']
h, res, err = run(own(1, {'foI': 1}, FA), lists=LISTS)
pg = last(h, 'luDraw1')
h2, res2, err2 = run(own(2, {'foI': 1}, FA, FB), lists=LISTS)
pg2 = last(h2, 'luDraw1')
check('B11 Data, Your own counts, One kind: the levels in D1, lineup A\'s counts in D2 and D3 with 50 and 60 lineups and 6 people, load as one curve, with '
      'the source line "Your counts: levels D1, lineup A D2 and D3", page 1\'s panel for one kind, and LU_VALS with -1 for the second kind; Two kinds '
      'adds lineup B from D4 and D5 (40 and 45 lineups, a named suspect), and its panel holds both',
      G(h, 'luNP') == 1 and one(pg, 6, 15) == 'Your counts: levels D1, lineup A D2 and D3' and panel1(pg) == want1(OWN1, 0)
      and [float(v) for v in G(h, 'LU_VALS')][3:5] == [-1.0, -1.0] and G(h2, 'luNP') == 2
      and one(pg2, 6, 15) == 'Your counts: levels D1, lineup A D2 and D3, B D4 and D5' and panel1(pg2) == want1(OWN2, 0),
      (panel1(pg), want1(OWN1, 0), panel1(pg2), G(h, 'LU_VALS')))
# the refusals of the forms: each with its sentence, and nothing changed
NO = 'Nothing was changed.'
cases = [
    ('Esc at How many kinds', lambda h: h.tap(*K1).choose(3).choose(0), None),
    ('Cancel on the levels form', own(1, CANCEL, None), None),
    ('levels list 10', own(1, {'foI': 10}, None), 'Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  ' + NO),
    ('levels list 1.5', own(1, {'foI': 1.5}, None), 'Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  ' + NO),
    ('levels D7, empty', own(1, {'foI': 7}, None), 'The list of levels, D7, must hold from 2 to 11 levels, and it holds 0.  ' + NO),
    ('levels D8, from high to low', own(1, {'foI': 8}, None), 'The levels of D8 must go from low to high, each above the one before, and level 2 does not.  ' + NO),
    ('levels D9 (1.5 is a level, which is fine), then Cancel on form A', own(1, {'foI': 9}, CANCEL), None),
    ('Cancel on form A', own(1, {'foI': 1}, CANCEL), None),
    ('form A, list 10', own(1, {'foI': 1}, dict(FA, fkI=10)), 'Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  ' + NO),
    ('form A, 0 lineups', own(1, {'foI': 1}, dict(FA, fkP=0)), 'The numbers of lineups must be whole numbers from 1 to 100,000, so nothing was changed.'),
    ('form A, 100,001 lineups', own(1, {'foI': 1}, dict(FA, fkA=100001)), 'The numbers of lineups must be whole numbers from 1 to 100,000, so nothing was changed.'),
    ('form A, 2.5 lineups', own(1, {'foI': 1}, dict(FA, fkA=2.5)), 'The numbers of lineups must be whole numbers from 1 to 100,000, so nothing was changed.'),
    ('form A, 0 people', own(1, {'foI': 1}, dict(FA, fkM=0)), 'The people in a lineup must be a whole number from 1 to 20, so nothing was changed.'),
    ('form A, 21 people', own(1, {'foI': 1}, dict(FA, fkM=21)), 'The people in a lineup must be a whole number from 1 to 20, so nothing was changed.'),
    ('form A, 2.5 people', own(1, {'foI': 1}, dict(FA, fkM=2.5)), 'The people in a lineup must be a whole number from 1 to 20, so nothing was changed.'),
    ('form A, D6 of 2 counts for 6 levels', own(1, {'foI': 1}, dict(FA, fkI=6)), 'D6 must hold one count for each of the 6 levels, and it holds 2.  ' + NO),
    ('form A, D9 with 1.5', own(1, {'foI': 1}, dict(FA, fkI=9)), 'Every count of D9 must be a whole number from 0 to 100,000, and count 1 is not.  ' + NO),
    ('form A, D0 of zeros', own(1, {'foI': 1}, dict(FA, fkI=0)), 'D0 holds no choices at all, and LineupLab needs at least 1 to draw its curves.  ' + NO),
    ('form A, 21 culprit choices in 20 lineups', own(1, {'foI': 1}, dict(FA, fkP=20)),
     'D2 counts 21 choices, but there were only 20 lineups with the culprit, and a witness makes one choice.  ' + NO),
    ('form A, 12 other choices in 11 lineups', own(1, {'foI': 1}, dict(FA, fkA=11)),
     'D3 counts 12 choices, but there were only 11 lineups without the culprit, and a witness makes one choice.  ' + NO),
    ('Cancel on form B', own(2, {'foI': 1}, FA, CANCEL), None),
    ('form B, 1 lineup with the culprit', own(2, {'foI': 1}, FA, dict(FB, fkP=1)),
     'D4 counts 18 choices, but there were only 1 lineup with the culprit, and a witness makes one choice.  ' + NO),
]
ref_state = None
bad_cases = []
for nm_, sc_, msg_ in cases:
    h, res, err = run(sc_, lists=LISTS)
    st_ = (tuple(L(h, 'luLv')), tuple(L(h, 'luCa')), G(h, 'luNP'), G(h, 'luSrc'), G(h, 'luSt'), G(h, 'luNL'))
    if ref_state is None: ref_state = (tuple(float(v) for v in s1['levels']), tuple(float(v) for v in us['c']), 2, 'Seale-Carlisle and Mickes (2016): US and UK lineups', 1, 11)
    if st_ != ref_state or boxes(h) != ([msg_] if msg_ else []) or err:
        bad_cases.append((nm_, st_[2:], boxes(h), err))
check('B12 every refusal of the forms for the student\'s own counts gives its sentence and changes nothing (the study and its levels stay as they were), '
      'and every Esc and Cancel changes nothing: %d cases' % len(cases), not bad_cases, bad_cases[:3])
h, res, err = run(lambda h: h.tap(*K4).press('Enter', 'Enter'))
pg_s = [p for p in h.pages if p.func in ('luPgEnd',)]
h2, res2, err2 = run(lambda h: h.tap(*K4).press('Esc'))
h3, res3, err3 = run(own(1, {'foI': 1}, FA, more=lambda h: h.tap(*K4).press('Enter')), lists=LISTS)
p1 = pg_s[0] if pg_s else None
check('B13 Every shows three pages for two kinds of lineup (the lineups and their sums, then a table of each kind, with its rings\' row in red) and two '
      'for one kind; Esc on the first page goes back to the chart',
      len(pg_s) == 3 and one(p1, 12, 8) == 'Every number 1/3: the lineups' and one(p1, 12, 59) == 'with the culprit: culprit chosen in 220 of 571 (38.5%)'
      and one(p1, 12, 72) == 'without it: someone chosen in 315 of 577 lineups, and' and one(p1, 12, 85) == '315 / 6 = 52.5 count for the innocent suspect (9.1%)'
      and one(p1, 12, 174) == 'US lineups 0.0163 and UK lineups 0.00927.  The larger area' and one(pg_s[1], 12, 8) == 'Every number 2/3: US lineups'
      and len([p for p in h2.pages if p.func == 'luPgEnd']) == 1 and len([p for p in h3.pages if p.func == 'luPgEnd']) == 2
      and one([p for p in h3.pages if p.func == 'luPgEnd'][0], 12, 161).startswith('The area under the curve, up to its last point, is '),
      ([alltext(p) for p in pg_s[:1]], len([p for p in h3.pages if p.func == 'luPgEnd'])))
tb = pg_s[1] if len(pg_s) > 1 else None
EDGES = [0, 40, 90, 148, 200, 248, 300]
def col(pg, k, y):
    """the text of a table's column k (1 to 6) in the row at y: it ends at the column's right edge, after the edge before"""
    v = [t.text for t in pg.texts if t.y == y and EDGES[k - 1] <= t.x < EDGES[k]]
    return v[0] if len(v) == 1 else v
rows_t = [[col(tb, k, 45 + 13 * r) for k in range(1, 7)] for r in range(1, 12)] if tb else []
want_t = [[str(s1['levels'][j]), str(us['c'][j]), inn(us['f'][j], 6), pctx(REF.rates(us, j)[0]), pctx(REF.rates(us, j)[1]), sigx(REF.rates(us, j)[2])]
          for j in range(10, -1, -1)]
check('B14 the table of US lineups: its levels from 100 down to 0, and in each row the culprit choices and the other choices / 6 at that level, and the '
      'correct ID rate, the false ID rate and the ratio at that level and above, as the exact numbers have them; the header row names the columns',
      rows_t == want_t and [col(tb, k, 45) for k in range(1, 7)] == ['Level', 'Culprit', 'Innocent', 'Correct', 'False', 'Ratio'], (rows_t[:2], want_t[:2]))
h, res, err = run(lambda h: h.tap(*K5).press(*(['Enter'] * 8)))
hp_ = [p for p in h.pages if p.func == 'luPgEnd']
h2, res2, err2 = run(lambda h: h.tap(*K5).press('Enter', 'Enter', 'Esc'))
check('B15 Help shows eight pages, 1/8 to 8/8, and Esc on any of them goes back to the chart (on page 3 here)',
      len(hp_) == 8 and [one(p, 12, 8)[:19] for p in hp_] == ['LineupLab help %d/8:' % k for k in range(1, 9)]
      and len([p for p in h2.pages if p.func == 'luPgEnd']) == 3, [one(p, 12, 8) for p in hp_])
ms = [run(lambda h, i=i: h.tap(*K6).choose(i)) for i in range(0, 8)]
h8, res8, err8 = run(lambda h: h.press('Enter').choose(7))
check('B16 the Menu: The ROC curve and Is a sure witness right? choose the page; Show every number, Studies or your own counts, How often suspects are '
      'guilty and Help open theirs; Quit ends the program; Esc at the menu changes nothing; Enter opens the menu too',
      len(pages(ms[2][0], 'luDraw2')) == 1 and len(pages(ms[1][0], 'luDraw2')) == 0 and len([p for p in ms[3][0].pages if p.func == 'luPgEnd']) >= 1
      and ms[4][0].chooses[1].title == 'The lineups to look at' and ms[5][0].chooses[1].title == 'How often are suspects guilty?'
      and len([p for p in ms[6][0].pages if p.func == 'luPgEnd']) >= 1 and len(pages(ms[7][0], 'luDraw1')) == 1 and ms[7][1] == ms[0][1]
      and len(pages(ms[0][0], 'luDraw1')) == 2 and res8 == ms[7][1], [len(pages(x[0], 'luDraw1')) for x in ms])
h, res, err = run(lambda h: h.tap(*K1).choose(2).press('Left', 'Left', 'Left'))
vals = [float(v) for v in G(h, 'LU_VALS')]
hr_a, far_a, _ = REF.rates(si, 3); hr_b, far_b, _ = REF.rates(se, 3); q2 = REF.q_of(s2['procs'])
want_v = [40, hr_a, far_a, hr_b, far_b, REF.area(REF.roc(si), q2), REF.area(REF.roc(se), q2), q2, REF.share_right(si, hi2), REF.share_right(se, hi2)]
check('B17 LU_VALS stays in Home: {the level of the rings, both rates of each kind there, the two areas, where they end, the share right of each kind in the '
      'chosen group}; for the look-alike study at 40 or more: %s; and the program returns "%s"' % (['%.4f' % float(v) for v in want_v], res),
      len(vals) == 10 and all(rel(a, b) < 1e-12 for a, b in zip(vals, want_v))
      and res == 'LineupLab, 40 or more: Simultaneous 46.7% and 20.6%, Sequential 37.9% and 20.3%; see LU_VALS', (vals, res))
# every screen of both studies, both pages, the shading off, each level and the shares, and the student's counts, for part D
for n in (1, 2):
    run(lambda h, n=n: (h.tap(*K1).choose(n), h.press('Left', 'Left'), h.tap(*K3), h.tap(*K4), h.press('Enter', 'Enter'), h.tap(*K2), h.tap(*K3),
                        h.press('Left', 'Down'), h.tap(*K5), h.press('Enter', 'Enter'), h.tap(*K4).choose(2).answer({'gyV': 1}), h.tap(*K3), h.press('Up')))
run(own(2, {'foI': 1}, FA, FB, more=lambda h: (h.tap(*K2), h.tap(*K3), h.press('Left'), h.tap(*K1).choose(0))), lists=LISTS)
WIDE_L = {'D1': [0.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.0, 100.0], 'D2': [9000.0] * 11, 'D3': [9000.0] * 11, 'D4': [1.0] * 11, 'D5': [1.0] * 11}
run(lambda h: (h.tap(*K1).choose(3).choose(2).answer({'foI': 1}, {'fkI': 2, 'fkJ': 3, 'fkP': 100000, 'fkA': 100000, 'fkM': 20},
                                                     {'fkI': 4, 'fkJ': 5, 'fkP': 100000, 'fkA': 99999, 'fkM': 7}),
               h.tap(*K4), h.press('Enter', 'Enter'), h.tap(*K2), h.tap(*K3), h.tap(*K5), h.press('Enter', 'Enter')), lists=WIDE_L)
TINY_L = {'D1': [0.0, 100.0], 'D2': [0.0, 1.0], 'D3': [1.0, 0.0]}
h, res, err = run(lambda h: (h.tap(*K1).choose(3).choose(1).answer({'foI': 1}, {'fkI': 2, 'fkJ': 3, 'fkP': 100000, 'fkA': 100000, 'fkM': 20}),
                             h.tap(*K4), h.press('Enter'), h.tap(*K2)), lists=TINY_L)
check('B18 counts so few that both rates are tiny (1 culprit choice in 100,000 lineups, and 1 other choice in 100,000 lineups of 20 people) still get '
      'charts whose tops are 1%%, so that the tick labels stay short: across %s and up %s' % (G(h, 'luXm'), G(h, 'luYm')),
      abs(G(h, 'luXm') - 0.01) < 1e-12 and abs(G(h, 'luYm') - 0.01) < 1e-12 and err is None, (G(h, 'luXm'), G(h, 'luYm'), err))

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
      % (len(titles_), max(titles_, key=len), max(len(t_) for t_ in titles_)), not _cut and len(titles_) == 4 and max(len(t_) for t_ in titles_) <= 31, (_cut[:4], titles_))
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
      '(%d different titles on the 3 forms)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), nitems, len(labs), len(helps), max(len(x) for x in helps), len(ititles)),
      not longi and nitems <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t_) for t_ in ititles) <= 31 and len(ititles) == 4,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
WIDE = {'luF(SIZE(rlL), 0)': '1,000', 'luF(rlI, 0)': '1,000', 'luF(rcK, 0)': '11', 'luF(SIZE(rcL), 0)': '1,000', 'luF(rcI, 0)': '1,000',
        'luF(rcS, 0)': '1,100,000', 'luF(rcN, 0)': '100,000', 'luPl(rcN, "lineup")': '100,000 lineups'}
srcboxes = []
for mm in msgs:
    txt = mm
    for k_, v_ in WIDE.items(): txt = txt.replace('" + ' + k_ + ' + "', v_)
    txt = txt.replace('" + rlNm + "', 'D9').replace('rcNm + "', 'D9').replace('" + rcWh + "', 'without')
    txt = txt.replace('"', '')
    if '+' in txt: txt = re.sub(r'\s*\+\s*', '', txt)
    srcboxes.append((len(mb_lines(txt)), txt))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source, each '
      'number taken at its widest (the most lines any of them takes: %d), and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) >= 12 and not any('+' in t_ or 'lu' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5 or '+' in t_ or 'lu' in t_], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
longest = max(RETS, key=len)
check('D8 what LineupLab returns fits the Program Catalog\'s box of five lines of 26 characters, the longest of the %d runs too (%r, %d lines)'
      % (len(RETS), longest, len(box_lines('LineupLab()', longest))), all(len(box_lines('LineupLab()', r_)) <= 5 for r_ in RETS), longest)
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: no label is wider than "Chance" at the menu\'s glyph widths (font 3: %s; "Chances", 52, was cut on '
      'the Virtual Calculator, Lessons Learned v7zzl)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), [(l_, px(l_, 3)) for l_ in labels_ if px(l_, 3) > px('Chance', 3)])
# the checked file
if not NOZIP:
    zp = os.path.join('candidates', 'LineupLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('LineupLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/LineupLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
