#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v2x.py -- round 31 (29 Nov 2026, evening): the Prime Loader v2x, whose chapter lists are the book's.

Why.  The build held the chapter plan of the Universal Companion Guide of 31 Oct 2026 (CHAPTERS), and the book's chapters
have changed since.  A real HP Prime takes one Sample at a time, and a Sample for chapters is made from that list, so:
  * Sample 1 (Chapters 1-3) had no FitCheck, which Chapter 3 describes, and Sample 2 (Chapters 4-6) had neither FitCheck
    (Chapters 5 and 6) nor the app CentralLimit (Chapter 4);
  * TTestLab (Chapters 9 and 11) and StudRange (Chapter 14) were named by no chapter, so the build's rule "a program of no
    chapter is advanced" put them into Advanced 3, though they are not among the 14 advanced Statisticles of the book's
    Appendix A;
  * Samples 4 and 5 held DataLoad, and Sample 4 held TDist3D, for chapters that do not name them;
  * the small tag beside each program in the list to tick ("Ch. 9, 12") came from the same list, so 11 tags differed
    from the book's table, and the nine advanced programs that the chapters point to had none.
(The page's menu "One chapter" also reads the list, and showed "Chapter 1 ... (no program yet)"; but that menu has
been hidden for both calculators since v2g, so no student saw it.)

