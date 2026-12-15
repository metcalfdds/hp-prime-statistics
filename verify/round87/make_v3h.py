#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3h.py -- round 87 (14 Dec 2026): the Prime Loader v3h, v3g's page built from starter pack v41, with the Samples of
the book's four volumes.

Why: the book's Volume I is now the A-to-Z edition (Draft 201): 26 Statisticles and DataLoad, with no chapters, and the
other 37 programs go to three later volumes (Roger, 14 Dec 2026, 19:34 and 20:00).  The Loader's Samples were made from
the old draft's chapters (CHAPTERS, ADVANCED, SECTIONS, CHAPTER_GROUPS).  Asked at 22:00 how a real HP Prime should get
Volume I, Roger chose "By topic, course order" (three Samples that follow a typical course, so the programs that a class
uses at the same time travel together) over the alphabet, and for the later volumes "By volume".  So v3h's Samples are:
  1 Volume I (data, probability, and distributions)     SampleLab, TankLab, FishLab, DescribeLab, DataLoad, BayesTree,
                                                         CoinLab, MontyLab, GaltonBoard, StatDist, Norm3, NormExplorer
  2 Volume I (sampling, estimates, and tests for means)  CentralLimit, SampDist, CICatcher, TDist3D, PowerViz, TTestLabG,
                                                         ResampLab
  3 Volume I (counts, relationships, and groups)         ChiTable, DiceLab, FitCheck, CorrLab, ScatterLab, AnovaLab, RankLab
    (TestChooser in each of the three)
  4 Volume II (research methods)       5 Volume III (applied statistics)    6 Volume III (FDAES by itself)
  7 Volume III (FinanceLab by itself)  8 Volume IV (advanced statistics)    9 Volume IV (EpiStats by itself)
The tag beside a program in the list to tick names its volume (TestChooser: "Volume I, every Sample").  A Sample's zip
for the Connectivity Kit is HP_Prime_Sample_N.zip.  Five of the programs' descriptions take the book's words (no
"chance", no "with a finger", "rotate" for "turn", "z-scores", "t-curve").  Starter pack v41 has TestChooser beta ver02,
which gains an older name, so the cable's counts change: 6,514,888 characters, 206,910 reports of a G1, 12,772 of a G2,
under 207 names (verify/round87/README.md shows how they were counted).

