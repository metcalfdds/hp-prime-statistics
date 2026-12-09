#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3a.py -- round 72 (8 Dec 2026): the Prime Loader v3a, built from starter pack v35, which holds all 28
candidates beside the 36 programs of before, so the Population is 64 (Roger, 8 Dec 2026, 23:05: "OH I think I want them
all to go in").  round 30's make_v2w.py (five programs more) and round 41's make_v2z.py were the models.

What changes in the build (prime-loader/build_loader_v3a.py, from v2z's, by exact replacements):
  * PROGRAMS gains the 28, each with a line in a student's words of what it does, and the name to type in Home (the
    name each one EXPORTs, which is its plain name: this script checks it in programs/).
  * CHAPTERS: the six games join the chapters of Section I where the book uses them (the book's index of the
    Statisticles, 8 Dec 2026): TankLab and FishLab in Chapter 1, CoinLab and MontyLab in Chapter 4, DiceLab in
    Chapter 12 and CorrLab in Chapter 13.  So they travel in the Samples for those chapters.
  * SECTIONS, new: the programs of the book's Sections II (forensic statistics, 10 programs), III (research methods,
    11) and IV (business and finance: FinanceLab), each in the order of the section's chapters.  Each section is a
    Sample of its own, after Advanced 3, so that Samples 1 to 8 keep the numbers that Roger gave them on 18 Nov 2026
    and the book uses: Sample 9 is Section II, Sample 10 is FDAES by itself (Section II), Sample 11 is Section III and
    Sample 12 is Section IV (FinanceLab by itself).
  * A program of more than 250,000 characters goes in a Sample by itself (ALONE_AT).  Until v3a the rule was that
    EpiStats, the longest program of all, goes alone (Roger, 18 Nov 2026, after his G1 reset when EpiStats was sent with
    two programs behind it); now FinanceLab (310,124 characters) and FDAES (275,392) are longer than EpiStats
    (293,172) or close to it, so they go alone too.  250,000 is chosen, not measured: no calculator has been tried with
    FDAES or FinanceLab and another program behind it.
  * The catalog says 'sections' and 'loader': 'v3a'.
In the template (loader_template_v3a.html): a first comment for v3a, and the tag beside a program in the list to tick
names its section ("Section II") where no chapter names it.
In the test (tests/test_loader_v3a.js): the page's new name, the counts (64 programs, 63 that travel by cable, 12
Samples), the group titles, the tags, the rule for a program that goes alone, and the cable's numbers counted from pack
v35.

