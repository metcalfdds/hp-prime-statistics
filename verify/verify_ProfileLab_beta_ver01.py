#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_ProfileLab_beta_ver01.py -- checks ProfileLab beta ver01 (29 and 30 Nov 2026), the second program for the second
volume of Statisticles (forensic statistics): how rare a DNA profile is (the product rule and the co-ancestry
coefficient theta), the paternity index, and the matches that a search of a database finds by coincidence.

Roger, 29 Nov 2026, 22:12, of the plan for the second volume, whose next program this is: "Well work on something".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, the names,
     every MSGBOX that refuses says that nothing was changed, the table of NIST's counts against the record that
     make_pf_table.py wrote from NIST's own file, Lucy's Table 14.3, and every number that a comment or a help page
     claims (Lucy's printed values beside the exact ones, the Handbook's 0.1%).
  A  arithmetic: every genotype's chance in every group against exact fractions, with and without theta; the
     Balding-Nichols formulas against the sequential draws of Weir (2020, p. 256), symbolically; Aitken and Taroni's
     Table 13.3; the whole profile, multiplied (for the numbers) and as a sum of logarithms (for the chart), against
     exact products; the paternity index against an enumeration of what the parents pass on, and every row of Lucy's
     Table 15.1; the chances after the evidence; a database search against mpmath at 50 digits from 1 in 1E30 to
     1 in 2 and from 1 person to 1E10; every text that a number becomes, read back to half a unit of its last
     digit; the made-up case of the most common alleles; the ladder of database sizes and the theta track; and
     A16, a model of the calculator's 12 digits (Python's decimal module), which gives the Virtual Calculator's
     9,405,207,084 for the third file's way and shows that the final file's numbers are the exact numbers' texts.
  B  behaviour: every soft key, tap, and key on the three pages, every form with its Cancel and each of its
     refusals (nothing changes), every menu with its Esc, the drags, the seven examples, the eight help pages, the
     chances page, the pages of every number, a change of group that a missing allele refuses, an exclusion, and
     the largest numbers that the forms take.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels, help lines, and titles; every message box in five lines (tools/msgbox_fit_v1.py), with its words at
     their widest; what the program returns inside the Program Catalog's box.

    python3 verify/verify_ProfileLab_beta_ver01.py            (about half a minute)
    python3 verify/verify_ProfileLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, itertools
from fractions import Fraction as Fr
from decimal import Decimal
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines  # noqa: E402
import mpmath  # noqa: E402
import sympy as sp  # noqa: E402
mpmath.mp.dps = 50
sys.path.insert(0, os.path.join(HERE, 'round33'))
import make_pf_table as MT  # noqa: E402

