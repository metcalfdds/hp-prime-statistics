#!/usr/bin/env python3
"""make_icons_on_pages.py -- round 145 (29 Dec 2026): the icon of the Statisticles (icons/) on every page of the site.

Roger, 28 Dec 2026: "You made an icon for the Statisticles website shortcut for windows -- is there one to make for Safari or
Firefox or iOS or Mac or anything?" and "Of course, please add all the icons everywhere they are needed".

Every page gets its lines right after its <title>, by exact replacement (each old text must stand exactly as often as this
script says, or nothing is written).  Two forms:

  a page of the site      three lines that name files of icons/: the 32-pixel tab icon, the 192-pixel one for an Android
                          Home screen, and apple-touch-icon.png for the Home Screen of an iPhone or iPad
  the two loader pages    the 32-pixel icon is written into the page itself, as the build puts everything else into it,
                          because a student may download the page and open it with nothing beside it; and one line names
                          ../icons/apple-touch-icon.png, which only a phone or a tablet asks for

What it writes:
  index.html, and the 17 web pages of math-theory-claude/ and cipherlab/      the three lines
  tools/make_pack_index_v2.py       (writes starter-pack/index.html)           v1 with the three lines
  tools/make_site_pages_v2.py       (writes math-labs/ and program-index/)     v1 with the three lines
  data-loader/build_page_v16.py, page_template_v16.html, tests/page_check_v16.js
  prime-loader/build_loader_v4c.py, loader_template_v4c.html, tests/test_loader_v4c.js

Run once, from the repository's top folder:  python3 verify/round145/make_icons_on_pages.py
Then the builds, in this order (README.md of this folder).  The older files of each pair are moved out with git rm.
"""
import glob, io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OUT = {}


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(src, table, dst=None):
    raw = rd(src)
    crlf = '\r\n' in raw
    s = raw.replace('\r\n', '\n')
    for old, new, n in table:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %s: the old text stands %d times, not %d: %r' % (src, k, n, old[:90]))
        s = s.replace(old, new)
    OUT[dst or src] = s.replace('\n', '\r\n') if crlf else s


def lines(up):
    return ('<link rel="icon" type="image/png" sizes="32x32" href="%sicons/favicon-32.png">\n'
            '<link rel="icon" type="image/png" sizes="192x192" href="%sicons/android-icon-192.png">\n'
            '<link rel="apple-touch-icon" sizes="180x180" href="%sicons/apple-touch-icon.png">\n' % (up, up, up))


APPLE = '<link rel="apple-touch-icon" sizes="180x180" href="../icons/apple-touch-icon.png">\n'

# ---- the pages that are written by hand ----
edit('index.html', [('<title>HP Prime Statistics</title>\n', '<title>HP Prime Statistics</title>\n' + lines(''), 1),
                    ('which tools/make_site_pages_v1.py writes', 'which tools/make_site_pages_v2.py writes', 1)])
webs = sorted(glob.glob('math-theory-claude/*_web.html') + glob.glob('cipherlab/*_web.html') + ['cipherlab/index.html'])
if len(webs) != 17:
    sys.exit('STOP: %d web pages of the Labs, not 17' % len(webs))
for p in webs:
    name = 'CipherLab5_Claude' if p == 'cipherlab/index.html' else os.path.basename(p)[:-len('_web.html')]
    edit(p, [('<title>%s</title>\n' % name, '<title>%s</title>\n%s' % (name, lines('../')), 1)])