What v2x does.
  1. CHAPTERS is the column "In this book" of the book's table of the Statisticles (Draft 142, 29 Nov 2026;
     verify/round31/book_table_draft142.json is the table as it was read from the book's manuscript): for each chapter,
     every Statisticle that the table names for the chapter, the advanced ones too.
  2. ADVANCED is the 14 Statisticles that the book's Appendix A describes one by one.  A Sample for chapters holds the
     programs that its chapters name, less the advanced ones, and the flowchart; the advanced ones stay in Samples 6 to 8
     (Advanced 1 is EpiStats alone, as before, and the build deals the other 13 into Advanced 2 and 3 as before).
     The build stops if a program is named neither by a chapter nor as advanced, so no program can become "advanced"
     again because a list fell behind.
  3. The limit for a Sample is 1,500,000 characters, a hard limit (Roger, 29 Nov 2026, 16:26: "Then lets use a hard
     limit of 1.5 million for safety"); it was 1,300,000.  With it Sample 3 (Chapters 7-9) can hold TTestLab, which the
     table names for Chapter 9.
  4. The page itself does not change: its words, its controls and its code are v2w's.  It shows the new lists because it
     reads them from its catalog.

Makes, by exact replacements (each one counted, so a file that has changed stops the run):
  prime-loader/build_loader_v2x.py           v2w's, with the new CHAPTERS, ADVANCED and LIMIT, the groups made from them,
                                             the catalog's "advanced" and "limit", and a line printed for each Sample
  prime-loader/loader_template_v2x.html      v2w's, with a first comment for v2x
  prime-loader/tests/test_loader_v2x.js      v2w's, with the new names, the Samples as they now are, two new checks (the
                                             Samples against the catalog's chapters; the tags), and the limit
and deletes the v2w files that these replace (git keeps them).  Then:
  python3 prime-loader/build_loader_v2x.py starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit KIT
  node prime-loader/tests/test_loader_v2x.js prime-loader/PrimeLoader_v2x.html starter-pack/..._v32.zip
Run from the repository's top folder:  python3 verify/round31/make_v2x.py
"""
import io, json, os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
HERE = os.path.dirname(os.path.abspath(__file__))


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v2x: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the book's table, as it was read from the manuscript of Draft 142 (read_book_table.py wrote the file) ----
BOOK = json.load(io.open(os.path.join(HERE, 'book_table_draft142.json'), encoding='utf-8'))
ADV = BOOK['advanced']                           # Appendix A's 14, in the appendix's order
assert len(ADV) == 14 and len(BOOK['chapters']) == 15 and len(BOOK['table']) == 36
lines = []
for c in BOOK['chapters']:
    assert c['programs'], c
    lines.append("  (%-3s %r, [%s]),\n" % (str(c['num']) + ',', c['loader_title'], ', '.join(repr(str(p)) for p in c['programs'])))
CH = ''.join(lines)

# ---- the build ----
s = rd('prime-loader/build_loader_v2w.py')
s = rep(s, '"""build_loader_v2w.py -- assembles PrimeLoader_v2w.html:', '"""build_loader_v2x.py -- assembles PrimeLoader_v2x.html:', 'build name')
s = rep(s, '    python3 build_loader_v2w.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v2x.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v2x (29 Nov 2026, round 31): v2w\'s page, word for word, with the chapter lists of the book.  CHAPTERS was the\n'
        'Companion Guide\'s chapter plan of 31 Oct 2026, and the book\'s chapters have changed since: FitCheck was in no Sample\n'
        'for Chapters 3, 5 and 6, which describe it; TTestLab and StudRange, which Chapters 9, 11 and 14 name, were "programs of\n'
        'no chapter" and so in Advanced 3; and the tags of the list to tick differed from the book\'s table for 11 programs.\n'
        'Now CHAPTERS is the column "In this book" of the book\'s table (Draft 142), ADVANCED is the 14 Statisticles of the\n'
        'book\'s Appendix A, a Sample for chapters holds what its chapters name less the advanced ones, the build stops if a\n'
        'program is named neither by a chapter nor as advanced, and the limit for a Sample is 1,500,000 characters (Roger,\n'
        '29 Nov 2026, 16:26: "Then lets use a hard limit of 1.5 million for safety"; verify/round31/make_v2x.py).\n', 'build usage and v2x')
s = rep(s, "# The book's chapters (Chapter Plan, 31 Oct 2026): (number, title, programs now, still to come).  v2w: SampleLab (for\n"
        "# Chapter 1) and DescribeLab (for Chapters 2 and 3) are written, as advanced programs of the book's Appendix A, which\n"
        "# its chapters point to, as they point to EpiStats, ErrorRate, RiskLab and TrendTest; so no chapter waits for them.\n"
        "CHAPTERS = [\n"
        "  (1,  'Data, Sampling, and Study Design', [], None),\n"
        "  (2,  'Graphs of Data', ['ScatterLab', 'DataLoad'], None),\n"
        "  (3,  'Describing Data with Numbers', ['DataLoad', 'NormExplorer'], None),\n"
        "  (4,  'Probability', ['BayesTree'], 'ProbLab'),\n"
        "  (5,  'Binomial and Poisson', ['StatDist', 'GaltonBoard'], None),\n"
        "  (6,  'The Normal Distribution', ['NormExplorer', 'Norm3', 'StatDist', 'GaltonBoard'], None),\n"
        "  (7,  'Sampling Distributions and the CLT', ['CentralLimit', 'SampDist', 'GaltonBoard'], None),\n"
        "  (8,  'Confidence Intervals', ['CICatcher', 'ResampLab'], None),\n"
        "  (9,  'Hypothesis Testing: One Sample', ['TTestLabG', 'TDist3D', 'PowerViz', 'FitCheck', 'AnovaLab'], None),\n"
        "  (10, 'Power and Sample Size', ['PowerViz'], None),\n"
        "  (11, 't-Tests: Two Samples', ['TTestLabG', 'TDist3D', 'DataLoad', 'ResampLab'], None),\n"
        "  (12, 'Chi-Square', ['ChiTable', 'FitCheck'], None),\n"
        "  (13, 'Correlation and Regression', ['ScatterLab', 'BiNorm3D'], None),\n"
        "  (14, 'ANOVA', ['AnovaLab', 'DataLoad'], None),\n"
        "  (15, 'Nonparametric Tests', ['RankLab', 'ResampLab', 'DataLoad'], None),\n"
        "]\n",
        "# The book's chapters (v2x, round 31): (number, title, the Statisticles that the book's table of the Statisticles names\n"
        "# for the chapter in its column \"In this book\", the advanced ones too; those with a section of their own in the chapter\n"
        "# come first, in the chapter's order).  Read from the book's Draft 142 (verify/round31/book_table_draft142.json), and\n"
        "# written here by verify/round31/make_v2x.py.  When a chapter of the book gains or loses a Statisticle, this list\n"
        "# changes with it; the book's own verification compares the two at every draft.\n"
        "CHAPTERS = [\n" + CH + "]\n"
        "# The 14 advanced Statisticles, which the book's Appendix A describes one by one, in the appendix's order.  They are in\n"
        "# the advanced Samples and in no Sample for chapters, whatever chapter points to them.\n"
        "ADVANCED = [%s]\n" % ',\n            '.join(', '.join(repr(str(p)) for p in ADV[i:i + 7]) for i in range(0, 14, 7)),
        'CHAPTERS')
s = rep(s, "for num, title, progs, _ in CHAPTERS:\n    for p in progs:\n        assert p in PROGRAMS, (num, p)\nassert ALWAYS_OFFERED in PROGRAMS\n",
        "for num, title, progs in CHAPTERS:\n    assert progs, num                             # v2x: every chapter of the book names a Statisticle\n"
        "    for p in progs:\n        assert p in PROGRAMS, (num, p)\nassert ALWAYS_OFFERED in PROGRAMS\n"
        "assert len(ADVANCED) == len(set(ADVANCED)) and all(p in PROGRAMS for p in ADVANCED) and ALWAYS_OFFERED not in ADVANCED\n", 'CHAPTERS, the checks')
s = rep(s, "# held all 30 programs (the G1 full after 15, the G2 stopped after 13: usb/logs/, 18 Nov).  A chapter group is its\n"
        "# chapters' programs and the flowchart.  The advanced programs (those of no chapter): EpiStats, the longest program\n"
        "# of all, is Advanced 1 by itself (Roger, 18 Nov, 17:25: \"I wounder if we maybe should handle EpiStats separately from\n"
        "# the others?\"; with ErrorRate and TrendTest sent behind it, his G1 would not run it and reset, and sent alone it ran),\n"
        "# and the others are dealt into Advanced 2 and Advanced 3, of about the same size, in alphabetical order within each,\n"
        "# by this script.\n"
        "CHAPTER_GROUPS = [(1, 3), (4, 6), (7, 9), (10, 12), (13, 15)]\n"
        "ALONE = 'EpiStats'\n",
        "# held all 30 programs (the G1 full after 15, the G2 stopped after 13: usb/logs/, 18 Nov).  A chapter group is its\n"
        "# chapters' programs, less the advanced ones (v2x), and the flowchart.  The advanced programs (ADVANCED, above; until\n"
        "# v2x they were \"those of no chapter\"): EpiStats, the longest program\n"
        "# of all, is Advanced 1 by itself (Roger, 18 Nov, 17:25: \"I wounder if we maybe should handle EpiStats separately from\n"
        "# the others?\"; with ErrorRate and TrendTest sent behind it, his G1 would not run it and reset, and sent alone it ran),\n"
        "# and the others are dealt into Advanced 2 and Advanced 3, of about the same size, in alphabetical order within each,\n"
        "# by this script.\n"
        "CHAPTER_GROUPS = [(1, 3), (4, 6), (7, 9), (10, 12), (13, 15)]\n"
        "ALONE = 'EpiStats'\n"
        "# v2x: the most characters that a Sample may send down the cable, a hard limit (Roger, 29 Nov 2026, 16:26: \"Then lets\n"
        "# use a hard limit of 1.5 million for safety\").  It is not a limit of the calculator: on 18 Nov 2026 his G1 held 15\n"
        "# programs (2,104,376 characters) and kept only the name of the 16th, and his G2 stopped at the 14th, at about 1.9\n"
        "# million, having slowed from 0.4 s an answer to 22 s.  It was 1,300,000 from v2g to v2w.\n"
        "LIMIT = 1500000\n", 'the groups, comment and LIMIT')
s = rep(s, "    progs = set(ALWAYS_OFFERED for _ in [0])\n    for num, title, p, _ in CHAPTERS:\n        if a <= num <= b:\n            progs |= set(p)\n",
        "    progs = set(ALWAYS_OFFERED for _ in [0])\n    for num, title, p in CHAPTERS:\n        if a <= num <= b:\n"
        "            progs |= set(k for k in p if k not in ADVANCED)      # v2x: an advanced program stays in the advanced Samples\n", 'the groups, chapters')
s = rep(s, "assert ALONE in PROGRAMS and ALONE not in _in_chapters, ALONE\n"
        "assert all(_chars(ALONE) >= _chars(k) for k in PROGRAMS), 'the program that goes alone is the longest'\n"
        "_adv = sorted((k for k in PROGRAMS if k not in _in_chapters and k != ALONE), key=lambda k: (-_chars(k), k))\n",
        "assert ALONE in ADVANCED and ALONE not in _in_chapters, ALONE\n"
        "assert all(_chars(ALONE) >= _chars(k) for k in PROGRAMS), 'the program that goes alone is the longest'\n"
        "# v2x: every program is named, by a chapter or as advanced (the flowchart goes with every chapter).  Until v2x a program\n"
        "# that no chapter named was taken for an advanced one, and so TTestLab and StudRange were in Advanced 3.\n"
        "_unnamed = sorted(set(PROGRAMS) - set(ADVANCED) - _in_chapters)\n"
        "if _unnamed or set(ADVANCED) & _in_chapters:\n"
        "    sys.exit('STOP: named neither by a chapter of CHAPTERS nor in ADVANCED: %s; in both: %s' % (_unnamed, sorted(set(ADVANCED) & _in_chapters)))\n"
        "_adv = sorted((k for k in ADVANCED if k != ALONE), key=lambda k: (-_chars(k), k))\n", 'the groups, advanced')
s = rep(s, "    assert g['chars'] < 1300000, (g['title'], g['chars'])      # both calculators gave out near 2,000,000 (18 Nov)\n",
        "    if g['chars'] > LIMIT:                                     # both calculators gave out near 2,000,000 (18 Nov)\n"
        "        sys.exit('STOP: %s would send %s characters, and the limit for a Sample is %s' % (g['title'], format(g['chars'], ','), format(LIMIT, ',')))\n",
        'the limit')
s = rep(s, "  'chapters': [{'num': n, 'title': t, 'programs': p, 'coming': c} for n, t, p, c in CHAPTERS],\n",
        "  'chapters': [{'num': n, 'title': t, 'programs': p} for n, t, p in CHAPTERS],\n"
        "  'advanced': ADVANCED,                          # v2x\n"
        "  'limit': LIMIT,                                # v2x\n", 'catalog')
s = rep(s, "print('index.html -> ' + page + '; Data Loader link: ' + DL_URL)\n",
        "print('index.html -> ' + page + '; Data Loader link: ' + DL_URL)\n"
        "for _i, g in enumerate(GROUPS):                  # v2x: the Samples, for the round's record\n"
        "    print('Sample %d, %s: %d program%s, %s characters by cable: %s' % (_i + 1, g['title'].replace('\\u2013', '-'), len(g['programs']), '' if len(g['programs']) == 1 else 's', format(g['chars'], ','), ', '.join(g['programs'])))\n"
        "print('the limit for a Sample: %s characters; the largest Sample: %s' % (format(LIMIT, ','), format(max(g['chars'] for g in GROUPS), ',')))\n",
        'build, the Samples printed')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2w.html')", "os.path.join(HERE, 'PrimeLoader_v2x.html')", 'build out')
s = rep(s, "  'loader': 'v2w',", "  'loader': 'v2x',", 'build version')
s = rep(s, "'loader_template_v2w.html'", "'loader_template_v2x.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2w.py:', '<!-- Written by build_loader_v2x.py:', 'build index note')
for gone in ("'PrimeLoader_v2w.html'", "'loader': 'v2w'", "'loader_template_v2w.html'", 'build_loader_v2w.py:', "'ProbLab'", "'coming'", '1300000', ', _ in CHAPTERS'):
    assert gone not in s, 'a v2w name or the old plan is left in the build: ' + gone
wr('prime-loader/build_loader_v2x.py', s)
os.remove('prime-loader/build_loader_v2w.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v2w.html')
s = rep(s, '/* PrimeLoader v2w (29 Nov 2026, round 30).',
        '/* PrimeLoader v2x (29 Nov 2026, round 31).  v2w\'s page, word for word.  What changed is in the catalog that the build\n'
        '   writes: the chapter lists are the book\'s (the column "In this book" of its table of the Statisticles), so each\n'
        '   Sample for chapters holds the programs that its chapters name, the 14 advanced Statisticles are the ones of the\n'
        '   book\'s Appendix A, and the tag beside a program in the list to tick names the book\'s chapters for it.  No Sample\n'
        '   is over 1,500,000 characters (Roger, 16:26: "Then lets use a hard limit of 1.5 million for safety"). */\n'
        '/* PrimeLoader v2w (29 Nov 2026, round 30).', 'template note')
wr('prime-loader/loader_template_v2x.html', s)
os.remove('prime-loader/loader_template_v2w.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v2w.js')
s = rep(s, '// test_loader_v2w.js -- drives PrimeLoader_v2w.html in Chromium', '// test_loader_v2x.js -- drives PrimeLoader_v2x.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2w.js PrimeLoader_v2w.html PACK.zip\n//\n',
        'node tests/test_loader_v2x.js PrimeLoader_v2x.html PACK.zip\n//\n'
        '// v2x (29 Nov 2026, round 31): test_loader_v2w.js with the page\'s new name and the Samples as the book\'s chapters make\n'
        '// them.  Sample 1 gains FitCheck; Sample 2 gains FitCheck and the app; Sample 3 gains TTestLab, and is 11 programs by\n'
        '// cable and the app; Sample 4 is ChiTable, FitCheck, PowerViz, RankLab, ResampLab, TestChooser, TTestLab and TTestLabG;\n'
        '// Sample 5 gains StudRange and loses DataLoad; the advanced programs other than EpiStats are the 13 of the book\'s\n'
        '// Appendix A, six in Advanced 2 and seven in Advanced 3.  Two checks are new: each Sample for chapters against the\n'
        '// catalog\'s chapters, and the tags of the list to tick.  The limit for a Sample is 1,500,000 characters (Roger, 16:26:\n'
        '// "Then lets use a hard limit of 1.5 million for safety").  verify/round31/make_v2x.py made this file.\n', 'test usage and v2x')
s = rep(s, "CAT0.loader === 'v2w'", "CAT0.loader === 'v2x'", 'test catalog version')
s = rep(s, 'PrimeLoader_v2w\\.html\\?data=1$', 'PrimeLoader_v2x\\.html\\?data=1$', 'test data link')
s = rep(s, 'url=PrimeLoader_v2w\\.html"', 'url=PrimeLoader_v2x\\.html"', 'test noscript')
s = rep(s, '/^HP Prime Loader, v2w, straight down the cable\\. /', '/^HP Prime Loader, v2x, straight down the cable\\. /', 'test log')
# the two new checks, after the check of the eight groups
s = rep(s, "        JSON.stringify(GROUPS.map(g => [g.title, g.programs.length])));\n"
        "  check('... with no group chosen yet the page asks for one, and there is nothing to download',",
        "        JSON.stringify(GROUPS.map(g => [g.title, g.programs.length])));\n"
        "  // v2x (round 31): the chapter lists are the book's, and a Sample for chapters is made from them\n"
        "  const CHS = await page.evaluate(() => CAT.chapters), ADV = await page.evaluate(() => CAT.advanced);\n"
        "  const wantOf = g => { const [a, b] = g.title.replace('Chapters ', '').split('–').map(Number); const w = new Set(['TestChooser']);\n"
        "    CHS.filter(c => c.num >= a && c.num <= b).forEach(c => c.programs.filter(n => !ADV.includes(n)).forEach(n => w.add(n))); return [...w].sort(); };\n"
        "  check('v2x: a Sample for chapters holds every Statisticle that the catalog names for one of its chapters, less the 14 advanced ones, and the flowchart, and nothing else; the 14 advanced Statisticles are in Samples 6 to 8 and in no other; every Statisticle is named by a chapter, or is advanced, or is the flowchart; and every one of the 15 chapters names a Statisticle',\n"
        "        ADV.length === 14 && CHS.length === 15 && CHS.every(c => c.programs.length >= 2 && c.programs.every(n => names.includes(n))) &&\n"
        "        GROUPS.slice(0, 5).every(g => JSON.stringify(g.programs.slice().sort()) === JSON.stringify(wantOf(g))) &&\n"
        "        JSON.stringify(GROUPS.slice(5).flatMap(g => g.programs).sort()) === JSON.stringify(ADV.slice().sort()) &&\n"
        "        names.every(n => n === 'TestChooser' || ADV.includes(n) || CHS.some(c => c.programs.includes(n))),\n"
        "        JSON.stringify(GROUPS.map(g => g.programs)));\n"
        "  const tagOf = n => page.$eval('label.prog:has(#p_' + n + ')', l => (l.querySelector('.ch') || { textContent: '' }).textContent);\n"
        "  const TAGS = { FitCheck: 'Ch. 3, 5, 6, 9, 12', TTestLab: 'Ch. 9, 11', TTestLabG: 'Ch. 9, 11', DataLoad: 'Ch. 1, 2', StudRange: 'Ch. 14', RankLab: 'Ch. 11, 13, 14, 15', CentralLimit: 'Ch. 4, 7',\n"
        "                 SampleLab: 'Ch. 1, 7', EpiStats: 'Ch. 8, 12', AgreeLab: '', BurrLab: '', TestChooser: 'any chapter' };\n"
        "  const tagsNow = {}; for (const n of Object.keys(TAGS)) tagsNow[n] = await tagOf(n);\n"
        "  check('v2x: the tag beside a program in the list to tick names the chapters that the book\\'s table names for it (FitCheck: Ch. 3, 5, 6, 9, 12; TTestLab: Ch. 9, 11; DataLoad: Ch. 1, 2; StudRange: Ch. 14), an advanced program that chapters point to has its chapters too (SampleLab: Ch. 1, 7), and one that no chapter names has no tag (AgreeLab)',\n"
        "        JSON.stringify(tagsNow) === JSON.stringify(TAGS) && names.every(n => n === 'TestChooser' || CHS.some(c => c.programs.includes(n)) || ADV.includes(n)), JSON.stringify(tagsNow));\n"
        "  check('... with no group chosen yet the page asks for one, and there is nothing to download',", 'test, the two new checks')
# the Samples as they now are
s = rep(s, "=== 'Chapters 7–9: AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLabG.'",
        "=== 'Chapters 7–9: AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLab, TTestLabG.'", 'test, Sample 3 summary')
s = rep(s, "check('its zip: the group\\'s ten programs and the app, byte for byte, and nothing else', g7Same && g7.programs.length === 11 &&",
        "check('its zip: the group\\'s eleven programs and the app, byte for byte, and nothing else', g7Same && g7.programs.length === 12 &&", 'test, Sample 3 zip')
s = rep(s, '/Downloaded HP_Prime_Chapters_7-9\\.zip \\(13 files\\)\\. Now go on to the next step/', '/Downloaded HP_Prime_Chapters_7-9\\.zip \\(14 files\\)\\. Now go on to the next step/', 'test, Sample 3 files')
s = rep(s, "=== ['ChiTable', 'DataLoad', 'FitCheck', 'PowerViz', 'ResampLab', 'TDist3D', 'TestChooser', 'TTestLabG'].map(CN).join(', ')",
        "=== ['ChiTable', 'FitCheck', 'PowerViz', 'RankLab', 'ResampLab', 'TestChooser', 'TTestLab', 'TTestLabG'].map(CN).join(', ')", 'test, Sample 4 programs')
s = rep(s, "/^Ready to send 10 programs\\. CentralLimit \\(an app or data\\) does not travel the Statisticles way: it goes by the official HP way, 2\\) below\\.$/",
        "/^Ready to send 11 programs\\. CentralLimit \\(an app or data\\) does not travel the Statisticles way: it goes by the official HP way, 2\\) below\\.$/", 'test, Sample 3 by cable')
s = rep(s, 'the other fifteen advanced programs are seven in Advanced 2 and eight in Advanced 3 (v2w)',
        'the other thirteen advanced programs are six in Advanced 2 and seven in Advanced 3 (v2x: the 14 of the book\\\'s Appendix A)', 'test advanced groups, words')
s = rep(s, "programs.length === 7 && CATALOG.groups.find(g => g.id === 'a3').programs.length === 8",
        "programs.length === 6 && CATALOG.groups.find(g => g.id === 'a3').programs.length === 7", 'test advanced groups, counts')
s = rep(s, "st.done && big.id === 'c7' && bigNames.length === 10 &&", "st.done && big.id === 'c7' && bigNames.length === 11 &&", 'test, the largest Sample')
s = rep(s, "and no group is over 1,300,000 characters (both calculators gave out near 2,000,000)'",
        "and no group is over 1,500,000 characters, the hard limit of v2x (Roger, 29 Nov 2026: \"Then lets use a hard limit of 1.5 million for safety\"; both calculators gave out near 2,000,000)'", 'test, the limit, words')
s = rep(s, '&& g.chars < 1300000), [charsCable,', '&& g.chars <= CATALOG.limit) && CATALOG.limit === 1500000, [charsCable,', 'test, the limit')
# Sample 2 holds the app now: it has no source to compare
s = rep(s, "bst.done && bgot.programs[B.calc] === bsrc && bgot.programs.Sudoku === 'OLD SUDOKU' && c4.every(n => bgot.programs[CN(n)] === packSource(n)) &&",
        "bst.done && bgot.programs[B.calc] === bsrc && bgot.programs.Sudoku === 'OLD SUDOKU' && c4.filter(n => CATALOG.programs[n].src).every(n => bgot.programs[CN(n)] === packSource(n)) && c4.includes('CentralLimit') &&",
        'test, the bonus and Sample 2')
for gone in ("CAT0.loader === 'v2w'", 'PrimeLoader_v2w\\.html', '1300000', "'TDist3D', 'TestChooser', 'TTestLabG'].map"):
    assert gone not in s, 'a v2w name or count is left in the test: ' + gone
wr('prime-loader/tests/test_loader_v2x.js', s)
os.remove('prime-loader/tests/test_loader_v2w.js')
for f in ('prime-loader/tests/test_loader_v2w_output.txt', 'prime-loader/PrimeLoader_v2w.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v2x: wrote build_loader_v2x.py, loader_template_v2x.html, tests/test_loader_v2x.js; removed their v2w files and PrimeLoader_v2w.html')
