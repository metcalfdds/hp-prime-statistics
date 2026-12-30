#!/usr/bin/env python3
"""make_v4f.py -- round 150 (30 Dec 2026): the tests of the Prime Loader v4f, which is v4e's page built from starter pack v60, in which each of the
71 programs, Sudoku, and eleven of the twelve Math Labs have a new version (a comma before the last "and" or "or" of a list), with a Back button and a
Home button.  Everything by exact replacements: each old text must stand exactly as often as this script says, or the run stops.

    python3 prime-loader/build_loader_v4f.py starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip --kit KIT
    python3 verify/round144/loader_counts.py prime-loader/PrimeLoader_v4f.html PACK FinanceLab EpiStats DataLoad Norm3 ChiTable > verify/round150/loader_counts.json
    python3 verify/round150/make_v4f.py             the page's test and the cable's test, with the counts of loader_counts.json

What the tests must expect: the page's version (v4f); one more older name for each program that they name; and the counts of characters, reports,
and names, read from the built page by loader_counts.py, which works them out apart from both tests.  The page's words with the new commas are in
WORDS.  No check is dropped or loosened."""
import io, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(HERE, '..', '..'))
BEFORE = '1adc5e2c'                                      # main after pull request 195: the last commit that holds v4e's files


def rd(p):
    "a file as main held it when the round began"
    s = subprocess.run(['git', 'show', BEFORE + ':' + p], capture_output=True, check=True).stdout.decode('utf-8'); return s.replace('\r\n', '\n'), '\r\n' in s