PROG = os.path.join('candidates', 'ProfileLab_beta_ver01.txt')
SRC = io.open(PROG, encoding='utf-8').read()
REC = json.load(open(os.path.join('verify', 'round33', 'nist1036_codis20_counts.json')))
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
LOCI = REC['loci']; GROUPS = REC['groups']
TURK = {4: {6: '0.006', 8: '0.506', 9: '0.094', 10: '0.063', 11: '0.294', 12: '0.038'},
        5: {14: '0.086', 15: '0.067', 16: '0.276', 17: '0.300', 18: '0.205', 19: '0.048', 20: '0.001', 21: '0.001'},
        3: {6: '0.295', 7: '0.147', 8: '0.184', 9: '0.232', 9.3: '0.026', 10: '0.116'}}   # Lucy 2005, Table 14.3, p. 167


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def S(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def fresh():
    """the program loaded and started (pfInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 6000
    h.execute('pfInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS = [], [], [], [], [0], []
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0):
    """a whole run of ProfileLab(): the opening page takes the first key, then the script; when the script is used
    up the harness presses Esc whenever the program waits, which leaves a page, then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('ProfileLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def then(*fs):
    def go(h):
        for f in fs: f(h)
    return go


def pages(h, func): return [p for p in h.pages if p.func == func]
def last(h, func):
    p = pages(h, func)
    return p[-1] if p else None
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def alltext(pg): return [t.text for t in pg.texts]
def drawn(h, title):
    """the drawn pages (help, every number, the chances) whose title holds the words given: pfPgEnd blits them"""
    return [p for p in h.pages if p.func == 'pfPgEnd' and any(title in t for t in alltext(p))]
STATE = ('pfPg', 'pfGrp', 'pfTh', 'pfOn', 'pfA1', 'pfA2', 'pfP1', 'pfP2', 'pfPT', 'pfQOn', 'pfC1', 'pfC2', 'pfM1', 'pfM2',
         'pfF1', 'pfF2', 'pfQ1', 'pfQ2', 'pfDT', 'pfDX', 'pfDN')
def state(h): return tuple(tuple(v) if isinstance(v, list) else v for v in (G(h, n) for n in STATE))


# ---------------------------------------------------------------- reading a number back from its text
NUMRE = re.compile(r'(-?)(\d+(?:\.\d+)?)(?:E(-?\d+))?$')


def num(s):
    """a number as ProfileLab writes it ("816,502", "0.00995", "1.86E18", "2.07E-7" with the Prime's minus) -> (value
    as mpf, the unit in its last place)"""
    s = s.replace(',', '').replace(MINUS, '-').strip()
    m = NUMRE.match(s)
    if not m: return None
    mant = Decimal(m.group(2)); ex = int(m.group(3) or 0)
    dec = len(m.group(2).split('.')[1]) if '.' in m.group(2) else 0
    val = mpmath.mpf(str(mant)) * mpmath.mpf(10) ** ex
    if m.group(1): val = -val
    return val, mpmath.mpf(10) ** (ex - dec)


def close(s, true, slack=1.000001):
    """the text s shows the true value to within half a unit of its last digit"""
    r = num(s)
    if r is None: return False
    val, ulp = r
    if isinstance(true, Fr): true = mpmath.mpf(true.numerator) / true.denominator
    return abs(val - mpmath.mpf(true)) <= ulp / 2 * slack


def box_lines(name, res, width=26):
    """what a program returns, as the Program Catalog's box shows it after a run: the name, the line in quotes, wrapped
    by words at 26 characters; the box has five lines (CICatcher on the Virtual Calculator, 15 Nov 2026)"""
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


# ---------------------------------------------------------------- references, in exact fractions
def bn(p, q, t, hom):
    """the Balding-Nichols match probability (Lucy 2005, Equation 35), exact when p, q, t are Fractions"""
    if hom: return (2 * t + (1 - t) * p) * (3 * t + (1 - t) * p) / ((1 + t) * (1 + 2 * t))
    return 2 * (t + (1 - t) * p) * (t + (1 - t) * q) / ((1 + t) * (1 + 2 * t))


def pi_enum(c, m, f, freq):
    """the paternity index by enumeration: each parent passes each of its two alleles with chance 1/2, and an
    unrelated man passes allele b with chance freq[b]; returns (P(child | Hp), P(child | Hd)) as Fractions"""
    num_ = den = Fr(0)
    cs = sorted(c)
    for a in m:
        for b in f:
            if sorted((a, b)) == cs: num_ += Fr(1, 4)
        for b in set(cs):
            if sorted((a, b)) == cs: den += Fr(1, 2) * freq[b]
    return num_, den


def lg(x): return float(mpmath.log10(mpmath.mpf(x.numerator) / x.denominator)) if isinstance(x, Fr) else math.log10(x)


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries, and the header names ProfileLab beta ver01, its date and Roger\'s words',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// PROFILELAB - beta ver01' in SRC
      and '// beta ver01 (29 Nov 2026): first version' in SRC and '"Well work on something"' in SRC)
m = re.search(r'EXPORT ProfileLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of ProfileLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 5 and sum(f.count('[0]') for f in fields) == 13 and all(re.fullmatch(r'(\{[A-Za-z0-9]+,\[0\]\},?)+', f) for f in fields), fields)
cdf = re.findall(r'(?:NORMALD|STUDENT|CHISQUARE|BINOMIAL|FISHER|POISSON)\w*', code)
check('S6 no distribution command at all (ProfileLab counts, multiplies, and adds logarithms), and no SIN, COS, or ASIN, so the angle setting of an '
      'app cannot touch it', not cdf and not re.search(r'\b(SIN|COS|ASIN|ACOS|TAN|ATAN)\(', code), cdf)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
# every routine is defined before the first line that calls it
first_def = {n: SRC.find('\n' + n + '(') for n in heads}
late = []
for n in heads:
    for mm_ in re.finditer(r'\b%s\(' % n, SRC):
        if mm_.start() < first_def[n] and SRC[:mm_.start()].rfind('\n') != first_def[n]:
            line_ = SRC[SRC.rfind('\n', 0, mm_.start()) + 1: SRC.find('\n', mm_.start())]
            if not line_.lstrip().startswith('//'): late.append(n); break
check('S7 only ProfileLab() and the list PF_VALS are EXPORTed; the other %d routines all begin with pf, none is spelled like the program\'s own '
      'name or like a built-in when case is ignored, and each is written before the first line that calls it' % len(heads),
      exports == ['PF_VALS', 'ProfileLab'] and all(n.startswith('pf') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'profilelab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b] and not late,
      (exports, [n for n in heads if n.lower() in names_b], late))
help_pages = re.findall(r'pfPage\("ProfileLab help (\d)/(\d): ([^"]+)"', SRC)
people = [max(sum(REC['counts'][l][g]) for l in LOCI) // 2 for g in GROUPS]
check('S8 the numbers that the comments and pages claim: eight help pages numbered 1/8 to 8/8; 20 loci and 20 lists of 20 places; NIST\'s '
      '%s people, 342 African American, 97 Asian, 361 Caucasian, and 236 Hispanic (counted from the record: %s); the series below 1E-4; NIST\'s '
      'statement in the header' % (format(sum(people), ','), people),
      [(a, b) for a, b, c in help_pages] == [(str(i), '8') for i in range(1, 9)] and SRC.count('MAKELIST(0, ivI, 1, 20, 1)') == 20
      and people == [342, 97, 361, 236] and sum(people) == 1036 and '1,036 people' in SRC and '342 African' in SRC
      and SRC.count('IF ABS(lpV) < 0.0001') == 1 and SRC.count('IF ABS(emV) < 0.0001') == 1
      and 'Pursuant to title 17 United States Code Section 105' in SRC and '"AS IS."' in SRC, help_pages)
msgs = re.findall(r'MSGBOX\((.*?)\);', SRC)
said = ('nothing was changed', 'Nothing was changed', 'was not changed', 'was not taken out', 'none to add')
check('S9 every MSGBOX (%d of them) refuses something and says in the same box that nothing was changed, or what was not done' % len(msgs),
      len(msgs) == 18 and all(any(w in mm for w in said) for mm in msgs), [mm[:80] for mm in msgs if not any(w in mm for w in said)])
# the table: what make_pf_table.py writes from the record is exactly what the program holds
blk = SRC[SRC.index(MT.BEGIN_MARK): SRC.index(MT.END_MARK) + len(MT.END_MARK)]
xl = os.environ.get('NIST_XLSX')
rec2 = MT.from_xlsx(xl) if xl and os.path.exists(xl) else None
check('S11 the table of counts in the program (pfTbl, pfLocs, pfPeople) is exactly what verify/round33/make_pf_table.py writes from its record '
      '(sha256 %s... of NIST\'s NIST1036_auSTR_Seq_SuppTables.xlsx, %s bytes)%s' % (REC['sha256'][:16], format(REC['bytes'], ','),
      ', and the record is what the spreadsheet itself gives' if rec2 else ''),
      blk == MT.ppl(REC) and (rec2 is None or rec2['counts'] == REC['counts']))
tk = re.search(r'pfTurk\(tkL\)\nBEGIN\n(.*?)\nEND;', SRC, re.S).group(1)
turk_ok = True
for L, d in TURK.items():
    mm_ = re.search(r'IF tkL == %d THEN RETURN \{\{([^}]*)\}, \{([^}]*)\}\}' % L, tk)
    al_ = [float(x) for x in mm_.group(1).split(',')]; fr_ = [x.strip() for x in mm_.group(2).split(',')]
    turk_ok &= al_ == [float(a) for a in d] and fr_ == list(d.values())
check('S12 Lucy\'s Table 14.3 in pfTurk is the table as Lucy prints it (2005, p. 167): TPOX 6 to 12, vWA 14 to 21, TH01 6 to 10 with 9.3, each '
      'frequency to three decimals as printed (his vWA column adds up to %s, as the comment says)' % sum(Fr(x) for x in TURK[5].values()),
      turk_ok and sum(Fr(x) for x in TURK[5].values()) == Fr('0.984'))
# Lucy's printed values and the Handbook's, beside the exact ones (help page 8)
T = {L: {a: Fr(v) for a, v in d.items()} for L, d in TURK.items()}
lucy0 = T[4][6] * T[4][9] * 2 * T[5][17] ** 2 * 2 * T[3][9] * T[3][9.3]
lucy3 = bn(T[4][6], T[4][9], Fr(3, 100), False) * bn(T[5][17], T[5][17], Fr(3, 100), True) * bn(T[3][9], T[3][9.3], Fr(3, 100), False)
lucy3r = Fr('0.0079') * Fr('0.1225') * Fr('0.0258')
pi_lucy = 1 / (2 * T[4][9]) * 1 / T[5][17] * 1 / (2 * T[3][7])
pi_lucyr = Fr('5.32') * Fr('3.33') * Fr('3.40')
hb = 1 - (1 - mpmath.mpf('1e-9')) ** 100000
h8 = ' '.join(re.findall(r'pfLn\("([^"]*)", \d+, pfBLUE\);', SRC[SRC.index('ProfileLab help 8/8'): SRC.index('"8/8, tap or key')]))
claims = {'816,502': round(float(1 / lucy0)) == 816502 and int(1 / lucy0) == 816501,
          '39,799': int(1 / lucy3) == 39799 and round(float(1 / lucy3r)) == 40051,
          '60.31': round(float(pi_lucy), 2) == 60.31 and round(float(pi_lucyr), 2) == 60.23,
          '0.01%': round(float(hb * 100), 4) == 0.01}
check('S13 Lucy\'s printed numbers beside the exact ones, as help page 8 states them: the stain 1 in %.2f (Lucy prints 816501, its whole part); '
      'with theta = 0.03 1 in %.2f (Lucy prints "40,0051", which is the %.1f of his rounded 0.0079 x 0.1225 x 0.0258); the paternity case\'s PI '
      '%.4f (Lucy 60.23 = 5.32 x 3.33 x 3.40); and the Handbook\'s example (2020, p. 331), 1 - (1 - 1E-9)^100,000 = %.6f%%, where it prints '
      '"about 0.1%%"' % (float(1 / lucy0), float(1 / lucy3), float(1 / lucy3r), float(pi_lucy), float(hb * 100)),
      all(claims.values()) and 'Lucy rounds his numbers at each step, and ProfileLab rounds only the answer, so he prints 816501 for 816,502, '
      '40,0051 for 39,799 (θ = 0.03), and 60.23 for the paternity case\'s PI of 60.31.' in h8
      and 'the Handbook (p. 331) prints about 0.1%, but the chance is about 0.01%.' in h8, (claims, h8))

if '--no-zip' not in sys.argv:
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog  # noqa: E402
    import zipfile  # noqa: E402
    _zp = os.path.join('candidates', 'ProfileLab_beta_ver01_checked.zip')
    _chk = zipfile.ZipFile(_zp).read('ProfileLab_beta_ver01.hpprgm')
    _text, _, _start, _end = kitprog.read(_chk)
    check('S10 the checked file in its zip, candidates/ProfileLab_beta_ver01_checked.zip (ProfileLab_beta_ver01.hpprgm, %s bytes), holds this '
          'source character for character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
          kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()

# ---- A1 the table, group by group, against the record
bad = []
for gi, g in enumerate(GROUPS, 1):
    S(h, 'pfGrp', float(gi))
    for li, l in enumerate(LOCI, 1):
        c = REC['counts'][l]; n = sum(c[g])
        want = [(a, k) for a, k in zip(c['alleles'], c[g]) if k > 0]
        got = h.execute('pfAlls(%d)' % li)
        if [float(a) for a, k in want] != got[0] or [float(k) for a, k in want] != got[1] \
                or any(abs(p_ - k / n) > 1e-15 for p_, (a, k) in zip(got[2], want)) or h.execute('pfTot(%d)' % li) != n:
            bad.append((g, l))
check('A1 every group\'s alleles at every locus, with each one\'s count and its frequency (the count over the group\'s total), are the record\'s '
      '(4 groups x 20 loci = 80 lists; an allele a group did not find is left out of its list)', not bad, bad[:4])

# ---- A2 every genotype's chance, both ways, against exact fractions
worst, ncase = 0, 0
for gi, g in enumerate(GROUPS, 1):
    for li, l in enumerate(LOCI, 1):
        c = REC['counts'][l]; n = sum(c[g])
        al = [(a, Fr(k, n)) for a, k in zip(c['alleles'], c[g]) if k > 0]
        pairs = [(x, y) for i, x in enumerate(al) for y in al[i:]]
        if gi != 3: pairs = random.Random(gi * 100 + li).sample(pairs, min(12, len(pairs)))
        for (a, p), (b, q) in pairs:
            A1, A2, P1, P2 = (G(h, n_) for n_ in ('pfA1', 'pfA2', 'pfP1', 'pfP2'))
            A1[li - 1], A2[li - 1], P1[li - 1], P2[li - 1] = float(a), float(b), float(p), float(q)
            for t in (Fr(0), Fr(1, 100), Fr(3, 100), Fr(1, 10)):
                got = h.execute('pfGt(%d, %s)' % (li, float(t)))
                ref = bn(p, q, t, a == b)
                worst = max(worst, abs(got / float(ref) - 1)); ncase += 1
check('A2 every genotype\'s chance against exact fractions: every pair of alleles of every locus for the Caucasian people and twelve '
      'pairs of every locus for the other groups, each at theta = 0, 0.01, 0.03, and 0.1 (%d cases): largest relative difference %.1e' % (ncase, worst),
      worst < 1e-13)

# ---- A3 the Balding-Nichols formulas from the sequential draws (Weir 2020, p. 256): the chance of drawing u after n alleles
#         of which n_u are u is [n_u t + (1 - t) p_u] / [1 + (n - 1) t]
t_, p_, q_ = sp.symbols('t p q', positive=True)
def draws(seq, freqs):
    pr, seen = sp.Integer(1), []
    for i, u in enumerate(seq):
        pr *= (seen.count(u) * t_ + (1 - t_) * freqs[u]) / (1 + (i - 1) * t_) if i > 0 else freqs[u]
        seen.append(u)
    return pr
fq = {'A': p_, 'B': q_}
hom_d = sp.simplify(draws('AAAA', fq) / draws('AA', fq))
het_d = sp.simplify(2 * draws('ABAB', fq) / draws('AB', fq))
hom_f = (2 * t_ + (1 - t_) * p_) * (3 * t_ + (1 - t_) * p_) / ((1 + t_) * (1 + 2 * t_))
het_f = 2 * (t_ + (1 - t_) * p_) * (t_ + (1 - t_) * q_) / ((1 + t_) * (1 + 2 * t_))
check('A3 the formulas of the header and of Lucy\'s Equation 35 are what the sequential draws give, symbolically: the chance that a second person '
      'has the genotype given that one person has it, Pr(AAAA)/Pr(AA) and 2 Pr(ABAB)/Pr(AB); and with theta = 0 they are p x p and 2 p q',
      sp.simplify(hom_d - hom_f) == 0 and sp.simplify(het_d - het_f) == 0 and sp.simplify(hom_f.subs(t_, 0) - p_ ** 2) == 0
      and sp.simplify(het_f.subs(t_, 0) - 2 * p_ * q_) == 0)

# ---- A4 Aitken and Taroni's Table 13.3 (2004, p. 408): the LR, 1 over the match probability, for a heterozygote whose two alleles have
#         the same frequency p
tab133 = {Fr(1, 100): (5000, 4152, 1301, 163), Fr(5, 100): (200, 193, 145, 61), Fr(1, 10): (50, 49, 43, 27)}
A1, A2, P1, P2 = (G(h, n_) for n_ in ('pfA1', 'pfA2', 'pfP1', 'pfP2'))
okt, rows = True, []
for p, printed in tab133.items():
    A1[0], A2[0], P1[0], P2[0] = 10.0, 11.0, float(p), float(p)
    got = [1 / h.execute('pfGt(1, %s)' % float(t)) for t in (0, 0.001, 0.01, 0.05)]
    ex = [float(1 / bn(p, p, Fr(t), False)) for t in ('0', '0.001', '0.01', '0.05')]
    rows.append([round(x, 2) for x in got])
    okt &= all(abs(g_ - e_) < 1e-9 * e_ and abs(g_ - pr_) < 1 for g_, e_, pr_ in zip(got, ex, printed))
check('A4 Aitken and Taroni\'s Table 13.3 (LR = 1 / the match probability, a heterozygote whose two alleles both have frequency p, at FST = 0, '
      '0.001, 0.01 and 0.05): ProfileLab gives %s, each within 1 of the printed whole number' % rows, okt, rows)

# ---- A5 the profile: pfCalc's sums against exact products, for random profiles in every group
worst, worstv, n5 = 0, 0, 0
rnd = random.Random(5)
for trial in range(60):
    gi = rnd.randint(1, 4); g = GROUPS[gi - 1]
    S(h, 'pfGrp', float(gi)); S(h, 'pfTh', float(rnd.choice([0, 0.01, 0.03, 0.05, 0.1])))
    t = Fr(G(h, 'pfTh')).limit_denominator(1000)
    on = [0.0] * 20; A1 = [0.0] * 20; A2 = [0.0] * 20; P1 = [0.0] * 20; P2 = [0.0] * 20; PT = [0.0] * 20
    prodH = prodB = Fr(1)
    for li in rnd.sample(range(1, 21), rnd.randint(1, 20)):
        c = REC['counts'][LOCI[li - 1]]; n = sum(c[g])
        al = [(a, Fr(k, n)) for a, k in zip(c['alleles'], c[g]) if k > 0]
        (a, p), (b, q) = sorted(rnd.sample(al, 2) if rnd.random() < 0.8 else [rnd.choice(al)] * 2)
        on[li - 1] = 1.0; A1[li - 1], A2[li - 1], P1[li - 1], P2[li - 1] = float(a), float(b), float(p), float(q)
        prodH *= bn(p, q, Fr(0), a == b); prodB *= bn(p, q, t, a == b)
    for n_, v in (('pfOn', on), ('pfA1', A1), ('pfA2', A2), ('pfP1', P1), ('pfP2', P2), ('pfPT', PT)): S(h, n_, v)
    h.execute('pfCalc()')
    worst = max(worst, abs(G(h, 'pfLH') - lg(prodH)), abs(G(h, 'pfLB') - lg(prodB))); n5 += 1
    worstv = max(worstv, abs(G(h, 'pfVH') / float(prodH) - 1), abs(G(h, 'pfVB') / float(prodB) - 1))
    n5 += 0 * int(G(h, 'pfN') == sum(on))
check('A5 the whole profile\'s chance both ways, multiplied (pfVH and pfVB, for the numbers on the screen) and as the sum of the loci\'s '
      'logarithms (pfLH and pfLB, for the chart), against exact products, for 60 random profiles of 1 to 20 loci in every group and at theta from 0 to '
      '0.1: largest relative difference %.1e, and %.1e in log10' % (worstv, worst), worstv < 1e-12 and worst < 1e-12)

# ---- A6 the paternity index: every row of Lucy's Table 15.1 (2005, p. 174), and an enumeration of what the parents pass on
pi_, pj_, pk_, pl_ = Fr(13, 100), Fr(7, 100), Fr(21, 100), Fr(3, 100)
fr6 = {1: pi_, 2: pj_, 3: pk_, 4: pl_}
i, j, k, l = 1, 2, 3, 4
tab151 = [((i, i), (i, i), (i, i), 1, pi_), ((i, i), (i, i), (i, j), Fr(1, 2), pi_), ((i, i), (i, i), (j, k), 0, pi_),
          ((i, i), (i, j), (i, i), Fr(1, 2), pi_ / 2), ((i, i), (i, j), (i, j), Fr(1, 4), pi_ / 2), ((i, i), (i, j), (i, k), Fr(1, 4), pi_ / 2),
          ((i, i), (i, j), (j, k), 0, pi_ / 2),
          ((i, j), (i, i), (j, j), 1, pj_), ((i, j), (i, i), (i, j), Fr(1, 2), pj_), ((i, j), (i, i), (j, k), Fr(1, 2), pj_), ((i, j), (i, i), (k, l), 0, pj_),
          ((i, j), (i, j), (i, i), Fr(1, 2), (pi_ + pj_) / 2), ((i, j), (i, j), (i, j), Fr(1, 2), (pi_ + pj_) / 2),
          ((i, j), (i, j), (i, k), Fr(1, 4), (pi_ + pj_) / 2), ((i, j), (i, j), (j, k), Fr(1, 4), (pi_ + pj_) / 2), ((i, j), (i, j), (k, l), 0, (pi_ + pj_) / 2),
          ((i, j), (i, k), (j, j), Fr(1, 2), pj_ / 2), ((i, j), (i, k), (i, j), Fr(1, 4), pj_ / 2), ((i, j), (i, k), (j, k), Fr(1, 4), pj_ / 2),
          ((i, j), (i, k), (j, l), Fr(1, 4), pj_ / 2), ((i, j), (i, k), (k, l), 0, pj_ / 2)]
def set_trio(h, L, c, m_, f, freq):
    for n_, v in (('pfC1', min(c)), ('pfC2', max(c)), ('pfM1', min(m_)), ('pfM2', max(m_)), ('pfF1', min(f)), ('pfF2', max(f)),
                  ('pfQ1', float(freq[min(c)])), ('pfQ2', float(freq[max(c)]))):
        G(h, n_)[L - 1] = float(v)
bad = []
for c, m_, f, numr, denr in tab151:
    set_trio(h, 1, c, m_, f, fr6)
    got = h.execute('pfPIx(1)')
    en = pi_enum(c, m_, f, fr6)
    if abs(got[0] - float(numr)) > 1e-15 or abs(got[1] - float(denr)) > 1e-15 or en != (numr, denr): bad.append((c, m_, f, got, en))
rnd = random.Random(6); nen = 0
for trial in range(3000):
    k_ = rnd.randint(2, 6); fr = {a: Fr(rnd.randint(1, 50), 100) for a in range(1, k_ + 1)}
    c = tuple(sorted(rnd.choices(range(1, k_ + 1), k=2))); m_ = tuple(rnd.choices(range(1, k_ + 1), k=2)); f = tuple(rnd.choices(range(1, k_ + 1), k=2))
    en = pi_enum(c, m_, f, fr)
    if en[1] == 0: continue          # the mother cannot be the child's mother: the form refuses it (B)
    set_trio(h, 1, c, m_, f, fr)
    got = h.execute('pfPIx(1)'); nen += 1
    if abs(got[0] - float(en[0])) > 1e-14 or abs(got[1] - float(en[1])) > 1e-14: bad.append((c, m_, f, got, en))
check('A6 the paternity index: the numerator and the denominator of every one of the 21 rows of Lucy\'s Table 15.1, and %d random trios at loci '
      'of 2 to 6 alleles, against an enumeration of what each parent passes on (each allele with chance 1/2; an unrelated man allele b with chance '
      'p_b); the trios where the mother shares no allele with the child are left to the form, which refuses them' % nen, not bad, bad[:3])

# ---- A7 Lucy's paternity case, and Aitken and Taroni's (2004, Section 9.8: Penta D and vWA)
h.execute('pfEx(3)')
cpi = G(h, 'pfVPI')
at1 = 1 / (2 * Fr('0.206')); at2 = 1 / Fr('0.2274')
post = lambda prior, lr: prior * lr / (prior * lr + 1 - prior)
check('A7 Lucy\'s paternity case (Table 15.2, with his Table 14.3): PI = %.6f against the exact %.6f; and Aitken and Taroni\'s Penta D and vWA '
      '(2004, pp. 313-315): PI = %.4f and %.4f, together %.4f (printed "1.07" x 10 = 10.7), and with a chance before of 1/2 the chance after %.3f '
      'and then %.3f (printed 0.708 and 0.914)' % (cpi, float(pi_lucy), float(at1), float(at2), float(at1 * at2), float(post(Fr(1, 2), at1)),
                                                  float(post(Fr(1, 2), at1 * at2))),
      abs(cpi - float(pi_lucy)) < 1e-12 * float(pi_lucy) and abs(G(h, 'pfLPI') - lg(pi_lucy)) < 1e-12 and G(h, 'pfExc') == 0 and round(float(post(Fr(1, 2), at1)), 3) == 0.708
      and round(float(post(Fr(1, 2), at1 * at2)), 3) == 0.914 and round(float(at1 * at2), 1) == 10.7)

# ---- A8 Aitken and Taroni's Table 9.11 (p. 316): three of its columns are chances before; the column headed 0.1 matches odds before of 0.1
cols = {Fr(1, 2): ('0.708', '0.914'), Fr(1, 4): ('0.447', '0.781'), Fr(1, 100): ('0.024', '0.097')}
okc = all(round(float(post(pr, at1)), 3) == float(a) and round(float(post(pr, at1 * at2)), 3) == float(b) for pr, (a, b) in cols.items())
odds01 = Fr(1, 10) / (1 + Fr(1, 10))
check('A8 Aitken and Taroni\'s Table 9.11: the columns 0.5, 0.25 and 0.01 are the chances after for those chances before; the column headed 0.1 '
      'prints 0.195 and 0.516, which are the chances after for odds before of 0.1 (a chance of 1/11: %.3f, %.3f), not for a chance of 0.1 (%.3f, '
      '%.3f); ProfileLab\'s Chances page uses chances before (noted for the book)' % (float(post(odds01, at1)), float(post(odds01, at1 * at2)),
                                                                                     float(post(Fr(1, 10), at1)), float(post(Fr(1, 10), at1 * at2))),
      okc and round(float(post(odds01, at1)), 3) == 0.195 and round(float(post(odds01, at1 * at2)), 3) == 0.516)

# ---- A9 the chance after the evidence, as text, for every chance before on the Chances page and PIs from 1E-6 to 1E300
bad = []
for lpi in (-6, -2, -0.5, 0, 0.3, 1.78, 4, 7.47, 12, 50, 300):
    S(h, 'pfLPI', float(lpi)); S(h, 'pfExc', 0.0)
    for pr in (0.1, 0.25, 0.5, 0.75, 0.9):
        s_ = h.execute('pfAfterS(%s)' % pr)
        odds = mpmath.mpf(10) ** lpi * pr / (1 - pr); true = odds / (1 + odds)
        if s_ == '> 0.9999':
            if true < mpmath.mpf('0.99995'): bad.append((lpi, pr, s_))
        elif not close(s_, true): bad.append((lpi, pr, s_, float(true)))
S(h, 'pfExc', 1.0)
check('A9 the chance after the evidence (PI / (1 + PI) for odds of 1 to 1, and its kin for the chances 0.1 to 0.9 before) read back from its '
      'text to half a unit of its last digit, for PIs from 1E-6 to 1E300; "> 0.9999" only where four decimals would round it to 1; 0 when a locus '
      'excludes him', not bad and h.execute('pfAfterS(0.5)') == '0' and h.execute('pfCPIs()') == '0', bad[:4])

# ---- A10 a database search against mpmath at 50 digits
h = fresh()
S(h, 'pfDT', 1.0)
worst_p, worst_q, bad = 0, 0, []
for lp in (-30, -20, -15, -12, -9, -7, -6, -4.0001, -4, -3.9999, -3, -2, -1, math.log10(0.5)):
    for N in (1, 10, 1000, 100000, 1e7, 1.8e7, 1e9, 1e10):
        X = float(mpmath.mpf(10) ** -lp)
        S(h, 'pfDX', X); S(h, 'pfDN', float(N)); h.execute('pfDCalc()')
        p = 1 / mpmath.mpf(X)
        q = (1 - p) ** int(N); P = 1 - q
        e1 = abs(G(h, 'pfDP') - P) / P; worst_p = max(worst_p, e1)
        if q > mpmath.mpf('1e-300'): worst_q = max(worst_q, abs(G(h, 'pfDQ') - q) / q)
        s_ = h.execute('pfPr(pfDP)')
        if not (s_ == '> 0.9999' and P >= mpmath.mpf('0.99995')) and not close(s_, P): bad.append((lp, N, s_, float(P)))
        if abs(G(h, 'pfDE') / float(N * p) - 1) > 1e-12: bad.append(('E', lp, N))
check('A10 a database search: the chance of at least one match by coincidence, 1 - (1 - p)^N, and of none, (1 - p)^N, against mpmath at 50 '
      'digits for p from 1E-30 to 1/2 (both sides of the series\' edge at 1E-4) and N from 1 to 1E10 (112 cases): largest relative difference '
      '%.1e and %.1e; every text reads back to half a unit of its last digit, and N p is right' % (worst_p, worst_q),
      worst_p < 1e-7 and worst_q < 1e-7 and not bad, bad[:4])

# ---- A11 the two examples of a search that the books work
ex_ok = []
for X, N, wantE, wantP, wantX, wantNp in ((1e6, 10000, 0.01, mpmath.mpf(1) - (1 - mpmath.mpf('1e-6')) ** 10000, '1,000,000', '100.0'),
                                          (1e9, 100000, 0.0001, mpmath.mpf(1) - (1 - mpmath.mpf('1e-9')) ** 100000, '1,000,000,000', '10,000')):
    S(h, 'pfDX', X); S(h, 'pfDN', float(N)); h.execute('pfDCalc()')
    ex_ok.append(abs(G(h, 'pfDE') - wantE) < 1e-15 and close(h.execute('pfPr(pfDP)'), wantP) and h.execute('pfDXs()') == wantX
                 and h.execute('pfIn(pfDX / pfDN)') == wantNp)
check('A11 Aitken and Taroni\'s search (2004, p. 416: 1 in a million and 10,000 people, N p = 1/100, at least one match %s, 1 / (N p) = 100) '
      'and the Handbook\'s (2020, p. 331: 1 in a billion and 100,000 people, N p = 0.0001, at least one match %s, about 0.01%%, 1 / (N p) = 10,000); '
      'each typed X is written in full'
      % (mpmath.nstr(1 - (1 - mpmath.mpf('1e-6')) ** 10000, 4), mpmath.nstr(1 - (1 - mpmath.mpf('1e-9')) ** 100000, 4)), all(ex_ok), ex_ok)

# ---- A12 every text that a number becomes, read back
bad = []
for L in [x / 7 for x in range(-30, 120)] + [5.99999999, 6, 9.99999999, 10, 11.999, 12, 30.5, 99.6, 154.3]:
    v = 10.0 ** L
    s_ = h.execute('pfIn(%r)' % v)
    if not close(s_, mpmath.mpf(v)): bad.append(('In', L, s_))
    if 1e-4 <= v < 999999.5 and 'E' in s_: bad.append(('In full', L, s_))
    if (v >= 999999.5 or v < 1e-4) and 'E' not in s_: bad.append(('In E', L, s_))
    if v >= 1:
        s_ = h.execute('pfInS(%r)' % v)
        if not close(s_, mpmath.mpf(v)) or (v < 99999.5) == ('E' in s_): bad.append(('InS', L, s_))
# the ends of the two forms, and a tie, which is rounded up as ROUND rounds it
for f_, v, want in (('pfIn', 816501.640625, '816,502'), ('pfIn', 999999.4, '999,999'), ('pfIn', 999999.5, '1.00E6'),
                    ('pfIn', 9405207087.89, '9.41E9'), ('pfIn', 2735000, '2.74E6'), ('pfIn', 12345.5, '12,346'), ('pfIn', 0.04536, '0.04536'),
                    ('pfIn', 100, '100.0'), ('pfIn', 1.063e-10, '1.063E' + MINUS + '10'), ('pfInS', 886.52, '886.5'), ('pfInS', 99999.4, '99,999'),
                    ('pfInS', 99999.5, '1.00E5'), ('pfInS', 1234.5, '1,235')):
    got_ = h.execute('%s(%r)' % (f_, v))
    if got_ != want: bad.append((f_, v, got_, want))
# X of the search: a typed X in full up to 9,999,999,999, the profile's as pfIn writes it; and the form's offer, rounded as the page writes it
for dt, X, want in ((1, 2.5, '2.500'), (1, 1e6, '1,000,000'), (1, 1e9, '1,000,000,000'), (1, 9999999999, '9,999,999,999'), (1, 1e10, '1.00E10'),
                    (1, 1e30, '1.00E30'), (0, 816501.640625, '816,502'), (0, 9405207087.89, '9.41E9')):
    S(h, 'pfDT', float(dt)); S(h, 'pfDX', float(X))
    if h.execute('pfDXs()') != want: bad.append(('DXs', dt, X, h.execute('pfDXs()'), want))
for v, want in ((816501.640625, 816502), (999999.4, 999999), (999999.5, 1000000), (9405207087.89, 9410000000), (1.69e17, 1.69e17)):
    if h.execute('pfR3(%r)' % v) != want: bad.append(('XR', v, h.execute('pfR3(%r)' % v), want))
for v in (0.0001, 0.00146, 0.006, 0.0258, 0.25, 0.295322, 0.5, 0.9999, 1):
    s_ = h.execute('pfSig(%r, 3)' % v)
    if not close(s_, v): bad.append(('Sig', v, s_))
for k_ in range(-8, 31):
    s_ = h.execute('pfPow(%d)' % k_)
    if not close(s_, mpmath.mpf(10) ** k_): bad.append(('Pow', k_, s_))
for v in (1e-40, 3.2e-11, 0.00099, 0.00995, 0.0099999, 0.01, 0.5, 0.9837, 0.99994, 0.99995, 0.999999):
    s_ = h.execute('pfPr(%r)' % v)
    if v >= 0.99995: ok_ = s_ == '> 0.9999'
    else: ok_ = close(s_, v)
    if not ok_: bad.append(('Pr', v, s_))
check('A12 every text that a number becomes reads back to half a unit of its last digit: "1 in N" from 1E-4 to 1E154, written in full from '
      '0.0001 to below 1,000,000 and with a power of ten outside that (a locus\'s column: in full below 100,000), a tie rounded up as ROUND rounds '
      'it; a typed X in full up to 9,999,999,999 and the profile\'s X as "1 in N"; the form\'s offer rounded as the page writes it; frequencies '
      'with three significant digits, the chart\'s powers of ten from 1E-8 to 1E30, and chances (with "> 0.9999" only where four decimals would '
      'round to 1)', not bad, bad[:5])

# ---- A13 the made-up case of the most common alleles, in every group
bad = []
for gi, g in enumerate(GROUPS, 1):
    h = fresh(); S(h, 'pfGrp', float(gi)); h.execute('pfEx(4)')
    prodB, cpi_ = Fr(1), Fr(1)
    for li, l in enumerate(LOCI, 1):
        c = REC['counts'][l]; n = sum(c[g])
        al = [(a, k) for a, k in zip(c['alleles'], c[g]) if k > 0]
        top = sorted(range(len(al)), key=lambda i_: (-al[i_][1], i_))[:4]
        a1, a2, a3, a4 = (al[i_][0] for i_ in top)
        if (G(h, 'pfA1')[li - 1], G(h, 'pfA2')[li - 1]) != (min(a1, a2), max(a1, a2)) or (G(h, 'pfM1')[li - 1], G(h, 'pfM2')[li - 1]) != (min(a1, a3), max(a1, a3)) \
                or (G(h, 'pfF1')[li - 1], G(h, 'pfF2')[li - 1]) != (min(a2, a4), max(a2, a4)):
            bad.append((g, l))
        prodB *= bn(Fr(al[top[0]][1], n), Fr(al[top[1]][1], n), Fr(1, 100), False)
        cpi_ *= 1 / (2 * Fr(al[top[1]][1], n))
    if abs(G(h, 'pfLB') - lg(prodB)) > 1e-12 or abs(G(h, 'pfLPI') - lg(cpi_)) > 1e-12 or G(h, 'pfTh') != 0.01 \
            or abs(G(h, 'pfVB') / float(prodB) - 1) > 1e-12 or abs(G(h, 'pfVPI') / float(cpi_) - 1) > 1e-12: bad.append((g, 'totals'))
check('A13 the example "Common types, 20 loci" in each of the four groups: at every locus the four most common alleles (a tie going to the smaller '
      'allele), the profile a1 and a2, the child a1 and a2, the mother a1 and a3, the alleged father a2 and a4; the profile\'s chance with theta = 0.01 '
      'and the PI, 1 / (2 p(a2)) at each locus, against exact products', not bad, bad[:4])

# ---- A14 the ladder of database sizes, the finger on the chart, and the theta track
h = fresh()
lad = [h.execute('pfLad(%d)' % s_) for s_ in range(31)]
want = [m_ * 10 ** e_ for e_ in range(11) for m_ in (1, 2, 5)][:31]
nx = [h.execute('pfNx(%d)' % x) for x in range(28, 206)]
steps = []
for start, d, want_ in ((18000000, 1, 20000000), (18000000, -1, 10000000), (20000000, -1, 10000000), (20000000, 1, 50000000), (1, -1, 1),
                        (10000000000, 1, 10000000000), (3, 10, 30), (3, -10, 0.3), (12345, 1, 20000), (12345, -1, 10000)):
    S(h, 'pfDN', float(start)); h.execute('pfStepN(%d)' % d); steps.append(G(h, 'pfDN') == max(1, min(1e10, round(want_))))
check('A14 the ladder of database sizes is 1, 2, 5, 10 ... 1E10 (31 steps); a finger anywhere on the chart gives a step of that ladder; Left and '
      'Right step along it from a size on it or between two of its steps, Up and Down multiply and divide by 10, and N stays from 1 to 1E10',
      lad == want and all(v in want for v in nx) and nx[0] == 1 and nx[-1] == 1e10 and all(steps), (lad[:6], steps))
xt = [h.execute('pfXt(%s)' % (k_ / 100)) for k_ in range(11)]
check('A15 the theta track runs from column 32 (theta = 0) to 200 (theta = 0.1), a tick every 0.01 (%s)' % xt,
      xt[0] == 32 and xt[-1] == 200 and all(b - a in (16, 17) for a, b in zip(xt, xt[1:])))

# ---- A16 the calculator's 12 digits.  The harness counts in 16 digits; this is a model of the Prime's 12: Python's decimal module at 12
#         digits, each step in the order ProfileLab takes it.  It shows what the header says: the loci's chances multiplied keep at least 10
#         digits, and every number on the screen is the exact number's text, but where the exact number is a tie (26.775 shown with four
#         digits): 62/684 has no end as a decimal, so 12 digits make it 26.7749999999 or 26.7750000001, and the last digit, half a unit away
#         either way, is the one the calculator's digits give.  The logarithms added up, as the first files that the Virtual Calculator ran
#         did, keep as few as 9, and they give the 9,405,207,084 that it showed for 9,405,207,088 (verify/round33/vc_record.txt).
from decimal import localcontext, ROUND_HALF_UP  # noqa: E402


def d_commas(s):
    w, _, f = s.partition('.')
    if len(w) >= 4: w = '{:,}'.format(int(w))
    return w + ('.' + f if f else '')


def d_text(v, top):
    """pfIn (top 999999.5) or pfInS (top 99999.5) on a Decimal held to 12 digits"""
    def ev(x, n):
        k = x.adjusted(); m = x.scaleb(-k).quantize(Decimal(1).scaleb(1 - n), rounding=ROUND_HALF_UP)
        if m >= 10: m = (m / 10).quantize(Decimal(1).scaleb(1 - n), rounding=ROUND_HALF_UP); k += 1
        return '%sE%s' % (format(m, 'f'), str(k).replace('-', MINUS))
    if v < Decimal('0.0001'): return ev(v, 4)
    if v >= top: return ev(v, 3)
    d = max(0, 3 - v.adjusted())
    return d_commas(format(v.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP), 'f'))


def f_text(x, top):
    """the same text for an exact Fraction, rounded half up"""
    def kof(y):
        k = 0
        while Fr(10) ** k > y: k -= 1
        while Fr(10) ** (k + 1) <= y: k += 1
        return k
    def ev(y, n):
        k = kof(y); m = math.floor(y / Fr(10) ** k * 10 ** (n - 1) + Fr(1, 2))
        if m >= 10 ** n: m //= 10; k += 1
        ds = str(m)
        return '%s.%sE%s' % (ds[0], ds[1:], str(k).replace('-', MINUS))
    if x < Fr(1, 10000): return ev(x, 4)
    if x >= top: return ev(x, 3)
    d = max(0, 3 - kof(x)); m = math.floor(x * 10 ** d + Fr(1, 2)); ds = str(m).rjust(d + 1, '0')
    return d_commas(ds[:-d] + '.' + ds[-d:] if d else ds)


TOP, TOPS = Fr(9999995, 10), Fr(999995, 10)


def d12(prof, th):
    """prof: [(p, q, homozygote)], each p and q held to 12 digits; returns each locus's chance and their product, worked and held to 12
    digits as pfGt and pfCalc work them, and the sum of their logarithms as the first files added them up"""
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        t = Decimal(th); one, two, three = Decimal(1), Decimal(2), Decimal(3)
        gtD = (one + t) * (one + two * t)
        xs, P, L = [], Decimal(1), Decimal(0)
        for p, q, hom in prof:
            v = one - t
            x = ((two * t + v * p) * (three * t + v * p)) / gtD if hom else ((two * (t + v * p)) * (t + v * q)) / gtD
            xs.append(x); P = P * x; L = L + x.log10()
        return xs, P, L


def exact(prof_f, th):
    t = Fr(th); xs, P = [], Fr(1)
    for p, q, hom in prof_f:
        x = bn(p, q, t, hom); xs.append(x); P *= x
    return xs, P


# the tour's screen: "Common types, 20 loci" (African American), theta = 0.049, N = 18,000,000
h = fresh(); h.execute('pfEx(4)'); h.execute('pfSetT(0.049)')
ca = REC['counts']; prof12, proff = [], []
for li, l in enumerate(LOCI, 1):
    c = ca[l]; n = sum(c['AfAm']); k1 = c['AfAm'][c['alleles'].index(G(h, 'pfA1')[li - 1])]; k2 = c['AfAm'][c['alleles'].index(G(h, 'pfA2')[li - 1])]
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        prof12.append((Decimal(k1) / Decimal(n), Decimal(k2) / Decimal(n), G(h, 'pfA1')[li - 1] == G(h, 'pfA2')[li - 1]))
    proff.append((Fr(k1, n), Fr(k2, n), G(h, 'pfA1')[li - 1] == G(h, 'pfA2')[li - 1]))
xs, P, L = d12(prof12, '0.049'); xf, Pf = exact(proff, '0.049')
with localcontext() as ctx:
    ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
    old = d_commas(format((Decimal(10) ** (-(L + Decimal(18000000).log10()))).quantize(Decimal(1), rounding=ROUND_HALF_UP), 'f'))
    new = d_text(Decimal(1) / P / Decimal(18000000), Decimal('999999.5'))
tour = (old, d_commas(str(math.floor(1 / (Pf * 18000000) + Fr(1, 2)))), new, f_text(1 / (Pf * 18000000), TOP), h.execute('pfIn(pfDX / pfDN)'))
# random profiles: the four groups, 1 to 20 loci, theta from 0 to 0.1; N from the ladder and the FBI's 18,000,000; and an X typed with N
rnd = random.Random(16); nprof, diff, ties, worst_v, worst_l, ntext = 3000, [], [], 0.0, 0.0, 0
ladder = [h.execute('pfLad(%d)' % s_) for s_ in range(31)] + [18000000]
for trial in range(nprof):
    g = GROUPS[rnd.randrange(4)]; th_ = '%g' % (rnd.randrange(0, 101) / 1000)
    p12, pf_ = [], []
    sorted_loci = sorted(rnd.sample(range(20), rnd.choice([rnd.randint(1, 20), 20])))
    for li in sorted_loci:
        c = ca[LOCI[li]]; cnt = c[g]; n = sum(cnt); idx = [i for i, v in enumerate(cnt) if v > 0]
        i1, i2 = rnd.choices(idx, [cnt[i] for i in idx], k=2)
        with localcontext() as ctx:
            ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
            p12.append((Decimal(cnt[i1]) / Decimal(n), Decimal(cnt[i2]) / Decimal(n), i1 == i2))
        pf_.append((Fr(cnt[i1], n), Fr(cnt[i2], n), i1 == i2))
    xs, P, L = d12(p12, th_); xf, Pf = exact(pf_, th_); N = int(rnd.choice(ladder))
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        X = Decimal(1) / P; XL = Decimal(10) ** (-L)
    worst_v = max(worst_v, abs(float(Fr(X) * Pf) - 1)); worst_l = max(worst_l, abs(float(Fr(XL) * Pf) - 1))
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        pairs = [('1 in', d_text(X, Decimal('999999.5')), 1 / Pf, TOP), ('1/(N p)', d_text(X / Decimal(N), Decimal('999999.5')), 1 / (Pf * N), TOP),
                 ('N p', d_text(Decimal(N) / X, Decimal('999999.5')), Pf * N, TOP)]
        pairs += [('locus', d_text(Decimal(1) / x, Decimal('99999.5')), 1 / x_, TOPS) for x, x_ in zip(xs, xf)]
        Xt = rnd.choice([rnd.randint(2, 10 ** rnd.randint(1, 12)), 10 ** rnd.randint(1, 12), rnd.randint(2, 999) * 10 ** rnd.randint(0, 9)])
        pairs += [('X / N', d_text(Decimal(Xt) / Decimal(N), Decimal('999999.5')), Fr(Xt, N), TOP)]
    ntext += len(pairs)
    for k_, a_, ex_, top_ in pairs:
        b_ = f_text(ex_, top_)
        if a_ == b_: continue
        # a tie: the text is exactly half a unit of its last digit from the exact number
        m_ = NUMRE.match(a_.replace(',', '').replace(MINUS, '-'))
        dec_ = len(m_.group(2).split('.')[1]) if '.' in m_.group(2) else 0
        v_ = Fr(m_.group(2)) * Fr(10) ** int(m_.group(3) or 0); ulp_ = Fr(10) ** (int(m_.group(3) or 0) - dec_)
        (ties if abs(v_ - ex_) == ulp_ / 2 else diff).append((k_, a_, b_, th_, N, g, float(ex_)))
check('A16 the calculator\'s 12 digits, in a model (Python\'s decimal module at 12 digits, each step in ProfileLab\'s order): on the tour\'s '
      'screen (Common types, African American, theta = 0.049, N = 18,000,000) the logarithms added up give 1 / (N p) = %s, as the Virtual '
      'Calculator showed, where the exact number is %s, and the chances multiplied give %s, the exact number\'s %s and the harness\'s %s; over %d '
      'random profiles the chances multiplied are within %.1e of the exact product (at least 10 digits: the header\'s claim), and the logarithms '
      'added up within %.1e (as few as 9); and every one of %s texts (each profile\'s 1 in N, 1 / (N p), N p, each locus\'s 1 in N, and a typed X '
      'over N) is the exact number\'s text, but %d where the exact number is a tie, half a unit from the text either way (%s)'
      % (tour + (nprof, worst_v, worst_l, format(ntext, ','), len(ties), '; '.join('a %s of %s shown %s, at theta = %s' % (t_[0], t_[6], t_[1], t_[3]) for t_ in ties[:3]))),
      tour[0] == '9,405,207,084' and tour[1] == '9,405,207,088' and tour[2] == tour[3] == tour[4] == '9.41E9' and worst_v < 1e-10
      and 1e-10 < worst_l < 1e-8 and not diff and len(ties) <= 3, (tour, worst_v, worst_l, diff[:4], ties[:4]))

# ================================================================ B. behaviour
print('=== B. behaviour')
# ---- B1 the start, the first chart, the end
h, res, err = run()
pw = last(h, 'pfWelcome'); pp = last(h, 'pfDrawP')
vals = G(h, 'PF_VALS')
check('B1 the opening page, then Lucy\'s stain from Turkey (TPOX 6, 9; vWA 17, 17; TH01 9, 9.3) with theta = 0: 1 in 816,502 both ways and '
      'LR = 816,502, TPOX picked; Esc ends it and returns %r; PF_VALS holds the six numbers' % res,
      err is None and pw is not None and 'ProfileLab' in alltext(pw) and one(pp, 206, 26) == 'Turkey' and one(pp, 206, 38) == 'Lucy, Table 14.3' and one(pp, 206, 78) == '1 in 816,502'
      and one(pp, 206, 104) == '1 in 816,502' and one(pp, 206, 118) == 'LR = 816,502' and one(pp, 206, 140) == 'Locus 2: TPOX'
      and res == 'ProfileLab: 1 in 816,502 with θ = 0; see PF_VALS' and len(vals) == 6 and abs(vals[2] - float(1 / lucy0)) < 1e-6
      and abs(vals[4] - float(pi_lucy)) < 1e-9, (res, vals))

# ---- B2 theta: the keys, their ends, the drag, the form
def th(h): return G(h, 'pfTh')
h, res, err = run(lambda h: h.press('Right', 'Right', 'Right', 'Up', 'Down', 'Down', 'Left'))
notes = [one(p, 6, 193) for p in pages(h, 'pfDrawP')]
ok2 = err is None and abs(th(h)) < 1e-12 and 'θ is already at the end of its track,' in notes
h, res, err = run(lambda h: h.press(*(['Up'] * 11)))
ok2 &= err is None and abs(th(h) - 0.1) < 1e-12 and one(last(h, 'pfDrawP'), 6, 193) == 'θ is already at the end of its track,'
h, res, err = run(lambda h: h.drag([(32 + 168 * 0.03 / 0.1, 170), (32 + 168 * 0.05 / 0.1, 172), (32 + 168 * 0.031 / 0.1, 169)]))
ok2 &= err is None and abs(th(h) - 0.031) < 1e-12 and one(last(h, 'pfDrawP'), 206, 52) == 'θ = 0.031'
lp3 = last(h, 'pfDrawP')
ok2 &= one(lp3, 206, 104) != '1 in 816,502' and one(lp3, 206, 78) == '1 in 816,502'
h, res, err = run(lambda h: (h.tap(*K3).answer(CANCEL), h.tap(*K3).answer({'ftV': -0.01}), h.tap(*K3).answer({'ftV': 0.2}), h.tap(*K3).answer({'ftV': 0.0375})))
ok2 &= err is None and abs(th(h) - 0.0375) < 1e-12 and boxes(h) == ['θ must be from 0 to 0.1, so nothing was changed.'] * 2 \
    and one(last(h, 'pfDrawP'), 206, 52) == 'θ = 0.0375'
h, res, err = run(lambda h: h.tap(230, 55).answer({'ftV': 0.03}))
ok2 &= err is None and abs(th(h) - 0.03) < 1e-12 and one(last(h, 'pfDrawP'), 206, 104) == '1 in 39,799'
check('B2 theta: Right, Up and Down step by 0.001 and 0.01, and at either end of the track a note says so; a drag along the track takes theta to '
      'the finger (0.031) and the blue numbers change while the gray ones stay; the form\'s Cancel changes nothing, -0.01 and 0.2 are refused, '
      '0.0375 is taken and shown as typed; a tap on the theta line of the panel opens the form, and 0.03 gives Lucy\'s 1 in 39,799', ok2)

# ---- B3 a tap on a bar picks its locus
picked = []
for x, want in ((40, 'Locus 1: TH01'), (120, 'Locus 2: TPOX'), (190, 'Locus 3: vWA')):
    h, res, err = run(lambda h, x=x: h.tap(x, 100))
    picked.append(err is None and one(last(h, 'pfDrawP'), 206, 140) == want)
h, res, err = run(lambda h: h.tap(190, 100))
pv = last(h, 'pfDrawP')
check('B3 a tap on each of the three bars picks its locus (TH01, TPOX, vWA), and the panel shows its alleles, how common they are as Lucy prints '
      'them, and its 1 in N (vWA 17, 17: 0.3 twice, 1 in 11.11)', all(picked) and one(pv, 206, 152) == '17, 17' and one(pv, 206, 164) == '0.3 twice'
      and one(pv, 206, 176) == '1 in 11.11', picked)

# ---- B4 the Locus key: choose alleles, type them, take a locus out, add one
ok4 = []
h0 = run()[0]; st0 = state(h0)
h, res, err = run(lambda h: h.tap(*K1).choose(0)); ok4.append(err is None and state(h) == st0)
h, res, err = run(lambda h: h.tap(*K1).choose(1, 0)); ok4.append(err is None and state(h) == st0)
h, res, err = run(lambda h: h.tap(*K1).choose(1, 3, 0)); ok4.append(err is None and state(h) == st0)
h, res, err = run(lambda h: h.tap(*K1).choose(1, 5, 2))      # TPOX: 11 then 8
pa = last(h, 'pfDrawP')
ok4.append(err is None and one(pa, 206, 152) == '8, 11' and one(pa, 206, 164) == '0.506, 0.294'
           and close(one(pa, 206, 176).replace('1 in ', ''), 1 / (2 * Fr('0.506') * Fr('0.294'))))
items_tpox = [c_.items for c_ in h.chooses if c_.title == 'TPOX: the first allele'][0]
ok4.append(items_tpox == ['6: 0.006', '8: 0.506', '9: 0.094', '10: 0.063', '11: 0.294', '12: 0.038'])
form = lambda **kw: dict({'flA': 10, 'flB': 11, 'flP': 0.1, 'flQ': 0.2}, **kw)
h, res, err = run(lambda h: (h.tap(*K1).choose(2).answer(CANCEL), h.tap(*K1).choose(2).answer(form(flA=9.25)), h.tap(*K1).choose(2).answer(form(flB=100)),
                             h.tap(*K1).choose(2).answer(form(flP=0)), h.tap(*K1).choose(2).answer(form(flQ=1.5)),
                             h.tap(*K1).choose(2).answer(form(flA=12, flB=12, flP=0.2, flQ=0.3)), h.tap(*K1).choose(2).answer(form(flP=0.6, flQ=0.5))))
ok4.append(err is None and state(h) == st0 and boxes(h) == [
    'An allele is a number of repeats from 1 to 99, with at most one decimal, such as 9 or 9.3, so nothing was changed.'] * 2 + [
    'Each frequency must be from 0.0001 to 1, so nothing was changed.'] * 2 + [
    'The two alleles are the same, so their two frequencies must be the same too.  Nothing was changed.',
    'Two different alleles cannot be more common together than all the alleles, so their frequencies must add up to 1 or less.  Nothing was changed.'])
h, res, err = run(lambda h: h.tap(*K1).choose(2).answer(form(flA=11.3, flB=7, flP=0.0123, flQ=0.4)))
pt = last(h, 'pfDrawP')
ok4.append(err is None and one(pt, 206, 152) == '7, 11.3  typed' and one(pt, 206, 164) == '0.4, 0.0123')
h, res, err = run(lambda h: (h.tap(*K1).choose(3), h.tap(*K1).choose(3), h.tap(*K1).choose(3)))
ok4.append(err is None and G(h, 'pfN') == 1 and boxes(h) == ['A profile needs at least one locus, so vWA was not taken out.'])
h, res, err = run(lambda h: (h.tap(*K1).choose(4, 0), h.tap(*K1).choose(4, 'CSF1PO').answer(form())))
ok4.append(err is None and G(h, 'pfN') == 4 and G(h, 'pfOn')[0] == 1 and G(h, 'pfPT')[0] == 1)
h, res, err = run(lambda h: (h.tap(*K1).choose(1, 1, 1)))
ok4.append(err is None and one(last(h, 'pfDrawP'), 206, 164) == '0.006 twice')
h, res, err = run(lambda h: (h.press('Enter').choose(5, 4), h.tap(*K1).choose(4)))
ok4.append(err is None and boxes(h) == ['The profile already has all 20 loci, so there is none to add.'])
h, res, err = run(lambda h: (h.tap(*K1).choose(4, 'CSF1PO').answer(CANCEL), h.tap(*K1).choose(1)))
check('B4 the Locus key: Esc at its menu and at either allele\'s list changes nothing; the first and second allele chosen from Lucy\'s table '
      '(TPOX 11 then 8 shows 8, 11 and 0.506, 0.294); the type form\'s Cancel and its six refusals change nothing; typed alleles are put in order with '
      'their frequencies and marked "typed"; a locus can be taken out down to the last one, which is refused; Add lists the loci that are not in the '
      'profile, and a locus that Lucy\'s table lacks goes to the type form; with all 20 loci Add is refused; the same allele twice is shown "twice"',
      all(ok4) and err is None, ok4)

# ---- B5 the Group key: Esc, a change that a missing allele refuses, a change that works, and typed loci kept
ok5 = []
h, res, err = run(lambda h: h.tap(*K2).choose(0)); ok5.append(err is None and state(h) == st0)
h, res, err = run(lambda h: h.tap(*K2).choose(2))
ok5.append(err is None and state(h) == st0 and boxes(h) == ['Allele 6 at TPOX is not in NIST\'s table of Asian people.  So the group was not changed.'])
h, res, err = run(lambda h: h.tap(*K2).choose(1))
pg = last(h, 'pfDrawP'); ca = REC['counts']
p6 = Fr(ca['TPOX']['AfAm'][ca['TPOX']['alleles'].index(6)], sum(ca['TPOX']['AfAm']))
ok5.append(err is None and G(h, 'pfGrp') == 1 and one(pg, 206, 26) == 'African American' and one(pg, 206, 38) == '342 people, NIST'
           and abs(G(h, 'pfP1')[3] - float(p6)) < 1e-15 and one(pg, 206, 164) == h.execute('pfSig(%r, 3)' % float(p6)) + ', ' + h.execute('pfSig(%r, 3)' % G(h, 'pfP2')[3]))
h, res, err = run(lambda h: (h.tap(*K1).choose(2).answer(form(flA=6, flB=9, flP=0.006, flQ=0.094)), h.tap(*K2).choose(2)))
ok5.append(err is None and G(h, 'pfGrp') == 5 and 'Allele' in boxes(h)[0])
h, res, err = run(lambda h: (h.tap(*K2).choose(1), h.tap(*K1).choose(2).answer(form(flA=6, flB=9, flP=0.25, flQ=0.25)), h.tap(*K2).choose(3)))
ok5.append(err is None and G(h, 'pfGrp') == 3 and G(h, 'pfP1')[3] == 0.25 and G(h, 'pfPT')[3] == 1)
check('B5 the Group key: Esc changes nothing; Asian is refused because NIST counted no allele 6 at TPOX among its Asian people, and the box names it; '
      'African American is taken, every allele is looked up again (TPOX 6 is 61 of 682), and the panel names the group and its 342 people; a locus '
      'whose frequencies were typed keeps them through a change of group', all(ok5), ok5)

# ---- B6 paternity: the page, its keys, the forms, an exclusion, the chances
ok6 = []
h, res, err = run(lambda h: h.tap(*K4))
pq = last(h, 'pfDrawQ')
ok6.append(err is None and one(pq, 206, 66) == '60.31' and one(pq, 206, 98) == 'is 1/2, after: 0.9837' and one(pq, 206, 118) == 'Locus 2: TPOX'
           and one(pq, 206, 130) == 'child 6, 9' and one(pq, 206, 142) == 'mother 6, 12' and one(pq, 206, 154) == 'alleged father:'
           and one(pq, 206, 166) == '8, 9' and one(pq, 206, 180) == 'PI = 5.319')
h, res, err = run(lambda h: (h.tap(*K4), h.press('Left'), h.press('Left'), h.press('Right'), h.press('Right'), h.press('Right'), h.tap(40, 70)))
ok6.append(err is None and [one(p, 206, 118) for p in pages(h, 'pfDrawQ')][1:] == ['Locus 1: TH01', 'Locus 1: TH01', 'Locus 2: TPOX', 'Locus 3: vWA', 'Locus 3: vWA', 'Locus 1: TH01'])
trio = lambda **kw: dict({'fqC1': 6, 'fqC2': 9, 'fqM1': 6, 'fqM2': 12, 'fqF1': 8, 'fqF2': 9}, **kw)
h0 = run(lambda h: h.tap(*K4))[0]; sq0 = state(h0)
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K1).choose(0), h.tap(*K1).choose(1).answer(CANCEL), h.tap(*K1).choose(1).answer(trio(fqF2=0.5)),
                             h.tap(*K1).choose(1).answer(trio(fqM1=10, fqM2=11)), h.tap(*K1).choose(1).answer(trio(fqC1=7, fqM1=7))))
ok6.append(err is None and state(h) == sq0 and boxes(h) == [
    'An allele is a number of repeats from 1 to 99, with at most one decimal, such as 9 or 9.3, so nothing was changed.',
    'The mother has neither of the child\'s alleles at TPOX, so she cannot be the child\'s mother as typed.  Nothing was changed.',
    'Allele 7 at TPOX is not in Lucy\'s Table 14.3.  So its frequency is not known, and nothing was changed.'])
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K1).choose(1).answer(trio(fqF1=10, fqF2=11))))
px_ = last(h, 'pfDrawQ')
ok6.append(err is None and G(h, 'pfExc') == 1 and one(px_, 206, 66) == '0' and one(px_, 206, 86) == 'He is excluded.'
           and one(px_, 206, 180) == 'PI = 0: he lacks the' and G(h, 'PF_VALS')[4] == 0)
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K1).choose(2), h.tap(*K1).choose(2), h.tap(*K1).choose(2)))
ok6.append(err is None and G(h, 'pfQN') == 1 and boxes(h)[-1].endswith('was not taken out.'))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K1).choose(3, 0), h.tap(*K1).choose(3, 'CSF1PO')))
ok6.append(err is None and G(h, 'pfQN') == 3 and boxes(h) == [
    "Lucy's Table 14.3 has only TPOX, vWA, and TH01, so nothing was changed.  A trio at CSF1PO needs one of NIST's groups (the Group key)."])
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K2).choose(1), h.tap(*K1).choose(3, 'CSF1PO').answer({})))
ok6.append(err is None and G(h, 'pfQN') == 4 and G(h, 'pfQOn')[0] == 1)
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K3)))
pc = drawn(h, 'The chance that he is the father')[-1]
rows_ = [one(pc, 116, 74 + 13 * i_) for i_ in range(1, 6)]
nots_ = [one(pc, 212, 74 + 13 * i_) for i_ in range(1, 6)]
ok6.append(err is None and [one(pc, 20, 74 + 13 * i_) for i_ in range(1, 6)] == ['0.1', '0.25', '0.5', '0.75', '0.9']
           and all(close(r_, post(Fr(pr), pi_lucy)) for r_, pr in zip(rows_, ('0.1', '0.25', '0.5', '0.75', '0.9')))
           and all(close(r_, 1 - post(Fr(pr), pi_lucy)) for r_, pr in zip(nots_, ('0.1', '0.25', '0.5', '0.75', '0.9'))))