# ---- the two tools that write pages ----
edit('tools/make_pack_index_v1.py', [
    ('"""make_pack_index_v1.py -- (15 Dec 2026, round 89) A FIXED ADDRESS FOR THE NEWEST STARTER PACK.\n',
     '"""make_pack_index_v2.py -- (15 Dec 2026, round 89) A FIXED ADDRESS FOR THE NEWEST STARTER PACK.\n\n'
     'v2 (29 Dec 2026, round 145): the page has the icon of the Statisticles (icons/), as every page of the site does.\n', 1),
    ('tools/current_check_v2.py (C6) fails', 'tools/current_check_v3.py (C6) fails', 1),
    ('    python3 tools/make_pack_index_v1.py ', '    python3 tools/make_pack_index_v2.py ', 2),
    ("sys.exit('make_pack_index_v1: ", "sys.exit('make_pack_index_v2: ", 1),
    ('<title>HP Prime Statistics starter pack</title>\n', '<title>HP Prime Statistics starter pack</title>\n' + lines('../'), 1),
    ('<!-- Written by tools/make_pack_index_v1.py:', '<!-- Written by tools/make_pack_index_v2.py:', 1),
    ("print('make_pack_index_v1: wrote", "print('make_pack_index_v2: wrote", 1),
], 'tools/make_pack_index_v2.py')
edit('tools/make_site_pages_v1.py', [
    ('"""make_site_pages_v1.py -- writes two pages', '"""make_site_pages_v2.py -- writes two pages', 1),
    ('    python3 tools/make_site_pages_v1.py [prime-loader/PrimeLoader_vNN.html]\n',
     '    python3 tools/make_site_pages_v2.py [prime-loader/PrimeLoader_vNN.html]\n\n'
     'v2 (29 Dec 2026, round 145): both pages have the icon of the Statisticles (icons/), as every page of the site does.\n', 1),
    ('<title>%(title)s</title>\n', '<title>%(title)s</title>\n' + lines('../'), 1),
    ('<!-- Written by tools/make_site_pages_v1.py from', '<!-- Written by tools/make_site_pages_v2.py from', 1),
    ("The Loader v4b (round 144) holds today's programs", "The Loader v4c (round 145) holds today's programs", 1),
], 'tools/make_site_pages_v2.py')

# ---- the Data Loader v16 ----
edit('data-loader/page_template_v15.html', [
    ('<title>HP Prime Data Loader</title>\n', '<title>HP Prime Data Loader</title>\n<link rel="icon" type="image/png" sizes="32x32" href="__ICON32__">\n' + APPLE, 1),
], 'data-loader/page_template_v16.html')
edit('data-loader/build_page_v15.py', [
    ('build_page_v15.py -- assembles DataLoader_v15.html from page_template_v15.html,', 'build_page_v16.py -- assembles DataLoader_v16.html from page_template_v16.html,', 1),
    ('\nv15 (25 Dec 2026, round 141):',
     '\nv16 (29 Dec 2026, round 145): the page has the icon of the Statisticles.  The 32-pixel one is written into the page\n'
     '(__ICON32__, from icons/favicon-32.png), because the page must also work as one downloaded file; index.html and the\n'
     'line for an iPhone or iPad name files of icons/.  Nothing the page says, computes or writes changed: the core is still\n'
     'v2 (verify/round145/make_icons_on_pages.py).\n'
     'v15 (25 Dec 2026, round 141):', 1),
    ('import glob, json, os, re, sys\n', 'import base64, glob, json, os, re, sys\n', 1),
    ("open(os.path.join(HERE, 'page_template_v15.html')", "open(os.path.join(HERE, 'page_template_v16.html')", 1),
    ("and t.count('__DATALOAD_CALC__') == 3\n",
     "and t.count('__DATALOAD_CALC__') == 3 and t.count('__ICON32__') == 1\n"
     "ICON32 = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(HERE, '..', 'icons', 'favicon-32.png'), 'rb').read()).decode('ascii')   # v16\n", 1),
    (".replace('__DATALOAD_CALC__', DATALOAD_CALC)\n", ".replace('__DATALOAD_CALC__', DATALOAD_CALC).replace('__ICON32__', ICON32)\n", 1),
    ("'DataLoader_v15.html'", "'DataLoader_v16.html'", 3),
    ("    '<title>HP Prime Data Loader</title>\\n'\n",
     "    '<title>HP Prime Data Loader</title>\\n'\n" + ''.join("    '%s\\n'\n" % l for l in lines('../').strip().split('\n')), 1),
    ('Written by build_page_v15.py', 'Written by build_page_v16.py', 1),
], 'data-loader/build_page_v16.py')
edit('data-loader/tests/page_check_v15.js', [
    ('// page_check_v15.js -- DataLoader_v15.html in Chromium (Playwright).  Run: node tests/page_check_v15.js   (28 Nov 2026)\n',
     '// page_check_v16.js -- DataLoader_v16.html in Chromium (Playwright).  Run: node tests/page_check_v16.js   (28 Nov 2026)\n'
     '// v16 (round 145, 29 Dec 2026): v15\'s checks on v16, and three for the icon: it is inside the page, a browser draws it at\n'
     '// 32 pixels, and the file that the line for an iPhone or iPad names is there.\n', 1),
    ("'DataLoader_v15.html'", "'DataLoader_v16.html'", 2),
    ("  check('no errors in the page', errs.length === 0, errs);\n",
     "  // ---- v16: the icon ----\n"
     "  {\n"
     "    const ic = await p.evaluate(async () => { const l = document.querySelector('link[rel=icon]'), a = document.querySelector('link[rel=apple-touch-icon]'); const im = new Image(); const ok = await new Promise(r => { im.onload = () => r(true); im.onerror = () => r(false); im.src = l.href; });\n"
     "      return { n: document.querySelectorAll('link[rel=icon]').length, inside: l.href.startsWith('data:image/png;base64,'), ok, w: im.naturalWidth, h: im.naturalHeight, b64: l.href.split(',')[1], apple: a && a.getAttribute('href') }; });\n"
     "    check('the page has one tab icon, written into the page itself, and it is icons/favicon-32.png', ic.n === 1 && ic.inside && Buffer.from(ic.b64, 'base64').equals(fs.readFileSync(path.join(__dirname, '..', '..', 'icons', 'favicon-32.png'))), ic.apple);\n"
     "    check('... a browser draws it, 32 pixels by 32', ic.ok && ic.w === 32 && ic.h === 32, [ic.ok, ic.w, ic.h]);\n"
     "    check('... and the line for an iPhone or iPad names a file that is there', ic.apple === '../icons/apple-touch-icon.png' && fs.existsSync(path.join(__dirname, '..', ic.apple)), ic.apple);\n"
     "  }\n"
     "  check('no errors in the page', errs.length === 0, errs);\n", 1),
], 'data-loader/tests/page_check_v16.js')

