#!/usr/bin/env python3
"""make_round152.py: round 152 (31 December 2026), the Back button and the Home button on every page of the site, bigger and brighter.  By exact
replacements, each counted.  Run once, from anywhere.

Roger, 31 December 2026, of the two buttons on Statisticles.com and bitemark.us: "Also--change the color and size of the "Home" and "Back" buttons so
they are easrier to see"; and, of the pages here: "all yes".  tools/back_home_v2.html takes the place of tools/back_home_v1.html.  No program
changed, and nothing else that a page does changed.

    index.html, 5 pages of cipherlab/, 12 of math-theory-claude/     the buttons
    tools/make_site_pages_v6.py          from v5: the pages program-index/ and math-labs/
    data-loader/build_page_v20.py        from v19, with page_template_v20.html and tests/page_check_v20.js
    prime-loader/build_loader_v4h.py     from v4g, with loader_template_v4h.html and tests/test_loader_v4h.js"""
import glob, io, os, subprocess, sys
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


def mv(a, b): subprocess.check_call(['git', 'mv', a, b])


OLD, NEW = rd('tools/back_home_v1.html').rstrip(), rd('tools/back_home_v2.html').rstrip()
SAID = 'bigger and brighter Back and Home\nbuttons (tools/back_home_v2.html)'

# ---- the pages written by hand
rep('index.html', (OLD, NEW), ('tools/make_site_pages_v5.py writes', 'tools/make_site_pages_v6.py writes'))
LABS = sorted(glob.glob('cipherlab/*.html') + glob.glob('math-theory-claude/*_web.html')); assert len(LABS) == 17
for f in LABS: rep(f, (OLD, NEW))

# ---- the pages program-index/ and math-labs/
mv('tools/make_site_pages_v5.py', 'tools/make_site_pages_v6.py'); wr('tools/make_site_pages_v6.py', rd('tools/make_site_pages_v6.py').replace('make_site_pages_v5', 'make_site_pages_v6'))
rep('tools/make_site_pages_v6.py', ("'back_home_v1.html'", "'back_home_v2.html'"), ('v5 (30 Dec 2026, round 151):', 'v6 (31 Dec 2026, round 152): ' + SAID + '.\nv5 (30 Dec 2026, round 151):'),
    ('The Loader v4g (round 151) holds', 'The Loader v4h (round 152) holds'))

# ---- the Data Loader
mv('data-loader/build_page_v19.py', 'data-loader/build_page_v20.py'); mv('data-loader/page_template_v19.html', 'data-loader/page_template_v20.html'); mv('data-loader/tests/page_check_v19.js', 'data-loader/tests/page_check_v20.js')
subprocess.check_call(['git', 'rm', '-q', '-f', 'data-loader/DataLoader_v19.html'])
rep('data-loader/build_page_v20.py',
    ('build_page_v19.py -- assembles DataLoader_v19.html from page_template_v19.html,', 'build_page_v20.py -- assembles DataLoader_v20.html from page_template_v20.html,'),
    ('\nv19 (30 Dec 2026, round 151):', '\nv20 (31 Dec 2026, round 152): ' + SAID + '.  Nothing the page computes or writes changed\n(verify/round152/make_round152.py).\nv19 (30 Dec 2026, round 151):'),
    ("'page_template_v19.html'", "'page_template_v20.html'"), ("'DataLoader_v19.html'", "'DataLoader_v20.html'", 3), ('Written by build_page_v19.py', 'Written by build_page_v20.py'))
rep('data-loader/tests/page_check_v20.js',
    ('// page_check_v19.js -- DataLoader_v19.html in Chromium (Playwright).  Run: node tests/page_check_v19.js   (28 Nov 2026)\n',
     '// page_check_v20.js -- DataLoader_v20.html in Chromium (Playwright).  Run: node tests/page_check_v20.js   (28 Nov 2026)\n// v20 (round 152, 31 Dec 2026): v19\'s checks on v20, whose Back and Home buttons are bigger and brighter.\n'),
    ("'DataLoader_v19.html'", "'DataLoader_v20.html'", 2))
rep('data-loader/page_template_v20.html', (OLD, NEW))

# ---- the Prime Loader
mv('prime-loader/build_loader_v4g.py', 'prime-loader/build_loader_v4h.py'); mv('prime-loader/loader_template_v4g.html', 'prime-loader/loader_template_v4h.html'); mv('prime-loader/tests/test_loader_v4g.js', 'prime-loader/tests/test_loader_v4h.js')
subprocess.check_call(['git', 'rm', '-q', '-f', 'prime-loader/PrimeLoader_v4g.html'])
rep('prime-loader/build_loader_v4h.py',
    ('"""build_loader_v4g.py -- assembles PrimeLoader_v4g.html:', '"""build_loader_v4h.py -- assembles PrimeLoader_v4h.html:'),
    ('    python3 build_loader_v4g.py PACK.zip [OUT.html] [--kit PATH]\n', '    python3 build_loader_v4h.py PACK.zip [OUT.html] [--kit PATH]\nv4h (31 Dec 2026, round 152): v4g\'s page, from the same starter pack v60, with ' + SAID + '; verify/round152/make_round152.py.\n'),
    ("os.path.join(HERE, 'PrimeLoader_v4g.html')", "os.path.join(HERE, 'PrimeLoader_v4h.html')"), ("  'loader': 'v4g',", "  'loader': 'v4h',"),
    ("'loader_template_v4g.html'", "'loader_template_v4h.html'"), ('<!-- Written by build_loader_v4g.py:', '<!-- Written by build_loader_v4h.py:'))
rep('prime-loader/loader_template_v4h.html', (OLD, NEW),
    ('/* PrimeLoader v4g (30 Dec 2026):', '/* PrimeLoader v4h (31 Dec 2026): v4g\'s page with bigger and brighter Back and Home buttons (round 152).  Nothing else changed.\n   PrimeLoader v4g (30 Dec 2026):'))
rep('prime-loader/tests/test_loader_v4h.js',
    ('// test_loader_v4g.js -- drives PrimeLoader_v4g.html in Chromium', '// test_loader_v4h.js -- drives PrimeLoader_v4h.html in Chromium'),
    ('node tests/test_loader_v4g.js PrimeLoader_v4g.html PACK.zip\n', 'node tests/test_loader_v4h.js PrimeLoader_v4h.html PACK.zip\n'),
    ('// v4g (30 Dec 2026, round 151):', '// v4h (31 Dec 2026, round 152): v4g\'s checks on v4h, whose Back and Home buttons are bigger and brighter; the programs and\n// the counts are v4g\'s (verify/round152/make_round152.py)\n// v4g (30 Dec 2026, round 151):'),
    ("&& CAT0.loader === 'v4g' &&", "&& CAT0.loader === 'v4h' &&"), ('/PrimeLoader_v4g\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4h\\.html\\?data=1$/.test(ipg.url())'),
    ('content="0; url=PrimeLoader_v4g\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4h\\.html"><\\/noscript>'),
    ('/^HP Prime Loader, v4g, straight down the cable\\. /', '/^HP Prime Loader, v4h, straight down the cable\\. /'))
subprocess.check_call(['git', 'rm', '-q', '-f', 'tools/back_home_v1.html'])