# the chances for a PI of 29 million (the made-up case at 20 loci): the chance after prints "> 0.9999", and the chance that he is
# not the father shows what is left of it
h, res, err = run(lambda h: (h.press('Enter').choose(5, 4), h.tap(*K4), h.tap(*K3)))
pc = drawn(h, 'The chance that he is the father')[-1]
cpi20 = mpmath.mpf(G(h, 'pfVPI'))
nots_ = [one(pc, 212, 74 + 13 * i_) for i_ in range(1, 6)]
ok6.append(err is None and all(one(pc, 116, 74 + 13 * i_) == '> 0.9999' for i_ in range(1, 6))
           and all(close(n_, (1 - pr) / (pr * cpi20 + 1 - pr)) for n_, pr in zip(nots_, (mpmath.mpf('0.1'), mpmath.mpf('0.25'), mpmath.mpf('0.5'), mpmath.mpf('0.75'), mpmath.mpf('0.9')))))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K4), h.tap(*K4), h.tap(*K5), h.press('Esc')))
ok6.append(err is None and [p.func for p in h.pages if p.func.startswith('pfDraw')] == ['pfDrawP', 'pfDrawQ', 'pfDrawP', 'pfDrawQ', 'pfDrawD', 'pfDrawP'])
check('B6 paternity: the page shows Lucy\'s case (PI = 60.31, and 0.9837 after a chance of 1/2 before; TPOX 6, 9 with 6, 12 and 8, 9, PI = 5.319); '
      'Left, Right and a tap pick a locus; the Trio menu\'s Esc, the form\'s Cancel and its three refusals (an allele that is not one, a mother who '
      'has neither of the child\'s alleles, a child\'s allele that the table lacks) change nothing; an alleged father without the father\'s allele '
      'is excluded (PI = 0, and "He is excluded."); a locus can be taken out down to the last one; Add refuses a locus that Lucy\'s table lacks and, '
      'with a NIST group, starts a trio from the group\'s alleles; the Chance key\'s page gives the chance after for 0.1 to 0.9 before, and the chance '
      'that he is not the father, which shows what is left when the first prints "> 0.9999"; Profile, Search and '
      'Esc move between the pages', all(ok6), ok6)