Run from the repository's top folder:  python3 verify/round87/make_v3h.py
Then:  python3 prime-loader/build_loader_v3h.py starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3h.js PrimeLoader_v3h.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip)
"""
import io, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3h: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


def cut(s, start, end, new, where):
    """the text from `start` up to (not including) `end`, each found once, becomes `new`"""
    if s.count(start) != 1 or s.count(end) != 1:
        raise SystemExit('make_v3h: %s: start %d times, end %d times' % (where, s.count(start), s.count(end)))
    a, b = s.index(start), s.index(end)
    assert a < b, where
    return s[:a] + new + s[b:]


VOLUMES = '''# v3h (round 87): the book's four volumes (Roger, 14 Dec 2026, 19:34: "Ok I want to only use the Statisticles that work
# for the undergraduate statistics class.  We can put the more advanced ones and the forensics and business in later
# volumes"; 20:00: ConfoundLab to Volume 2, TTestLab to Volume 3, BiNorm3D to Volume 4).  Volume I is the A-to-Z
# edition's 26 Statisticles and DataLoad; the later volumes are the first sort of that evening (the manuscript's
# records, REORG_PLAN_v8.md).  (the volume's number, a few words for it, its programs)
VOLUMES = [
  ('I',   'the course', ['AnovaLab', 'BayesTree', 'CentralLimit', 'ChiTable', 'CICatcher', 'CoinLab', 'CorrLab', 'DataLoad',
                         'DescribeLab', 'DiceLab', 'FishLab', 'FitCheck', 'GaltonBoard', 'MontyLab', 'Norm3', 'NormExplorer',
                         'PowerViz', 'RankLab', 'ResampLab', 'SampDist', 'SampleLab', 'ScatterLab', 'StatDist', 'TankLab',
                         'TDist3D', 'TestChooser', 'TTestLabG']),
  ('II',  'research methods', ['AgreeLab', 'CheckLab', 'ConfoundLab', 'DesignChooser', 'GraphLab', 'HotSpotLab', 'MeasureLab',
                               'NetworkLab', 'RateLab', 'RRLab', 'RTMLab', 'SeriesLab']),
  ('III', 'applied statistics', ['BenfordLab', 'DNAMixLR', 'ErrorRate', 'ExhibitLab', 'FDAES', 'FinanceLab', 'GlassLab',
                                 'IDLab', 'LineupLab', 'LRLab', 'MetaLab', 'NetLab', 'ProfileLab', 'RiskLab', 'SurvLab',
                                 'TippettLab', 'TTestLab']),
  ('IV',  'advanced statistics', ['BayesLab', 'BiNorm3D', 'BurrLab', 'EpiStats', 'OCLab', 'RegressLab', 'StudRange',
                                  'TrendTest']),
]
# v3h: Volume I's Samples for a real HP Prime, in the order of a typical course, so that the programs a class uses at the
# same time travel together (Roger, 14 Dec 2026, about 22:00, chose "By topic, course order" over the alphabet):
# (a few words for the Sample, its programs).  The flowchart, TestChooser, goes with each of them.
VOLUME_I_SAMPLES = [
  ('data, probability, and distributions', ['SampleLab', 'TankLab', 'FishLab', 'DescribeLab', 'DataLoad', 'BayesTree',
                                            'CoinLab', 'MontyLab', 'GaltonBoard', 'StatDist', 'Norm3', 'NormExplorer']),
  ('sampling, estimates, and tests for means', ['CentralLimit', 'SampDist', 'CICatcher', 'TDist3D', 'PowerViz', 'TTestLabG',
                                                'ResampLab']),
  ('counts, relationships, and groups', ['ChiTable', 'DiceLab', 'FitCheck', 'CorrLab', 'ScatterLab', 'AnovaLab', 'RankLab']),
]
ALWAYS_OFFERED = 'TestChooser'      # the flowchart fits every Sample of Volume I: it goes with each

'''

ASSERTS = '''_vol = [p for _, _, ps in VOLUMES for p in ps]                            # v3h
assert len(_vol) == len(set(_vol)) and sorted(_vol) == sorted(PROGRAMS), 'every program is in exactly one volume'
_s1 = [p for _, ps in VOLUME_I_SAMPLES for p in ps]
assert len(_s1) == len(set(_s1)) and sorted(_s1 + [ALWAYS_OFFERED]) == sorted(VOLUMES[0][2]), \\
    "Volume I's Samples hold Volume I's programs, each once, and the flowchart goes with every one"

'''

GROUPS_NOTE = '''# Samples for a real HP Prime, because neither of Roger's calculators held all the programs (the G1 full after 15, the
# G2 stopped after 13: usb/logs/, 18 Nov 2026).  v2g to v3g made them from the old draft's chapters (Roger, 18 Nov 2026:
# "for a physical G1 or G2 choose 1) Ch 1-3, 2) Ch 4-6 ..."); v3h makes them from the volumes: Volume I in the three
# Samples of VOLUME_I_SAMPLES, each with the flowchart, and each later volume in one Sample, less any program that goes
# alone (ALONE_AT, below), which is a Sample of its own after it.  EpiStats went alone from v2h (Roger, 18 Nov 2026,
# 17:25: "I wounder if we maybe should handle EpiStats separately from the others?"; with ErrorRate and TrendTest sent
# behind it, his G1 would not run it and reset, and sent alone it ran).
'''

GROUPS_CODE = '''# v3h: the groups (VOLUMES and VOLUME_I_SAMPLES, above), sized by the characters each program sends down the cable.
def _chars(k):
    return src_len.get(k, 0)
GROUPS = []
for words, progs in VOLUME_I_SAMPLES:
    GROUPS.append({'title': 'Volume I (%s)' % words, 'programs': sorted(set(progs) | {ALWAYS_OFFERED}, key=str.lower)})
for num, words, progs in VOLUMES[1:]:
    rest = [k for k in progs if _chars(k) <= ALONE_AT]
    if rest:
        GROUPS.append({'title': 'Volume %s (%s)' % (num, words), 'programs': sorted(rest, key=str.lower)})
    for k in sorted((k for k in progs if _chars(k) > ALONE_AT), key=str.lower):
        GROUPS.append({'title': 'Volume %s (%s by itself)' % (num, k), 'programs': [k]})
for _n, g in enumerate(GROUPS, start=1):         # the page numbers the Samples in this order; the Kit's zip is HP_Prime_Sample_N
    g['id'], g['file'] = 'g%d' % _n, 'Sample_%d' % _n
assert all(_chars(k) <= ALONE_AT for k in VOLUMES[0][2]), 'no program of Volume I goes alone'
for g in GROUPS:
    g['chars'] = sum(_chars(k) for k in g['programs'])
    assert len(g['programs']) == 1 or all(_chars(k) <= ALONE_AT for k in g['programs']), g['title']   # v3a
    if g['chars'] > LIMIT:                                     # both calculators gave out near 2,000,000 (18 Nov)
        sys.exit('STOP: %s would send %s characters, and the limit for a Sample is %s' % (g['title'], format(g['chars'], ','), format(LIMIT, ',')))
assert sorted(set(k for g in GROUPS for k in g['programs'])) == sorted(PROGRAMS), 'every program is in a group'
'''

# ---- the build ----
s = rd('prime-loader/build_loader_v3g.py')
s = rep(s, '"""build_loader_v3g.py -- assembles PrimeLoader_v3g.html: the page template, the loader\'s core, the Data Loader\'s core\n'
           '(for its zip writer), the USB core, the chapter list, and every program file from a starter pack, embedded so the\n'
           'page works offline.',
        '"""build_loader_v3h.py -- assembles PrimeLoader_v3h.html: the page template, the loader\'s core, the Data Loader\'s core\n'
        '(for its zip writer), the USB core, the book\'s volumes and Samples, and every program file from a starter pack,\n'
        'embedded so the page works offline.', 'build name')
