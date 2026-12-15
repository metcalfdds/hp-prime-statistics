#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3i.py -- round 88 (15 Dec 2026): the Prime Loader v3i, v3h's page built from starter pack v42, in which
CentralLimit is an ordinary program (beta ver05) and no longer an app.

Why: Roger, 15 Dec 2026, 09:18: an app dragged onto his G1 or G2 by the Connectivity Kit "starts on the Symb page
again", and "we need a simple way to load this app because students just won't do this--".  He chose to make it an
ordinary program.  For the Loader that means:
  - CentralLimit is a program file, CentralLimit_beta_ver05.hpprgm, and travels by the cable like the other 63, so the
    cable now carries all 64, and "Not sent this way" and the Kit's "drag the whole folder" for the app are gone;
  - its older copies are the app's folders (CentralLimit.hpappdir and CentralLimit_beta_ver01.hpappdir to
    CentralLimit_beta_ver04.hpappdir).  The catalog gains two lists for every program: olderfiles, the file or folder
    names of its older copies, which the Virtual Calculator's load moves into the backup, and oldercable, the names of
    its older copies that were programs, which the cable asks the calculator to take off.  For CentralLimit the cable
    asks for none: what the calculator does with a program delete for the name of an app has not been tried, so the page
    sends none, and it tells a student whose calculator has the old app how to take it off by hand, in the steps tried
    on the Virtual Calculator this morning (Apps, the highlight on it, the Del key, Delete if a menu of Reset and
    Delete opens, which it does for the app last opened, and OK);
  - the page's sentences that told a student to start CentralLimit from the Apps key are gone.
Starter pack v42 has CentralLimit beta ver05, so the cable's counts change: 64 programs by cable, 6,657,004 characters,
211,423 reports of a G1 and 13,050 of a G2, under 208 names (each number counted by the test itself; README).