# ---- B7 a database search: the page, the forms, the keys, the drag
ok7 = []
h, res, err = run(lambda h: h.tap(*K5))
pd = last(h, 'pfDrawD')
ok7.append(err is None and one(pd, 206, 38) == '816,502' and one(pd, 206, 50) == '(the profile, θ)' and one(pd, 206, 64) == 'N = 18,000,000'
           and close(one(pd, 206, 90), 18000000 / (1 / lucy0)) and one(pd, 206, 116) == '> 0.9999')
h0 = run(lambda h: h.tap(*K5))[0]; sd0 = state(h0)
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K1).answer(CANCEL), h.tap(*K1).answer({'fdV': 1}), h.tap(*K1).answer({'fdV': 1e31}),
                             h.tap(*K2).answer(CANCEL), h.tap(*K2).answer({'fnV': 0}), h.tap(*K2).answer({'fnV': 1e11}), h.tap(*K2).answer({'fnV': 2.5})))
ok7.append(err is None and state(h) == sd0 and boxes(h) == ['X must be from 2 to 1E30, so nothing was changed.'] * 2
           + ['N must be a whole number from 1 to 10,000,000,000, so nothing was changed.'] * 3)
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K1).answer({'fdV': 1000000}), h.tap(*K2).answer({'fnV': 10000})))
pd = last(h, 'pfDrawD')
ok7.append(err is None and one(pd, 206, 38) == '1,000,000' and one(pd, 206, 50) == '(typed)' and one(pd, 206, 64) == 'N = 10,000'
           and one(pd, 206, 90) == '0.01000' and one(pd, 206, 116) == '0.00995' and one(pd, 206, 142) == '100.0' and one(pd, 206, 168) == '1/p = 1,000,000')
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K1).answer({'fdV': 1000000}), h.tap(*K3)))
ok7.append(err is None and G(h, 'pfDT') == 0 and one(last(h, 'pfDrawD'), 206, 50) == '(the profile, θ)'
           and one(last(h, 'pfDrawD'), 6, 193) == 'p is the profile\'s chance with θ again.')