s = rep(s, '    python3 build_loader_v3g.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3h.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3h (14 Dec 2026, round 87): for starter pack v41, in which TestChooser is beta ver02; the Samples are the book\'s four\n'
        'volumes (VOLUMES), Volume I in three Samples in the order of a typical course (VOLUME_I_SAMPLES), in place of the\n'
        'old draft\'s chapters; and five descriptions in the book\'s words (verify/round87/make_v3h.py).\n', 'build usage and v3h')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3g.html')", "os.path.join(HERE, 'PrimeLoader_v3h.html')", 'build out')
s = rep(s, "  'loader': 'v3g',", "  'loader': 'v3h',", 'build version')
s = rep(s, "'loader_template_v3g.html'", "'loader_template_v3h.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3g.py:', '<!-- Written by build_loader_v3h.py:', 'build index note')
# the descriptions in the book's words (v3h)
s = rep(s, "'Correlation in 3-D: turn the bivariate normal with a finger'", "'Correlation in 3-D: rotate the bivariate normal on the touch screen'", 'BiNorm3D')
s = rep(s, "'The normal curve: areas, z scores, your own data'", "'The normal curve: areas, z-scores, your own data'", 'NormExplorer')
s = rep(s, "'Build a scatterplot with your finger; fit the line'", "'Build a scatterplot on the touch screen, and fit the line'", 'ScatterLab')
s = rep(s, "\"Student's t as a surface: every t curve at once, turned with a finger\"", "\"Student's t as a surface: every t-curve at once, rotated on the touch screen\"", 'TDist3D')
s = rep(s, "'Crime hot spots, and what chance alone draws on a map'", "'Crime hot spots, and what random scatter alone draws on a map'", 'HotSpotLab')
# the chapters, the advanced programs and the sections give way to the volumes
s = cut(s, "# The book's chapters (v2x, round 31): (number, title,", "\nDATA = {", VOLUMES.rstrip('\n') + '\n', 'chapters block')
s = cut(s, "for num, title, progs in CHAPTERS:\n", "# Groups for a real HP Prime (Roger, 18 Nov 2026, 16:16", ASSERTS, 'asserts')
s = cut(s, "# Groups for a real HP Prime (Roger, 18 Nov 2026, 16:16", "# v3a (round 72): a program of more than ALONE_AT characters", GROUPS_NOTE, 'groups note')
s = cut(s, "# The groups (see CHAPTER_GROUPS), sized by the characters each program sends down the cable.", "\nbuf = io.BytesIO()", GROUPS_CODE, 'groups code')
s = rep(s, "  'chapters': [{'num': n, 'title': t, 'programs': p} for n, t, p in CHAPTERS],\n"
           "  'advanced': ADVANCED,                          # v2x\n"
           "  'sections': [{'num': n, 'words': w, 'programs': p} for n, w, p in SECTIONS],      # v3a\n",
        "  'chapters': [],                                # v3h: the book has no chapters now; the page's hidden chapter list stays empty\n"
        "  'volumes': [{'num': n, 'words': w, 'programs': p} for n, w, p in VOLUMES],         # v3h\n", 'catalog')
_code = s[s.index('"""', s.index('"""') + 3) + 3:]          # the history in the docstring keeps the old names
for gone in ('CHAPTERS', 'ADVANCED', 'SECTIONS', 'CHAPTER_GROUPS', "ALONE = ", '_sectioned', '_in_chapters'):
    assert gone not in _code, gone
wr('prime-loader/build_loader_v3h.py', s)
os.remove('prime-loader/build_loader_v3g.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v3g.html')
s = rep(s, '/* PrimeLoader v3g (14 Dec 2026, round 86).',
        '/* PrimeLoader v3h (14 Dec 2026, round 87).  Built from starter pack v41, in which TestChooser is beta ver02, with the\n'
        '   Samples of the book\'s four volumes that the build now writes: Volume I in three Samples in the order of a typical\n'
        '   course, each with TestChooser, and the later volumes after them, a program of more than 250,000 characters by\n'
        '   itself.  The tag beside a program in the list to tick names its volume (chaptersOf). */\n'
        '/* PrimeLoader v3g (14 Dec 2026, round 86).', 'template comment')
s = rep(s, "// The chapters each program belongs to, for the small tag beside its name.\n"
           "function chaptersOf(name) {\n"
           "  const n = CAT.chapters.filter(c => c.programs.includes(name)).map(c => c.num);\n"
           "  const sec = (CAT.sections || []).filter(c => c.programs.includes(name)).map(c => 'Section ' + c.num);      // v3a\n"
           "  return name === CAT.always ? 'any chapter' : n.length ? 'Ch. ' + n.join(', ') : sec.length ? sec.join(', ') : '';\n"
           "}\n",
        "// v3h: the volume each program belongs to, for the small tag beside its name; the flowchart goes with every Sample\n"
        "// of Volume I.  (Until v3g the tag named the old draft's chapters.)\n"
        "function chaptersOf(name) {\n"
        "  const v = (CAT.volumes || []).filter(c => c.programs.includes(name)).map(c => 'Volume ' + c.num);\n"
        "  return name === CAT.always ? 'Volume I, every Sample' : v.join(', ');\n"
        "}\n", 'template tag')
wr('prime-loader/loader_template_v3h.html', s)
os.remove('prime-loader/loader_template_v3g.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v3g.js')
s = rep(s, '// test_loader_v3g.js -- drives PrimeLoader_v3g.html in Chromium', '// test_loader_v3h.js -- drives PrimeLoader_v3h.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3g.js PrimeLoader_v3g.html PACK.zip\n//\n',
        'node tests/test_loader_v3h.js PrimeLoader_v3h.html PACK.zip\n//\n'
        '// v3h (14 Dec 2026, round 87): test_loader_v3g.js with the page\'s new name, the Samples of the book\'s four volumes in\n'
        '// place of the old draft\'s chapters (nine Samples: Volume I in three, each with TestChooser; Volume II; Volume III,\n'
        '// FDAES by itself, FinanceLab by itself; Volume IV, EpiStats by itself), the volume in the tag beside a program, the\n'
        '// zips named HP_Prime_Sample_N.zip, and the cable\'s counts with TestChooser beta ver02: 6,514,888 characters, 206,910\n'
        '// reports of a G1 and 12,772 of a G2, under 207 names.  Sample 1 is 13 programs, and the page names the programs of a\n'
        '// choice in its next steps only up to 8 and in what happened only up to 12, so the check of Sample 1\'s send reads the\n'
        '// sentences that the page writes for 13, and the two programs ticked further on keep the named forms tested.  The\n'
        '// largest Sample, Volume III\'s, holds no app, so the page\'s sentence about the app is read after Sample 2, in the loop\n'
        '// that sends every Sample, and the largest Sample\'s report is asked to say nothing of an app.  Every other check is\n'
        '// v3g\'s.  verify/round87/make_v3h.py made this file.\n', 'test usage and v3h')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3g'", "CAT0.loader === 'v3h'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3g\\.html\\?data=1$', 'PrimeLoader_v3h\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3g\\.html"', 'url=PrimeLoader_v3h\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3g, straight down the cable\\. /', '/^HP Prime Loader, v3h, straight down the cable\\. /', 'test log')