# ---- the Prime Loader v4c ----
edit('prime-loader/loader_template_v4b.html', [
    ('<title>HP Prime Loader</title>\n', '<title>HP Prime Loader</title>\n<link rel="icon" type="image/png" sizes="32x32" href="__ICON32__">\n' + APPLE, 1),
    ("/* PrimeLoader v4b (28 Dec 2026, night): v4a's page",
     "/* PrimeLoader v4c (29 Dec 2026): v4b's page with the icon of the Statisticles in the browser's tab (round 145).  The\n"
     "   programs, the starter pack (v57) and everything the page says and does are v4b's.\n"
     "   PrimeLoader v4b (28 Dec 2026, night): v4a's page", 1),
], 'prime-loader/loader_template_v4c.html')
edit('prime-loader/build_loader_v4b.py', [
    ('"""build_loader_v4b.py -- assembles PrimeLoader_v4b.html:', '"""build_loader_v4c.py -- assembles PrimeLoader_v4c.html:', 1),
    ('    python3 build_loader_v4b.py PACK.zip [OUT.html] [--kit PATH]\n',
     '    python3 build_loader_v4c.py PACK.zip [OUT.html] [--kit PATH]\n'
     'v4c (29 Dec 2026, round 145): v4b\'s page, from the same starter pack v57, with the icon of the Statisticles.  The 32-pixel\n'
     'one is written into the page (__ICON32__, from icons/favicon-32.png), because the page must also work as one downloaded\n'
     'file; index.html and the line for an iPhone or iPad name files of icons/ (verify/round145/make_icons_on_pages.py).\n', 1),
    ("os.path.join(HERE, 'PrimeLoader_v4b.html')", "os.path.join(HERE, 'PrimeLoader_v4c.html')", 1),
    ("  'loader': 'v4b',", "  'loader': 'v4c',", 1),
    ("'loader_template_v4b.html'", "'loader_template_v4c.html'", 1),
    ("parts = {\n", "parts = {\n  '__ICON32__': 'data:image/png;base64,' + base64.b64encode(open(os.path.join(HERE, '..', 'icons', 'favicon-32.png'), 'rb').read()).decode('ascii'),   # v4c\n", 1),
    ("            '<title>HP Prime Loader</title>\\n'\n",
     "            '<title>HP Prime Loader</title>\\n'\n" + ''.join("            '%s\\n'\n" % l for l in lines('../').strip().split('\n')), 1),
    ('<!-- Written by build_loader_v4b.py:', '<!-- Written by build_loader_v4c.py:', 1),
], 'prime-loader/build_loader_v4c.py')
edit('prime-loader/tests/test_loader_v4b.js', [
    ('// test_loader_v4b.js -- drives PrimeLoader_v4b.html in Chromium', '// test_loader_v4c.js -- drives PrimeLoader_v4c.html in Chromium', 1),
    ('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4b.js PrimeLoader_v4b.html PACK.zip\n',
     '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4c.js PrimeLoader_v4c.html PACK.zip\n', 1),
    ('// 71 programs, Volume III with 23, Sample 6 with nine, and the counts of that day (verify/round144/make_test_v4b.py)\n',
     '// 71 programs, Volume III with 23, Sample 6 with nine, and the counts of that day (verify/round144/make_test_v4b.py)\n'
     '// v4c (29 Dec 2026, round 145): v4b\'s checks on v4c, whose programs are the same, and three for the icon: it is inside the\n'
     '// page, a browser draws it at 32 pixels, and the file that the line for an iPhone or iPad names is there\n', 1),
    ("&& CAT0.loader === 'v4b' &&", "&& CAT0.loader === 'v4c' &&", 1),
    ('/PrimeLoader_v4b\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4c\\.html\\?data=1$/.test(ipg.url())', 1),
    ('content="0; url=PrimeLoader_v4b\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4c\\.html"><\\/noscript>', 1),
    ('/^HP Prime Loader, v4b, straight down the cable\\. /', '/^HP Prime Loader, v4c, straight down the cable\\. /', 1),
    ("  const idx = fs.readFileSync(path.join(path.dirname(PAGE), 'index.html'), 'utf8');\n",
     "  {                                                                                            // v4c: the icon\n"
     "    const ic = await page.evaluate(async () => { const l = document.querySelector('link[rel=icon]'), a = document.querySelector('link[rel=apple-touch-icon]'); const im = new Image(); const ok = await new Promise(r => { im.onload = () => r(true); im.onerror = () => r(false); im.src = l.href; });\n"
     "      return { n: document.querySelectorAll('link[rel=icon]').length, inside: l.href.startsWith('data:image/png;base64,'), ok, w: im.naturalWidth, h: im.naturalHeight, b64: l.href.split(',')[1], apple: a && a.getAttribute('href') }; });\n"
     "    check('the page has one tab icon, written into the page itself, and it is icons/favicon-32.png', ic.n === 1 && ic.inside && Buffer.from(ic.b64, 'base64').equals(fs.readFileSync(path.join(path.dirname(PAGE), '..', 'icons', 'favicon-32.png'))), ic.apple);\n"
     "    check('... a browser draws it, 32 pixels by 32', ic.ok && ic.w === 32 && ic.h === 32, [ic.ok, ic.w, ic.h].join());\n"
     "    check('... and the line for an iPhone or iPad names a file that is there', ic.apple === '../icons/apple-touch-icon.png' && fs.existsSync(path.join(path.dirname(PAGE), ic.apple)), ic.apple);\n"
     "  }\n"
     "  const idx = fs.readFileSync(path.join(path.dirname(PAGE), 'index.html'), 'utf8');\n", 1),
], 'prime-loader/tests/test_loader_v4c.js')

for p, s in OUT.items():
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', p)
print(len(OUT), 'files')
