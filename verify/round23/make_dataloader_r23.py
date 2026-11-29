#!/usr/bin/env python3
"""make_dataloader_r23.py -- Round 23 (28 Nov 2026): the Data Loader v9 from v8, by exact replacements.

WHY.  The Data Loader's steps send a student to the Program Catalog to tap DataLoad, and from this round the catalog
lists that program as DataLoad_beta_ver01 (the label: verify/round23/README.md).  A sentence that sends a student to a
thing on a screen names it by the words on it (round 22), so the step on the page, and the two lines of the note that
goes into the zip, now give the name as the catalog shows it.  The build reads the label from programs/, so the name
cannot be typed wrong; and the Prime Loader's build stops when the Data Loader names another version of DataLoad than
programs/ holds, so the page cannot be left behind when DataLoad gets its next label.

Nothing the page computes or writes into the .hpmat file has changed: the core is still dl_core_v2.js.

Called by make_tools_r23.py:   python3 verify/round23/make_tools_r23.py dataloader
"""

BUILD_HEAD = '''v9 (28 Nov 2026, round 23): the template's v9.  From this round the Program Catalog lists DataLoad under its labeled name,
DataLoad_beta_ver01 (Roger: "show the _beta label in the catalog so they know what they've got"), so step 4 on the page and
two lines of the note that goes into the zip give the name as the catalog shows it.  This script reads the label from
programs/DataLoad_beta_verNN.txt and puts the name in (__DATALOAD_CALC__, three places); the Prime Loader's build stops if
this page names another version than programs/ holds.  Nothing the page computes or writes into the .hpmat file has
changed: the core is still v2.

'''