h, res, err = run(lambda h: (h.tap(*K5), h.press('Right'), h.press('Left'), h.press('Left'), h.press('Up'), h.press('Down')))
ok7.append(err is None and G(h, 'pfDN') == 5000000.0 and [one(p, 206, 64) for p in pages(h, 'pfDrawD')] ==
           ['N = 18,000,000', 'N = 20,000,000', 'N = 10,000,000', 'N = 5,000,000', 'N = 50,000,000', 'N = 5,000,000'])
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K2).answer({'fnV': 1}), h.press('Left'), h.press('Down'), h.tap(*K2).answer({'fnV': 10000000000}),
                             h.press('Right'), h.press('Up')))
notes7 = [one(p, 6, 193) for p in pages(h, 'pfDrawD')]
ok7.append(err is None and 'N runs from 1 to 10,000,000,000.' in notes7 and 'N is at its end, 1 person.' in notes7
           and 'N is at its end, 10,000,000,000.' in notes7)
h, res, err = run(lambda h: (h.tap(*K5), h.drag([(40, 100), (100, 100), (140, 90)])))
ok7.append(err is None and G(h, 'pfDN') == h0.execute('pfNx(140)') if h0 else False)
h, res, err = run(lambda h: (h.tap(*K5), h.tap(230, 40).answer({'fdV': 50}), h.tap(230, 66).answer({'fnV': 7})))
ok7.append(err is None and G(h, 'pfDX') == 50 and G(h, 'pfDN') == 7)
# a profile of 1 in 20,412,541 (Lucy's stain and CSF1PO 10, 11 typed at 0.1 and 0.2): the panels write 2.04E7, and the form offers 20,400,000
h, res, err = run(lambda h: (h.tap(*K1).choose(4, 'CSF1PO').answer(form()), h.tap(*K5), h.tap(*K1).answer(CANCEL)))
x7 = 1 / (lucy0 * 2 * Fr(1, 10) * Fr(2, 10)); pd = last(h, 'pfDrawD')
ok7.append(err is None and one(last(h, 'pfDrawP'), 206, 104) == '1 in 2.04E7' and one(pd, 206, 38) == '2.04E7' and one(pd, 206, 168) == '1/p = 2.04E7'
           and h.inputs[-1].before == {'fdV': 20400000} and close(one(pd, 206, 142), x7 / 18000000) and close(one(pd, 206, 90), 18000000 / x7))