# the list to tick: the tags name the volume
b = rep(b, "check('\"Only the programs I tick\": the list of 64 shows, each with what it does and its chapters; nothing ticked, so Load is off',\n"
           "        await page.isVisible('#proglist') && await page.locator('#proglist .prog .what').count() === 64 && /Ch\\. 9, 11/.test(await page.textContent('label.prog:has(#p_TTestLabG)')) &&\n"
           "        /any chapter/.test(await page.textContent('label.prog:has(#p_TestChooser)'))",
        "check('\"Only the programs I tick\": the list of 64 shows, each with what it does and its volume; nothing ticked, so Load is off',\n"
        "        await page.isVisible('#proglist') && await page.locator('#proglist .prog .what').count() === 64 && (await page.textContent('label.prog:has(#p_TTestLabG) .ch')) === 'Volume I' &&\n"
        "        (await page.textContent('label.prog:has(#p_TestChooser) .ch')) === 'Volume I, every Sample'", 'test list tags')
# part 9: the nine Samples
b = cut(b, "  check('a real HP Prime: step 2 offers twelve groups", "  check('... with no group chosen yet the page asks for one, and there is nothing to download'",
        "  const T9 = ['Volume I (data, probability, and distributions)', 'Volume I (sampling, estimates, and tests for means)', 'Volume I (counts, relationships, and groups)',\n"
        "              'Volume II (research methods)', 'Volume III (applied statistics)', 'Volume III (FDAES by itself)', 'Volume III (FinanceLab by itself)',\n"
        "              'Volume IV (advanced statistics)', 'Volume IV (EpiStats by itself)'];\n"
        "  check('a real HP Prime: step 2 offers nine Samples and neither \"All the programs\" nor \"One chapter\" (neither calculator held all 30 on 18 Nov): (v3h) Volume I in three, in the order of a typical course, each with TestChooser; Volume II; Volume III, FDAES by itself and FinanceLab by itself; Volume IV and EpiStats by itself; every program is in a Sample',\n"
        "        !(await page.isVisible('#w_all')) && !(await page.isVisible('#w_chapter')) && await page.isChecked('#w_group') && await page.isVisible('#group') &&\n"
        "        JSON.stringify(GROUPS.map(g => g.title)) === JSON.stringify(T9) && JSON.stringify(GROUPS.map(g => g.id)) === JSON.stringify(T9.map((t, i) => 'g' + (i + 1))) &&\n"
        "        JSON.stringify(await page.$$eval('#group option', o => o.map(x => x.value))) === JSON.stringify([''].concat(GROUPS.map(g => g.id))) &&\n"
        "        names.every(n => GROUPS.some(g => g.programs.includes(n))) && GROUPS.every(g => g.programs.length >= (['g6', 'g7', 'g9'].includes(g.id) ? 1 : 3) && g.programs.every(n => names.includes(n))) &&\n"
        "        GROUPS[5].programs.join() === 'FDAES' && GROUPS[6].programs.join() === 'FinanceLab' && GROUPS[8].programs.join() === 'EpiStats' &&\n"
        "        GROUPS.slice(0, 3).every(g => g.programs.includes('TestChooser')) && GROUPS.every((g, i) => GROUPS.every((h, j) => i === j || !g.programs.some(n => n !== 'TestChooser' && h.programs.includes(n)))),\n"
        "        JSON.stringify(GROUPS.map(g => [g.title, g.programs.length])));\n"
        "  // v3h (round 87): the volumes are the catalog's, and each Sample is made from them\n"
        "  const VOL = await page.evaluate(() => CAT.volumes), CHS = await page.evaluate(() => CAT.chapters);\n"
        "  const volOf = n => VOL.find(v => v.programs.includes(n)).num;\n"
        "  check('v3h: the catalog has the book\\'s four volumes, which hold every program once (27, 12, 17 and 8) and no chapter; Samples 1 to 3 hold Volume I between them, each program once and TestChooser in each; every later Sample holds programs of one volume, the one its title names, and together they hold the later volumes; no Sample of more than one program holds a program of more than 250,000 characters',\n"
        "        VOL.length === 4 && JSON.stringify(VOL.map(v => [v.num, v.programs.length])) === JSON.stringify([['I', 27], ['II', 12], ['III', 17], ['IV', 8]]) && CHS.length === 0 &&\n"
        "        JSON.stringify(VOL.flatMap(v => v.programs).sort()) === JSON.stringify(names.slice().sort()) &&\n"
        "        JSON.stringify(GROUPS.slice(0, 3).flatMap(g => g.programs.filter(n => n !== 'TestChooser')).concat(['TestChooser']).sort()) === JSON.stringify(VOL[0].programs.slice().sort()) &&\n"
        "        GROUPS.slice(3).every(g => g.programs.every(n => volOf(n) === g.title.match(/^Volume ([IV]+) /)[1])) &&\n"
        "        JSON.stringify(GROUPS.slice(3).flatMap(g => g.programs).sort()) === JSON.stringify(VOL.slice(1).flatMap(v => v.programs).sort()),\n"
        "        JSON.stringify(GROUPS.map(g => g.programs)));\n"
        "  const tagOf = n => page.$eval('label.prog:has(#p_' + n + ')', l => (l.querySelector('.ch') || { textContent: '' }).textContent);\n"
        "  const TAGS = { FitCheck: 'Volume I', TTestLab: 'Volume III', TTestLabG: 'Volume I', DataLoad: 'Volume I', StudRange: 'Volume IV', RankLab: 'Volume I', CentralLimit: 'Volume I',\n"
        "                 SampleLab: 'Volume I', EpiStats: 'Volume IV', AgreeLab: 'Volume II', BurrLab: 'Volume IV', TestChooser: 'Volume I, every Sample', ConfoundLab: 'Volume II', BiNorm3D: 'Volume IV',\n"
        "                 TankLab: 'Volume I', MontyLab: 'Volume I', DiceLab: 'Volume I', CorrLab: 'Volume I', LRLab: 'Volume III', FDAES: 'Volume III', CheckLab: 'Volume II', FinanceLab: 'Volume III' };\n"
        "  const tagsNow = {}; for (const n of Object.keys(TAGS)) tagsNow[n] = await tagOf(n);\n"
        "  const tagsAll = {}; for (const n of names) tagsAll[n] = await tagOf(n);\n"
        "  check('v3h: the tag beside a program in the list to tick names its volume (TTestLab: Volume III; ConfoundLab: Volume II; BiNorm3D: Volume IV; TTestLabG: Volume I), and TestChooser\\'s says that it goes with every Sample of Volume I; every program has its volume\\'s tag',\n"
        "        JSON.stringify(tagsNow) === JSON.stringify(TAGS) && names.every(n => tagsAll[n] === (n === 'TestChooser' ? 'Volume I, every Sample' : 'Volume ' + volOf(n))), JSON.stringify(tagsNow));\n",
        'test part 9 Samples')
