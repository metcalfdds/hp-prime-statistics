#!/usr/bin/env python3
"""make_round22.py -- round 22 (28 Nov 2026): the two loader pages name the Virtual Calculator's button as it reads.

Roger, 28 Nov 2026, 14:25, after Draft 134 of the book: "Fix the loader pages--why don't you go ahead and do that? Fix
everything that's needs to be fixed".  The Prime Loader's button for the Virtual Calculator reads "Load onto the Virtual
Calculator" (id="load"), but the page's own sentences, its two error messages, and the Data Loader's steps for a data file
(on the page and in the note that goes into the zip) said "click Load".  The book's Draft 134 names the button as it reads.
Nothing that either page does, writes or sends has changed, and no program has changed: starter pack v29 is used as it is.

Makes, by exact replacements (each one asserted, so a file that has changed stops the run):
  prime-loader/build_loader_v2t.py        v2s's, with a v2t paragraph in its description and the new names
  prime-loader/loader_template_v2t.html   v2s's, with a first comment for v2t and the button's name in seven places
  prime-loader/tests/test_loader_v2t.js   v2s's, with the new names, the new sentence, and one check more
  data-loader/build_page_v8.py            v7's, with a v8 paragraph and the new names
  data-loader/page_template_v8.html       v7's, with the button's name in the steps and in the zip's note
  data-loader/tests/page_check_v8.js      v7's, with the new name and three checks more
and deletes the files that these replace, and the two built pages of before (git keeps them).  Then, in this order
(the Prime Loader's build takes the newest Data Loader page for its link, and the Data Loader's new check reads the
current Prime Loader):
  python3 data-loader/build_page_v8.py
  python3 prime-loader/build_loader_v2t.py starter-pack/HP_Prime_Statistics_Starter_Pack_v29.zip --kit KIT
  node data-loader/tests/test_core_v2.js ; node data-loader/tests/page_check_v8.js
  node prime-loader/tests/test_loader_v2t.js prime-loader/PrimeLoader_v2t.html starter-pack/HP_Prime_Statistics_Starter_Pack_v29.zip
  node tools/pages_a11y_v1.js
Run from the repository's top folder:  python3 verify/round22/make_round22.py"""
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
        raise SystemExit('make_round22: %s: the old text stands %d times, not %d' % (where, c, n))
    return s.replace(a, b)


BUTTON = 'Load onto the Virtual Calculator'

# ================================================================== the Prime Loader, v2s -> v2t
s = rd('prime-loader/build_loader_v2s.py')
s = rep(s, '"""build_loader_v2s.py -- assembles PrimeLoader_v2s.html:', '"""build_loader_v2t.py -- assembles PrimeLoader_v2t.html:', 'build name')
s = rep(s, '    python3 build_loader_v2s.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v2t.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v2t (28 Nov 2026, round 22): v2s\'s page with the Virtual Calculator\'s button named as it reads, "Load onto the\n'
        'Virtual Calculator", in the seven places that said "Load" (a sentence of step 3, the fold under it and its first\n'
        'sentence, two sentences of the help\'s answer about a program that is gone, and two error messages), as the book\'s\n'
        'Draft 134 names it; built from starter pack v29 as before, with the Data Loader\'s v8 link (verify/round22/make_round22.py).\n', 'build usage and v2t')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2s.html')", "os.path.join(HERE, 'PrimeLoader_v2t.html')", 'build out')