h, res, err = run(lambda h: (h.press('Enter').choose(5, 4), h.tap(*K5)))
pflat = last(h, 'pfDrawD')
ok7.append(err is None and one(pflat, 37, 40) == 'The blue curve stays on 0: even' and one(pflat, 37, 52) == '1E10 people give a chance of')
check('B7 a database search: the page starts with the profile\'s chance and N = 18,000,000 (N p = 22.05, at least one match "> 0.9999"); the two '
      'forms\' Cancels and five refusals change nothing; typed values are taken (1 in 1,000,000 and 10,000 people: N p = 0.01, at least one 0.00995, '
      '1/(N p) = 100); Prof. p goes back to the profile\'s chance and says so; Left and Right step along 1, 2, 5, 10 ..., Up and Down by ten, and at '
      'either end a note says so; a drag takes N to the finger; taps on the panel open the forms; a profile of 1 in 20,412,541 is written 2.04E7, '
      'and the form offers 20,400,000; a profile too rare for the chart gets a note',
      all(ok7), ok7)

# ---- B8 the menu, the examples, every number, help, quitting
ok8 = []
h, res, err = run(lambda h: (h.press('Enter').choose(0), h.press('Enter').choose(2), h.press('Enter').choose(3), h.press('Enter').choose(1)))
ok8.append(err is None and [p.func for p in h.pages if p.func.startswith('pfDraw')] == ['pfDrawP', 'pfDrawP', 'pfDrawQ', 'pfDrawD', 'pfDrawP'])
h, res, err = run(lambda h: h.press('Enter').choose(7))
ok8.append(err is None and res.startswith('ProfileLab: 1 in') and len(pages(h, 'pfDrawP')) == 1)
# the page that each example opens is the one drawn after the menu (the harness's Esc then goes back to the profile)
for exn, (pg_, grp, thv) in enumerate([('pfDrawP', 5, 0), ('pfDrawP', 5, 0.03), ('pfDrawQ', 5, 0), ('pfDrawP', 1, 0.01), ('pfDrawD', 5, 0),
                                        ('pfDrawD', 5, 0), ('pfDrawD', 5, 0)], 1):
    h, res, err = run(lambda h, e=exn: h.press('Enter').choose(5, e))
    drawn_ = [p.func for p in h.pages if p.func.startswith('pfDraw')]
    ok8.append(err is None and drawn_[1] == pg_ and G(h, 'pfGrp') == grp and abs(G(h, 'pfTh') - thv) < 1e-12)