def main(old, wr, rep, git_rm, N):
    n0 = N[0]
    # ---- the template ----
    s = old('data-loader/page_template_v8.html')
    s = rep(s, "tap <b>DataLoad</b>, tap <b>Run</b>, and choose <i>Columns</i> or <i>Scores by group</i>.</li>",
            "tap <b>__DATALOAD_CALC__</b> (which is DataLoad: the end of its name is its version label), tap <b>Run</b>, and choose <i>Columns</i> or <i>Scores by group</i>.</li>",
            where='dl step 4')
    s = rep(s, "    '4. Start it, open the Statistics 1Var app once, then run DataLoad from the Program Catalog.',\n",
            "    '4. Start it, open the Statistics 1Var app once, then run DataLoad from the Program Catalog, which lists it with',\n"
            "    '   its version label, as __DATALOAD_CALC__.',\n", where='dl note 4')
    s = rep(s, "onto the calculator in the Connectivity Kit (not yet tested), then run DataLoad.', '',\n",
            "onto the calculator in the Connectivity Kit (not yet tested), then run DataLoad',\n"
            "    '(__DATALOAD_CALC__ in the Program Catalog).', '',\n", where='dl note kit')
    wr('data-loader/page_template_v9.html', s)
    # ---- the build ----
    s = old('data-loader/build_page_v8.py')
    s = rep(s, '"""build_page_v8.py -- assembles DataLoader_v8.html from page_template_v8.html, dl_core_v2.js and the Rossi example.\n\n',
            '"""build_page_v9.py -- assembles DataLoader_v9.html from page_template_v9.html, dl_core_v2.js and the Rossi example.\n\n' + BUILD_HEAD, where='dl build head')
    s = rep(s, "import json, os\n", "import glob, json, os, re, sys\n", where='dl build import')
    s = rep(s, "t = open(os.path.join(HERE, 'page_template_v8.html'), encoding='utf-8').read()\n",
            "t = open(os.path.join(HERE, 'page_template_v9.html'), encoding='utf-8').read()\n"
            "# v9: DataLoad's name on the calculator, from the name of its file in programs/\n"
            "_m = [re.match(r'^(DataLoad_beta_ver\\d\\d)\\.txt$', os.path.basename(p)) for p in glob.glob(os.path.join(HERE, '..', 'programs', 'DataLoad_*.txt'))]\n"
            "_m = [x for x in _m if x]\n"
            "if len(_m) != 1: sys.exit('STOP: programs/ holds %d files for DataLoad' % len(_m))\n"
            "DATALOAD_CALC = _m[0].group(1)\n", where='dl build template')
    s = rep(s, "assert t.count('/*CORE*/') == 1 and t.count('/*EXAMPLE*/') == 1 and t.count('__PRIMELOADER_URL__') == 2\n",
            "assert t.count('/*CORE*/') == 1 and t.count('/*EXAMPLE*/') == 1 and t.count('__PRIMELOADER_URL__') == 2 and t.count('__DATALOAD_CALC__') == 3\n", where='dl build assert')
    s = rep(s, ".replace('__PRIMELOADER_URL__', PRIMELOADER_URL)\n", ".replace('__PRIMELOADER_URL__', PRIMELOADER_URL).replace('__DATALOAD_CALC__', DATALOAD_CALC)\n", where='dl build replace')
    s = rep(s, "open(os.path.join(HERE, 'DataLoader_v8.html'), 'w', encoding='utf-8').write(t)\nprint('DataLoader_v8.html', len(t), 'bytes')\n",
            "open(os.path.join(HERE, 'DataLoader_v9.html'), 'w', encoding='utf-8').write(t)\nprint('DataLoader_v9.html', len(t), 'bytes; DataLoad is named', DATALOAD_CALC)\n", where='dl build out')
    s = rep(s, "page = 'DataLoader_v8.html'\n", "page = 'DataLoader_v9.html'\n", where='dl build page')
    s = rep(s, "<!-- Written by build_page_v8.py: sends", "<!-- Written by build_page_v9.py: sends", where='dl build index')
    wr('data-loader/build_page_v9.py', s)
    # ---- the test ----
    s = old('data-loader/tests/page_check_v8.js')
    s = rep(s, "// page_check_v8.js -- DataLoader_v8.html in Chromium (Playwright).  Run: node tests/page_check_v8.js   (28 Nov 2026)\n",
            "// page_check_v9.js -- DataLoader_v9.html in Chromium (Playwright).  Run: node tests/page_check_v9.js   (28 Nov 2026)\n"
            "// v9 (round 23): v8's checks, and three more: step 4 on the page, and two lines of the note that goes into the zip, name\n"
            "// DataLoad as the Program Catalog lists it from this round, DataLoad_beta_verNN; that name is the one programs/ gives;\n"
            "// and the current Prime Loader carries DataLoad under the same name.\n", where='dl test head')
    s = rep(s, "path.join(__dirname, '..', 'DataLoader_v8.html')", "path.join(__dirname, '..', 'DataLoader_v9.html')", count=2, where='dl test page')
    s = rep(s, "  await p.click('#clear'); await settle();\n\n  // ---- v6: accessibility (WCAG 2.1 AA) ----\n",
            "  // ---- v9: DataLoad, by the name the Program Catalog shows ----\n"
            "  {\n"
            "    const progs = fs.readdirSync(path.join(__dirname, '..', '..', 'programs')).filter(x => /^DataLoad_beta_ver\\d\\d\\.txt$/.test(x));\n"
            "    const calc = progs.length === 1 ? progs[0].replace(/\\.txt$/, '') : '(programs/ holds ' + progs.length + ' files for DataLoad)';\n"
            "    check('v9 step 4 sends the student to tap DataLoad under the name that the Program Catalog shows, ' + calc + ', and says what the end of the name is',\n"
            "          howto.includes('press Shift, then Program, tap ' + calc + ' (which is DataLoad: the end of its name is its version label), tap Run, and choose Columns or Scores by group.') && progs.length === 1, howto);\n"
            "    check('v9 ... and the note in the zip names it the same way, in its step 4 and in its line for a G1 or G2',\n"
            "          rm.includes('then run DataLoad from the Program Catalog, which lists it with\\r\\n   its version label, as ' + calc + '.\\r\\n') &&\n"
            "          rm.includes('then run DataLoad\\r\\n(' + calc + ' in the Program Catalog).\\r\\n') && !/__[A-Z_]+__/.test(rm) && !/__DATALOAD/.test(howto), rm);\n"
            "    const pl = path.join(__dirname, '..', '..', 'prime-loader');\n"
            "    const cur = fs.readFileSync(path.join(pl, 'index.html'), 'utf8').match(/(PrimeLoader_v[0-9a-z]+\\.html)/)[1];\n"
            "    check('v9 ... and the current Prime Loader, ' + cur + ', carries DataLoad under that name', fs.readFileSync(path.join(pl, cur), 'utf8').includes('\"calc\": \"' + calc + '\"'), cur);\n"
            "  }\n"
            "  await p.click('#clear'); await settle();\n\n  // ---- v6: accessibility (WCAG 2.1 AA) ----\n", where='dl test new checks')
    wr('data-loader/tests/page_check_v9.js', s)
    for p in ('data-loader/page_template_v8.html', 'data-loader/build_page_v8.py', 'data-loader/DataLoader_v8.html',
              'data-loader/tests/page_check_v8.js', 'data-loader/tests/page_check_v8_output.txt'):
        git_rm(p)
    print('data-loader: page_template_v9.html, build_page_v9.py and tests/page_check_v9.js written (%d replacements); the v8 files removed' % (N[0] - n0))
