#!/usr/bin/env python3
"""make_test_v3l.py -- round 95 (20 Dec 2026): prime-loader/tests/test_loader_v3l.js from test_loader_v3k.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3l changes, and so what its test must expect (verify/round95/test_loader_v3k_on_v3l_output.txt is the
old test's run on the new page: 5 FAIL, these):
  - the page's version: v3l (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - v2u, the label: a program's older names number its version, AND, for a program that had another name, its old
    names after them, oldest first (DrugSampLab: SeizureLab, ExhibitLab, ExhibitLab_beta_ver01);
  - the cable's counts: DrugSampLab beta ver02 is 999 characters longer than ExhibitLab beta ver01 by the cable and has
    four older names more, so the 64 programs are 6,659,073 characters, 211,489 reports of a G1 and 13,054 of a G2,
    under 213 names (the numbers that the old test printed, and the cable's own test, verify/round95/usbtest_*);
  - and one new check, 5d: DrugSampLab's older copies under its old names, ExhibitLab_beta_ver01.hpprgm (as pack v43
    and Loader v3k put it on a calculator), ExhibitLab.hpprgm and SeizureLab.hpprgm, all go into the backup when
    DrugSampLab is loaded onto the Virtual Calculator, and the report names them.  Two copies would share every
    routine's name.
No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round95/make_test_v3l.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3k.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3l.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3l: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3k.js -- drives PrimeLoader_v3k.html in Chromium', '// test_loader_v3l.js -- drives PrimeLoader_v3l.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3k.js PrimeLoader_v3k.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3l.js PrimeLoader_v3l.html PACK.zip\n'
    '// v3l (20 Dec 2026, round 95): ExhibitLab is DrugSampLab beta ver02, whose older names end with its old names; the\n'
    '// counts of round 95; and check 5d, its old names\' files into the backup (verify/round95/make_test_v3l.py)\n', 'the usage')
rep("const LAST = n => CAT0.programs[n].older[CAT0.programs[n].older.length - 1];",
    "const LAST = n => CAT0.programs[n].older[CAT0.programs[n].older.length - 1];\n"
    "  const RENAMED = { DrugSampLab: ['SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01'] };   // v3l: its old names, oldest first",
    'RENAMED')
rep("CAT0.programs[n].older.length === Number(CN(n).slice(-2)) && CAT0.programs[n].files.every(f => f.split('/')[0] === F(n))) &&",
    "CAT0.programs[n].older.length === Number(CN(n).slice(-2)) + (RENAMED[n] || []).length &&\n"
    "                         (RENAMED[n] || []).every((x, i) => CAT0.programs[n].older[Number(CN(n).slice(-2)) + i] === x) &&\n"
    "                         CAT0.programs[n].files.every(f => f.split('/')[0] === F(n))) &&", 'v2u, the older names')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3k',", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3l',", 'v2u, the version')
rep('/PrimeLoader_v3k\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3l\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3k\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3l\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3k, straight down the cable\\. /', '/^HP Prime Loader, v3l, straight down the cable\\. /', 'the details')
rep("the 64 programs that travel by cable are 6,658,074 characters, which would be 211,457 reports of a G1 and 13,052 of a G2, "
    "and they can stand on a calculator under 209 names in all",
    "the 64 programs that travel by cable are 6,659,073 characters, which would be 211,489 reports of a G1 and 13,054 of a G2, "
    "and they can stand on a calculator under 213 names in all", 'counts, words')
rep("charsCable === 6658074 && reportsOf(namesCable, 55, 63) === 211457 && reportsOf(namesCable, 1015, 1023) === 13052 && ROOM === 209 &&",
    "charsCable === 6659073 && reportsOf(namesCable, 55, 63) === 211489 && reportsOf(namesCable, 1015, 1023) === 13054 && ROOM === 213 &&",
    'counts, numbers')
rep("  // ---- 6. a data file on its own: it is added, with DataLoad ----\n",
    "  // ---- 5d (v3l). a program that had another name: DrugSampLab's older copies under its old names, ExhibitLab_beta_ver01\n"
    "  // (as pack v43 and Loader v3k put it on a calculator), ExhibitLab and SeizureLab, all go into the backup ----\n"
    "  await page.reload();\n"
    "  await seed('ExhibitLab_beta_ver01.hpprgm', [91, 92]);\n"
    "  await seed('ExhibitLab.hpprgm', [93]);\n"
    "  await seed('SeizureLab.hpprgm', [94]);\n"
    "  await page.locator('#more > summary').click();\n"
    "  await page.check('#w_pick');\n"
    "  await page.check('#p_DrugSampLab');\n"
    "  const nb5d = folders(t);\n"
    "  await page.click('#load');\n"
    "  t = await loaded();\n"
    "  {\n"
    "    const f5d = folders(t).filter(f => !nb5d.includes(f)), rep5d = await page.textContent('#report');\n"
    "    const OLD5D = ['ExhibitLab.hpprgm', 'ExhibitLab_beta_ver01.hpprgm', 'SeizureLab.hpprgm'], B5D = 'HP Prime/Loader backups/' + f5d[0] + '/';\n"
    "    check('v3l, a program that had another name (' + CN('DrugSampLab') + ', which was ExhibitLab_beta_ver01, ExhibitLab and SeizureLab): the three older copies are in a new backup folder byte for byte, ' +\n"
    "          'with the file that was replaced, and none is on the calculator; the new one is the pack\\'s',\n"
    "          CN('DrugSampLab') === 'DrugSampLab_beta_ver02' &&\n"
    "          JSON.stringify(CAT0.programs.DrugSampLab.older) === JSON.stringify(['DrugSampLab', 'DrugSampLab_beta_ver01', 'SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']) &&\n"
    "          f5d.length === 1 && JSON.stringify(inBackup(t, f5d[0])) === JSON.stringify(OLD5D.concat([F('DrugSampLab')]).sort()) &&\n"
    "          small(t[B5D + 'ExhibitLab_beta_ver01.hpprgm']) === '[91,92]' && small(t[B5D + 'ExhibitLab.hpprgm']) === '[93]' && small(t[B5D + 'SeizureLab.hpprgm']) === '[94]' &&\n"
    "          OLD5D.every(x => !(C + x in t)) && same(t[C + F('DrugSampLab')], packFile(F('DrugSampLab'))) &&\n"
    "          JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC), f5d.length && inBackup(t, f5d[0]));\n"
    "    check('... and the report names the three older copies and says why they were moved',\n"
    "          OLD5D.every(x => rep5d.includes(x)) && rep5d.includes('which were moved into the backup, ' + WHYOLD + '.'), rep5d);\n"
    "  }\n\n"
    "  // ---- 6. a data file on its own: it is added, with DataLoad ----\n", 'check 5d')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3l: wrote', os.path.relpath(DST, ROOT))