s = rep(s, "  'loader': 'v2s',", "  'loader': 'v2t',", 'build version')
s = rep(s, "'loader_template_v2s.html'", "'loader_template_v2t.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2s.py:', '<!-- Written by build_loader_v2t.py:', 'build index note')
wr('prime-loader/build_loader_v2t.py', s)
os.remove('prime-loader/build_loader_v2s.py')

s = rd('prime-loader/loader_template_v2s.html')
s = rep(s, '/* PrimeLoader v2s (28 Nov 2026, round 21).',
        '/* PrimeLoader v2t (28 Nov 2026, round 22).  v2s\'s page with the Virtual Calculator\'s button named as it reads,\n'
        '   "Load onto the Virtual Calculator", wherever a sentence sends the student to it (verify/round22). */\n'
        '/* PrimeLoader v2s (28 Nov 2026, round 21).', 'template note')
s = rep(s, '<b>The first time you click Load, the browser asks two things:</b>',
        '<b>The first time you click %s, the browser asks two things:</b>' % BUTTON, 'template: the first time')
s = rep(s, '<summary>What Load does</summary>', '<summary>What happens when you click %s</summary>' % BUTTON, 'template: the fold')
s = rep(s, '>Load checks that the calculator is closed, copies the programs into the calculator\'s folder,',
        '>The page checks that the calculator is closed, copies the programs into the calculator\'s folder,', 'template: the fold\'s sentence')
s = rep(s, '<b>On the Virtual Calculator:</b> Load never deletes a program.',
        '<b>On the Virtual Calculator:</b> loading never deletes a program.', 'template: the help')
s = rep(s, 'programs back, click <b>Load</b> again.', 'programs back, click <b>%s</b> again.' % BUTTON, 'template: the help, again')
s = rep(s, 'Click Load again and choose Edit files (or Allow) when it asks.',
        'Click %s again and choose Edit files (or Allow) when it asks.' % BUTTON, 'template: the message, not allowed')
s = rep(s, 'Make sure the calculator is closed, then click Load again.',
        'Make sure the calculator is closed, then click %s again.' % BUTTON, 'template: the message, something went wrong')
wr('prime-loader/loader_template_v2t.html', s)
os.remove('prime-loader/loader_template_v2s.html')

s = rd('prime-loader/tests/test_loader_v2s.js')
s = rep(s, '// test_loader_v2s.js -- drives PrimeLoader_v2s.html in Chromium', '// test_loader_v2t.js -- drives PrimeLoader_v2t.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2s.js PrimeLoader_v2s.html PACK.zip\n//\n',
        'node tests/test_loader_v2t.js PrimeLoader_v2t.html PACK.zip\n//\n'
        '// v2t (28 Nov 2026, round 22): test_loader_v2s.js with the page\'s new name, its new sentence in the help ("loading never\n'
        '// deletes a program"), and one check more: wherever the page tells the student to click the Virtual Calculator\'s button,\n'
        '// it names the button as the button reads.  Starter pack v29 as before, so the cable\'s counted numbers are v2s\'s.\n',
        'test usage and v2t')
s = rep(s, 'PrimeLoader_v2s\\.html\\?data=1$', 'PrimeLoader_v2t\\.html\\?data=1$', 'test data link')
s = rep(s, 'url=PrimeLoader_v2s\\.html"', 'url=PrimeLoader_v2t\\.html"', 'test noscript')
s = rep(s, '/^HP Prime Loader, v2s, straight down the cable\\. /', '/^HP Prime Loader, v2t, straight down the cable\\. /', 'test log')
s = rep(s, "/On the Virtual Calculator: Load never deletes a program\\./.test(await page.textContent('.help')) && !/One chapter/.test(await page.evaluate(() => document.querySelector('main').innerText)));\n",
        "/On the Virtual Calculator: loading never deletes a program\\./.test(await page.textContent('.help')) && !/One chapter/.test(await page.evaluate(() => document.querySelector('main').innerText)));\n"
        "  { const src = fs.readFileSync(PAGE, 'utf8');\n"
        "    check('v2t: wherever the page tells the student to click the Virtual Calculator\\'s button, it names the button as the button reads, Load onto the Virtual Calculator (5 places, and no bare \"click Load\")',\n"
        "          (src.match(/[Cc]lick (<b>)?Load onto the Virtual Calculator/g) || []).length === 5 && !/[Cc]lick (<b>)?Load(?! onto)/.test(src) && />Load onto the Virtual Calculator<\\/button>/.test(src),\n"
        "          (src.match(/[Cc]lick (<b>)?Load\\b.{0,30}/g) || [])); }\n",
        'test: the help, and the button\'s name')
wr('prime-loader/tests/test_loader_v2t.js', s)
os.remove('prime-loader/tests/test_loader_v2s.js')
os.remove('prime-loader/PrimeLoader_v2s.html')

# ================================================================== the Data Loader, v7 -> v8
s = rd('data-loader/build_page_v7.py')
s = rep(s, '"""build_page_v7.py -- assembles DataLoader_v7.html from page_template_v7.html, dl_core_v2.js and the Rossi example.\n\n',
        '"""build_page_v8.py -- assembles DataLoader_v8.html from page_template_v8.html, dl_core_v2.js and the Rossi example.\n\n'
        'v8 (28 Nov 2026, round 22): the template\'s v8, in which the steps for the Virtual Calculator, on the page and in the note\n'
        'that goes into the zip, name the Prime Loader\'s button as it reads, "Load onto the Virtual Calculator" (they said "Load").\n'
        'Nothing the page computes or writes into the .hpmat file has changed: the core is still v2.\n\n', 'dl build v8')
s = rep(s, "open(os.path.join(HERE, 'page_template_v7.html'), encoding='utf-8')", "open(os.path.join(HERE, 'page_template_v8.html'), encoding='utf-8')", 'dl build template')
s = rep(s, "open(os.path.join(HERE, 'DataLoader_v7.html'), 'w', encoding='utf-8')", "open(os.path.join(HERE, 'DataLoader_v8.html'), 'w', encoding='utf-8')", 'dl build out')
s = rep(s, "print('DataLoader_v7.html', len(t), 'bytes')", "print('DataLoader_v8.html', len(t), 'bytes')", 'dl build print')
s = rep(s, "page = 'DataLoader_v7.html'", "page = 'DataLoader_v8.html'", 'dl build index')
s = rep(s, '<!-- Written by build_page_v7.py:', '<!-- Written by build_page_v8.py:', 'dl build index note')
wr('data-loader/build_page_v8.py', s)
os.remove('data-loader/build_page_v7.py')

s = rd('data-loader/page_template_v7.html')
s = rep(s, '<li>Close the Virtual Calculator, then click <b>Load</b>. The Loader checks the file,',
        '<li>Close the Virtual Calculator, then click <b>%s</b>. The Loader checks the file,' % BUTTON, 'dl template: the steps')
s = rep(s, "    '3. Close the Virtual Calculator, then click Load.',", "    '3. Close the Virtual Calculator, then click %s.'," % BUTTON, 'dl template: the zip note')
wr('data-loader/page_template_v8.html', s)
os.remove('data-loader/page_template_v7.html')

s = rd('data-loader/tests/page_check_v7.js')
s = rep(s, '// page_check_v7.js -- DataLoader_v7.html in Chromium (Playwright).  Run: node tests/page_check_v7.js   (27 Nov 2026)\n',
        '// page_check_v8.js -- DataLoader_v8.html in Chromium (Playwright).  Run: node tests/page_check_v8.js   (28 Nov 2026)\n'
        '// v8: v7\'s checks, and three more: the steps for the Virtual Calculator, on the page and in the note that goes into the\n'
        '// zip, name the Prime Loader\'s button as it reads ("Load onto the Virtual Calculator"), and the current Prime Loader (the\n'
        '// one that prime-loader/index.html sends a browser to) has that button and the "Add a data file you were given" of step 2.\n',
        'dl test name')
s = rep(s, "path.join(__dirname, '..', 'DataLoader_v7.html')", "path.join(__dirname, '..', 'DataLoader_v8.html')", 'dl test page', n=2)
s = rep(s, "  await p.click('#clear'); await settle();\n\n  // ---- v6: accessibility (WCAG 2.1 AA) ----\n",
        "  // ---- v8: the Prime Loader's button, by the name it carries ----\n"
        "  const howto = await p.textContent('ol.howto');\n"
        "  check('v8 the steps for the Virtual Calculator name the Prime Loader\\'s button as it reads, Load onto the Virtual Calculator',\n"
        "        /Close the Virtual Calculator, then click Load onto the Virtual Calculator\\./.test(howto) && !/click Load\\./.test(howto), howto);\n"
        "  check('v8 ... and so does the note in the zip', /\\r\\n3\\. Close the Virtual Calculator, then click Load onto the Virtual Calculator\\.\\r\\n/.test(rm) && !/click Load\\.\\r\\n/.test(rm), rm);\n"
        "  {\n"
        "    const pl = path.join(__dirname, '..', '..', 'prime-loader');\n"
        "    const cur = fs.readFileSync(path.join(pl, 'index.html'), 'utf8').match(/(PrimeLoader_v[0-9a-z]+\\.html)/)[1];\n"
        "    const src = fs.readFileSync(path.join(pl, cur), 'utf8');\n"
        "    check('v8 ... and the current Prime Loader, ' + cur + ', has that button and, in its step 2, \"Add a data file you were given\"',\n"
        "          />Load onto the Virtual Calculator<\\/button>/.test(src) && />Add a data file you were given/.test(src) && /<h2 id=\"s2\">/.test(src), cur);\n"
        "  }\n"
        "  await p.click('#clear'); await settle();\n\n  // ---- v6: accessibility (WCAG 2.1 AA) ----\n",
        'dl test: v8 checks')
wr('data-loader/tests/page_check_v8.js', s)
os.remove('data-loader/tests/page_check_v7.js')
os.remove('data-loader/DataLoader_v7.html')
for old in ('data-loader/tests/page_check_v7_output.txt', 'prime-loader/tests/test_loader_v2s_output.txt'):
    if os.path.exists(old):
        os.remove(old)
print('make_round22: v2t and v8 written; the v2s and v7 files they replace removed')
