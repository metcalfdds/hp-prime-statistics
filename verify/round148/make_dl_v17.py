#!/usr/bin/env python3
"""make_dl_v17.py -- round 148 (29 Dec 2026): the Data Loader v17 from v16.

DataLoad is beta ver08 since this round, and the Data Loader names it as the Program Catalog shows it, in step 4 and in two lines of the note that
goes into the zip (the build reads the label from programs/).  So the page's words change, and it gets a new name, as every changed page does.
The template is v16's word for word under the name page_template_v17.html; build_page_v17.py and tests/page_check_v17.js are v16's with the new
names and a note.  Nothing the page computes or writes into the .hpmat file changes: the core is still v2.
Run from anywhere, then remove the v16 files:  python3 verify/round148/make_dl_v17.py"""
import io, os, sys
DL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data-loader'))
rd = lambda p: io.open(os.path.join(DL, p), encoding='utf-8', newline='').read()


def edit(src, dst, table):
    s = rd(src); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    for a, b, n in table:
        k = s.count(a)
        if k != n: sys.exit('make_dl_v17: %s: the old text stands %d times, not %d: %r' % (src, k, n, a[:90]))
        s = s.replace(a, b)
    io.open(os.path.join(DL, dst), 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print('wrote data-loader/' + dst)


edit('build_page_v16.py', 'build_page_v17.py', [
    ('build_page_v16.py -- assembles DataLoader_v16.html from page_template_v16.html,', 'build_page_v17.py -- assembles DataLoader_v17.html from page_template_v17.html,', 1),
    ('\nv16 (29 Dec 2026, round 145):', '\nv17 (29 Dec 2026, round 148): DataLoad beta ver08, so the name that this script reads from programs/ and puts in three\n'
     'places is DataLoad_beta_ver08.  The template is v16\'s word for word, under the name page_template_v17.html\n(verify/round148/make_dl_v17.py).\nv16 (29 Dec 2026, round 145):', 1),
    ("'page_template_v16.html'", "'page_template_v17.html'", 1), ("'DataLoader_v16.html'", "'DataLoader_v17.html'", 3), ('Written by build_page_v16.py', 'Written by build_page_v17.py', 1)])
edit('page_template_v16.html', 'page_template_v17.html', [])
edit('tests/page_check_v16.js', 'tests/page_check_v17.js', [
    ('// page_check_v16.js -- DataLoader_v16.html in Chromium (Playwright).  Run: node tests/page_check_v16.js   (28 Nov 2026)\n',
     '// page_check_v17.js -- DataLoader_v17.html in Chromium (Playwright).  Run: node tests/page_check_v17.js   (28 Nov 2026)\n'
     '// v17 (round 148, 29 Dec 2026): v16\'s checks on v17, the page for DataLoad beta ver08, whose name is read from programs/.\n', 1),
    ("'DataLoader_v16.html'", "'DataLoader_v17.html'", 2)])