Run from the repository's top folder:  python3 verify/round72/make_v3a.py
Then:  python3 prime-loader/build_loader_v3a.py starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3a.js PrimeLoader_v3a.html ../starter-pack/..._v35.zip)
"""
import glob, io, math, os, re, sys, zipfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, KIT)
from hpkit import program as kitprog  # noqa: E402
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3a: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the 28, with what each does in a student's words (the program's own header says the same at more length) ----
NEW = [
  ('BenfordLab',    "Benford's law: do the first digits of the amounts look made up?"),
  ('CheckLab',      'Is a published number right? Work its p-value out again'),
  ('CoinLab',       'A game: real or fake coin flips? The longest run tells'),
  ('ConfoundLab',   'A third variable: more police, more crime?'),
  ('CorrLab',       'A game: guess the correlation from a scatterplot'),
  ('DesignChooser', 'From a research question to a research design: tap your answers'),
  ('DiceLab',       'A game: is the die fair or loaded? Roll it and decide'),
  ('FDAES',         'Forensic dental age estimation (FDAES)'),
  ('FinanceLab',    'Beyond the Iconic 12C: loans, bonds, cash flows, forecasts and more'),
  ('FishLab',       'A game: catch, tag and catch again to count the fish in a pond'),
  ('GlassLab',      'Comparing glass: the match interval and the likelihood ratio'),
  ('GraphLab',      'Honest graphs and misleading graphs'),
  ('HotSpotLab',    'Crime hot spots, and what chance alone draws on a map'),
  ('IDLab',         'Positive identification, piece by piece, as likelihood ratios'),
  ('LRLab',         'What a likelihood ratio is: two curves, one for each side'),
  ('LineupLab',     'Is a sure witness a right one? ROC curves for police lineups'),
  ('MeasureLab',    'Reliability and validity: shots at a target'),
  ('MetaLab',       'Meta-analysis: many studies combined, with forest and funnel plots'),
  ('MontyLab',      'A game: the Monty Hall problem. Stay or switch?'),
  ('NetLab',        'Several pieces of evidence: small Bayesian networks you tap'),
  ('NetworkLab',    'A network of people: who has the most ties?'),
  ('ProfileLab',    'How rare is a DNA profile? Multiply across the loci'),
  ('RRLab',         'Randomized response: asking about crimes without exposing anyone'),
  ('RTMLab',        'Regression to the mean: the highest counts drift back down'),
  ('RateLab',       'Counts or rates? Five cities of different sizes'),
  ('SeriesLab',     'Before and after: the interrupted time series'),
  ('TankLab',       'A game: estimate how many tanks were made from a few serial numbers'),
  ('TippettLab',    "Can a method's likelihood ratios be trusted? The Tippett plot"),
]
assert len(NEW) == 28 and len(set(k for k, _ in NEW)) == 28
for k, what in NEW:
    f = glob.glob('programs/%s_beta_ver[0-9][0-9].txt' % k)
    assert len(f) == 1, (k, f)
    ex = re.findall(r'^EXPORT ([A-Za-z0-9_]+)\s*\(', rd(f[0]), re.M)
    assert ex == [k], (k, ex)                     # the name typed in Home is the plain name, and there is one entry
    assert len(what) <= 70 and '  ' not in what, k

# ---- the cable's numbers, counted from pack v35 as the test counts them (the test counts them again) ----
z = zipfile.ZipFile(PACK)
cable = {}                                       # calculator name: the source that travels down the cable
for n in z.namelist():
    if n.startswith('Copy these into Prime/') and n.endswith('.hpprgm') and n.count('/') == 1:
        text = kitprog.read(z.read(n))[0]
        cable[n.split('/')[1][:-len('.hpprgm')]] = text.rstrip('\0')
older = {k: int(k.rsplit('_ver', 1)[1]) for k in cable}          # the plain name and each earlier label
CHARS = sum(len(t) for t in cable.values())
G1 = sum(1 + math.ceil((10 + 2 * len(k) + 2 * len(t) - 55) / 63) for k, t in cable.items())
G2 = sum(1 + math.ceil((10 + 2 * len(k) + 2 * len(t) - 1015) / 1023) for k, t in cable.items())
ROOM = sum(1 + older[k] for k in cable)
NCABLE = len(cable)
print('pack v35: %d programs by cable, %s characters, %s reports of a G1, %s of a G2, room %d'
      % (NCABLE, format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM))
assert NCABLE == 63, NCABLE

# ---- the build ----
s = rd('prime-loader/build_loader_v2z.py')
s = rep(s, '"""build_loader_v2z.py -- assembles PrimeLoader_v2z.html:', '"""build_loader_v3a.py -- assembles PrimeLoader_v3a.html:', 'build name')
s = rep(s, '    python3 build_loader_v2z.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3a.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3a (8 Dec 2026, round 72): built from starter pack v35, which holds the 28 candidates beside the 36 programs of\n'
        'before, so the Population is 64 (Roger, 8 Dec 2026: "OH I think I want them all to go in").  The six games join the\n'
        'Samples for the chapters where the book uses them (CHAPTERS), the programs of the book\'s Sections II, III and IV\n'
        'make Samples of their own after Advanced 3 (SECTIONS), and a program of more than 250,000 characters goes in a\n'
        'Sample by itself (ALONE_AT): EpiStats as before, and now FDAES and FinanceLab (verify/round72/make_v3a.py).\n',
        'build usage and v3a')
s = rep(s, "  'TrendTest':    ('TrendTest.hpprgm', 'beta 3m', 'Chi-square for a trend', 'TrendTest'),\n}\n",
        "  'TrendTest':    ('TrendTest.hpprgm', 'beta 3m', 'Chi-square for a trend', 'TrendTest'),\n"
        "  # v3a (round 72): the 28 that were candidates until round 72 (their versions, like every program's, come from\n"
        "  # programs/ below)\n"
        + ''.join("  %s(%r, 'beta ver01', %r, %r),\n" % (('%r:' % k).ljust(16), k + '.hpprgm', what, k) for k, what in NEW)
        + "}\n", 'build programs')
s = rep(s, "  (1,  'Data, Sampling, and Study Design', ['SampleLab', 'DataLoad']),\n",
        "  (1,  'Data, Sampling, and Study Design', ['SampleLab', 'DataLoad', 'TankLab', 'FishLab']),\n", 'build chapter 1')
s = rep(s, "  (4,  'Probability', ['BayesTree', 'BayesLab', 'GaltonBoard', 'CentralLimit']),\n",
        "  (4,  'Probability', ['BayesTree', 'BayesLab', 'GaltonBoard', 'CentralLimit', 'CoinLab', 'MontyLab']),\n", 'build chapter 4')
s = rep(s, "  (12, 'Chi-Square', ['ChiTable', 'FitCheck', 'EpiStats', 'TrendTest']),\n",
        "  (12, 'Chi-Square', ['ChiTable', 'FitCheck', 'EpiStats', 'TrendTest', 'DiceLab']),\n", 'build chapter 12')
s = rep(s, "  (13, 'Correlation and Regression', ['ScatterLab', 'BiNorm3D', 'RegressLab', 'RankLab', 'RiskLab']),\n",
        "  (13, 'Correlation and Regression', ['ScatterLab', 'BiNorm3D', 'RegressLab', 'RankLab', 'RiskLab', 'CorrLab']),\n", 'build chapter 13')
s = rep(s, "  (15, 'Nonparametric Tests', ['RankLab', 'ResampLab']),\n]\n",
        "  (15, 'Nonparametric Tests', ['RankLab', 'ResampLab']),\n]\n"
        "# v3a (round 72): the six games are named by the chapters of Section I that use them, as the book's index of the\n"
        "# Statisticles has them (8 Dec 2026): TankLab and FishLab in Chapter 1, CoinLab and MontyLab in Chapter 4, DiceLab in\n"
        "# Chapter 12 and CorrLab in Chapter 13.\n", 'build chapter 15')
s = rep(s, "ALWAYS_OFFERED = 'TestChooser'      # the flowchart fits every chapter: offered beside them\n",
        "ALWAYS_OFFERED = 'TestChooser'      # the flowchart fits every chapter: offered beside them\n"
        "# v3a (round 72): the programs of the book's later sections, each section in the order of its chapters (the book's\n"
        "# index of the Statisticles, 8 Dec 2026): (the section's number, a few words for it, its programs).  Each section is\n"
        "# a Sample of its own, after Advanced 3, less any program that goes alone (ALONE_AT, below), which is a Sample of\n"
        "# its own beside it.\n"
        "SECTIONS = [\n"
        "  ('II',  'forensic statistics', ['NetLab', 'LRLab', 'BenfordLab', 'IDLab', 'ProfileLab', 'GlassLab', 'FDAES',\n"
        "                                  'LineupLab', 'MetaLab', 'TippettLab']),\n"
        "  ('III', 'research methods', ['DesignChooser', 'RRLab', 'MeasureLab', 'ConfoundLab', 'RTMLab', 'SeriesLab',\n"
        "                               'RateLab', 'HotSpotLab', 'NetworkLab', 'CheckLab', 'GraphLab']),\n"
        "  ('IV',  'business and finance', ['FinanceLab']),\n"
        "]\n", 'build sections')
s = rep(s, "assert len(ADVANCED) == len(set(ADVANCED)) and all(p in PROGRAMS for p in ADVANCED) and ALWAYS_OFFERED not in ADVANCED\n",
        "assert len(ADVANCED) == len(set(ADVANCED)) and all(p in PROGRAMS for p in ADVANCED) and ALWAYS_OFFERED not in ADVANCED\n"
        "_sectioned = [p for _, _, ps in SECTIONS for p in ps]                     # v3a\n"
        "assert len(_sectioned) == len(set(_sectioned)) and all(p in PROGRAMS for p in _sectioned), _sectioned\n"
        "assert not set(_sectioned) & (set(ADVANCED) | {ALWAYS_OFFERED} | set(p for _, _, ps in CHAPTERS for p in ps)), 'a program is in a section and elsewhere'\n",
        'build section asserts')
s = rep(s, "CHAPTER_GROUPS = [(1, 3), (4, 6), (7, 9), (10, 12), (13, 15)]\nALONE = 'EpiStats'\n",
        "CHAPTER_GROUPS = [(1, 3), (4, 6), (7, 9), (10, 12), (13, 15)]\nALONE = 'EpiStats'\n"
        "# v3a (round 72): a program of more than ALONE_AT characters goes in a Sample by itself.  Until v3a EpiStats, the\n"
        "# longest program, was the only one; FinanceLab (310,124) and FDAES (275,392) came with round 72.  The number is\n"
        "# chosen, not measured: EpiStats (293,172) is the only long program that a calculator has been seen to refuse with\n"
        "# programs behind it, and the next longest of the 36 of before, StatDist, is 229,362.\n"
        "ALONE_AT = 250000\n", 'build ALONE_AT')
s = rep(s, "assert all(_chars(ALONE) >= _chars(k) for k in PROGRAMS), 'the program that goes alone is the longest'\n",
        "assert all(_chars(ALONE) >= _chars(k) for k in PROGRAMS if k not in _sectioned), 'EpiStats is the longest of the Samples for chapters and the advanced ones'\n"
        "assert _chars(ALONE) > ALONE_AT and all(_chars(k) <= ALONE_AT for k in _in_chapters), 'no Sample for chapters holds a program that goes alone'\n",
        'build ALONE assert')
s = rep(s, "_unnamed = sorted(set(PROGRAMS) - set(ADVANCED) - _in_chapters)\n",
        "_unnamed = sorted(set(PROGRAMS) - set(ADVANCED) - _in_chapters - set(_sectioned))\n", 'build unnamed')
s = rep(s, "for g in GROUPS:\n    g['chars'] = sum(_chars(k) for k in g['programs'])\n",
        "for num, words, progs in SECTIONS:              # v3a: the sections, after Advanced 3\n"
        "    rest = [k for k in progs if _chars(k) <= ALONE_AT]\n"
        "    if rest:\n"
        "        GROUPS.append({'id': 's' + num.lower(), 'title': 'Section %s (%s)' % (num, words), 'file': 'Section_' + num,\n"
        "                       'programs': sorted(rest, key=str.lower)})\n"
        "    for k in progs:\n"
        "        if _chars(k) > ALONE_AT:\n"
        "            GROUPS.append({'id': 's' + num.lower() + ('_' + k.lower() if rest else ''),\n"
        "                           'title': 'Section %s (%s)' % (num, k + ' by itself' if rest else words),\n"
        "                           'file': 'Section_' + num + ('_' + k if rest else ''), 'programs': [k]})\n"
        "for g in GROUPS:\n    g['chars'] = sum(_chars(k) for k in g['programs'])\n"
        "    assert len(g['programs']) == 1 or all(_chars(k) <= ALONE_AT for k in g['programs']), g['title']   # v3a\n",
        'build section groups')
s = rep(s, "  'advanced': ADVANCED,                          # v2x\n",
        "  'advanced': ADVANCED,                          # v2x\n"
        "  'sections': [{'num': n, 'words': w, 'programs': p} for n, w, p in SECTIONS],      # v3a\n"
        "  'alone_at': ALONE_AT,                          # v3a\n", 'build catalog sections')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2z.html')", "os.path.join(HERE, 'PrimeLoader_v3a.html')", 'build out')
s = rep(s, "  'loader': 'v2z',", "  'loader': 'v3a',", 'build version')
s = rep(s, "'loader_template_v2z.html'", "'loader_template_v3a.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2z.py:', '<!-- Written by build_loader_v3a.py:', 'build index note')
for gone in ("'PrimeLoader_v2z.html'", "'loader': 'v2z'", "'loader_template_v2z.html'", 'build_loader_v2z.py:'):
    assert gone not in s, 'a v2z name is left in the build: ' + gone
wr('prime-loader/build_loader_v3a.py', s)
os.remove('prime-loader/build_loader_v2z.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v2z.html')
i = s.find('/* PrimeLoader v2z ')
assert i > 0, 'the template\'s v2z comment'
s = s[:i] + ('/* PrimeLoader v3a (8 Dec 2026, round 72).  v2z\'s page, built from starter pack v35, which holds the 28 programs\n'
             '   that were candidates until round 72, so the Population is 64.  What changed is mostly in the catalog that the\n'
             '   build writes: the six games are in the Samples for their chapters, and Samples 9 to 12 are the book\'s Sections\n'
             '   II, III and IV, with FDAES and FinanceLab each in a Sample by itself.  On the page, the tag beside a program in\n'
             '   the list to tick names its section ("Section II") where no chapter names it (chaptersOf). */\n') + s[i:]
s = rep(s, "function chaptersOf(name) {\n  const n = CAT.chapters.filter(c => c.programs.includes(name)).map(c => c.num);\n"
           "  return name === CAT.always ? 'any chapter' : n.length ? 'Ch. ' + n.join(', ') : '';\n}\n",
        "function chaptersOf(name) {\n  const n = CAT.chapters.filter(c => c.programs.includes(name)).map(c => c.num);\n"
        "  const sec = (CAT.sections || []).filter(c => c.programs.includes(name)).map(c => 'Section ' + c.num);      // v3a\n"
        "  return name === CAT.always ? 'any chapter' : n.length ? 'Ch. ' + n.join(', ') : sec.length ? sec.join(', ') : '';\n}\n",
        'template chaptersOf')
wr('prime-loader/loader_template_v3a.html', s)
os.remove('prime-loader/loader_template_v2z.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v2z.js')
s = rep(s, '// test_loader_v2z.js -- drives PrimeLoader_v2z.html in Chromium', '// test_loader_v3a.js -- drives PrimeLoader_v3a.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2z.js PrimeLoader_v2z.html PACK.zip\n//\n',
        'node tests/test_loader_v3a.js PrimeLoader_v3a.html PACK.zip\n//\n'
        '// v3a (8 Dec 2026, round 72): test_loader_v2z.js with the page\'s new name and starter pack v35, which holds 64\n'
        '// programs, 63 of which travel by cable, in 12 Samples: the six games in the Samples for their chapters, Samples 9 to\n'
        '// 12 for the book\'s Sections II, III and IV, and a program of more than 250,000 characters in a Sample by itself\n'
        '// (EpiStats, FDAES and FinanceLab).  The counts, the group titles, the tags beside the programs and the check of the\n'
        '// program that goes alone are new; every other check is v2z\'s.  The 63 programs that travel by cable are %s\n'
        '// characters, %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names (README, v3a).\n'
        '// verify/round72/make_v3a.py made this file.\n'
        % (format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM),
        'test usage and v3a')
head_end = s.index('\nconst ')                    # the header of comments ends at the first statement
head, body = s[:head_end], s[head_end:]
b = body
b = rep(b, "CAT0.loader === 'v2z'", "CAT0.loader === 'v3a'", 'test catalog version')
b = rep(b, 'PrimeLoader_v2z\\.html\\?data=1$', 'PrimeLoader_v3a\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v2z\\.html"', 'url=PrimeLoader_v3a\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v2z, straight down the cable\\. /', '/^HP Prime Loader, v3a, straight down the cable\\. /', 'test log')
b = rep(b, 'names.length === 36', 'names.length === 64', 'test names')
b = rep(b, 'The Population: all 36 Statisticles', 'The Population: all 64 Statisticles', 'test Population', n=8)
b = rep(b, 'count() === 36', 'count() === 64', 'test tick boxes counted', n=3)
b = rep(b, 'the 36 tick boxes', 'the 64 tick boxes', 'test tick boxes, words')
b = rep(b, 'all 36 are ADDED', 'all 64 are ADDED', 'test comment, added')
b = rep(b, 'the list of 36', 'the list of 64', 'test list', n=2)
b = rep(b, 'not one of the 36 and in no Sample', 'not one of the 64 and in no Sample', 'test bonus, not one of')
b = rep(b, 'Object.keys(CATALOG.programs).length === 36', 'Object.keys(CATALOG.programs).length === 64', 'test bonus, catalog count')
b = rep(b, 'the list to tick still has 36 programs, and the Population is still the 36',
        'the list to tick still has 64 programs, and the Population is still the 64', 'test bonus, still')
b = rep(b, "names it after the 36'", "names it after the 64'", 'test bonus, after')
b = rep(b, 'packPrg.length === 35', 'packPrg.length === 63', 'test pack program files')
b = rep(b, "the pack\\'s 35 program files", "the pack\\'s 63 program files", 'test pack program files, words')
b = rep(b, 'cable.length === 35 &&', 'cable.length === %d &&' % NCABLE, 'test programs that travel by cable')
b = rep(b, '38 files', '66 files', 'test files on the calculator', n=5)
b = rep(b, '39 files', '67 files', 'test bonus files', n=2)
b = rep(b, 'the 35 and the app', 'the 63 and the app', 'test second time')
b = rep(b, 'holds all 35 programs and the app', 'holds all 63 programs and the app', 'test Firefox zip')
b = rep(b, 'and the 35 program files too', 'and the 63 program files too', 'test bonus program files')
# the twelve Samples
b = rep(b, "check('a real HP Prime: step 2 offers eight groups and neither \"All the programs\" nor \"One chapter\" (neither calculator held all 30 on 18 Nov): Chapters 1–3, 4–6, 7–9, 10–12, 13–15 and Advanced 1 (EpiStats alone), 2, 3; every program is in a group',",
        "check('a real HP Prime: step 2 offers twelve groups and neither \"All the programs\" nor \"One chapter\" (neither calculator held all 30 on 18 Nov): Chapters 1–3, 4–6, 7–9, 10–12, 13–15, Advanced 1 (EpiStats alone), 2, 3, and (v3a) Section II, FDAES by itself, Section III and Section IV (FinanceLab); every program is in a group',",
        'test twelve groups, words')
b = rep(b, "JSON.stringify(GROUPS.map(g => g.title)) === JSON.stringify(['Chapters 1–3', 'Chapters 4–6', 'Chapters 7–9', 'Chapters 10–12', 'Chapters 13–15', 'Advanced 1', 'Advanced 2', 'Advanced 3']) &&",
        "JSON.stringify(GROUPS.map(g => g.title)) === JSON.stringify(['Chapters 1–3', 'Chapters 4–6', 'Chapters 7–9', 'Chapters 10–12', 'Chapters 13–15', 'Advanced 1', 'Advanced 2', 'Advanced 3', "
        "'Section II (forensic statistics)', 'Section II (FDAES by itself)', 'Section III (research methods)', 'Section IV (business and finance)']) &&",
        'test twelve groups, titles')
b = rep(b, "GROUPS.every(g => g.programs.length >= (g.id === 'a1' ? 1 : 3) && g.programs.every(n => names.includes(n))) && GROUPS[5].programs.join() === 'EpiStats' &&",
        "GROUPS.every(g => g.programs.length >= (['a1', 'sii_fdaes', 'siv'].includes(g.id) ? 1 : 3) && g.programs.every(n => names.includes(n))) && GROUPS[5].programs.join() === 'EpiStats' &&"
        " GROUPS[9].programs.join() === 'FDAES' && GROUPS[11].programs.join() === 'FinanceLab' &&",
        'test twelve groups, sizes')
b = rep(b, "check('v2x: a Sample for chapters holds every Statisticle that the catalog names for one of its chapters, less the 14 advanced ones, and the flowchart, and nothing else; the 14 advanced Statisticles are in Samples 6 to 8 and in no other; every Statisticle is named by a chapter, or is advanced, or is the flowchart;",
        "check('v2x: a Sample for chapters holds every Statisticle that the catalog names for one of its chapters, less the 14 advanced ones, and the flowchart, and nothing else; the 14 advanced Statisticles are in Samples 6 to 8 and in no other; (v3a) the 22 of the book\\'s Sections II, III and IV are in Samples 9 to 12 and in no other; every Statisticle is named by a chapter, or is advanced, or is in a section, or is the flowchart;",
        'test v2x check, words')
b = rep(b, "        JSON.stringify(GROUPS.slice(5).flatMap(g => g.programs).sort()) === JSON.stringify(ADV.slice().sort()) &&\n"
           "        names.every(n => n === 'TestChooser' || ADV.includes(n) || CHS.some(c => c.programs.includes(n))),\n",
        "        JSON.stringify(GROUPS.slice(5, 8).flatMap(g => g.programs).sort()) === JSON.stringify(ADV.slice().sort()) &&\n"
        "        SEC.length === 3 && JSON.stringify(GROUPS.slice(8).flatMap(g => g.programs).sort()) === JSON.stringify(SEC.flatMap(c => c.programs).sort()) && SEC.flatMap(c => c.programs).length === 22 &&\n"
        "        names.every(n => n === 'TestChooser' || ADV.includes(n) || CHS.some(c => c.programs.includes(n)) || SEC.some(c => c.programs.includes(n))),\n",
        'test v2x check, sections')
b = rep(b, "const CHS = await page.evaluate(() => CAT.chapters), ADV = await page.evaluate(() => CAT.advanced);\n",
        "const CHS = await page.evaluate(() => CAT.chapters), ADV = await page.evaluate(() => CAT.advanced), SEC = await page.evaluate(() => CAT.sections);\n",
        'test sections from the catalog')
b = rep(b, "SampleLab: 'Ch. 1, 7', EpiStats: 'Ch. 8, 12', AgreeLab: '', BurrLab: '', TestChooser: 'any chapter' };",
        "SampleLab: 'Ch. 1, 7', EpiStats: 'Ch. 8, 12', AgreeLab: '', BurrLab: '', TestChooser: 'any chapter',\n"
        "                 TankLab: 'Ch. 1', MontyLab: 'Ch. 4', DiceLab: 'Ch. 12', CorrLab: 'Ch. 13', LRLab: 'Section II', FDAES: 'Section II', CheckLab: 'Section III', FinanceLab: 'Section IV' };",
        'test tags')
b = rep(b, "an advanced program that chapters point to has its chapters too (SampleLab: Ch. 1, 7), and one that no chapter names has no tag (AgreeLab)',",
        "an advanced program that chapters point to has its chapters too (SampleLab: Ch. 1, 7), and one that no chapter names has no tag (AgreeLab); (v3a) a game has the chapter that uses it (DiceLab: Ch. 12), and a program of a later section has the section (LRLab: Section II; FinanceLab: Section IV)',",
        'test tags, words')
b = rep(b, "names.every(n => n === 'TestChooser' || CHS.some(c => c.programs.includes(n)) || ADV.includes(n)), JSON.stringify(tagsNow));",
        "names.every(n => n === 'TestChooser' || CHS.some(c => c.programs.includes(n)) || ADV.includes(n) || SEC.some(c => c.programs.includes(n))), JSON.stringify(tagsNow));",
        'test tags, every program named')
b = rep(b, "holding its eight programs byte for byte', dl.suggestedFilename() === 'HP_Prime_Chapters_10-12.zip' && g10.programs.length === 8 &&",
        "holding its nine programs byte for byte (v3a: DiceLab is the ninth)', dl.suggestedFilename() === 'HP_Prime_Chapters_10-12.zip' && g10.programs.length === 9 && g10.programs.includes('DiceLab') &&",
        'test Chapters 10-12')
b = rep(b, "(await page.textContent('#realprogs')) === ['ChiTable', 'FitCheck', 'PowerViz', 'RankLab', 'ResampLab', 'TestChooser', 'TTestLab', 'TTestLabG'].map(CN).join(', ')",
        "(await page.textContent('#realprogs')) === ['ChiTable', 'DiceLab', 'FitCheck', 'PowerViz', 'RankLab', 'ResampLab', 'TestChooser', 'TTestLab', 'TTestLabG'].map(CN).join(', ')",
        'test Chapters 10-12 named')
b = rep(b, "check('cable: Advanced 1 is EpiStats by itself, the longest program of all (sent to the author\\'s G1 with two programs behind it, it would not run and the calculator reset; sent alone it ran: Roger, 18 Nov),",
        "check('cable: Advanced 1 is EpiStats by itself, the longest program of the Samples for chapters and the advanced ones (sent to the author\\'s G1 with two programs behind it, it would not run and the calculator reset; sent alone it ran: Roger, 18 Nov); (v3a) every program of more than 250,000 characters is in a Sample by itself (EpiStats, FDAES and FinanceLab) and every Sample of more than one program holds none;",
        'test EpiStats alone, words')
b = rep(b, "        Object.keys(CATALOG.programs).every(n => packSource('EpiStats').length >= (CATALOG.programs[n].src ? packSource(n).length : 0)) &&\n",
        "        Object.keys(CATALOG.programs).filter(n => !CATALOG.sections.some(c => c.programs.includes(n))).every(n => packSource('EpiStats').length >= (CATALOG.programs[n].src ? packSource(n).length : 0)) &&\n"
        "        CATALOG.alone_at === 250000 && JSON.stringify(Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src && packSource(n).length > CATALOG.alone_at).sort()) === JSON.stringify(['EpiStats', 'FDAES', 'FinanceLab']) &&\n"
        "        CATALOG.groups.every(g => g.programs.length === 1 || g.programs.every(n => !CATALOG.programs[n].src || packSource(n).length <= CATALOG.alone_at)) &&\n",
        'test the programs that go alone')
# v3a: the 151 deletes that go before Chapters 1-3 take 45 s (0.3 s each), more than the 30 s that v2z's test gave a
# load to end in; the checks' own bounds already grow with the deletes ((ROOM - ch12.length) * 300 + 4200 ms)
b = rep(b, "await u.p.click('#usbsend'); await usbEnd(u.p, 30000);", "await u.p.click('#usbsend'); await usbEnd(u.p, (ROOM - ch12.length) * 300 + 30000);", 'test waits after the deletes', n=3)
b = rep(b, "await u.p.waitForFunction(() => /^Verifying the download of /.test(document.getElementById('usbstatus').textContent));",
        "await u.p.waitForFunction(() => /^Verifying the download of /.test(document.getElementById('usbstatus').textContent), null, { timeout: (ROOM - ch12.length) * 300 + 60000 });",
        'test wait for the first verifying, after the deletes')
# v3a: Chapters 1-3 begins DataLoad, FishLab, FitCheck (90,969 characters before FitCheck, 296,956 with it), so the full
# calculator of the check holds 250,000 characters, where it held 300,000, for the third program to be the one it refuses
b = rep(b, "u = await usbPage({ product: 0x1541, room: 300000 });", "u = await usbPage({ product: 0x1541, room: 250000 });", 'test the full calculator')
b = rep(b, "check('cable, the eight groups one after another onto one G2:", "check('cable, the twelve groups one after another onto one G2:", 'test every group, words')
b = rep(b, 'groupsOk && CATALOG.groups.length === 8,', 'groupsOk && CATALOG.groups.length === 12,', 'test every group, count')
b = rep(b, "check('... counted, because the page\\'s notes say it: the 35 programs that travel by cable are 4,586,208 characters, which would be 145,646 reports of a G1 and 8,986 of a G2, and they can stand on a calculator under 79 names in all,",
        "check('... counted, because the page\\'s notes say it: the %d programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all,"
        % (NCABLE, format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM), 'test counted words')
b = rep(b, 'charsCable === 4586208 && reportsOf(namesCable, 55, 63) === 145646 && reportsOf(namesCable, 1015, 1023) === 8986 && ROOM === 79 && namesCable.length === 35',
        'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d && namesCable.length === %d'
        % (CHARS, G1, G2, ROOM, NCABLE), 'test counted numbers')
s = head + b
for gone in ("CAT0.loader === 'v2z'", 'PrimeLoader_v2z\\.html', 'charsCable === 4586208', '=== 36', '=== 35'):
    assert gone not in b, 'a v2z name or count is left in the test: ' + gone
wr('prime-loader/tests/test_loader_v3a.js', s)
os.remove('prime-loader/tests/test_loader_v2z.js')
for f in ('prime-loader/tests/test_loader_v2z_output.txt', 'prime-loader/PrimeLoader_v2z.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v3a: wrote build_loader_v3a.py, loader_template_v3a.html, tests/test_loader_v3a.js; removed their v2z files and '
      'PrimeLoader_v2z.html')