b = rep(b, "  await page.selectOption('#group', 'c7');\n  check('a real HP Prime: step 3 is the Connectivity Kit",
        "  await page.selectOption('#group', 'g2');\n  check('a real HP Prime: step 3 is the Connectivity Kit", 'test select g2')
b = rep(b, "(await page.textContent('#summary')) === 'Chapters 7–9: AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLab, TTestLabG.'",
        "(await page.textContent('#summary')) === 'Volume I (sampling, estimates, and tests for means): CentralLimit, CICatcher, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLabG.'", 'test summary g2')
b = rep(b, "check('Chapters 7–9 download as HP_Prime_Chapters_7-9.zip, the name the step shows', dl.suggestedFilename() === 'HP_Prime_Chapters_7-9.zip' && (await page.textContent('#zipname3')) === 'HP_Prime_Chapters_7-9.zip'",
        "check('Sample 2 downloads as HP_Prime_Sample_2.zip, the name the step shows', dl.suggestedFilename() === 'HP_Prime_Sample_2.zip' && (await page.textContent('#zipname3')) === 'HP_Prime_Sample_2.zip'", 'test zip g2')
b = rep(b, "const g7 = GROUPS.find(g => g.id === 'c7');", "const g7 = GROUPS.find(g => g.id === 'g2');", 'test g7')
b = rep(b, "check('its zip: the group\\'s eleven programs and the app, byte for byte, and nothing else', g7Same && g7.programs.length === 12",
        "check('its zip: the Sample\\'s seven programs and the app, byte for byte, and nothing else', g7Same && g7.programs.length === 8", 'test zip contents g2')