Run from the repository's top folder:  python3 verify/round88/make_v3i.py
Then:  python3 prime-loader/build_loader_v3i.py starter-pack/HP_Prime_Statistics_Starter_Pack_v42.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3i.js PrimeLoader_v3i.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v42.zip)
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
        raise SystemExit('make_v3i: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---------------------------------------------------------------------------------------------------- the build
s = rd('prime-loader/build_loader_v3h.py')
s = rep(s, '"""build_loader_v3h.py -- assembles PrimeLoader_v3h.html:', '"""build_loader_v3i.py -- assembles PrimeLoader_v3i.html:', 'build name')
s = rep(s, '    python3 build_loader_v3h.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3i.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3i (15 Dec 2026, round 88): for starter pack v42, in which CentralLimit is an ordinary program, beta ver05, and no\n'
        'longer an app: its file is CentralLimit_beta_ver05.hpprgm, and it travels by the cable like the others.  Every program\n'
        'gains two lists in the catalog: olderfiles, the file or folder names of its older copies (CentralLimit\'s, up to beta\n'
        'ver04, are the app\'s folders, .hpappdir: APP_UNTIL), which the Virtual Calculator\'s load moves into the backup, and\n'
        'oldercable, the names of its older copies that were programs, which the cable asks a calculator to take off\n'
        '(CentralLimit\'s: none, because what a program delete does to an app of that name has not been tried).\n'
        '(verify/round88/make_v3i.py)\n', 'build usage and v3i')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3h.html')", "os.path.join(HERE, 'PrimeLoader_v3i.html')", 'build out')
s = rep(s, "  'loader': 'v3h',", "  'loader': 'v3i',", 'build version')
s = rep(s, "'loader_template_v3h.html'", "'loader_template_v3i.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3h.py:', '<!-- Written by build_loader_v3i.py:', 'build index note')
s = rep(s, "  'CentralLimit': ('CentralLimit.hpappdir', 'beta 3g', 'The central limit theorem, one sample at a time (an app)', None),\n",
        "  'CentralLimit': ('CentralLimit.hpprgm', 'beta 3g', 'The central limit theorem, one sample at a time', 'CentralLimit'),      # v3i: a program\n",
        'build CentralLimit')
s = rep(s, '''for _k in sorted(PROGRAMS):
    _ext = os.path.splitext(PROGRAMS[_k][0])[1]
    assert PROGRAMS[_k][0] == _k + _ext and _ext in ('.hpprgm', '.hpappdir'), _k
    _ver = _label(_k, 'programs')
    PROGRAMS[_k] = (CALC[_k] + _ext, _ver) + PROGRAMS[_k][2:]
''', '''for _k in sorted(PROGRAMS):
    _ext = os.path.splitext(PROGRAMS[_k][0])[1]
    assert PROGRAMS[_k][0] == _k + _ext and _ext in ('.hpprgm', '.hpappdir'), _k
    _ver = _label(_k, 'programs')
    PROGRAMS[_k] = (CALC[_k] + _ext, _ver) + PROGRAMS[_k][2:]

# v3i (round 88): a program that was an app until some version.  CentralLimit was an app, built on Statistics 1Var, under
# its plain name and as beta ver01 to beta ver04, and is an ordinary program from beta ver05 (Roger, 15 Dec 2026: an app
# dragged onto a calculator by the Connectivity Kit started on its Symbolic view).  So its older copies are FOLDERS,
# <name>.hpappdir, which the Virtual Calculator's load moves into the backup by those names (OLDER_FILES), and the cable
# asks a calculator to take off only its older copies that were programs (OLDER_CABLE): it sends no program delete for
# the name of an app, because what a calculator does with one has not been tried.
APP_UNTIL = {'CentralLimit': 4}
OLDER_FILES, OLDER_CABLE = {}, {}
for _k in PROGRAMS:
    _ext = os.path.splitext(PROGRAMS[_k][0])[1]
    _files, _cable = [], []
    for _n in OLDER[_k]:
        _m = re.match(r'^.*_beta_ver(\\d\\d)$', _n)
        _v = int(_m.group(1)) if _m else 0
        if _k in APP_UNTIL and _v <= APP_UNTIL[_k]:
            _files.append(_n + '.hpappdir')
        else:
            _files.append(_n + _ext)
            _cable.append(_n)
    OLDER_FILES[_k], OLDER_CABLE[_k] = _files, _cable
assert PROGRAMS['CentralLimit'][0].endswith('.hpprgm') and OLDER_CABLE['CentralLimit'] == [] and \\
    OLDER_FILES['CentralLimit'] == ['CentralLimit.hpappdir'] + ['CentralLimit_beta_ver%02d.hpappdir' % j for j in range(1, 5)]
''', 'build older files')
s = rep(s, "  'programs': {k: {'file': v[0], 'version': v[1], 'what': v[2], 'home': v[3], 'calc': CALC[k], 'older': OLDER[k],\n",
        "  'programs': {k: {'file': v[0], 'version': v[1], 'what': v[2], 'home': v[3], 'calc': CALC[k], 'older': OLDER[k],\n"
        "                   'olderfiles': OLDER_FILES[k], 'oldercable': OLDER_CABLE[k],      # v3i\n", 'build catalog')
wr('prime-loader/build_loader_v3i.py', s)
os.remove('prime-loader/build_loader_v3h.py')

# ---------------------------------------------------------------------------------------------------- the template
s = rd('prime-loader/loader_template_v3h.html')
s = rep(s, '/* PrimeLoader v3h (14 Dec 2026, round 87).',
        '/* PrimeLoader v3i (15 Dec 2026, round 88).  Built from starter pack v42, in which CentralLimit is an ordinary program\n'
        '   (beta ver05), not an app: it travels by the cable like the other programs, and the page\'s sentences on starting an\n'
        '   app and dragging its folder are gone.  Its older copies are the app\'s folders, which the Virtual Calculator\'s load\n'
        '   moves into the backup (the catalog\'s olderfiles); the cable sends no delete for them (oldercable), so for a real\n'
        '   HP Prime the page says how to take the old app off by hand (#cableoldapp, #realoldapp), in the steps tried on the\n'
        '   Virtual Calculator on 15 Dec 2026: Apps, the highlight on it, the Del key, Delete if a menu of Reset and Delete\n'
        '   opens (it does for the app last opened; for another app the Del key asks at once), and OK. */\n'
        '/* PrimeLoader v3h (14 Dec 2026, round 87).', 'template comment')
OLDAPP = ('<b>CentralLimit</b> was an app until it became a program. If your calculator still has the app (press <kbd>Apps</kbd>, and look for '
          'CentralLimit among the apps there), take the app off yourself, because the page can take only programs off a calculator: '
          'move the highlight to CentralLimit with the arrow keys, and press the <kbd>Del</kbd> key. If a short menu of Reset and Delete '
          'opens, which it does when CentralLimit was the last app you opened, choose <b>Delete</b>, and then tap <b>OK</b> when the '
          'calculator asks "Are you sure you want to delete this app?" '
          'The new CentralLimit is a program, so it is in the Program Catalog with the others.')
s = rep(s, ' or the folder <code class="appold">CentralLimit.hpappdir</code> beside the new <code class="appdir">CentralLimit_beta_ver01.hpappdir</code>.',
        ' or the folder <code class="appold">CentralLimit.hpappdir</code> beside the new <code class="appdir">CentralLimit_beta_ver01.hpprgm</code> (CentralLimit was an app, which is a folder, until it became a program).',
        'template manual older')
s = rep(s, '        <p class="why" id="manualapp" hidden><b>CentralLimit</b> is an app rather than a program: press <kbd>Apps</kbd>, move to <span class="appcalc">CentralLimit</span> without touching it (its name is on two lines under its icon), and tap <b>Start</b>, and then press <kbd>View</kbd> to see its menu.</p>\n',
        '', 'template manual app')
s = rep(s, '            <p class="why" id="realapp" hidden><b>CentralLimit</b> is an app, not a program, so it is a folder: <code class="appdir">CentralLimit.hpappdir</code>. Drag the whole folder onto the calculator\'s name the same way. (This one step has not been tried on a real calculator yet; if the Kit will not take the folder, tell your instructor.)</p>\n',
        '            <p class="why" id="realoldapp" hidden>' + OLDAPP + '</p>\n', 'template Kit app')
s = rep(s, ' Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, press <kbd>Esc</kbd>, then tap <b>Run</b>.\n'
           '            <p class="why" id="realapp2" hidden><b>CentralLimit</b> is an app rather than a program: press <kbd>Apps</kbd>, move to <span class="appcalc">CentralLimit</span> without touching it (its name is on two lines under its icon), and tap <b>Start</b>, and then press <kbd>View</kbd> to see its menu.</p></li>\n',
        ' Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, press <kbd>Esc</kbd>, then tap <b>Run</b>.</li>\n',
        'template Kit app 2')
s = rep(s, '</a>.) CentralLimit and data files go only by 2).</p>', '</a>.) Data files go only by 2).</p>', 'template two ways')
s = rep(s, 'Click its name, then click <b>Connect</b>, which lets this page talk to that one calculator and to nothing else.</p></li>\n',
        'Click its name, then click <b>Connect</b>, which lets this page talk to that one calculator and to nothing else.</p>\n'
        '          <p class="why" id="cableoldapp" hidden>' + OLDAPP + '</p></li>\n', 'template cable old app')
s = rep(s, "//   olderFiles(ks)  the same as file or folder names (AnovaLab.hpprgm, CentralLimit.hpappdir)\n"
           "function calcName(k) { return PROGS[k].calc; }\n"
           "function extOf(k) { const f = PROGS[k].file; return f.slice(f.lastIndexOf('.')); }\n"
           "function olderNames(ks) { const o = []; for (const k of ks) for (const n of PROGS[k].older) o.push(n); return o; }\n"
           "function olderFiles(ks) { const o = []; for (const k of ks) for (const n of PROGS[k].older) o.push(n + extOf(k)); return o; }\n",
        "//   olderFiles(ks)  the same as file or folder names (AnovaLab.hpprgm, CentralLimit.hpappdir)\n"
        "// v3i (round 88): CentralLimit was an app until beta ver04 and is a program from beta ver05, so its older copies are\n"
        "// folders.  The catalog gives each program olderfiles (the file or folder names of its older copies, which the\n"
        "// Virtual Calculator's load moves into the backup) and oldercable (the names of its older copies that were programs,\n"
        "// which the cable asks the calculator to take off: none of CentralLimit's, which were apps).\n"
        "function calcName(k) { return PROGS[k].calc; }\n"
        "function extOf(k) { const f = PROGS[k].file; return f.slice(f.lastIndexOf('.')); }\n"
        "function olderNames(ks) { const o = []; for (const k of ks) for (const n of (PROGS[k].oldercable || PROGS[k].older)) o.push(n); return o; }\n"
        "function olderFiles(ks) { const o = []; for (const k of ks) for (const n of (PROGS[k].olderfiles || PROGS[k].older.map(x => x + extOf(k)))) o.push(n); return o; }\n",
        'template older helpers')
s = rep(s, "  if (PROGS.CentralLimit) { put('appcalc', calcName('CentralLimit')); put('appdir', PROGS.CentralLimit.file); put('appold', PROGS.CentralLimit.older[PROGS.CentralLimit.older.length - 1] + extOf('CentralLimit')); }\n",
        "  if (PROGS.CentralLimit) { const of = olderFiles(['CentralLimit']); put('appdir', PROGS.CentralLimit.file); put('appold', of[of.length - 1]); }      // v3i\n",
        'template app names')
s = rep(s, "  // the cable carries programs; an app (three files) and data go by the Kit\n",
        "  // the cable carries programs; data go by the Kit (v3i: so does any app, and the book has none now)\n", 'template cable comment')
s = rep(s, "' (an app or data) goes by the official HP way, 2) below.'", "' (data) goes by the official HP way, 2) below.'", 'template nothing by cable')
s = rep(s, "' (an app or data) does not travel the Statisticles way: it goes by the official HP way, 2) below.'",
        "' (data) does not travel the Statisticles way: it goes by the official HP way, 2) below.'", 'template ready')
s = rep(s, "  $('manualapp').hidden = !sel.includes('CentralLimit'); $('realapp').hidden = !sel.includes('CentralLimit'); $('realapp2').hidden = !sel.includes('CentralLimit');\n",
        "  $('realoldapp').hidden = !sel.includes('CentralLimit'); $('cableoldapp').hidden = !sel.includes('CentralLimit');      // v3i: an old app of that name, by hand\n",
        'template app notes')
s = rep(s, "  if (sel.includes('CentralLimit')) li('<b>CentralLimit</b> is an app: press <kbd>Apps</kbd>, move to ' + esc(calcName('CentralLimit')) + ' without touching it (its name is on two lines under its icon), and tap <b>Start</b>. Then press <kbd>View</kbd> for its menu.');\n",
        '', 'template next steps app')
s = rep(s, "' (an app or data). For ' + (rest.length === 1 ? 'it' : 'those')", "' (data). For ' + (rest.length === 1 ? 'it' : 'those')", 'template not sent')
for gone in ('manualapp', "'realapp'", 'realapp2', 'appcalc', 'an app or data', 'is an app', 'hpappdir</code>. Drag'):
    assert gone not in s, gone
wr('prime-loader/loader_template_v3i.html', s)
os.remove('prime-loader/loader_template_v3h.html')

# ---------------------------------------------------------------------------------------------------- the test
s = rd('prime-loader/tests/test_loader_v3h.js')
s = rep(s, '// test_loader_v3h.js -- drives PrimeLoader_v3h.html in Chromium', '// test_loader_v3i.js -- drives PrimeLoader_v3i.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3h.js PrimeLoader_v3h.html PACK.zip\n//\n',
        'node tests/test_loader_v3i.js PrimeLoader_v3i.html PACK.zip\n//\n'
        '// v3i (15 Dec 2026, round 88): test_loader_v3h.js with the page\'s new name, and CentralLimit an ordinary program\n'
        '// (beta ver05): the pack holds 64 program files and no app, so the Virtual Calculator takes 64 files, Sample 2\'s zip\n'
        '// holds 8, every Sample goes wholly by the cable, and nothing is "not sent this way" but data; CentralLimit\'s older\n'
        '// copies, the app\'s folders, are moved into the backup by the Virtual Calculator\'s load (the catalog\'s olderfiles),\n'
        '// and the cable sends no delete for them (oldercable), so the page\'s note on taking the old app off by hand shows for\n'
        '// a real HP Prime whenever CentralLimit is chosen, by the cable and by the Kit; the cable\'s counts: 64 programs,\n'
        '// 6,657,004 characters, 211,423 reports of a G1 and 13,050 of a G2, under 208 names.  Every other check is v3h\'s.\n'
        '// verify/round88/make_v3i.py made this file.\n', 'test usage and v3i')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3h'", "CAT0.loader === 'v3i'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3h\\.html\\?data=1$', 'PrimeLoader_v3i\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3h\\.html"', 'url=PrimeLoader_v3i\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3h, straight down the cable\\. /', '/^HP Prime Loader, v3i, straight down the cable\\. /', 'test log')
# the label: every program is a file now
b = rep(b, "check('v2u, the label: every program, the app and the bonus has a name for the calculator",
        "check('v2u, the label: every program and the bonus has a name for the calculator", 'test label words')
b = rep(b, "F(n) === CN(n) + (n === 'CentralLimit' ? '.hpappdir' : '.hpprgm') && CAT0.programs[n].older[0] === n &&",
        "F(n) === CN(n) + '.hpprgm' && CAT0.programs[n].older[0] === n &&", 'test label file')
b = rep(b, "        JSON.stringify(names.map(n => [CN(n), CAT0.programs[n].older])).slice(0, 300));\n",
        "        JSON.stringify(names.map(n => [CN(n), CAT0.programs[n].older])).slice(0, 300));\n"
        "  check('v3i: CentralLimit is a program, beta ver05; its older copies are the app\\'s five folders, the plain name and beta ver01 to beta ver04, which the cable is sent no delete for; every other program\\'s older copies are its older names as program files, each of which the cable may take off',\n"
        "        F('CentralLimit') === 'CentralLimit_beta_ver05.hpprgm' && JSON.stringify(CAT0.programs.CentralLimit.olderfiles) === JSON.stringify(['CentralLimit', 'CentralLimit_beta_ver01', 'CentralLimit_beta_ver02', 'CentralLimit_beta_ver03', 'CentralLimit_beta_ver04'].map(x => x + '.hpappdir')) &&\n"
        "        JSON.stringify(CAT0.programs.CentralLimit.oldercable) === '[]' && names.filter(n => n !== 'CentralLimit').every(n => JSON.stringify(CAT0.programs[n].olderfiles) === JSON.stringify(CAT0.programs[n].older.map(x => x + '.hpprgm')) &&\n"
        "        JSON.stringify(CAT0.programs[n].oldercable) === JSON.stringify(CAT0.programs[n].older)), JSON.stringify(CAT0.programs.CentralLimit));\n", 'test v3i older')
b = rep(b, "  const APPDIR = F('CentralLimit'), APP = fs.readdirSync(path.join(tmp, 'Copy these into Prime', APPDIR)).map(f => APPDIR + '/' + f).sort();      // v2u: the app's folder carries the label, and so do its three files\n",
        "  const APP = [];      // v3i: the pack holds no app now (CentralLimit is a program); the checks below that add the app's files add none\n", 'test APP')
b = rep(b, "  check('all the programs: the pack\\'s 63 program files and the app\\'s three, byte for byte', packPrg.length === 63 && packPrg.every(n => same(t[C + n], packFile(n))) && APP.length === 3 && APP.every(n => same(t[C + n], packFile(n))) &&\n"
           "        Object.keys(t).filter(k => k.startsWith(C + APPDIR + '/')).length === 3 && JSON.stringify(packPrg) === JSON.stringify(names.filter(n => n !== 'CentralLimit').map(F).sort()));\n",
        "  check('all the programs: the pack\\'s 64 program files, byte for byte, CentralLimit\\'s among them (v3i: a program, no longer an app)', packPrg.length === 64 && packPrg.every(n => same(t[C + n], packFile(n))) &&\n"
        "        !packed.some(n => n.endsWith('.hpappdir')) && JSON.stringify(packPrg) === JSON.stringify(names.map(F).sort()));\n", 'test all programs')
b = rep(b, "  check('next steps: the Program Catalog, what the label at the end of each name is, and CentralLimit as an app, by the name that stands under its icon',\n"
           "        nx.includes('Your programs are all listed there. ' + LABELNOTE) && /CentralLimit is an app/.test(nx) && nx.includes('move to ' + CN('CentralLimit') + ' without touching it (its name is on two lines under its icon)'), nx);\n",
        "  check('next steps: the Program Catalog and what the label at the end of each name is; (v3i) nothing about starting an app, since CentralLimit is a program in the catalog with the others',\n"
        "        nx.includes('Your programs are all listed there. ' + LABELNOTE) && !/is an app|press Apps/.test(nx), nx);\n", 'test next steps 1')
b = rep(b, "check('the report: 66 files, the programs already there left but for the two older copies, which are named, in the backup and not deleted', /^66 files went onto the calculator, and each was read back and checked\\./.test(rep) &&",
        "check('the report: 64 files, the programs already there left but for the two older copies (v3i: the old app\\'s folder is CentralLimit\\'s older copy), which are named, in the backup and not deleted', /^64 files went onto the calculator, and each was read back and checked\\./.test(rep) &&", 'test report 64')
b = rep(b, "check('all the programs a second time: the 63 and the app are there byte for byte with the student\\'s own, and a second backup folder holds the 66 files that were replaced',",
        "check('all the programs a second time: the 64 are there byte for byte with the student\\'s own, and a second backup folder holds the 64 files that were replaced',", 'test second load')
b = rep(b, "check('the sample data is M1 byte for byte, and the old M1 is in the third backup with the 66 files replaced',",
        "check('the sample data is M1 byte for byte, and the old M1 is in the third backup with the 64 files replaced',", 'test third load')
b = rep(b, "  check('next steps: CentralLimit is an app; the data and DataLoad, by its name in the Program Catalog', /CentralLimit is an app/.test(nx) && /Statistics 1Var/.test(nx)",
        "  check('next steps: (v3i) nothing about an app; the data and DataLoad, by its name in the Program Catalog', !/is an app|press Apps/.test(nx) && /Statistics 1Var/.test(nx)", 'test next steps 2')
b = rep(b, "check('ticked programs are added (two the student had taken off): the other 28, the app and the student\\'s own all stay; nothing was replaced, so no backup was made',",
        "check('ticked programs are added (two the student had taken off): the others and the student\\'s own all stay; nothing was replaced, so no backup was made',", 'test ticked')
# a real HP Prime by the Kit
b = rep(b, "  check('... the app\\'s note shows for a group that has the app, and says it has not been tried on a real calculator; the last step says how to start an app', await page.isVisible('#realapp') && /has not been tried on a real calculator yet/.test(await page.textContent('#realapp')) && !(await page.isVisible('#realdata')) &&\n"
           "        await page.isVisible('#realapp2') && /press Apps/.test(await page.textContent('#realapp2')) &&\n"
           "        (await page.textContent('#realapp')).includes('so it is a folder: ' + F('CentralLimit') + '.') && (await page.textContent('#realapp2')).includes('move to ' + CN('CentralLimit') + ' without touching it (its name is on two lines under its icon)'),\n"
           "        await page.textContent('#realapp'));\n",
        "  const OLDAPP = 'CentralLimit was an app until it became a program. If your calculator still has the app (press Apps, and look for CentralLimit among the apps there), take the app off yourself, because the page can take only programs off a calculator: move the highlight to CentralLimit with the arrow keys, and press the Del key. If a short menu of Reset and Delete opens, which it does when CentralLimit was the last app you opened, choose Delete, and then tap OK when the calculator asks \"Are you sure you want to delete this app?\" The new CentralLimit is a program, so it is in the Program Catalog with the others.';\n"
        "  check('... (v3i) for a Sample that holds CentralLimit, the note on an older CentralLimit app shows, with the steps that take it off by hand (Apps, the highlight, the Del key, Delete if a menu opens, OK); there is no note on dragging an app\\'s folder or on starting an app',\n"
        "        await page.isVisible('#realoldapp') && (await page.textContent('#realoldapp')) === OLDAPP && !(await page.isVisible('#realdata')) && !(await page.$('#realapp')) && !(await page.$('#realapp2')) &&\n"
        "        !/hpappdir/.test(await page.textContent('#step3real')), await page.textContent('#realoldapp'));\n", 'test Kit app note')
b = rep(b, "  check('its zip: the Sample\\'s seven programs and the app, byte for byte, and nothing else', g7Same && g7.programs.length === 8",
        "  check('its zip: the Sample\\'s eight programs, CentralLimit\\'s among them, byte for byte, and nothing else', g7Same && g7.programs.length === 8 && g7.programs.includes('CentralLimit')", 'test zip g2')
b = rep(b, "/Downloaded HP_Prime_Sample_2\\.zip \\(10 files\\)\\. Now go on to the next step/", "/Downloaded HP_Prime_Sample_2\\.zip \\(8 files\\)\\. Now go on to the next step/", 'test status g2')
b = rep(b, "  check('a real HP Prime, a group with no app in it: its programs are named, and the app\\'s notes go',\n"
           "        (await page.textContent('#realprogs')) === ['AnovaLab', 'ChiTable', 'CorrLab', 'DiceLab', 'FitCheck', 'RankLab', 'ScatterLab', 'TestChooser'].map(CN).join(', ') && !(await page.isVisible('#realapp')) && !(await page.isVisible('#realapp2')), await page.textContent('#realprogs'));\n",
        "  check('a real HP Prime, a Sample without CentralLimit: its programs are named, and the note on an old CentralLimit app goes',\n"
        "        (await page.textContent('#realprogs')) === ['AnovaLab', 'ChiTable', 'CorrLab', 'DiceLab', 'FitCheck', 'RankLab', 'ScatterLab', 'TestChooser'].map(CN).join(', ') && !(await page.isVisible('#realoldapp')), await page.textContent('#realprogs'));\n", 'test g3 notes')
# Firefox
b = rep(b, "        ', for example, or the folder ' + LAST('CentralLimit') + '.hpappdir beside the new ' + F('CentralLimit') + '. Delete each older copy from the Prime folder (click the older copy once, and then press the Delete key), ' + WHYOLD + '.' && await p2.isVisible('#manualolder') &&\n"
           "        LAST('AnovaLab') === 'AnovaLab_beta_ver01' && LAST('CentralLimit') === 'CentralLimit_beta_ver03',\n",
        "        ', for example, or the folder ' + LAST('CentralLimit') + '.hpappdir beside the new ' + F('CentralLimit') + ' (CentralLimit was an app, which is a folder, until it became a program). Delete each older copy from the Prime folder (click the older copy once, and then press the Delete key), ' + WHYOLD + '.' && await p2.isVisible('#manualolder') &&\n"
        "        LAST('AnovaLab') === 'AnovaLab_beta_ver01' && LAST('CentralLimit') === 'CentralLimit_beta_ver04' && F('CentralLimit') === 'CentralLimit_beta_ver05.hpprgm',\n", 'test Firefox older')
b = rep(b, "  check('Firefox: the zip of everything holds all 63 programs and the app at its top level, byte for byte', allSame && fs.readdirSync(fo).length === packed.length, fs.readdirSync(fo).length);\n"
           "  check('Firefox: the status says what to do next', /Downloaded HP_Prime_all_programs\\.zip \\(66 files\\)\\. Now go on to the next step/.test(await p2.textContent('#dlstatus2')), await p2.textContent('#dlstatus2'));\n"
           "  check('Firefox: the app note shows, since all the programs include the app, and names the app as the Application Library shows it', await p2.isVisible('#manualapp') &&\n"
           "        (await p2.textContent('#manualapp')).includes('move to ' + CN('CentralLimit') + ' without touching it (its name is on two lines under its icon)'), await p2.textContent('#manualapp'));\n",
        "  check('Firefox: the zip of everything holds all 64 programs at its top level, byte for byte', allSame && fs.readdirSync(fo).length === packed.length && packed.length === 64, fs.readdirSync(fo).length);\n"
        "  check('Firefox: the status says what to do next', /Downloaded HP_Prime_all_programs\\.zip \\(64 files\\)\\. Now go on to the next step/.test(await p2.textContent('#dlstatus2')), await p2.textContent('#dlstatus2'));\n"
        "  check('Firefox: (v3i) there is no note on starting an app, since CentralLimit is a program', !(await p2.$('#manualapp')) && !/press Apps/.test(await p2.textContent('#step3manual')), await p2.textContent('#step3manual'));\n", 'test Firefox zip')
# the cable
b = rep(b, "github.com/metcalfdds/hp-prime-statistics/issues.) CentralLimit and data files go only by 2).' &&",
        "github.com/metcalfdds/hp-prime-statistics/issues.) Data files go only by 2).' &&", 'test two ways')
b = rep(b, "  check('cable: a group with the app in it (Sample 2): CentralLimit is named as not travelling this way before anything is sent; the Kit\\'s steps stay folded until they are wanted',\n"
           "        /^Ready to send 7 programs\\. CentralLimit \\(an app or data\\) does not travel the Statisticles way: it goes by the official HP way, 2\\) below\\.$/.test(await u.p.textContent('#usbstatus')) && !(await u.p.evaluate(() => document.getElementById('kitfold').open)),\n"
           "        await u.p.textContent('#usbstatus'));\n",
        "  check('cable: (v3i) Sample 2 holds CentralLimit, a program now, so all eight go the Statisticles way and there is nothing to say before sending; the note on an old CentralLimit app shows, and the Kit\\'s steps stay folded',\n"
        "        (await u.p.textContent('#usbstatus')) === '' && !(await u.p.isDisabled('#usbsend')) && await u.p.isVisible('#cableoldapp') && (await u.p.textContent('#cableoldapp')) === OLDAPP &&\n"
        "        !(await u.p.evaluate(() => document.getElementById('kitfold').open)), await u.p.textContent('#usbstatus'));\n", 'test cable g2')
b = rep(b, "check('cable: Sample 1 (' + ch12.join(', ') + ') has no app in it: nothing to say before sending', (await u.p.textContent('#usbstatus')) === '' && ch12.every(n => CATALOG.programs[n].src), await u.p.textContent('#usbstatus'));",
        "check('cable: Sample 1 (' + ch12.join(', ') + '): nothing to say before sending, and no note on an old app', (await u.p.textContent('#usbstatus')) === '' && ch12.every(n => CATALOG.programs[n].src) && !(await u.p.isVisible('#cableoldapp')), await u.p.textContent('#usbstatus'));",
        'test cable g1')
b = rep(b, "    const OLD = n => CATALOG.programs[n].older;      // v2v: a program's older names, one or more\n",
        "    const OLD = n => CATALOG.programs[n].oldercable;      // v2v: a program's older names; v3i: those that were programs\n", 'test OLD')
b = rep(b, "'(v2v: PowerViz under PowerViz_beta_ver02, PowerViz and PowerViz_beta_ver01), the older copies of each program being sent, never the name being sent, never the app, the bonus or anything else',",
        "'(v2v: PowerViz under PowerViz_beta_ver02, PowerViz and PowerViz_beta_ver01), the older copies of each program being sent, never the name being sent, never the bonus or anything else; (v3i) CentralLimit under its name of today, and under none of its older names, which were apps',",
        'test room words')
b = rep(b, "room.length === ROOM - ch12.length && cable.length === 63 &&",
        "room.length === ROOM - ch12.length && cable.length === 64 && room.includes(CN('CentralLimit')) && CATALOG.programs.CentralLimit.older.every(o => !room.includes(o)) &&",
        'test room count')
b = rep(b, "  const ROOM = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src).reduce((t, n) => t + 1 + CATALOG.programs[n].older.length, 0);",
        "  const ROOM = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src).reduce((t, n) => t + 1 + CATALOG.programs[n].oldercable.length, 0);      // v3i: oldercable",
        'test ROOM')
b = rep(b, "  let groupsOk = true; const groupNotes = []; let appSeen = null;      // v3h: what the page said after the Sample with the app in it\n",
        "  let groupsOk = true; const groupNotes = []; const notSent = [];      // v3i: any Sample after which something was not sent this way\n", 'test loop start')
b = rep(b, "    if (g.programs.includes('CentralLimit')) appSeen = { title: g.title, report: s.report, kitOpen: s.kitOpen };\n",
        "    if (s.report.some(l => /^Not sent this way/.test(l)) || s.kitOpen) notSent.push(g.title);\n", 'test loop set')
b = rep(b, "  check('... (v3h) after the Sample with the app in it (' + (appSeen ? appSeen.title : 'none') + '), CentralLimit is said not to have been sent this way, and the Kit\\'s steps are opened for it',\n"
           "        !!appSeen && appSeen.report.some(l => /^Not sent this way: CentralLimit \\(an app or data\\)\\. For it, use the official HP way \\(2, just below\\)\\.$/.test(l)) && appSeen.kitOpen, JSON.stringify(appSeen));\n",
        "  check('... (v3i) every program of every Sample went by the cable, CentralLimit\\'s Sample too: after none of them does the page say that something was not sent this way, or open the Kit\\'s steps',\n"
        "        notSent.length === 0, JSON.stringify(notSent));\n", 'test loop check')
b = rep(b, "the 63 programs that travel by cable are 6,514,888 characters, which would be 206,910 reports of a G1 and 12,772 of a G2, and they can stand on a calculator under 207 names in all",
        "the 64 programs that travel by cable are 6,657,004 characters, which would be 211,423 reports of a G1 and 13,050 of a G2, and they can stand on a calculator under 208 names in all", 'test counts words')
b = rep(b, "charsCable === 6514888 && reportsOf(namesCable, 55, 63) === 206910 && reportsOf(namesCable, 1015, 1023) === 12772 && ROOM === 207 && namesCable.length === 63 &&",
        "charsCable === 6657004 && reportsOf(namesCable, 55, 63) === 211423 && reportsOf(namesCable, 1015, 1023) === 13050 && ROOM === 208 && namesCable.length === 64 &&", 'test counts')
# the slips: CentralLimit alone goes by the cable now
b = rep(b, "  check('slip: only CentralLimit ticked, which is an app: Send is off, and the page says it goes by the Kit, whose steps are open',\n"
           "        await u.p.isDisabled('#usbsend') && /^Nothing in your choice goes the Statisticles way: CentralLimit \\(an app or data\\) goes by the official HP way, 2\\) below\\.$/.test(await u.p.textContent('#usbstatus')) &&\n"
           "        await u.p.evaluate(() => document.getElementById('kitfold').open) && await u.p.isVisible('#download3'), await u.p.textContent('#usbstatus'));\n",
        "  check('(v3i) only CentralLimit ticked, a program now: Send is on, the page has nothing to say before sending, the note on an old CentralLimit app shows, and the Kit\\'s steps stay folded',\n"
        "        !(await u.p.isDisabled('#usbsend')) && (await u.p.textContent('#usbstatus')) === '' && await u.p.isVisible('#cableoldapp') &&\n"
        "        !(await u.p.evaluate(() => document.getElementById('kitfold').open)), await u.p.textContent('#usbstatus'));\n", 'test slip CentralLimit')
b = rep(b, "  check('... with DataLoad ticked too and the sample data: Send is on for the one program, and the data is named with the app as going by the Kit',\n"
           "        !(await u.p.isDisabled('#usbsend')) && /^Ready to send 1 program\\. CentralLimit, M1 \\(an app or data\\) does not travel the Statisticles way: it goes by the official HP way, 2\\) below\\.$/.test(await u.p.textContent('#usbstatus')), await u.p.textContent('#usbstatus'));\n",
        "  check('... with DataLoad ticked too and the sample data: Send is on for the two programs, and the data is named as going by the Kit',\n"
        "        !(await u.p.isDisabled('#usbsend')) && /^Ready to send 2 programs\\. M1 \\(data\\) does not travel the Statisticles way: it goes by the official HP way, 2\\) below\\.$/.test(await u.p.textContent('#usbstatus')), await u.p.textContent('#usbstatus'));\n", 'test slip data')
# the bonus with the Population on the Virtual Calculator: 64 program files and Sudoku, where v3h wrote 63 program files,
# the app's three files and Sudoku (the first full run of this test, 15 Dec 2026, 10:29 to 11:05, failed here alone:
# the page said "65 files went onto the calculator", and the check still asked for 67)
b = rep(b, "    check('bonus, Virtual Calculator, the Population and Sudoku: 67 files went on, Sudoku.hpprgm byte for byte as the pack\\'s bonus file, and the 63 program files too',\n"
           "          had === undefined && same(bt[C + B.file], bonusFile) && /^67 files went onto the calculator, and each was read back and checked\\./.test(brep) &&\n",
        "    check('bonus, Virtual Calculator, the Population and Sudoku: (v3i) 65 files went on, the 64 programs, CentralLimit\\'s among them, and Sudoku, Sudoku.hpprgm byte for byte as the pack\\'s bonus file, and the 64 program files too',\n"
        "          had === undefined && same(bt[C + B.file], bonusFile) && /^65 files went onto the calculator, and each was read back and checked\\./.test(brep) && packPrg.length === 64 &&\n",
        'test bonus with the Population')
for gone in ("CAT0.loader === 'v3h'", 'PrimeLoader_v3h', 'APPDIR', 'appSeen', 'an app or data', "'#realapp'", "'#realapp2'", "'#manualapp'", 'cable.length === 63', 'ROOM === 207', '67 files went'):
    assert gone not in b or gone in ("'#realapp'", "'#realapp2'", "'#manualapp'"), gone
wr('prime-loader/tests/test_loader_v3i.js', head + b)
os.remove('prime-loader/tests/test_loader_v3h.js')
for f in ('prime-loader/tests/test_loader_v3h_output.txt', 'prime-loader/PrimeLoader_v3h.html'):
    if os.path.exists(f):
        os.remove(f)
print('wrote prime-loader/build_loader_v3i.py, loader_template_v3i.html and tests/test_loader_v3i.js; took away v3h\'s')
