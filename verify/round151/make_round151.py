#!/usr/bin/env python3
"""make_round151.py: round 151 (30 December 2026), one disclaimer on every page of the site, in the READMEs, and in the directions of the Beta
Bundle.  By exact replacements, each counted.  Run once, from anywhere.

Roger, 30 December 2026: "Your wording is great—please use this disclaimer throughout all", and "Yes, everywhere".  The wording is in
tools/disclaimer_v1.txt; only its first words change with the place.  No program changed, and nothing that a page does changed.

    index.html, 5 pages of cipherlab/, 12 of math-theory-claude/     the paragraph, by hand
    tools/make_site_pages_v5.py          from v4: the paragraph in the pages program-index/ and math-labs/
    tools/make_beta_bundle_v4.py         from v3, with beta_bundle_start_here_v4.html
    data-loader/build_page_v19.py        from v18, with page_template_v19.html and tests/page_check_v19.js
    prime-loader/build_loader_v4g.py     from v4f, with loader_template_v4g.html and tests/test_loader_v4g.js"""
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


def mv(a, b): subprocess.check_call(['git', 'mv', a, b])


SAY = ' '.join(rd('tools/disclaimer_v1.txt').split())
HTML = SAY.replace('s r.o.', 's&nbsp;r.o.').replace('identify the products.', 'identify the&nbsp;products.')
PAGE = HTML.replace('@@FIRST@@', 'This page, our books, and our <i>Statisticles</i>'); MD = SAY.replace('@@FIRST@@', 'This repository, our books, and our *Statisticles*')
assert PAGE.count('&nbsp;') == 2 and "'" not in PAGE and '"' not in PAGE and '%' not in PAGE

# ---- the pages written by hand
OWN = 'Free for educational and personal use. &copy; 2026 Roger Metcalf, MBA. Written with AI assistance (Anthropic Claude).</footer>'
rep('index.html', (OWN, OWN.replace('</footer>', '\n  <p style="margin:.8em 0 0">' + PAGE + '</p></footer>')), ('tools/make_site_pages_v4.py writes', 'tools/make_site_pages_v5.py writes'))
n = 0
for f in sorted(glob.glob('cipherlab/*.html') + glob.glob('math-theory-claude/*_web.html')):
    s = rd(f); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    if '<footer class="foot band"' in s:
        m = re.search(r'(<footer class="foot band".*?)(</div>\s*</footer>)', s, re.S); assert m and s.count('<footer') == 1, f
        s = s[:m.end(1)] + '<p style="margin:10px 0 0;max-width:80ch">' + PAGE + '</p>' + s[m.start(2):]
    else:
        assert s.count('</section>\n<script>') == 1 and '<footer' not in s, f
        s = s.replace('</section>\n<script>', '</section>\n<footer class="band" style="padding-block:20px"><div class="wrap"><p class="note" style="font-size:14px;margin:0">' + PAGE + '</p></div></footer>\n<script>')
    wr(f, s.replace('\n', '\r\n') if crlf else s); n += 1
assert n == 17; print('the web pages of the labs:', n)

# ---- the pages program-index/ and math-labs/
mv('tools/make_site_pages_v4.py', 'tools/make_site_pages_v5.py'); wr('tools/make_site_pages_v5.py', rd('tools/make_site_pages_v5.py').replace('make_site_pages_v4', 'make_site_pages_v5'))
rep('tools/make_site_pages_v5.py', (OWN, OWN.replace('</footer>', '\n  <p style="margin:.8em 0 0">' + PAGE + '</p></footer>')),
    ('v4 (30 Dec 2026, round 150):', 'v5 (30 Dec 2026, round 151): both pages have the disclaimer of tools/disclaimer_v1.txt.\nv4 (30 Dec 2026, round 150):'),
    ('The Loader v4f (round 150) holds', 'The Loader v4g (round 151) holds'))

# ---- the Beta Bundle's tool and its directions
mv('tools/beta_bundle_start_here_v3.html', 'tools/beta_bundle_start_here_v4.html'); mv('tools/make_beta_bundle_v3.py', 'tools/make_beta_bundle_v4.py')
for f in ('tools/beta_bundle_start_here_v4.html', 'tools/make_beta_bundle_v4.py'): wr(f, rd(f).replace('make_beta_bundle_v3', 'make_beta_bundle_v4').replace('beta_bundle_start_here_v3', 'beta_bundle_start_here_v4'))
rep('tools/beta_bundle_start_here_v4.html', ('<p>Not affiliated with or endorsed by HP Inc., its calculator licensees, or NumWorks. The <i>Statisticles</i> are teaching aids,',
    '<p>' + HTML.replace('@@FIRST@@', 'This bundle, our books, and our <i>Statisticles</i>') + '</p>\n<p>Our <i>Statisticles</i> are teaching aids,'))