b = rep(b, "/Downloaded HP_Prime_Chapters_7-9\\.zip \\(14 files\\)\\. Now go on to the next step/", "/Downloaded HP_Prime_Sample_2\\.zip \\(10 files\\)\\. Now go on to the next step/", 'test status g2')
b = rep(b, "  await page.selectOption('#group', 'c10');\n  const g10 = GROUPS.find(g => g.id === 'c10');",
        "  await page.selectOption('#group', 'g3');\n  const g10 = GROUPS.find(g => g.id === 'g3');", 'test g3')
b = rep(b, "(await page.textContent('#realprogs')) === ['ChiTable', 'DiceLab', 'FitCheck', 'PowerViz', 'RankLab', 'ResampLab', 'TestChooser', 'TTestLab', 'TTestLabG'].map(CN).join(', ')",
        "(await page.textContent('#realprogs')) === ['AnovaLab', 'ChiTable', 'CorrLab', 'DiceLab', 'FitCheck', 'RankLab', 'ScatterLab', 'TestChooser'].map(CN).join(', ')", 'test realprogs g3')
b = rep(b, "check('Chapters 10–12 download as HP_Prime_Chapters_10-12.zip, holding its nine programs byte for byte (v3a: DiceLab is the ninth)', dl.suggestedFilename() === 'HP_Prime_Chapters_10-12.zip' && g10.programs.length === 9",
        "check('Sample 3 downloads as HP_Prime_Sample_3.zip, holding its eight programs byte for byte (DiceLab among them)', dl.suggestedFilename() === 'HP_Prime_Sample_3.zip' && g10.programs.length === 8", 'test zip g3')
b = rep(b, "const zc = path.join(tmp, 'c10.zip'); await dl.saveAs(zc);\n  const oc = path.join(tmp, 'c10');", "const zc = path.join(tmp, 'g3.zip'); await dl.saveAs(zc);\n  const oc = path.join(tmp, 'g3');", 'test g3 temp names')
b = rep(b, "  await page.selectOption('#group', 'c4');\n  await page.locator('#more > summary').click();",
        "  await page.selectOption('#group', 'g3');\n  await page.locator('#more > summary').click();", 'test data group')
b = rep(b, "!GROUPS.find(g => g.id === 'c4').programs.includes('DataLoad')", "!GROUPS.find(g => g.id === 'g3').programs.includes('DataLoad')", 'test data group DataLoad')
# the cable
b = rep(b, "  await u.p.selectOption('#group', 'c7');\n  check('cable: a group with the app in it (Chapters 7–9):",
        "  await u.p.selectOption('#group', 'g2');\n  check('cable: a group with the app in it (Sample 2):", 'test cable g2')
b = rep(b, "/^Ready to send 11 programs\\. CentralLimit", "/^Ready to send 7 programs\\. CentralLimit", 'test cable ready')
b = rep(b, "selectOption('#group', 'c1')", "selectOption('#group', 'g1')", 'test cable g1 selects', n=16)
b = rep(b, "find(g => g.id === 'c1')", "find(g => g.id === 'g1')", 'test cable g1 finds', n=2)
b = rep(b, "check('cable: Chapters 1–3 (' + ch12.join(', ') + ') has no app in it", "check('cable: Sample 1 (' + ch12.join(', ') + ') has no app in it", 'test cable g1 name')
b = rep(b, "check('cable, Chapters 1–3 to a G2:", "check('cable, Sample 1 to a G2:", 'test cable g1 G2')
b = rep(b, "new RegExp('\\\\nChosen: Chapters 1–3; ' + ch12.length", "new RegExp('\\\\nChosen: Volume I \\\\(data, probability, and distributions\\\\); ' + ch12.length", 'test cable chosen')
b = rep(b, "what is taken off before Chapters 1–3 goes on", "what is taken off before Sample 1 goes on", 'test cable room')
b = rep(b, "  await u.p.selectOption('#group', 'a1');\n  const ch5 = CATALOG.groups.find(g => g.id === 'a1')",
        "  await u.p.selectOption('#group', 'g9');\n  const ch5 = CATALOG.groups.find(g => g.id === 'g9')", 'test cable g9')