h, res, err = run(lambda h: h.press('Enter').choose(5, 0)); ok8.append(err is None and state(h) == st0)
h, res, err = run(lambda h: (h.press('Enter').choose(5, 2), h.press('Enter').choose(5, 7)))
pd = last(h, 'pfDrawD'); ok8.append(err is None and one(pd, 206, 38) == '39,799' and one(pd, 206, 64) == 'N = 18,000,000')
h, res, err = run(lambda h: (h.press('Enter').choose(5, 6)))
pd = last(h, 'pfDrawD'); ok8.append(err is None and one(pd, 206, 38) == '1,000,000,000' and one(pd, 206, 90) == '0.0001000' and one(pd, 206, 116) == '1.00E' + MINUS + '4')
check('B8 the menu: Esc, each page, Quit (which returns the summary); each of the seven examples loads its page, group and theta, and the menu\'s '
      'Esc changes nothing; Lucy\'s stain with theta = 0.03 searched against 18,000,000 people; the Handbook\'s search (1 in a billion, 100,000 '
      'people: N p = 0.0001000 and at least one match 1.00E-4, about 0.01%)', all(ok8), ok8)
ok9 = []
h, res, err = run(lambda h: (h.press('Enter').choose(6), h.press(*(['Enter'] * 7))))
hp_ = drawn(h, 'ProfileLab help')
ok9.append(err is None and len(hp_) == 8)
for k_ in range(1, 8):
    h, res, err = run(lambda h, k_=k_: (h.press('Enter').choose(6), h.press(*(['Enter'] * (k_ - 1))), h.press('Esc')))
    ok9.append(err is None and len(drawn(h, 'ProfileLab help')) == k_)
