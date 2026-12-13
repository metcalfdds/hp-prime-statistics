#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r81.py -- round 81 (13 Dec 2026): the 48 programs' new versions, starter pack v38 and the Prime Loader v3e
in the READMEs, the program guides, the test status and CLAUDE.md, the notes of the pack, and the round's own README,
by exact, counted replacements; every file is written at the end, so a failed replacement writes nothing.

The counts are read from the round's records (the verify script's output, the log of the Checks, the Loader's test,
the pack's builder), never typed.  With --dry nothing is written, and a record that is not there yet counts as 0, so
that the replacements can be tried before the long checks have ended.

    python3 verify/round81/make_docs_r81.py [--dry]
"""
import hashlib, io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import make_round81 as B
os.chdir(ROOT)
DRY = '--dry' in sys.argv
WRITES = {}


def rd(p): return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()
def wr(p, s): WRITES[p] = s
def have(p): return os.path.exists(p)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n: sys.exit('make_docs_r81: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:110]))
    return s.replace(a, b)


def need(p):
    if have(p): return rd(p)
    if DRY: return ''
    sys.exit('make_docs_r81: %s is not there yet' % p)


N = len(B.PROGRAMS)
assert N == 48, N
NEWS = {n: B.PROGRAMS[n][1] for n in B.PROGRAMS}; OLDS = {n: B.PROGRAMS[n][0] for n in B.PROGRAMS}
REPS = sum(len([1 for a, b, k in B.PROGRAMS[n][3] if not a.startswith('// ')]) for n in B.PROGRAMS)

# ---- the counts, read from the round's records ----
vout = need('verify/verify_round81_v1_output.txt').strip().split('\n')
m = re.match(r'(\d+) checks, (\d+) failed', vout[-1]) if vout and vout[-1] else None
if not m and not DRY: sys.exit('make_docs_r81: the verify script\'s output does not end with its count: %r' % vout[-1][:80])
NV, NVF = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
if NVF: sys.exit('make_docs_r81: the verify script has %d failed checks' % NVF)
vtxt = '\n'.join(vout)
if not DRY:
    for n in B.PROGRAMS:
        if not re.search(r'\b%s\b[^\n]*seeds in' % re.escape(n), vtxt): sys.exit('make_docs_r81: the verify output has no run of the keys for %s' % n)
SEEDS = sum(int(x) for x in re.findall(r'(\d+) seeds in \d+ s;', vtxt)); SAME = sum(int(x) for x in re.findall(r'seeds in \d+ s; (\d+) the same in both', vtxt))
CLOCK = sum(int(x) for x in re.findall(r'(\d+) ended by the 60-second clock', vtxt))
LINES = sum(int(x) for x in re.findall(r'every line that differs \((\d+) lines? of the old file\)', vtxt))     # the lines whose text changed, each program's title line among them
chk = need('verify/round81/check_log.txt')
NCHK = sum(1 for n in B.PROGRAMS if re.search(r'^%s \| editor title [^\n]*No errors in the program' % re.escape(NEWS[n]), chk, re.M))
if NCHK != N and not DRY: sys.exit('make_docs_r81: %d of the %d programs have a Check in check_log.txt' % (NCHK, N))
lt = need('prime-loader/tests/test_loader_v3e_output.txt')
NP, NF = len(re.findall(r'^PASS', lt, re.M)), len(re.findall(r'^FAIL', lt, re.M))
if (NF or NP < 150) and not DRY: sys.exit('make_docs_r81: the Loader\'s test: %d PASS, %d FAIL' % (NP, NF))
a11y = need('verify/round81/pages_a11y_output.txt')
ma = re.search(r'(\d+) PASS, (\d+) FAIL', a11y)
if not DRY and (not ma or int(ma.group(2))): sys.exit('make_docs_r81: the pages\' accessibility check did not end 0 FAIL')
A11Y = ma.group(0) if ma else '0 PASS, 0 FAIL'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip'
if have(PACK):
    _d = open(PACK, 'rb').read(); PACK_MB = '%.1f' % (len(_d) / 1e6); PACK_SHA = hashlib.sha256(_d).hexdigest()[:12]
elif DRY: PACK_MB, PACK_SHA = '0.0', '000000000000'
else: sys.exit('make_docs_r81: %s is not there yet' % PACK)
pc = need('verify/round81/pack_compare_output.txt')
p2 = need('verify/round81/pack_v38_pass2_output.txt')
if not DRY and len(re.findall(r'  checked \(\+\d+\)', p2)) != 65: sys.exit('make_docs_r81: the pack\'s second pass does not mark 64 programs and the bonus as checked')
mp = re.search(r'the same, byte for byte: (\d+)', pc)
PACK_SAME = int(mp.group(1)) if mp else 0
if not DRY and 'RESULT: every file' not in pc: sys.exit('make_docs_r81: the comparison of the packs did not end as expected')
FACTS = json.load(open('verify/round81/facts.json')) if have('verify/round81/facts.json') else {}
def fact(k):
    if k in FACTS: return FACTS[k]
    if DRY: return '@@%s@@' % k
    sys.exit('make_docs_r81: verify/round81/facts.json has no %r' % k)
LOADER = {'chars': '6,513,278', 'g1': '206,859', 'g2': '12,769', 'names': '206', 'cable': '63'}     # counted by make_v3e.py; the Loader's test checks each
bl = need('verify/round81/build_loader_v3e_output.txt')
ut = need('prime-loader/usb/tests/test_usb_core_v3d_output.txt').strip().split('\n')[-1]
if not DRY and not re.match(r'\d+ PASS, 0 FAIL$', ut): sys.exit('make_docs_r81: the cable\'s own test did not end 0 FAIL: %r' % ut)
USB = ut
SAMPLES = re.findall(r'^(Sample \d+), ([^:]+): (\d+) programs?, ([\d,]+) characters by cable', bl, re.M)
mL = re.search(r'the largest Sample: ([\d,]+)', bl)
if not DRY and (len(SAMPLES) != 12 or not mL): sys.exit('make_docs_r81: the Loader\'s build output does not list 12 Samples and the largest')
LARGEST = mL.group(1) if mL else '0'
LARGEST_NAME = next((nm for sn, nm, k, c in SAMPLES if c == LARGEST), 'Chapters 7-9').replace('-', '–')
if not DRY and LARGEST_NAME != 'Chapters 7–9': sys.exit('make_docs_r81: the largest Sample is now %s: read the sentence of CLAUDE.md again' % LARGEST_NAME)
SAMPLE_TXT = '; '.join('%s, %s, %s' % (sn, nm.replace('-', '–'), c) for sn, nm, k, c in SAMPLES)

# what each program's row of the front README says about its new version (a clause after "13 December 2026: ")
CLAUSE = {
 'TankLab': 'the page Many says "the proportion below N" where it said "the share below N"',
 'MontyLab': 'the record, the page Many and two help pages say "the exact probabilities" and "the proportion of games won" where they said "the exact chances" and "the share of the games won"',
 'RiskLab': 'every page and help page says "proportion" where it said "share", and the ROC page and help page 3 call the dotted line "random guessing" where they said "chance"',
 'SampleLab': 'its labs and help pages say "probability" where "chance" meant one, and "a random draw", "at random" and "the random re-runs" where they said that chance picks, decides or makes something',
 'AgreeLab': 'agreement "by chance" is agreement "by coincidence", kappa\'s pe and Fleiss\'s Pe are the "expected agreement" where they were the "chance agreement", and "share" is "proportion"',
 'BiNorm3D': 'the legend beside the surface and help page 2 say "the proportion" of the (x, y) pairs inside an ellipse where they said "the share"',
 'CentralLimit': 'the box that a held bar opens says "proportion = " where it said "share = ", and the form of the geometric population says "Probability of success per try" where it said "Chance of success on each try"',
 'ChiTable': 'the page of the exact test and help page 6 say "the probability" and "the probabilities" where they said "the chance" and "the chances"',
 'ConfoundLab': 'help page 4 says "the proportion of people born abroad" where it said "the share"',
 'CorrLab': 'help page 2 says that r squared is "the proportion of the spread in y that the line accounts for" where it said "the share"',
 'DNAMixLR': 'help page 1 says "P(E|H): the probability that" where it said "the chance that"',
 'DescribeLab': 'the help page on the frequency table says "as a percent of n" where it said "as a share of n"',
 'DiceLab': 'two help pages say "the probability" and "the proportion of loaded dice caught" where they said "the chance" and "the share"',
 'GaltonBoard': 'the menu\'s seventh item is "Right-bounce probability p" where it was "Chance of a right bounce p", in the same place of the menu, and its form is titled "Probability of a right bounce"',
 'MeasureLab': 'help page 3 says that reliability is "the proportion of the spread of a measured score that is true score" where it said "the share"',
 'NetworkLab': 'help page 2 says "the proportion of all the pairs of other people" where it said "the share"',
 'ResampLab': 'help page 1 says "random shuffling alone" where it said "chance alone", and the page on BCa says "proportion" where it said "share"',
 'ScatterLab': 'help page 2 is titled "r squared, the proportion explained" where it said "the share explained"',
 'SeriesLab': 'help page 2 says "because every month\'s count is partly random" where it said "has some chance in it"',
 'StudRange': 'help page 3 says "has probability alpha" where it said "has chance alpha"',
 'SurvLab': 'a tap on the lower panel of the test\'s third page says "the proportion still at risk at t" where it said "the share"',
 'TDist3D': 'the opening page and help page 3 say "the probability beyond +/-2" where they said "the chance"',
 'AnovaLab': 'eta squared is the "proportion of SS between groups" where it was the "share", and the help says "the probability" and "random variation" where it said "the chance" and "chance"',
 'BayesLab': 'its pages and help pages say "probability" where they said "chance" ("Probability that p1 < p2")',
 'BayesTree': 'four boxes of the tree and help page 2 say "proportion" where they said "share", and Youden\'s J is the "ROC height above the diagonal" where it was "above chance"',
 'CICatcher': 'four help pages say "proportion" where they said "share", and the two wrong readings of an interval say "a 95 % probability that" where they said "a 95 % chance"',
 'CoinLab': 'the page of many lists and help pages 2 and 4 say "the exact probability" where they said "the chance"',
 'EpiStats': 'kappa\'s pe is the "Expected agreement" where it was the "Agreement by chance", the dotted line of the ROC square is "random guessing", and help page 10 says "row proportion of N"',
 'FishLab': 'the page of many ponds and help pages 2 to 5 say "the exact probabilities" and "the proportion of tagged fish" where they said "the exact chances" and "the share of tagged fish"',
 'GlassLab': 'the page of every number on the errors and four help pages say "probability" and "proportion" where they said "chance" and "share"',
 'RTMLab': 'the first slider is "Proportion that is luck" where it was "Share that is chance", and help page 3 says "let a random draw decide" where it said "let chance decide"',
 'RankLab': 'the runs test says "as many runs as a random order gives" where it said "as chance gives", and the help says "probability" where it said "chance"',
 'RateLab': 'the soft key that opens the page of the 40 towns is "Towns" where it was "Chance", the menu\'s second item is "40 towns, one true rate" where it was "Chance and small towns", and the help says "random variation" where it said "chance"',
 'RegressLab': 'the page of the degrees and the help say "the probability above F" and "the proportion of y\'s variation" where they said "the chance" and "share"',
 'BenfordLab': 'the help says "the law\'s proportion" and "the data\'s proportion" where it said "share", and it says what happens "when the law holds" where it said what chance alone gives',
 'DesignChooser': 'where a question, an answer or a help page said that chance decides something, it says that "a random draw" does, and the key to the diagrams reads "R = at random"',
 'ErrorRate': 'the pages say "exact probability" where they said "exact chance", and a "chance match" in a database is a "random match"',
 'FitCheck': 'the expected "shares" of a goodness-of-fit test are "proportions" (the menu items read "My counts D1, proportions D2" and "D1 counts, D2 proportions"), equal shares are "equally likely", and "chance" is "probability"',
 'HotSpotLab': 'it asks "hot spots, or random scatter?" where it asked "hot spots, or chance?", and dots fall "at random" where they fell "by chance alone"',
 'IDLab': 'every page says "the probability" where it said "the chance", and the line that it returns says "it is him with probability"',
 'LRLab': 'every page and help page says "the probability" where it said "the chance", and the two forms are titled "If Hp: the probability of the type" and "If Hd: the probability of the type"',
 'LineupLab': 'every page, form and help page says "proportion" where it said "share", and the menu\'s item is "Type a percent, from 1 to 99%"',
 'MetaLab': 'every page and help page says "proportion" where it said "share", and the help says that the studies "differ only at random" where it said "by chance"',
 'OCLab': 'the help pages, the form of the sampling plans and the line that it returns say "probability" where they said "chance"',
 'RRLab': 'the first slider is "The true proportion" where it was "The true share", and the pages say "the proportion who said yes" and "the probability of the real question"',
 'TippettLab': 'every page and help page says "proportion" where it said "share", and the plot\'s title is "Tippett plot: the proportion of LRs larger"',
 'NetLab': 'every page, form, message box and help page says "probability" where it said "chance"; the page and the menu\'s item are "The tables of probabilities", and the column of the page Every is headed "prob."',
 'ProfileLab': 'every page and help page says "probability" where it said "chance", and the third soft key is "Father" where it was "Chance"',
}
assert set(CLAUSE) == set(B.PROGRAMS), set(CLAUSE) ^ set(B.PROGRAMS)
ROWNAME = {'ErrorRate': 'ErrorRate Lab'}

# ---- the front README ----
p = 'README.md'
s = rd(p)
s = rep(s, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip)** (one 2.7 MB zip,', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip)** (one %s MB zip,' % PACK_MB, p + ' pack link')
for n in B.PROGRAMS:
    vo, vn = OLDS[n][-5:], NEWS[n][-5:]
    s = rep(s, '**%s** (beta %s,' % (ROWNAME.get(n, n), vo),
            '**%s** (beta %s, 13 December 2026: %s ([round 81](verify/round81/README.md); [notes](docs/changes/%s_CHANGES.md)); beta %s,'
            % (ROWNAME.get(n, n), vn, CLAUSE[n], NEWS[n], vo), p + ' row of ' + n)
s = rep(s, 'as they now are, has been sent to a G1 or a G2 yet.) The full dated record',
        'as they now are, has been sent to a G1 or a G2 yet. 13 December 2026: 48 programs have a new version in which only the words on '
        'their screens changed, "probability" and "proportion" where they said "chance" and "share"; each new version was Checked on the '
        'Virtual Calculator, and none of them has been on a G1 or a G2 yet.) The full dated record', p + ' what ran on a calculator')
# the README's own descriptions of what the programs show, in the programs' new words
for a, b in [
    ('and the level is the share of samples whose interval does.', 'and the level is the proportion of samples whose interval does.'),
    ('and the chance of a value beyond ±2 (0.295', 'and the probability of a value beyond ±2 (0.295'),
    ('- The chance of a coincidental match in a database search.', '- The probability of a random match in a database search.'),
    ('with a marker to drag and the chance of not rejecting beside the chance of rejecting for every curve',
     'with a marker to drag and the probability of not rejecting beside the probability of rejecting for every curve'),
    ('it draws the chance of accepting against the fraction defective', 'it draws the probability of accepting against the fraction defective'),
    ('where the chance that p₁ < p₂ stands beside the chance that p₁ > p₂. A red marker to drag gives the chance below it beside the chance above it on every chart.',
     'where the probability that p₁ < p₂ stands beside the probability that p₁ > p₂. A red marker to drag gives the probability below it beside the probability above it on every chart.'),
    ('with the chance below each statistic beside the chance above it.', 'with the probability below each statistic beside the probability above it.'),
    ('shows that every unit has the same chance n/N of being chosen.', 'shows that every unit has the same probability, n/N, of being chosen.'),
    ('so that a student can see that chance made the two groups alike in age and in prior convictions',
     'so that a student can see that the random assignment made the two groups alike in age and in prior convictions'),
    ('and every chance against its exact answer.', 'and every probability against its exact answer.'),
    ('it shows the two chances, with 1,000 squares', 'it shows the two probabilities, with 1,000 squares'),
    ('with the chance that he is the father for several chances before the evidence', 'with the probability that he is the father for several probabilities before the evidence'),
    ('the panel reads the share of each kind of pair whose LR is larger', 'the panel reads the proportion of each kind of pair whose LR is larger'),
    ('beside the line on which the share right equals the confidence', 'beside the line on which the proportion right equals the confidence'),
    ('every box works out its chances again, with a short dark line at each chance before; Steps shows the question\'s chance after each piece of evidence',
     'every box works out its probabilities again, with a short dark line at each probability before; Steps shows the question\'s probability after each piece of evidence'),
    ('BenfordLab draws the share of each first digit of a set of values beside the share that the law gives',
     'BenfordLab draws the proportion of each first digit of a set of values beside the proportion that the law gives'),
    ('and the chance that the skeleton is the missing man if he is 1 of N people', 'and the probability that the skeleton is the missing man if he is 1 of N people'),
    ('Prior draws the chance against N;', 'Prior draws that probability against N;'),
    ('the chance that a person is at least 18 from the stage of a third molar', 'the probability that a person is at least 18 from the stage of a third molar'),
    ('beside the exact chance that 200 real flips hold a run of 6 or more (96.5%)', 'beside the exact probability that 200 real flips hold a run of 6 or more (96.5%)'),
    ('A page of many ponds draws the rule\'s guesses beside the exact chances.', 'A page of many ponds draws the rule\'s guesses beside the exact probabilities.'),
    ('Two sliders set the share of the spread that is chance and how many places are picked.', 'Two sliders set the proportion of the spread that is luck and how many places are picked.'),
    ('where chance alone puts the small towns at the top and at the bottom (Wainer, 2007).', 'where random variation alone puts the small towns at the top and at the bottom (Wainer, 2007).'),
    ('crime hot spots, and what chance alone does. Seventy-two', 'crime hot spots, and what random scatter alone does. Seventy-two'),
    ('Dots that fall by chance alone still leave empty squares and busy squares.', 'Dots that fall at random still leave empty squares and busy squares.'),
    ('The share of people with the trait is still estimated, with its margin of error. Two sliders set the true share and the chance of the real question,',
     'The proportion of people with the trait is still estimated, with its margin of error. Two sliders set the true proportion and the probability of the real question,'),
]:
    s = rep(s, a, b, p + ' description: ' + a[:50])
left = [(mm.group(0), s[max(0, mm.start() - 60):mm.end() + 40].replace('\n', ' ')) for mm in re.finditer(r'(?i)\bchances?\b|\bshares?\b', s)]
wr(p, s)
README_LEFT = left

# ---- the program guides, which quote the screens ----
GUIDES = [
 ('docs/binorm3d-guide.md', [('- The share inside Q = k² is 1 − e^(−k²/2)', '- The proportion inside Q = k² is 1 − e^(−k²/2)')]),
 ('docs/chitable-guide.md', [('Bar width = the row\'s share of N;', 'Bar width = the row\'s proportion of N;'),
                             ('to the column shares of the grey "all" bar', 'to the column proportions of the grey "all" bar'),
                             ('and add up the chances of the tables no more probable than the observed one.', 'and add up the probabilities of the tables no more probable than the observed one.'),
                             ('One table\'s chance is C(', 'One table\'s probability is C(')]),
 ('docs/cicatcher-guide.md', [('not "a 95 % chance μ is in this interval"', 'not "a 95 % probability that μ is in this interval"'),
                              ('- Right: "We are 95 % confident the true share is between 28.5 % and 47.5 %."', '- Right: "We are 95 % confident the true proportion is between 28.5 % and 47.5 %."'),
                              ('- Wrong: "There is a 95 % chance the true share is in this interval."', '- Wrong: "There is a 95 % probability that the true proportion is in this interval."')]),
 ('docs/errorrate-guide.md', [('| **Blue curve** | the chance of a record this good', '| **Blue curve** | the probability of a record this good'),
                              ('the true rate under your finger, and the chance of the record at that rate |', 'the true rate under your finger, and the probability of the record at that rate |'),
                              ('This line turns red once that chance is below α', 'This line turns red once that probability is below α'),
                              ('The **pink area** under the posterior is the chance the true rate exceeds it', 'The **pink area** under the posterior is the probability that the true rate exceeds it'),
                              ('beside the exact chance (1 − p)^30 = 21.5 %', 'beside the exact probability (1 − p)^30 = 21.5 %'),
                              ('each profile still matches by chance with probability RMP', 'each profile is still a random match with probability RMP'),
                              ('**P(at least one chance match) = 1 − (1 − RMP)^N**, and the expected number of chance matches is **N × RMP**',
                               '**P(at least one random match) = 1 − (1 − RMP)^N**, and the expected number of random matches is **N × RMP**'),
                              ('| the last true rate, and the chance of the record at that rate |', '| the last true rate, and the probability of the record at that rate |'),
                              ('| the simulated share of records at least this good |', '| the simulated proportion of records at least this good |'),
                              ('is expected to give one chance match.', 'is expected to give one random match.')]),
 ('docs/tdist3d-guide.md', [('P(|t| > 2), the chance of a value past 2 in either direction', 'P(|t| > 2), the probability of a value past 2 in either direction'),
                            ('- **The chance beyond ±2.**', '- **The probability beyond ±2.**')]),
 ('docs/scatterlab-guide.md', [('2. **r²: the share explained**', '2. **r²: the proportion explained**')]),
 ('docs/historical-cross-checks.md', [('HP\'s answer is the chance that a positive is a **false** positive', 'HP\'s answer is the probability that a positive is a **false** positive')]),
]
GUIDE_N = 0
for gp, pairs in GUIDES:
    g = rd(gp)
    for a, b in pairs:
        g = rep(g, a, b, gp + ': ' + a[:50]); GUIDE_N += 1
    wr(gp, g)

# ---- the test status ----
p = 'docs/test-status.md'
s = rd(p)
s = rep(s, '- **9 December 2026, evening: round 79.',
        '- **13 December 2026: round 81. New words on the screens of 48 programs, starter pack v38 and the Prime Loader v3e '
        '(`verify/round81/README.md`).** Roger, of the book, on 12 December: "I don\'t like the use of the word "share" instead of "proportion"" and '
        '"I don\'t like the reference to "chances" instead of probability"; and on 13 December, of the programs, whose screens the book\'s figures show: '
        '"Well,change the wording in the programs" and "...and screenshots". So every text that a program of the main set puts on the screen says '
        '"probability" for the chance of something, says what is random where chance did something (a random draw, at random, random variation, random '
        'scatter, random guessing, a random match, coincidence), and says "proportion" for a share of a whole: %s lines changed in 48 programs, each '
        'program\'s title line among them, and each of the 48 has the next number of its label. The verb "to share" stays, and so does the name of the magazine *Chance*. Only text inside quotation marks changed, '
        'and the headers; where a line grew, its last words moved to the next line. One script checks the round, `verify/verify_round81_v1.py`: %s checks, '
        '0 failed. For each program it builds the new file again from the file on `main`, reads it back, measures every changed line at its widest in the '
        'room of its place, and runs the same random keys on the old file and on the new one in the PC harness: %s runs, of which %s drew the same texts at '
        'the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back '
        'as the old ones%s. The gate passed every new file. On the Virtual Calculator each of the 48 was Checked ("No errors in the program"), and %s '
        'Starter pack v38 holds the 48 new files and the 16 others, each Checked; the Prime Loader v3e is v3d\'s page built from that pack, and its test '
        'ended %d PASS, 0 FAIL; the cable\'s own test, with EpiStats\'s new name and the new counts of characters and reports, %s; '
        '`tools/current_check_v1.py` 0 failed. Not yet on a G1 or a G2.\n'
        '- **9 December 2026, evening: round 79.' % ('{:,}'.format(LINES), '{:,}'.format(NV), '{:,}'.format(SEEDS), '{:,}'.format(SAME),
                                                      (' (%d runs were ended by the 60-second clock of the computer and were not compared)' % CLOCK) if CLOCK else '',
                                                      fact('vc_sentence'), NP, USB), p)
wr(p, s)

# ---- verify/README.md ----
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**FinanceLab beta ver11** (9 December 2026, evening, round 79;',
        '**New words on the screens of 48 programs** (13 December 2026, round 81; `verify/round81/`, whose README is the round\'s account): '
        '`verify_round81_v1.py` and its saved output, %s checks, 0 failures, one script for all 48 programs, as a round that changes only words has '
        '(`--only A,B` runs it for some of them, `--seeds N` sets the number of runs of the keys). T1: each new file is `round81/make_round81.py`\'s build '
        'of the file on `main`, read back it is that file, and only text inside quotation marks and the header changed. T2: the gate\'s record, '
        '`case_scan_v3`, `fleet_names_v2`, `screen_text_v1`, and no text on a screen of `programs/` says "chance" or "share" but the ones that stay (the '
        'verb, the magazine\'s name). T3: every changed line measured at its widest in the room of its place, every changed message box in five lines, '
        'every returned line in five lines of the Program Catalog\'s box. T4: the same random keys on the old file and on the new one, %s runs, %s the same '
        'in both once the new words are read back as the old ones. `round81/reflow_check.py` (output beside it) compares the pages of the two programs that '
        'break their paragraphs into lines themselves, FitCheck and ResampLab. The Checks on the Virtual Calculator are `round81/check_log.txt`, the '
        'Checked files `round81/checked/`, and what was looked at there `round81/vc_record.txt`. Starter pack v38 and the Prime Loader v3e (its test, %d '
        'PASS, 0 FAIL).\n\n'
        '**FinanceLab beta ver11** (9 December 2026, evening, round 79;' % ('{:,}'.format(NV), '{:,}'.format(SEEDS), '{:,}'.format(SAME), NP), p)
wr(p, s)

# ---- prime-loader/README.md ----
p = 'prime-loader/README.md'
s = rd(p)
s = rep(s, '### What v3d changes (9 December 2026, evening): FinanceLab beta ver11',
        '### What v3e changes (13 December 2026): new versions of 48 programs\n\n'
        'v3e is v3d\'s page built from starter pack v38, in which 48 programs have a new version with new words on their screens ("probability" and '
        '"proportion" where they said "chance" and "share"; round 81, `verify/round81/README.md`). The other 16 programs, the bonus and the sample data are '
        'v37\'s files, byte for byte. Nothing on the page itself changed but the names and the counts. Each of the 48 gains one older name, the name of '
        'its version before, which the cable takes off a calculator and the route for the Virtual Calculator moves into the backup; 47 of them travel by '
        'cable (CentralLimit is an app and goes with the Connectivity Kit), so the programs that travel by cable can stand on a calculator under %s names, '
        'where they were 159. They are %s characters, which would be %s reports of a G1 and %s of a G2. `verify/round81/make_v3e.py` made the build, the '
        'page\'s source and the test from v3d\'s, each by exact replacements, with those numbers counted from the pack. The test, `tests/test_loader_v3e.js`: '
        '%d PASS, 0 FAIL. `tools/pages_a11y_v1.js` on the Prime Loader v3e and the Data Loader: %s. No calculator has taken a program from v3e.\n\n'
        'The Samples hold the same programs as in v3d, and each Sample grew a little with its new files. In characters by cable: %s. The largest is '
        'still Sample 3, %s characters, under the limit of 1,500,000.\n\n'
        '### What v3d changes (9 December 2026, evening): FinanceLab beta ver11' % (LOADER['names'], LOADER['chars'], LOADER['g1'], LOADER['g2'], NP, A11Y, SAMPLE_TXT, LARGEST), p + ' v3e section')
s = rep(s, '| `PrimeLoader_v3d.html` |', '| `PrimeLoader_v3e.html` |', p + ' table page')
s = rep(s, '| `loader_template_v3d.html` |', '| `loader_template_v3e.html` |', p + ' table template')
s = rep(s, '| `build_loader_v3d.py` | `python3 build_loader_v3d.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip',
        '| `build_loader_v3e.py` | `python3 build_loader_v3e.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip', p + ' table build')
s = rep(s, '| `tests/test_loader_v3d.js` | The Chromium test: `node tests/test_loader_v3d.js PrimeLoader_v3d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip`',
        '| `tests/test_loader_v3e.js` | The Chromium test: `node tests/test_loader_v3e.js PrimeLoader_v3e.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip`',
        p + ' table test')
wr(p, s)

# ---- the notes of the pack ----
p = 'docs/changes/StarterPack_v38_NOTES.md'
wr(p, '''# Starter pack v38: notes (13 December 2026)

Built by `tools/make_starter_pack_v9.py v38 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 81 (13 December 2026). Roger asked for the words on the programs' screens to be the book's ("Well,change the wording in the programs"): "probability" where a screen said "chance", and "proportion" where it said "share". Forty-eight programs of the main set have a new version, each with the next number of its label, so the pack was built again. `verify/round81/README.md` is the round's account.

## What changed

- **Forty-eight programs are new versions** (47 `.hpprgm` files and the app, CentralLimit). Each is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round81/checked/`).
- **The first line of `READ_ME_FIRST.txt`, and the names in it**: v38, 2026-12-13.
- **Nothing else.** %d files of the zip are v37's, byte for byte: the other 16 programs, the bonus, the sample data and the app's files that are not its program (`verify/round81/pack_compare.py`, whose output is beside it). The builder is v9, as for v37.

## What has been tested

The first pass built the pack without checked files; its 43 new files of the round's second and third parts went onto the Virtual Calculator (the first five had gone on earlier in the day), and each was Checked there under its labeled name: "No errors in the program", 48 times (`verify/round81/check_log.txt`). The calculator was closed and the 48 files were copied back before any program ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: the line of each of the 64 programs, and the bonus's, ends "checked (+N)", where N is the size of the compiled block in bytes (`verify/round81/pack_v38_pass2_output.txt`). The checked files of the 16 programs that did not change, and of the bonus, are the files of pack v37.

**Not tried on a G1 or a G2.** No file of this pack has been on a calculator.

## What the version means for someone who copies the pack by hand

The 48 programs have new names, because the version is part of the name, so the older copies must come off the calculator first: two copies of one program share one pool of routine names. The pack's instructions begin with that step, and the Prime Loader does it by itself.
''' % (PACK_SHA, PACK_SAME))

# ---- CLAUDE.md ----
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'with starter pack v37 and the Prime Loader v3d. Say "the main set"',
        'with starter pack v37 and the Prime Loader v3d. Round 81 (13 Dec 2026) gave 48 programs of the main set new words on their screens, '
        '"probability" and "proportion" where they said "chance" and "share" (Roger: "Well,change the wording in the programs"; "…and screenshots"), '
        'each with the next number of its label, with starter pack v38 and the Prime Loader v3e. Say "the main set"', p + ' round 81 in the opening')
s = rep(s, 'starter pack v37 and the Prime Loader v3d by `verify/round79/make_v3d.py`) is the newest, round 78\'s',
        'starter pack v37 and the Prime Loader v3d by `verify/round79/make_v3d.py`) the one before it, round 78\'s', p + ' round 79 no longer newest')
s = rep(s, 'its records and a README; round 79\'s (9 Dec 2026, evening: FinanceLab beta ver11,',
        'its records and a README; round 81\'s (13 Dec 2026: new words on the screens of 48 programs, each built from its file on `main` by '
        '`verify/round81/make_round81.py`, whose tables are `batch_a.py` to `batch_d.py`, by exact, counted replacements of text inside quotation marks, '
        'with every changed line measured in the room of its place, one verify script for all 48, `verify/verify_round81_v1.py`, which runs the same '
        'random keys on the old file and on the new one and reads the new words back as the old ones, a Check of each on the Virtual Calculator, '
        'starter pack v38, the Prime Loader v3e by `verify/round81/make_v3e.py`, and Lessons Learned v7zzzp with rules 152 to 157) is the newest, '
        'round 80\'s (10 Dec 2026: no program changed; Lessons Learned v7zzzo with rules 148 to 151, and facts 17 and 18 of `tools/prime_facts_v1.py`, '
        'from the programs of a printed manual typed into the Virtual Calculator) the one before it, round 79\'s (9 Dec 2026, evening: FinanceLab beta ver11,',
        p + ' round list')
s = rep(s, '(`git show 348f447:programs/<file> > verify/<file>`, which the script looks for first).',
        '(`git show 348f447:programs/<file> > verify/<file>`, which the script looks for first). **Since round 81 the scripts of the 48 programs whose '
        'words changed name files that are no longer in `programs/`** (`verify_TankLab_beta_ver01.py` names `programs/TankLab_beta_ver01.txt`, and it also '
        'reads other programs by their names of that day and runs `fleet_names_v2.py` over the folder). Each program\'s arithmetic and dialog checks are '
        'that script\'s, which ran on the same code, because round 81 changed only text inside quotation marks (`verify/verify_round81_v1.py`: T1 shows it '
        'line by line, and T4 runs the same keys on both files). Such a script runs again at the commit that it was written for, in a work tree of its '
        'own (`git worktree add /tmp/before81 823b8f3`, then run it there); putting one old file back into `programs/` is not enough. The cable\'s own test '
        'names EpiStats and counts every program, so it changes with such a round (`verify/round81/make_usbtest_r81.py`).',
        p + ' old scripts')
s = rep(s, '(`python3 tools/make_starter_pack_v9.py v38 --kit $HPKIT`)', '(`python3 tools/make_starter_pack_v9.py v39 --kit $HPKIT`)', p + ' pack command')
s = rep(s, '- **The Prime Loader** (`prime-loader/`, v3d since 9 Dec 2026, evening, which is v3c\'s page built from starter pack v37, whose FinanceLab is beta ver11 (round 79);',
        '- **The Prime Loader** (`prime-loader/`, v3e since 13 Dec 2026, which is v3d\'s page built from starter pack v38, whose 48 programs with new words on '
        'their screens have the next number of their labels (round 81); v3d, of 9 Dec 2026, evening, was v3c\'s page built from starter pack v37, whose '
        'FinanceLab is beta ver11 (round 79);', p + ' Loader')
s = rep(s, 'and the largest Sample, Chapters 7–9, is 1,369,699 characters.', 'and the largest Sample, Chapters 7–9, is %s characters.' % LARGEST, p + ' the largest Sample')
s = rep(s, '(`BONUS` in `prime-loader/build_loader_v3d.py`)', '(`BONUS` in `prime-loader/build_loader_v3e.py`)', p + ' bonus build')
s = rep(s, '(`build_loader_v3d.py`:', '(`build_loader_v3e.py`:', p + ' groups build')
s = rep(s, '(`tests/test_loader_v3d.js`,', '(`tests/test_loader_v3e.js`,', p + ' Loader test')
s = rep(s, '`PrimeLoader_v3d.html`,', '`PrimeLoader_v3e.html`,', p + ' one file')
s = rep(s, '(159 less the programs sent since v3d, when FinanceLab gained a tenth older name,',
        '(206 less the programs sent since v3e, when 47 programs that travel by cable gained one more older name each, 159 less them since v3d, when '
        'FinanceLab gained a tenth older name,', p + ' deletes')
s = rep(s, '- **Commas in big numbers** (2 Nov 2026;',
        '- **"Probability" and "proportion" on a screen** (13 Dec 2026, round 81; Roger, of the book, 12 Dec 2026: "I don\'t like the use of the word '
        '"share" instead of "proportion"", "I don\'t like the reference to "chances" instead of probability", and, when the first rewrite had kept some '
        'uses back, "I still don\'t like the way you use the word "chance"  I told you to rewrite and I want you to rewrite it"; of the programs, 13 Dec '
        '2026: "Well,change the wording in the programs", "…and screenshots"). No text that a program puts on the screen says "chance" or "chances": it '
        'says "probability" for the chance of something, and where chance did something it says what is random (a random draw, at random, random '
        'variation, random scatter, random guessing, a random match; for two raters, coincidence and the expected agreement). None says "share" for a part '
        'of a whole: it says "proportion" (or "percent", where the number is one). The verb stays ("the two groups share one curve"), and so does a name '
        '(the magazine *Chance*); `KEEP` in `verify/round81/make_round81.py` and its batches lists each text that stays, with its reason. A soft key has '
        'room for about eight letters, so a key that said "Chance" names its page instead ("Towns", "Father"). When he does not like a word, every use of '
        'it is rewritten, in the programs, the book and the documents that describe a screen; no kind of use is kept back and offered as a choice. '
        '`verify/verify_round81_v1.py` (T2) reads every quoted text of `programs/` for the two words, and a new program\'s verify script does the same. '
        'When words change, measure every changed line in the room of its place (`verify/round81/fit.py`, the glyph widths of the Virtual Calculator), '
        'and check the lines that a program breaks itself by building its pages (`verify/round81/reflow_check.py`).\n'
        '- **Commas in big numbers** (2 Nov 2026;', p + ' the convention')
wr(p, s)

# ---- the round's own README ----
p = 'verify/round81/README.md'
rows = ''.join('| %s | %s | %s | %d |\n' % (n, OLDS[n][-5:], NEWS[n][-5:], len([1 for a, b, k in B.PROGRAMS[n][3] if not a.startswith('// ')])) for n in sorted(B.PROGRAMS))
keep = ''.join('- %s: %s\n' % (n, '; '.join('"%s"' % t for t in sorted(v))) for n, v in sorted(B.KEEP.items()))
wr(p, '''# Round 81: "probability" and "proportion" on the screens of 48 programs, starter pack v38 and the Prime Loader v3e (13 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

On 12 December 2026 Roger read a draft of the book and wrote: "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability". The book was rewritten. Its figures are captures of the programs' screens, and the screens still said "chance" and "share", so on 13 December he wrote: "Well,change the wording in the programs" and "...and screenshots".

This round changes the words on the screens. Every text that a program of the main set puts on the screen now says "probability" for the chance of something; where chance did something, the text says what is random (a random draw, at random, random variation, random scatter, random guessing, a random match; for two raters, coincidence and the expected agreement); and it says "proportion" for a share of a whole. That is %s changed lines in 48 of the 64 programs, each program's title line among them. Each of the 48 has the next number of its label. Only text inside quotation marks changed, and the headers: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line.

The round has three parts, which are three commits: the five programs whose screens are in the book's figures (TankLab, MontyLab, RiskLab, SampleLab and AgreeLab), then 29 programs, then 14.

## The 48 programs

| Program | Was | Is | Replacements in the build |
| --- | --- | --- | --- |
%s
Sixteen programs did not change: 15 of them had neither word on a screen, and FDAES has only the verb ("the methods share root transparency").

**Texts that stay**, because the word is the verb "to share" or a name:

%s
## What a reader of the book needs to know

No menu item, soft key or page moved, and no number on any page changed. These names changed, each in its old place:

- GaltonBoard: the menu's seventh item is "Right-bounce probability p" (it was "Chance of a right bounce p").
- RateLab: the third soft key of the cities' page is "Towns" (it was "Chance"), and the menu's second item is "40 towns, one true rate" (it was "Chance and small towns").
- ProfileLab: the third soft key is "Father" (it was "Chance"); the page that it opens is titled "The probability that he is the father".
- NetLab: the menu's item and its page are "The tables of probabilities" (they were "The tables of chances").
- FitCheck: the menu items are "My counts D1, equally likely", "My counts D1, proportions D2", "D1 counts, equally likely" and "D1 counts, D2 proportions".
- LineupLab: the menu's item is "Type a percent, from 1 to 99%%" (it was "Type a share, from 1 to 99%%").
- RTMLab: the first slider is "Proportion that is luck" (it was "Share that is chance"). RRLab: the first slider is "The true proportion".

Each program's change note, `docs/changes/<file>_CHANGES.md`, lists every changed line, old beside new.

## The files

| File | What it is |
| --- | --- |
| `make_round81.py`, `batch_a.py`, `batch_b.py`, `batch_c.py`, `batch_d.py`, `r81lib.py` | the build: each new file from its file on `main` (`823b8f3`) by exact replacements, each with the number of times that it must match; the tables hold, for each program, the replacements, the header's entry, the lines to measure, the message boxes and the texts that stay. `--check` builds every file again and compares it with `programs/` |
| `fit.py`, `places.py` | the width of a text in pixels at the glyph widths of the Virtual Calculator (`../round11/glyph_widths_vc.json`), and the list of every text with one of the two words, with the room of its place |
| `draft.py`, `rules.py` | the word rules that proposed the new lines of the third part, and moved a line's last words to the next line where the line grew; every proposal was read before it went into a batch |
| `gates/` | the gate's record for each new file: PASS, the kit's lint 0 errors, 48 times |
| `../verify_round81_v1.py`, `../verify_round81_v1_output.txt`, `verify_record.json` | the round's check, %s checks, 0 failed, and its record of the runs |
| `reflow_check.py`, `reflow_check_output.txt` | the pages of FitCheck and ResampLab, which break their paragraphs into lines themselves, built from the old file and from the new one |
| `check_log.txt`, `checked/`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the 48 Checks on the Virtual Calculator, and each Checked file, collected before anything ran |
| `vc_tour.py`, `vc_explore.py`, `vc/`, `vc_record.txt` | what was looked at on the Virtual Calculator, with the captures |
| `overlap_*.txt` | `tools/text_overlap_v1.py` on the first five programs |
| `pack_v38_pass1_output.txt`, `pack_v38_pass2_output.txt`, `pack_compare.py`, `pack_compare_output.txt` | starter pack v38, built in two passes (in the second, each of the 64 programs and the bonus is marked "checked"), and v38 beside v37: %d files are v37's, byte for byte |
| `make_v3e.py`, `build_loader_v3e_output.txt`, `../../prime-loader/tests/test_loader_v3e_output.txt` | the Prime Loader v3e, v3d's page built from pack v38, and its test: %d PASS, 0 FAIL |
| `make_usbtest_r81.py`, `../../prime-loader/usb/tests/test_usb_core_v3d_output.txt` | the cable's own test, which sends EpiStats by name and counts every program of `programs/`, with EpiStats's new name and the new counts: %s |
| `pages_a11y_output.txt`, `current_check_output.txt` | `tools/pages_a11y_v1.js` (%s) and `tools/current_check_v1.py` (0 failed) |
| `mend_showcase.py` | the verify scripts of three showcase programs (FieldLab, TrussLab, MandelLab) read NetworkLab's routines from `programs/NetworkLab_beta_ver01.txt` and stopped when NetworkLab became beta ver02; each now reads NetworkLab's file under whatever label it has, and all three pass again |
| `make_notes_r81.py`, `make_docs_r81.py`, `make_ll_v7zzzp.py`, `facts.json` | the scripts that wrote the 48 change notes, the documents and Lessons Learned v7zzzp, and the facts of the Virtual Calculator that they quote |

## What was checked, and what was found

- **Every new file is its build, and only words changed (T1).** Each file of `programs/` is `make_round81.py`'s build of the file on `main`. Read back, with each replacement undone, it is that file. Every line that differs has the same code once the text inside its quotation marks is blanked.
- **No text on a screen of `programs/` says "chance" or "share" (T2)**, but the texts listed above. The gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` say of each new file what they said of the old one.
- **Every changed line fits (T3).** Each was measured at its widest in the room of its place: the width argument of its `TEXTOUT_P`, the widest line that the same helper draws, a message box's five lines, the five lines of the Program Catalog's box for a returned line, the 30 characters of a menu item, a soft key's slot.
- **The same keys give the same pages (T4).** %s runs of random keys, the same on the old file and on the new one: %s were the same in both, once the new words are read back as the old ones%s.
- **The lines that a program breaks itself.** FitCheck and ResampLab set a paragraph into lines when they draw it. `reflow_check.py` built those pages from both files: the same number of lines and pages in each.
- **The Virtual Calculator.** Each of the 48 was Checked: "No errors in the program". %s
- **What the checks of the checking found.** The first runs of T4 failed for reasons of the script, not of a program: a new line that is the beginning of its old line was read back twice; a heading that is set against its right edge moved its left edge when its word changed; and a soft key's new name was applied to a label of a diagram with the same word. The script now reads the new run back one way only, compares a right-aligned text by its right edge, and keeps the soft keys in a record of their own. The first run over all 48 programs then failed for RiskLab at 8 of its 40 sets of keys, again for a reason of the script: RiskLab hands a changed text to a routine that glues it to "Fairness: " for a title, and the script did not read such a piece back. It does now (`glued_arg`), for that one text of the 48 programs, and the run was made again from the start. Lessons Learned v7zzzp has the rules (152 to 157).

## Not yet done

No G1 or G2 has run any of the 48 new versions. Each change note has a short device checklist.
''' % ('{:,}'.format(LINES), rows, keep, '{:,}'.format(NV), PACK_SAME, NP, USB, A11Y, '{:,}'.format(SEEDS), '{:,}'.format(SAME),
       (' (%d more were ended by the 60-second clock of the computer and were not compared)' % CLOCK) if CLOCK else '', fact('vc_readme')))

if DRY:
    print('make_docs_r81 --dry: %d documents would be written; %d changed lines in %d programs; verify %d checks; seeds %d, same %d, clock %d; Checks %d; Loader %d PASS; '
          'pack %s MB; guides %d replacements' % (len(WRITES), LINES, N, NV, SEEDS, SAME, CLOCK, NCHK, NP, PACK_MB, GUIDE_N))
    print('the two words left in README.md (%d):' % len(README_LEFT))
    for w, c in README_LEFT: print('   ', c)
    sys.exit(0)
for _p, _s in WRITES.items():
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r81: wrote %d documents (verify %s checks; %s runs of the keys, %s the same; the Loader\'s test %d PASS; pack %s MB)'
      % (len(WRITES), '{:,}'.format(NV), '{:,}'.format(SEEDS), '{:,}'.format(SAME), NP, PACK_MB))
