#!/usr/bin/env python3
"""make_round150.py: round 150 (30 December 2026), the tools and pages that carry the serial comma, each under its next number, and a Back button
and a Home button on every web page. By exact replacements, each counted. Run once, from anywhere, after the commas of pages.json are in.

    tools/make_starter_pack_v12.py   from v11: the commas in the pack's instructions and in the page beside it
    tools/make_site_pages_v4.py      from v3: the commas in the pages program-index/ and math-labs/
    tools/make_beta_bundle_v3.py     from v2, with beta_bundle_start_here_v3.html
    data-loader/build_page_v18.py    from v17, with page_template_v18.html and tests/page_check_v18.js
    prime-loader/build_loader_v4f.py from v4e, with loader_template_v4f.html (its test is made by make_v4f.py)

Roger, 29 December 2026, 9:24 PM, of the website: "I would like all our pages to have a "Back" button and a "Home" button". Statisticles.com and
bitemark.us have had them since that night; this puts the same two buttons on the pages here. Home goes to Statisticles.com."""
import glob, io, os, re, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
rd = lambda f: io.open(f, encoding='utf-8', newline='').read()


def wr(f, s): io.open(f, 'w', encoding='utf-8', newline='').write(s)


def rep(f, *pairs):
    s = rd(f); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    for p in pairs:
        a, b, n = (p + (1,))[:3]
        if s.count(a) != n: sys.exit('%s: stands %d times, not %d: %r' % (f, s.count(a), n, a[:90]))
        s = s.replace(a, b)
    wr(f, s.replace('\n', '\r\n') if crlf else s); print('%-46s %d' % (f, len(pairs)))


def mv(a, b, *names):
    subprocess.check_call(['git', 'mv', a, b]); s = rd(b)
    for x, y in names: s = s.replace(x, y)
    wr(b, s)


# ---- the starter pack's tool
mv('tools/make_starter_pack_v11.py', 'tools/make_starter_pack_v12.py')
rep('tools/make_starter_pack_v12.py',
    ('"""make_starter_pack_v11.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n',
     '"""make_starter_pack_v12.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n\nv12 (30 Dec 2026, round 150): THE OXFORD COMMA.  A list in the instructions and on the page has a comma before its last\n"and" or "or" (Roger: "House style is to use the Oxford comma--sweep everything for that").  Nothing else is different.\n'),
    ('Built by `tools/make_starter_pack_v11.py`', 'Built by `tools/make_starter_pack_v12.py`'), ("'`python3 tools/make_starter_pack_v11.py %s --kit", "'`python3 tools/make_starter_pack_v12.py %s --kit"),
    ("', '.join(c(f) for f in files[:-1]) + ' and ' + c(files[-1])))", "', '.join(c(f) for f in files[:-1]) + (', and ' if len(files) > 2 else ' and ') + c(files[-1])))"),
    ("L += ['- %s and %s carry MicroPython.", "L += ['- %s, and %s carry MicroPython."),
    ("its change notes and how it was tested are in the repository: programs/,'", "its change notes, and how it was tested are in the repository: programs/,'"), ("' docs/changes/ and verify/.', '']", "' docs/changes/, and verify/.', '']"),
    ('pasted from Excel, SPSS or a CSV file into', 'pasted from Excel, SPSS, or a CSV file into'), ("choose clear. AnovaLab, RankLab and'", "choose clear. AnovaLab, RankLab, and'"))

# ---- the pages program-index/ and math-labs/
mv('tools/make_site_pages_v3.py', 'tools/make_site_pages_v4.py', ('make_site_pages_v3', 'make_site_pages_v4'))
BACK = rd('tools/back_home_v1.html').rstrip('\n')
rep('tools/make_site_pages_v4.py',
    ('v3 (29 Dec 2026, round 149): neither page', 'v4 (30 Dec 2026, round 150): a list has a comma before its last "and" or "or", and both pages have a Back button and a\nHome button (tools/back_home_v1.html).\nv3 (29 Dec 2026, round 149): neither page'),
    ('not validated for forensic, clinical or legal use.', 'not validated for forensic, clinical, or legal use.'), ('Volumes II, III and IV. Each is listed', 'Volumes II, III, and IV. Each is listed'),
    ('step through the rules and analyze', 'step through the rules, and analyze'), ('amicable pairs and aliquot chains', 'amicable pairs, and aliquot chains'), ('candidate zeros, spacings and prime counts', 'candidate zeros, spacings, and prime counts'),
    ('gap histogram and number grid', 'gap histogram, and number grid'), ('truth tables, valid arguments and Venn ', 'truth tables, valid arguments, and Venn '),
    ('at desktop, tablet and phone sizes', 'at desktop, tablet, and phone sizes'),
    ("loader = os.path.basename(page)\n", "FOOT = FOOT.replace('</body>', open(os.path.join(ROOT, 'tools', 'back_home_v1.html'), encoding='utf-8').read().rstrip() + '\\n</body>')      # Back and Home\nloader = os.path.basename(page)\n"))

# ---- the Beta Bundle's tool and its directions
mv('tools/beta_bundle_start_here_v2.html', 'tools/beta_bundle_start_here_v3.html'); mv('tools/make_beta_bundle_v2.py', 'tools/make_beta_bundle_v3.py', ('make_beta_bundle_v2', 'make_beta_bundle_v3'), ('beta_bundle_start_here_v2', 'beta_bundle_start_here_v3'))
rep('tools/beta_bundle_start_here_v3.html', ('Written by tools/make_beta_bundle_v2.py from tools/beta_bundle_start_here_v2.html.', 'Written by tools/make_beta_bundle_v3.py from tools/beta_bundle_start_here_v3.html.'))
rep('tools/make_beta_bundle_v3.py', ('| Sudoku, Roulette, Blackjack, Keno and RetroRPN | the starter pack, [extras/games/](../extras/games/) and [extras/retro/]', '| Sudoku, Roulette, Blackjack, Keno, and RetroRPN | the starter pack, [extras/games/](../extras/games/), and [extras/retro/]'),
    ('the templates, the test scripts and the diagnostics.', 'the templates, the test scripts, and the diagnostics.'), ("ChatGPT's number-theory labs and the labs that combine", "ChatGPT's number-theory labs, and the labs that combine"),
    ('A new starter pack, Prime Loader or Data Loader takes the next bundle number in the same round. The address', 'A new starter pack, Prime Loader, or Data Loader takes the next bundle number in the same round. The address'))