b = rep(b, "check('cable: a second group without unplugging (Advanced 1: ' + ch5.join(', ')", "check('cable: a second group without unplugging (Sample 9: ' + ch5.join(', ')", 'test cable second')
b = rep(b, "check('cable: Advanced 1 is EpiStats by itself, the longest program of the Samples for chapters and the advanced ones (sent to the author\\'s G1 with two programs behind it, it would not run and the calculator reset; sent alone it ran: Roger, 18 Nov); (v3a) every program of more than 250,000 characters is in a Sample by itself (EpiStats, FDAES and FinanceLab) and every Sample of more than one program holds none; the other thirteen advanced programs are six in Advanced 2 and seven in Advanced 3 (v2x: the 14 of the book\\'s Appendix A), and the page explains the list of two names EpiStats shows when it is run',\n"
           "        ch5.join() === 'EpiStats' && CATALOG.groups.filter(g => g.programs.includes('EpiStats')).length === 1 && CATALOG.groups.find(g => g.id === 'a2').programs.length === 6 && CATALOG.groups.find(g => g.id === 'a3').programs.length === 7 &&\n"
           "        Object.keys(CATALOG.programs).filter(n => !CATALOG.sections.some(c => c.programs.includes(n))).every(n => packSource('EpiStats').length >= (CATALOG.programs[n].src ? packSource(n).length : 0)) &&\n",
        "check('cable: Sample 9 is EpiStats by itself (sent to the author\\'s G1 with two programs behind it, it would not run and the calculator reset; sent alone it ran: Roger, 18 Nov); (v3a) every program of more than 250,000 characters is in a Sample by itself (EpiStats, FDAES and FinanceLab) and every Sample of more than one program holds none; (v3h) the rest of Volume II, III and IV is one Sample each, of 12, 15 and 7 programs; and the page explains the list of two names EpiStats shows when it is run',\n"
        "        ch5.join() === 'EpiStats' && CATALOG.groups.filter(g => g.programs.includes('EpiStats')).length === 1 &&\n"
        "        JSON.stringify(['g4', 'g5', 'g8'].map(i => CATALOG.groups.find(g => g.id === i).programs.length)) === JSON.stringify([12, 15, 7]) &&\n", 'test cable alone')
b = rep(b, "check('cable, the twelve groups one after another onto one G2:", "check('cable, the nine groups one after another onto one G2:", 'test cable all groups name')
b = rep(b, "groupsOk && CATALOG.groups.length === 12,", "groupsOk && CATALOG.groups.length === 9,", 'test cable all groups count')
b = rep(b, "st.done && big.id === 'c7' && bigNames.length === 11 &&", "st.done && big.id === 'g5' && bigNames.length === 15 &&", 'test cable big')
b = rep(b, "the 63 programs that travel by cable are 6,513,278 characters, which would be 206,859 reports of a G1 and 12,769 of a G2, and they can stand on a calculator under 206 names in all",
        "the 63 programs that travel by cable are 6,514,888 characters, which would be 206,910 reports of a G1 and 12,772 of a G2, and they can stand on a calculator under 207 names in all", 'test counts words')
b = rep(b, "charsCable === 6513278 && reportsOf(namesCable, 55, 63) === 206859 && reportsOf(namesCable, 1015, 1023) === 12769 && ROOM === 206 &&",
        "charsCable === 6514888 && reportsOf(namesCable, 55, 63) === 206910 && reportsOf(namesCable, 1015, 1023) === 12772 && ROOM === 207 &&", 'test counts')
# the bonus by the cable
b = rep(b, "    // the cable: Chapters 1-3 and Sudoku, then Chapters 4-6 without it\n", "    // the cable: Sample 1 and Sudoku, then Sample 2 without it\n", 'test bonus comment')
b = rep(b, "check('bonus, cable: the summary names Chapters 1–3 and the bonus', (await ub.p.textContent('#summary')) === 'Chapters 1–3: ' + c1.join(', ')",
        "check('bonus, cable: the summary names Sample 1 and the bonus', (await ub.p.textContent('#summary')) === 'Volume I (data, probability, and distributions): ' + c1.join(', ')", 'test bonus summary')
b = rep(b, "new RegExp('\\\\nChosen: Chapters 1–3, and the bonus Sudoku; '", "new RegExp('\\\\nChosen: Volume I \\\\(data, probability, and distributions\\\\), and the bonus Sudoku; '", 'test bonus chosen')
b = rep(b, "    await ub.p.selectOption('#group', 'c4');", "    await ub.p.selectOption('#group', 'g2');", 'test bonus g2')
b = rep(b, "const c4 = CATALOG.groups.find(g => g.id === 'c4').programs;", "const c4 = CATALOG.groups.find(g => g.id === 'g2').programs;", 'test bonus g2 find')
# The largest Sample is Volume III's now (Sample 5), which holds no app, where Chapters 7-9 held CentralLimit: the check of
# what the page says of the app after a send reads the send of the Sample that holds it (Sample 2), in the loop that sends
# every Sample, and the largest Sample's report is asked to say nothing of an app and to leave the Kit's steps folded
b = rep(b, "  let groupsOk = true; const groupNotes = [];\n",
        "  let groupsOk = true; const groupNotes = []; let appSeen = null;      // v3h: what the page said after the Sample with the app in it\n",
        'test loop appSeen')
