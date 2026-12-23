#!/usr/bin/env python3
"""make_test_v3s.py -- round 128 (22 Dec 2026): prime-loader/tests/test_loader_v3s.js from test_loader_v3r.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3s changes, and so what its test must expect:
  - the page's version: v3s (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - ten Samples where there were nine: Volume III goes in two, of 8 and 7 programs, so FDAES is Sample 7, FinanceLab 8,
    Volume IV 9 and EpiStats 10; the largest is Sample 1 now, 13 programs, which goes onto the pretend G1;
  - every program has a new version, so the programs that the test names have new numbers and more older names:
    PowerViz beta ver04, DrugSampLab beta ver03, ChiTable beta ver03 and Norm3 beta ver04 (seven deletes, not four);
  - CentralLimit beta ver08 has older copies of both kinds: the app's five folders, and beta ver05 to ver07, which were
    programs, so the cable takes those three off; the page's example of an old folder is still beta ver04's;
  - the counts: 7,117,213 characters, 226,033 reports of a G1 and 13,949 of a G2, under 358 names;
  - every Math Lab has a new version: all twelve are named here.
No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round128/make_test_v3s.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3r.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3s.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3s: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3r.js -- drives PrimeLoader_v3r.html in Chromium', '// test_loader_v3s.js -- drives PrimeLoader_v3s.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3r.js PrimeLoader_v3r.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3s.js PrimeLoader_v3s.html PACK.zip\n', 'the usage')
rep('// (verify/round101/make_test_v3r.py)\n',
    '// (verify/round101/make_test_v3r.py)\n'
    '// v3s (22 Dec 2026, round 128): starter pack v48, every program and Math Lab in a new version; ten Samples, Volume III in\n'
    '// two; CentralLimit\'s older copies of both kinds; the counts of round 128 (verify/round128/make_test_v3s.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3r' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3s' &&", 'v2u, the version')
rep('/PrimeLoader_v3r\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3s\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3r\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3s\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3r, straight down the cable\\. /', '/^HP Prime Loader, v3s, straight down the cable\\. /', 'the details')

# ---- CentralLimit: beta ver08, older copies of both kinds ----
rep("check('v3i: CentralLimit is a program, beta ver05; its older copies are the app\\'s five folders, the plain name and beta ver01 to beta ver04, which the cable is sent no delete for; every other",
    "check('v3i: CentralLimit is a program, (v3s) beta ver08; its older copies are the app\\'s five folders, the plain name and beta ver01 to beta ver04, which the cable is sent no delete for, and (v3s) the program files beta ver05 to beta ver07, which it is; every other", 'v3i, the words')
rep("F('CentralLimit') === 'CentralLimit_beta_ver05.hpprgm' && JSON.stringify(CAT0.programs.CentralLimit.olderfiles) === JSON.stringify(['CentralLimit', 'CentralLimit_beta_ver01', 'CentralLimit_beta_ver02', 'CentralLimit_beta_ver03', 'CentralLimit_beta_ver04'].map(x => x + '.hpappdir')) &&\n",
    "F('CentralLimit') === 'CentralLimit_beta_ver08.hpprgm' && JSON.stringify(CAT0.programs.CentralLimit.olderfiles) === JSON.stringify(['CentralLimit', 'CentralLimit_beta_ver01', 'CentralLimit_beta_ver02', 'CentralLimit_beta_ver03', 'CentralLimit_beta_ver04'].map(x => x + '.hpappdir').concat(CLPROG.map(x => x + '.hpprgm'))) &&\n",
    'v3i, the files')
rep("JSON.stringify(CAT0.programs.CentralLimit.oldercable) === '[]' &&", "JSON.stringify(CAT0.programs.CentralLimit.oldercable) === JSON.stringify(CLPROG) &&", 'v3i, the cable')
rep("  const LAST = n => CAT0.programs[n].older[CAT0.programs[n].older.length - 1];\n",
    "  const LAST = n => CAT0.programs[n].older[CAT0.programs[n].older.length - 1];\n"
    "  const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07'];      // v3s: its older copies that were programs\n"
    "  const LASTAPP = CAT0.programs.CentralLimit.olderfiles.filter(x => x.endsWith('.hpappdir')).pop();       // v3s: the newest that was an app, a folder\n",
    'CLPROG and LASTAPP')
rep("', for example, or the folder ' + LAST('CentralLimit') + '.hpappdir beside the new '", "', for example, or the folder ' + LASTAPP + ' beside the new '", 'the page\'s example of a folder')
rep("LAST('AnovaLab') === 'AnovaLab_beta_ver01' && LAST('CentralLimit') === 'CentralLimit_beta_ver04' && F('CentralLimit') === 'CentralLimit_beta_ver05.hpprgm',",
    "LAST('AnovaLab') === 'AnovaLab_beta_ver06' && LASTAPP === 'CentralLimit_beta_ver04.hpappdir' && LAST('CentralLimit') === 'CentralLimit_beta_ver07' && F('CentralLimit') === 'CentralLimit_beta_ver08.hpprgm',",
    'the page\'s examples')
rep("(v3i) CentralLimit under its name of today, and under none of its older names, which were apps',",
    "(v3i) CentralLimit under its name of today, and under none of its older names that were apps, (v3s) but under the three that were programs',", 'the cable, CentralLimit, words')
rep("CATALOG.programs.CentralLimit.older.every(o => !room.includes(o)) &&",
    "CATALOG.programs.CentralLimit.older.length === 8 && CATALOG.programs.CentralLimit.older.every(o => room.includes(o) === CLPROG.includes(o)) &&", 'the cable, CentralLimit')

# ---- PowerViz, DrugSampLab, ChiTable and Norm3: their versions and older names of today ----
rep("whose older names are PowerViz and PowerViz_beta_ver01): both older copies are",
    "whose older names are PowerViz and PowerViz_beta_ver01 to _ver03): an older copy under the first and one under the second are", 'v2v, the words')
rep("CN('PowerViz') === 'PowerViz_beta_ver02' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01']) &&",
    "CN('PowerViz') === 'PowerViz_beta_ver04' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03']) &&", 'v2v, PowerViz')
rep("CN('DrugSampLab') === 'DrugSampLab_beta_ver02' &&", "CN('DrugSampLab') === 'DrugSampLab_beta_ver03' &&", 'v3l, DrugSampLab')
rep("JSON.stringify(['DrugSampLab', 'DrugSampLab_beta_ver01', 'SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']) &&",
    "JSON.stringify(['DrugSampLab', 'DrugSampLab_beta_ver01', 'DrugSampLab_beta_ver02', 'SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']) &&", 'v3l, its older names')
rep("(v2v: PowerViz under PowerViz_beta_ver02, PowerViz and PowerViz_beta_ver01)", "(v2v: PowerViz under PowerViz_beta_ver04, PowerViz and PowerViz_beta_ver01 to _ver03)", 'the cable, PowerViz, words')
rep("['PowerViz_beta_ver02', 'PowerViz', 'PowerViz_beta_ver01'].every(x => room.includes(x)) &&",
    "['PowerViz_beta_ver04', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03'].every(x => room.includes(x)) &&", 'the cable, PowerViz')
rep("(four deletes, because ChiTable has two older names since round 81 and Norm3 since round 99)", "(seven deletes, because ChiTable has three older names and Norm3 four)", 'two programs, words')
rep("line.endsWith('if they are there (4): '", "line.endsWith('if they are there (7): '", 'two programs, the number')
rep("/\\(4\\): ChiTable, ChiTable_beta_ver01, Norm3, Norm3_beta_ver01\\.$/.test(line)",
    "/\\(7\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03\\.$/.test(line)", 'two programs, the names')

# ---- ten Samples ----
rep("'Volume II (research methods)', 'Volume III (applied statistics)', 'Volume III (FDAES by itself)',",
    "'Volume II (research methods)', 'Volume III (evidence and likelihood ratios)', 'Volume III (data, error rates, and risk)', 'Volume III (FDAES by itself)',", 'the titles')
rep("step 2 offers nine Samples and neither", "step 2 offers ten Samples and neither", 'nine, words')
rep("each with TestChooser; Volume II; Volume III, FDAES by itself and FinanceLab by itself;", "each with TestChooser; Volume II; Volume III in two (v3s), FDAES by itself and FinanceLab by itself;", 'the Samples, words')
rep("(['g6', 'g7', 'g9'].includes(g.id) ? 1 : 3)", "(['g7', 'g8', 'g10'].includes(g.id) ? 1 : 3)", 'the Samples of one program')
rep("GROUPS[5].programs.join() === 'FDAES' && GROUPS[6].programs.join() === 'FinanceLab' && GROUPS[8].programs.join() === 'EpiStats' &&",
    "GROUPS[6].programs.join() === 'FDAES' && GROUPS[7].programs.join() === 'FinanceLab' && GROUPS[9].programs.join() === 'EpiStats' &&\n"
    "        GROUPS[4].programs.join() === 'DNAMixLR,GlassLab,IDLab,LineupLab,LRLab,NetLab,ProfileLab,TippettLab' && GROUPS[5].programs.join() === 'BenfordLab,DrugSampLab,ErrorRate,MetaLab,RiskLab,SurvLab,TTestLab' &&",
    'which Sample holds which')
rep("await u.p.selectOption('#group', 'g9');", "await u.p.selectOption('#group', 'g10');", 'the second group')
rep("CATALOG.groups.find(g => g.id === 'g9').programs", "CATALOG.groups.find(g => g.id === 'g10').programs", 'the second group\'s programs')
rep("a second group without unplugging (Sample 9: '", "a second group without unplugging (Sample 10: '", 'the second group, words')
rep("check('cable: Sample 9 is EpiStats by itself", "check('cable: Sample 10 is EpiStats by itself", 'EpiStats, words')
rep("(v3h) the rest of Volume II, III and IV is one Sample each, of 12, 15 and 7 programs;",
    "(v3h) the rest of Volumes II and IV is one Sample each, of 12 and 7 programs, and (v3s) the rest of Volume III is two, of 8 and 7;", 'the later volumes, words')
rep("JSON.stringify(['g4', 'g5', 'g8'].map(i => CATALOG.groups.find(g => g.id === i).programs.length)) === JSON.stringify([12, 15, 7]) &&",
    "JSON.stringify(['g4', 'g5', 'g6', 'g9'].map(i => CATALOG.groups.find(g => g.id === i).programs.length)) === JSON.stringify([12, 8, 7, 7]) &&", 'the later volumes')
rep("st.done && big.id === 'g5' && bigNames.length === 15 &&", "st.done && big.id === 'g1' && bigNames.length === 13 &&", 'the largest Sample')

# ---- the counts ----
rep("the 64 programs that travel by cable are 6,664,073 characters, which would be 211,647 reports of a G1 and 13,065 of a G2, and they can stand on a calculator under 220 names in all",
    "the 64 programs that travel by cable are 7,117,213 characters, which would be 226,033 reports of a G1 and 13,949 of a G2, and they can stand on a calculator under 358 names in all", 'counts, words')
rep("charsCable === 6664073 && reportsOf(namesCable, 55, 63) === 211647 && reportsOf(namesCable, 1015, 1023) === 13065 && ROOM === 220 &&",
    "charsCable === 7117213 && reportsOf(namesCable, 55, 63) === 226033 && reportsOf(namesCable, 1015, 1023) === 13949 && ROOM === 358 &&", 'counts, numbers')

rep("check('cable, the nine groups one after another onto one G2:", "check('cable, the ten groups one after another onto one G2:", 'the groups by cable, words')
rep("groupsOk && CATALOG.groups.length === 9, groupNotes", "groupsOk && CATALOG.groups.length === 10, groupNotes", 'the groups by cable, the number')

# ---- the wait for a load ----
# taking 345 names off, 0.3 s apart, is 104 s before the first program goes; the wait of 120 s ran out in the step that
# rests after each program, which took 100 s in v3r's test with 207 names
rep("null, { timeout: ms || 120000 });", "null, { timeout: ms || 300000 });", 'the wait for a load')

# ---- the Math Labs ----
rep("check('v3o, the Math Labs: twelve, FirstDigitLab_Claude 1.02 among them,", "check('v3o, the Math Labs: twelve, FirstDigitLab_Claude 1.03 among them,", 'part 15, the words')
rep("!('BenfordLab_Claude' in L) && FD.version === '1.02' &&", "!('BenfordLab_Claude' in L) && FD.version === '1.03' &&", 'part 15, the version')
rep("    const R101 = { EuclidLab_Claude: '1.01', FirstDigitLab_Claude: '1.02', LogicLab_Claude: '1.02', PerfectNumberLab_Claude: '1.01',\n"
    "                   PiDigitsLab_Claude: '1.01', PrimeRaceLab_Claude: '1.01' };\n"
    "    check('v3r, the Math Labs of round 101 (\"probability\" and \"proportion\" on their screens): EuclidLab_Claude, PerfectNumberLab_Claude, ' +\n"
    "          'PiDigitsLab_Claude and PrimeRaceLab_Claude are 1.01, FirstDigitLab_Claude and LogicLab_Claude 1.02, the other six 1.0, and all twelve are checked',\n"
    "          Object.keys(R101).every(n => n in L) && labNames.every(n => L[n].version === (R101[n] || '1.0') && CATALOG.labs_checked[n] === true),\n",
    "    const R128 = { CollatzLab_Claude: '1.01', EuclidLab_Claude: '1.02', FirstDigitLab_Claude: '1.03', GoldbachLab_Claude: '1.02', LogicLab_Claude: '1.03',\n"
    "                   PerfectNumberLab_Claude: '1.03', PiDigitsLab_Claude: '1.02', PrimeRaceLab_Claude: '1.03', PrimeSpiralLab_Claude: '1.04',\n"
    "                   PvsNPLab_Claude: '1.01', RiemannLab_Claude: '1.01', TwinPrimeLab_Claude: '1.03' };\n"
    "    check('v3r, the Math Labs carry their versions, (v3s) those of 22 December 2026, and all twelve are checked: ' + Object.keys(R128).map(n => n + ' ' + R128[n]).join(', '),\n"
    "          Object.keys(R128).sort().join() === labNames.slice().sort().join() && labNames.every(n => L[n].version === R128[n] && CATALOG.labs_checked[n] === true),\n",
    'part 15, the versions')
left = s.replace('v3r (21 Dec 2026, round 101)', '').replace('make_test_v3r', '').replace("check('v3r, the Math Labs carry", '')
if 'v3r' in left:
    sys.exit('make_test_v3s: a v3r is left: %r' % left[left.index('v3r') - 60:left.index('v3r') + 30])
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3s: wrote', os.path.relpath(DST, ROOT))