# ---- the Data Loader
mv('data-loader/build_page_v17.py', 'data-loader/build_page_v18.py'); mv('data-loader/page_template_v17.html', 'data-loader/page_template_v18.html'); mv('data-loader/tests/page_check_v17.js', 'data-loader/tests/page_check_v18.js')
subprocess.check_call(['git', 'rm', '-q', '-f', 'data-loader/DataLoader_v17.html'])
rep('data-loader/build_page_v18.py',
    ('build_page_v17.py -- assembles DataLoader_v17.html from page_template_v17.html,', 'build_page_v18.py -- assembles DataLoader_v18.html from page_template_v18.html,'),
    ('\nv17 (29 Dec 2026, round 148):', '\nv18 (30 Dec 2026, round 150): DataLoad beta ver09, so the name that this script reads from programs/ and puts in three\nplaces is DataLoad_beta_ver09; the lists on the page have a comma before their last "and" or "or"; and the page has a Back\n'
     'button and a Home button.  Nothing the page computes or writes changed (verify/round150/make_round150.py).\nv17 (29 Dec 2026, round 148):'),
    ("'page_template_v17.html'", "'page_template_v18.html'"), ("'DataLoader_v17.html'", "'DataLoader_v18.html'", 3), ('Written by build_page_v17.py', 'Written by build_page_v18.py'))
rep('data-loader/tests/page_check_v18.js',
    ('// page_check_v17.js -- DataLoader_v17.html in Chromium (Playwright).  Run: node tests/page_check_v17.js   (28 Nov 2026)\n',
     '// page_check_v18.js -- DataLoader_v18.html in Chromium (Playwright).  Run: node tests/page_check_v18.js   (28 Nov 2026)\n'
     '// v18 (round 150, 30 Dec 2026): v17\'s checks on v18, the page for DataLoad beta ver09, whose name is read from programs/.\n'),
    ("'DataLoader_v17.html'", "'DataLoader_v18.html'", 2))

# ---- the Prime Loader
mv('prime-loader/build_loader_v4e.py', 'prime-loader/build_loader_v4f.py'); mv('prime-loader/loader_template_v4e.html', 'prime-loader/loader_template_v4f.html')
rep('prime-loader/build_loader_v4f.py',
    ('"""build_loader_v4e.py -- assembles PrimeLoader_v4e.html:', '"""build_loader_v4f.py -- assembles PrimeLoader_v4f.html:'),
    ('    python3 build_loader_v4e.py PACK.zip [OUT.html] [--kit PATH]\n', '    python3 build_loader_v4f.py PACK.zip [OUT.html] [--kit PATH]\n'
     'v4f (30 Dec 2026, round 150): v4e\'s page built from starter pack v60, in which the lists on the programs\' screens have a\n'
     'comma before their last "and" or "or"; the page\'s own lists have it too, and the page has a Back button and a Home\nbutton (verify/round150/make_round150.py).\n'),
    ("os.path.join(HERE, 'PrimeLoader_v4e.html')", "os.path.join(HERE, 'PrimeLoader_v4f.html')"), ("  'loader': 'v4e',", "  'loader': 'v4f',"),
    ("'loader_template_v4e.html'", "'loader_template_v4f.html'"), ('<!-- Written by build_loader_v4e.py:', '<!-- Written by build_loader_v4f.py:'),
    ("'A prior, the data and the posterior: Bayes", "'A prior, the data, and the posterior: Bayes"), ('frequency tables, histograms and the ogive', 'frequency tables, histograms, and the ogive'), ('2 x 2 tables, risk and odds', '2 x 2 tables, risk, and odds'),
    ('watch alpha, beta and power', 'watch alpha, beta, and power'), ('cash flows, forecasts and more', 'cash flows, forecasts, and more'), ('catch, tag and catch again', 'catch, tag, and catch again'), ('Perfect, abundant and deficient numbers', 'Perfect, abundant, and deficient numbers'))
rep('prime-loader/loader_template_v4f.html',
    ('/* PrimeLoader v4e (29 Dec 2026):', '/* PrimeLoader v4f (30 Dec 2026): v4e\'s page built from starter pack v60; the lists on the page have a comma before their last "and" or\n   "or", and the page has a Back button and a Home button (round 150).  Nothing the page does changed.\n   PrimeLoader v4e (29 Dec 2026):'))

# ---- Back and Home on every page
n = 0
for f in ['index.html', 'data-loader/page_template_v18.html', 'prime-loader/loader_template_v4f.html'] + sorted(glob.glob('cipherlab/*.html') + glob.glob('math-theory-claude/*_web.html')):
    s = rd(f); crlf = '\r\n' in s; s = s.replace('\r\n', '\n'); assert s.count('</body>') == 1 and 'stxbackhome' not in s, f
    s = s.replace('</body>', BACK + '\n</body>'); wr(f, s.replace('\n', '\r\n') if crlf else s); n += 1
rep('index.html', ('tools/make_site_pages_v3.py writes', 'tools/make_site_pages_v4.py writes'))
print('Back and Home on', n, 'pages')