# ---- the Data Loader
mv('data-loader/build_page_v18.py', 'data-loader/build_page_v19.py'); mv('data-loader/page_template_v18.html', 'data-loader/page_template_v19.html'); mv('data-loader/tests/page_check_v18.js', 'data-loader/tests/page_check_v19.js')
subprocess.check_call(['git', 'rm', '-q', '-f', 'data-loader/DataLoader_v18.html'])
rep('data-loader/build_page_v19.py',
    ('build_page_v18.py -- assembles DataLoader_v18.html from page_template_v18.html,', 'build_page_v19.py -- assembles DataLoader_v19.html from page_template_v19.html,'),
    ('\nv18 (30 Dec 2026, round 150):', '\nv19 (30 Dec 2026, round 151): the disclaimer of tools/disclaimer_v1.txt at the foot of the page.  Nothing the page\ncomputes or writes changed (verify/round151/make_round151.py).\nv18 (30 Dec 2026, round 150):'),
    ("'page_template_v18.html'", "'page_template_v19.html'"), ("'DataLoader_v18.html'", "'DataLoader_v19.html'", 3), ('Written by build_page_v18.py', 'Written by build_page_v19.py'))
rep('data-loader/tests/page_check_v19.js',
    ('// page_check_v18.js -- DataLoader_v18.html in Chromium (Playwright).  Run: node tests/page_check_v18.js   (28 Nov 2026)\n',
     '// page_check_v19.js -- DataLoader_v19.html in Chromium (Playwright).  Run: node tests/page_check_v19.js   (28 Nov 2026)\n// v19 (round 151, 30 Dec 2026): v18\'s checks on v19, which has the disclaimer of tools/disclaimer_v1.txt.\n'),
    ("'DataLoader_v18.html'", "'DataLoader_v19.html'", 2))
AID = 'A teaching aid: not validated for forensic, clinical, or legal use.</p>\n'
rep('data-loader/page_template_v19.html', (AID, AID + '    <p>' + PAGE + '</p>\n'))

# ---- the Prime Loader
mv('prime-loader/build_loader_v4f.py', 'prime-loader/build_loader_v4g.py'); mv('prime-loader/loader_template_v4f.html', 'prime-loader/loader_template_v4g.html'); mv('prime-loader/tests/test_loader_v4f.js', 'prime-loader/tests/test_loader_v4g.js')
rep('prime-loader/build_loader_v4g.py',
    ('"""build_loader_v4f.py -- assembles PrimeLoader_v4f.html:', '"""build_loader_v4g.py -- assembles PrimeLoader_v4g.html:'),
    ('    python3 build_loader_v4f.py PACK.zip [OUT.html] [--kit PATH]\n', '    python3 build_loader_v4g.py PACK.zip [OUT.html] [--kit PATH]\nv4g (30 Dec 2026, round 151): v4f\'s page, from the same starter pack v60, with the disclaimer of tools/disclaimer_v1.txt at\nits foot (verify/round151/make_round151.py).\n'),
    ("os.path.join(HERE, 'PrimeLoader_v4f.html')", "os.path.join(HERE, 'PrimeLoader_v4g.html')"), ("  'loader': 'v4f',", "  'loader': 'v4g',"),
    ("'loader_template_v4f.html'", "'loader_template_v4g.html'"), ('<!-- Written by build_loader_v4f.py:', '<!-- Written by build_loader_v4g.py:'))
FREE = 'written with Claude (Anthropic). Free for educational and personal use. © 2026 Roger Metcalf.</p>\n'
rep('prime-loader/loader_template_v4g.html', (FREE, FREE + '    <p>' + PAGE + '</p>\n'),
    ('/* PrimeLoader v4f (30 Dec 2026):', '/* PrimeLoader v4g (30 Dec 2026): v4f\'s page with a disclaimer at its foot (round 151).  Nothing the page does changed.\n   PrimeLoader v4f (30 Dec 2026):'))
rep('prime-loader/tests/test_loader_v4g.js',
    ('// test_loader_v4f.js -- drives PrimeLoader_v4f.html in Chromium', '// test_loader_v4g.js -- drives PrimeLoader_v4g.html in Chromium'),
    ('node tests/test_loader_v4f.js PrimeLoader_v4f.html PACK.zip\n', 'node tests/test_loader_v4g.js PrimeLoader_v4g.html PACK.zip\n'),
    ('// v4f (30 Dec 2026, round 150):', '// v4g (30 Dec 2026, round 151): v4f\'s checks on v4g, whose page has a disclaimer at its foot; the programs and the counts\n// are v4f\'s (verify/round151/make_round151.py)\n// v4f (30 Dec 2026, round 150):'),
    ("&& CAT0.loader === 'v4f' &&", "&& CAT0.loader === 'v4g' &&"), ('/PrimeLoader_v4f\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4g\\.html\\?data=1$/.test(ipg.url())'),
    ('content="0; url=PrimeLoader_v4f\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4g\\.html"><\\/noscript>'),
    ('/^HP Prime Loader, v4f, straight down the cable\\. /', '/^HP Prime Loader, v4g, straight down the cable\\. /'))

# ---- the two READMEs
AID = 'Teaching and demonstration aids, provided as-is: not validated for forensic, clinical, or legal use. Free for educational and personal use ([LICENSE](LICENSE.txt)).'
rep('README.md', (AID, MD + '\n\n' + AID))
s = rd('other-calculators/README.md'); crlf = '\r\n' in s; wr('other-calculators/README.md', s.rstrip('\r\n') + ('\r\n\r\n' if crlf else '\n\n') + MD + ('\r\n' if crlf else '\n'))