def put(s, pairs, what):
    for a, b, n in pairs:
        c = s.count(a)
        if c != n: sys.exit('make_v4f: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:110]))
        s = s.replace(a, b)
    return s


def write(p, s, crlf): io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print('wrote', p)


N = json.load(io.open('verify/round150/loader_counts.json', encoding='utf-8')); O = json.loads(rd('verify/round148/loader_counts.json')[0]); c = lambda n: format(n, ',')
assert N['loader'] == 'v4f' and N['programs'] == O['programs'] == 71 and N['room'] == O['room'] + 71 and N['volumes'] == O['volumes'], (N['loader'], N['programs'], N['room'], O['room'])
F, E, D = N['FinanceLab'], N['EpiStats'], N['DataLoad']; FO, EO, DO = O['FinanceLab'], O['EpiStats'], O['DataLoad']
B = json.load(io.open('verify/round150/built.json', encoding='utf-8')); v = lambda n: int(B[n]['version'][-2:]); assert all(N[n]['calc'] == '%s_%s' % (n, B[n]['version'].replace(' ', '_')) for n in ('FinanceLab', 'EpiStats', 'DataLoad', 'Norm3', 'ChiTable'))
assert len(N['Norm3']['older']) == 11 and len(N['ChiTable']['older']) == 9
w = lambda x: (c(x['chars']), c(x['g1']), c(x['g2'])); n = lambda x: (x['chars'], x['g1'], x['g2'])
WORDS = 'programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all'
NUM = 'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d &&'
CL, PV, DS = v('CentralLimit'), v('PowerViz'), v('DrugSampLab')
LABS = {k: (B[k]['version'][:2] + '%02d' % (int(B[k]['version'][2:]) - 1), B[k]['version']) for k in B if k.endswith('Lab_Claude') and not k.startswith('Cipher')}; assert len(LABS) == 11
s, crlf = rd('prime-loader/tests/test_loader_v4e.js')
s = put(s, [
    ('// test_loader_v4e.js -- drives PrimeLoader_v4e.html in Chromium', '// test_loader_v4f.js -- drives PrimeLoader_v4f.html in Chromium', 1),
    ('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4e.js PrimeLoader_v4e.html PACK.zip\n', '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4f.js PrimeLoader_v4f.html PACK.zip\n', 1),
    ('// v4e (29 Dec 2026, round 148):', '// v4f (30 Dec 2026, round 150): starter pack v60, with a new version of every program and of eleven Math Labs, the page\'s\n// own words with a comma before the last "and" or "or" of a list, and the counts of that day (verify/round150/make_v4f.py)\n// v4e (29 Dec 2026, round 148):', 1),
    ("&& CAT0.loader === 'v4e' &&", "&& CAT0.loader === 'v4f' &&", 1), ('/PrimeLoader_v4e\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4f\\.html\\?data=1$/.test(ipg.url())', 1),
    ('content="0; url=PrimeLoader_v4e\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4f\\.html"><\\/noscript>', 1),
    ('/^HP Prime Loader, v4e, straight down the cable\\. /', '/^HP Prime Loader, v4f, straight down the cable\\. /', 1),
    # the programs that the test names
    ("'CentralLimit_beta_ver11'];", "'CentralLimit_beta_ver11', 'CentralLimit_beta_ver12'];", 1),
    ('CentralLimit is a program, (v4e) beta ver12;', 'CentralLimit is a program, (v4f) beta ver13;', 1), ('(v3s) the program files beta ver05 to beta ver11, which', '(v3s) the program files beta ver05 to beta ver12, which', 1),
    ("F('CentralLimit') === 'CentralLimit_beta_ver12.hpprgm'", "F('CentralLimit') === 'CentralLimit_beta_ver13.hpprgm'", 2), ("LAST('CentralLimit') === 'CentralLimit_beta_ver11' &&", "LAST('CentralLimit') === 'CentralLimit_beta_ver12' &&", 1),
    ('CATALOG.programs.CentralLimit.older.length === 12 &&', 'CATALOG.programs.CentralLimit.older.length === 13 &&', 1), ("LAST('AnovaLab') === 'AnovaLab_beta_ver12' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver13' &&", 1),
    ('PowerViz and PowerViz_beta_ver01 to _ver07)', 'PowerViz and PowerViz_beta_ver01 to _ver08)', 2), ("CN('PowerViz') === 'PowerViz_beta_ver08' &&", "CN('PowerViz') === 'PowerViz_beta_ver09' &&", 1),
    ("'PowerViz_beta_ver06', 'PowerViz_beta_ver07'", "'PowerViz_beta_ver06', 'PowerViz_beta_ver07', 'PowerViz_beta_ver08'", 2), ('(v2v: PowerViz under PowerViz_beta_ver08,', '(v2v: PowerViz under PowerViz_beta_ver09,', 1), ("['PowerViz_beta_ver08', 'PowerViz', ", "['PowerViz_beta_ver09', 'PowerViz', ", 1),
    ("CN('DrugSampLab') === 'DrugSampLab_beta_ver07' &&", "CN('DrugSampLab') === 'DrugSampLab_beta_ver08' &&", 1), ("'DrugSampLab_beta_ver06', 'SeizureLab'", "'DrugSampLab_beta_ver06', 'DrugSampLab_beta_ver07', 'SeizureLab'", 1),
    ('(eighteen deletes, because ChiTable has eight older names and Norm3 ten)', '(twenty deletes, because ChiTable has nine older names and Norm3 eleven)', 1),
    ("line.endsWith('if they are there (18): '", "line.endsWith('if they are there (20): '", 1), ('/\\(18\\): ChiTable, ChiTable_beta_ver01,', '/\\(20\\): ChiTable, ChiTable_beta_ver01,', 1),
    ('ChiTable_beta_ver07, Norm3, ', 'ChiTable_beta_ver07, ChiTable_beta_ver08, Norm3, ', 1), (', Norm3_beta_ver09\\.', ', Norm3_beta_ver09, Norm3_beta_ver10\\.', 1),
    # the versions of the Math Labs, eleven of them one hundredth higher
    ('FirstDigitLab_Claude 1.06 among them', 'FirstDigitLab_Claude 1.07 among them', 1), ("FD.version === '1.06' &&", "FD.version === '1.07' &&", 1), ('(v4e) those of round 148,', '(v4f) those of round 150,', 1),
    ('const R148 = {', 'const R150 = {', 1), ('Object.keys(R148)', 'Object.keys(R150)', 2), ("+ R148[n]).join(', ')", "+ R150[n]).join(', ')", 1), ('L[n].version === R148[n] &&', 'L[n].version === R150[n] &&', 1)] +
    [("%s: '%s'" % (l, a), "%s: '%s'" % (l, b), 1) for l, (a, b) in LABS.items()] + [
    (WORDS % (w(O) + (O['room'],)), WORDS % (w(N) + (N['room'],)), 1), (NUM % (n(O) + (O['room'],)), NUM % (n(N) + (N['room'],)), 1)], 'the page\'s test')
assert (CL, PV, DS) == (13, 9, 8)
# the page's own words, with their new commas: the pairs of words.json, [the old text, the new one, how often it stands in the test]
W = json.load(io.open('verify/round150/loader_words.json', encoding='utf-8')) if os.path.exists('verify/round150/loader_words.json') else []
s = put(s, W, 'the page\'s words'); write('prime-loader/tests/test_loader_v4f.js', s, crlf)

# the cable's own test: the names of the three programs that it sends or counts, and the counts.  An acknowledgement comes after every 77 reports and
# after the last one; reports are numbered 02 to FD, 252 numbers in turn; and the position of the last one is 63 bytes a report, less 8.
U = 'prime-loader/usb/tests/test_usb_core_v3d.js'; s, crlf = rd(U); L = s.split('\n')
for a, b, k in ((EO['calc'], E['calc'], None), (DO['calc'], D['calc'], None), (FO['calc'], F['calc'], 2)):
    code = [i for i, l in enumerate(L) if not l.lstrip().startswith('//')]; m = sum(L[i].count(a) for i in code); assert m and (k is None or m == k), (a, m)
    for i in code: L[i] = L[i].replace(a, b)
s = '\n'.join(L)
r1 = lambda x: x['g1']; acks = lambda r: -(-r // 77); num = lambda r: '%02X' % (r % 252 or 252); pos = lambda r: 63 * r - 8
one = lambda x: x['chars'] + 1; byt = lambda x: 2 * one(x) + 48     # what a G2 is sent of DataLoad: its characters with the line end, two bytes each, and the message's head and name
assert (acks(r1(EO)), num(r1(EO)), pos(r1(EO)), byt(DO)) == (134, 'DB', 648829, 119236), (acks(r1(EO)), num(r1(EO)), pos(r1(EO)), byt(DO))        # the formulas give round 148's numbers
A0, A1 = acks(r1(EO)), acks(r1(E)); R0, R1 = r1(EO), r1(E)
pairs = [
    ('programs are %s characters: %s reports of a G1 and %s of a G2,' % w(O), 'programs are %s characters: %s reports of a G1 and %s of a G2,' % w(N), 1),
    ("is %s characters (%s and %s reports)'" % w(FO), "is %s characters (%s and %s reports)'" % w(F), 1),
    ('chars === %d && g1Reports === %d && g2Reports === %d &&' % n(O), 'chars === %d && g1Reports === %d && g2Reports === %d &&' % n(N), 1),
    ('biggest.chars === %d && reportsOf(biggest, 63) === %d && reportsOf(biggest, 1023) === %d,' % n(FO), 'biggest.chars === %d && reportsOf(biggest, 63) === %d && reportsOf(biggest, 1023) === %d,' % n(F), 1),
    ('to a G1: %s reports, the last numbered %s;' % (c(R0), num(R0)), 'to a G1: %s reports, the last numbered %s;' % (c(R1), num(R1)), 1),
    ('out.reports === %d && out.acks.length === %d && multiples(out.acks, 63, %d) && out.acks[%d].seq === 0x%s && out.acks[%d].pos === %d &&' % (R0, A0, R0, A0 - 1, num(R0), A0 - 1, pos(R0)),
     'out.reports === %d && out.acks.length === %d && multiples(out.acks, 63, %d) && out.acks[%d].seq === 0x%s && out.acks[%d].pos === %d &&' % (R1, A1, R1, A1 - 1, num(R1), A1 - 1, pos(R1)), 1),
    ("seenG1.filter(x => /\\/%d$/.test(x)).length === %d && seenG1[0] === '77/%d' && seenG1[%d] === '%d/%d'" % (R0, A0, R0, A0 - 1, R0, R0), "seenG1.filter(x => /\\/%d$/.test(x)).length === %d && seenG1[0] === '77/%d' && seenG1[%d] === '%d/%d'" % (R1, A1, R1, A1 - 1, R1, R1), 1),
    ('out.reports === %d &&' % EO['g2'], 'out.reports === %d &&' % E['g2'], 1),
    ('stopped after 3,061 of %s bytes' % c(byt(DO) - 34), 'stopped after 3,061 of %s bytes' % c(byt(D) - 34), 2),
    ('%s characters\\.\\n(.*\\n)*?  Sent %s bytes in %d reports,' % (c(one(DO)), c(byt(DO)), DO['g2']), '%s characters\\.\\n(.*\\n)*?  Sent %s bytes in %d reports,' % (c(one(D)), c(byt(D)), D['g2']), 1),
    ('came back against %s sent;' % c(one(DO)), 'came back against %s sent;' % c(one(D)), 1), ('of its %s reports acknowledged' % c(R0), 'of its %s reports acknowledged' % c(R1), 1),
    ('want = product === G1 ? %d : %d;' % (O['g1'], O['g2']), 'want = product === G1 ? %d : %d;' % (N['g1'], N['g2']), 1)]
NOTE = ("// 30 Dec 2026 (round 150): all 71 programs have a new version (a comma before the last \"and\" or \"or\" of a list).  The test\n// sends %s (%s characters: %s reports of a G1, with %d acknowledgements, the last numbered %s, and\n// %d reports of a G2) and %s (%s characters with its line end: %s bytes in %d reports of a G2).\n"
        "// The 71 programs are %s characters, %s reports of a G1 and %s of a G2; the longest, %s,\n// is %s characters.  No check of the cable's own behaviour changed (verify/round150/make_v4f.py).\n"
        % (E['calc'], c(E['chars']), c(R1), A1, num(R1), E['g2'], D['calc'], c(one(D)), c(byt(D)), D['g2'], c(N['chars']), c(N['g1']), c(N['g2']), F['calc'], c(F['chars'])))
ANCHOR = "// is %s characters.  No check of the cable's own behaviour changed (verify/round148/make_v4e.py).\n" % c(FO['chars'])
s = put(s, [(ANCHOR, ANCHOR + NOTE, 1)] + pairs, 'the cable\'s test'); write(U, s, crlf)
json.dump(dict(note=NOTE, pairs=pairs), io.open('verify/round150/usb_numbers.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