h, res, err = run(lambda h: (h.press('Enter').choose(4), h.press('Enter', 'Enter')))
sh_ = drawn(h, 'Every number:')
ok9.append(err is None and len(sh_) == 3)
h, res, err = run(lambda h: (h.press('Enter').choose(5, 4), h.press('Enter').choose(4), h.press(*(['Enter'] * 4))))
sh_ = drawn(h, 'Every number:')
ok9.append(err is None and len(sh_) == 5 and alltext(sh_[0])[2:7] == ['Locus', 'Alleles', 'Frequencies', 'Rule: 1 in', 'θ: 1 in'])
for k_ in range(1, 5):
    h, res, err = run(lambda h, k_=k_: (h.press('Enter').choose(5, 4), h.press('Enter').choose(4), h.press(*(['Enter'] * (k_ - 1))), h.press('Esc')))
    ok9.append(err is None and len(drawn(h, 'Every number:')) == k_)
check('B9 help has eight pages, and Esc on any of the first seven goes back to the chart; Show every number has one page of the profile, one of '
      'paternity and one of the search for Lucy\'s case, and two of the profile and two of paternity for 20 loci, with Esc on any page going back',
      all(ok9), ok9)
# the numbers on the pages of every number, read back
h, res, err = run(lambda h: (h.press('Enter').choose(5, 4), h.press('Enter').choose(4), h.press('Enter')))
sh_ = drawn(h, 'Every number:')
okn = []
for pg in sh_[:2]:
    for t in pg.texts:
        if t.x == 214 and t.y > 41 and t.y < 186:
            L = [l for l in range(1, 21) if one(pg, 12, t.y) == LOCI[l - 1]][0]
            okn.append(close(t.text, mpmath.mpf(10) ** -G(h, 'pfHW')[L - 1]))
        if t.x == 264 and t.y > 41 and t.y < 186:
            L = [l for l in range(1, 21) if one(pg, 12, t.y) == LOCI[l - 1]][0]
            okn.append(close(t.text, mpmath.mpf(10) ** -G(h, 'pfBN')[L - 1]))
check('B10 the pages of every number for 20 loci: each locus\'s 1 in N by the product rule and with theta reads back to half a unit of its last '
      'digit (%d numbers)' % len(okn), len(okn) == 40 and all(okn))

# ---- B11 the largest numbers: rare alleles at all 20 loci, theta = 0.1, a database of 1E10
def rare(h):
    h.press('Enter').choose(5, 4)
    for L in range(1, 21):
        h.tap(*K1).choose(2).answer({'flA': 5, 'flB': 50, 'flP': 0.0001, 'flQ': 0.0001})
        h.press('Right')
    h.tap(*K3).answer({'ftV': 0.1})
h, res, err = run(then(rare, lambda h: h.tap(*K5), lambda h: h.tap(*K2).answer({'fnV': 10000000000}), lambda h: h.tap(*K4), lambda h: h.tap(*K4)))
pr_ = [p for p in pages(h, 'pfDrawP')][-1]
okb = err is None and one(pr_, 206, 104).startswith('1 in ') and 'E' in one(pr_, 206, 104)
# a paternity case at 20 loci with rare paternal alleles
def rareq(h):
    h.press('Enter').choose(5, 4); h.tap(*K4)
    for L in range(1, 21):
        h.press('Right')
h, res2, err2 = run(rareq)
okb &= err2 is None
# the widest alleles in the paternity panel and on its page of every number: 98.8 and 98.9 (99 is the limit)
h, res3, err3 = run(lambda h: (h.tap(*K4), h.tap(*K1).choose(1).answer(trio(fqM1=6, fqM2=98.8, fqF1=98.8, fqF2=98.9)),
                               h.press('Enter').choose(4), h.press('Enter')))
pq3 = last(h, 'pfDrawQ')
okb &= err3 is None and one(pq3, 206, 166) == '98.8, 98.9' and one(pq3, 206, 142) == 'mother 6, 98.8'
bls = [box_lines('ProfileLab_beta_ver01', r_) for r_ in set(RETS)]
check('B11 the largest numbers that the forms take run without an error and are shown with a power of ten (rare alleles of 0.0001 at all 20 loci, '
      'theta = 0.1 and a database of 10,000,000,000), and the widest alleles a parent can have (98.8 and 98.9, below the limit of 99) fit the paternity panel; the %d different lines that ProfileLab returned in all these runs are %d to %d characters long '
      'and fit the five lines of the catalog\'s box' % (len(set(RETS)), min(len(r_) for r_ in RETS), max(len(r_) for r_ in RETS)),
      okb and all(len(b_) <= 5 for b_ in bls), (okb, [b_ for b_ in bls if len(b_) > 5]))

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
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d); no form label is longer than 14 characters (%d labels) '
      'and no help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 (%d different titles)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), len(labs), len(helps), max(len(x) for x in helps), len(ititles)),
      not longi and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t_) for t_ in ititles) <= 31,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], [t_ for t_ in ititles if len(t_) > 31]))
# every MSGBOX of the source, with its words at their widest, and every box shown above
widest = {'pfLocN(alL)': 'D22S1045', 'pfLocN(fqL)': 'D22S1045', 'pfLocN(pfSel)': 'D22S1045', 'pfLocN(pfQS)': 'D22S1045',
          'gpM': 'Allele 30.2 at D22S1045 is not in NIST\'s table of African American people.',
          'pfMissS(fqL, fqC1)': 'Allele 30.2 at D22S1045 is not in NIST\'s table of African American people.',
          'pfMissS(fqL, fqC2)': 'Allele 30.2 at D22S1045 is not in NIST\'s table of African American people.'}
srcboxes = []
for mm in msgs:
    txt = mm
    for k_, v_ in widest.items():
        txt = txt.replace('" + %s + "' % k_, v_).replace('%s + "' % k_, v_).replace('" + %s' % k_, v_)
    txt = txt.strip('"')
    srcboxes.append((len(mb_lines(txt)), txt))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source, with the '
      'longest locus name (D22S1045) and the longest sentence about a missing allele put in their places (the most lines any of them takes: %d), and '
      'the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not [t_ for n_, t_ in srcboxes if '+' in t_],
      ([t_ for n_, t_ in srcboxes if n_ > 5 or '+' in t_], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t_) for t_ in titles_)), not _cut and len(titles_) >= 2 and max(len(t_) for t_ in titles_) <= 31, _cut[:4])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