b = rep(b, "    groupsOk = groupsOk && ok; groupNotes.push(g.title + ': ' + (ok ? 'ok' : s.status + '|' + s.failh + '|' + Object.keys(m.programs).length));\n  }\n",
        "    groupsOk = groupsOk && ok; groupNotes.push(g.title + ': ' + (ok ? 'ok' : s.status + '|' + s.failh + '|' + Object.keys(m.programs).length));\n"
        "    if (g.programs.includes('CentralLimit')) appSeen = { title: g.title, report: s.report, kitOpen: s.kitOpen };\n  }\n",
        'test loop appSeen set')
b = rep(b, "        groupsOk && CATALOG.groups.length === 9, groupNotes.join('; '));\n",
        "        groupsOk && CATALOG.groups.length === 9, groupNotes.join('; '));\n"
        "  check('... (v3h) after the Sample with the app in it (' + (appSeen ? appSeen.title : 'none') + '), CentralLimit is said not to have been sent this way, and the Kit\\'s steps are opened for it',\n"
        "        !!appSeen && appSeen.report.some(l => /^Not sent this way: CentralLimit \\(an app or data\\)\\. For it, use the official HP way \\(2, just below\\)\\.$/.test(l)) && appSeen.kitOpen, JSON.stringify(appSeen));\n",
        'test loop app check')
b = rep(b, "  check('... CentralLimit is said not to have been sent this way, and the Kit\\'s steps are opened for it', st.report.some(l => /^Not sent this way: CentralLimit \\(an app or data\\)\\. For it, use the official HP way \\(2, just below\\)\\.$/.test(l)) && st.kitOpen && /Device: HP Prime G1 \\(USB 03F0:1541\\)/.test(st.log) &&\n",
        "  check('... (v3h) the largest Sample holds no app, so the page says nothing of one and leaves the Kit\\'s steps folded; the details name the G1 and its reports of 64 bytes', !st.report.some(l => /^Not sent this way/.test(l)) && !st.kitOpen && /Device: HP Prime G1 \\(USB 03F0:1541\\)/.test(st.log) &&\n",
        'test largest no app')
# Sample 1 is 13 programs now, where Chapters 1-3 were fewer than 9: the page names the programs in its next steps only for
# a choice of 8 or fewer, and in what happened only for 12 or fewer (the template, unchanged since v2u), so the check reads
# the sentence that the page writes for the Sample's size; the two programs ticked further on keep the named forms tested
b = rep(b, "the other Statisticles programs taken off to make room, the student\\'s own left)',\n",
        "the other Statisticles programs taken off to make room, the student\\'s own left); (v3h) Sample 1 is ' + ch12.length + ' programs, and the page names the programs there only for a choice of 8 or fewer in the next steps and 12 or fewer in what happened, as it always has, so for 13 it says that they are all listed in the catalog and gives their number',\n",
        'test cable g1 next label')
b = rep(b, "st.next[1].includes('Yours are: ' + ch12.map(CN).join(', ') + '. ' + LABELNOTE)",
        "st.next[1].includes((ch12.length <= 8 ? 'Yours are: ' + ch12.map(CN).join(', ') + '.' : 'Your programs are all listed there.') + ' ' + LABELNOTE)",
        'test cable g1 next')
b = rep(b, "st.report[0].includes(' programs went down the cable: ' + ch12.map(CN).join(', ') + '. ')",
        "st.report[0].startsWith(ch12.length + ' programs went down the cable' + (ch12.length <= 12 ? ': ' + ch12.map(CN).join(', ') : '') + '. ')",
        'test cable g1 report')
b = rep(b, "          st.next[1].includes('Yours are: ' + CN('ChiTable') + ', ' + CN('Norm3') + '. ' + LABELNOTE), JSON.stringify([st.list, Object.keys(got.programs), line, st.report, st.next[1]]));",
        "          st.next[1].includes('Yours are: ' + CN('ChiTable') + ', ' + CN('Norm3') + '. ' + LABELNOTE) && st.report[0].startsWith('2 programs went down the cable: ' + CN('ChiTable') + ', ' + CN('Norm3') + '. '),\n"
        "          JSON.stringify([st.list, Object.keys(got.programs), line, st.report, st.next[1]]));",
        'test ticked two report')
for gone in ("'c1'", "'c4'", "'c7'", "'c10'", "'a1'", "'a2'", "'a3'", 'CAT.sections', 'CATALOG.sections', 'CAT.advanced', "CAT0.loader === 'v3g'", 'PrimeLoader_v3g',
             'Chapters 1–3', 'Chapters 7–9', 'HP_Prime_Chapters'):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3h.js', head + b)
os.remove('prime-loader/tests/test_loader_v3g.js')
for f in ('prime-loader/tests/test_loader_v3g_output.txt', 'prime-loader/PrimeLoader_v3g.html'):
    if os.path.exists(f):
        os.remove(f)
print('wrote prime-loader/build_loader_v3h.py, loader_template_v3h.html and tests/test_loader_v3h.js; took away v3g\'s')
