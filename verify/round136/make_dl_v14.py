#!/usr/bin/env python3
"""verify/round136/make_dl_v14.py -- round 136 (23 Dec 2026): the Data Loader v14 from v13.

DataLoad is beta ver06 since round 135, and the Data Loader names it as the Program Catalog shows it, in step 4 and in
two lines of the note that goes into the zip (the build reads the label from programs/).  So the page's words change,
and it gets a new name, DataLoader_v14.html, as every changed page does.  The template is v13's word for word, under the
name page_template_v14.html; build_page_v14.py and tests/page_check_v14.js are v13's with the new names and a note.
Nothing the page computes or writes into the .hpmat file changes: the core is still v2.  DataLoad beta ver06 changed
one line of a Help page (round 135: "Standard deviation s" where it said "The SD s"), so what the page says of
DataLoad's own choices holds.
Run from the repository's root, then remove the v13 files:  python3 verify/round136/make_dl_v14.py
"""
import io, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DL = os.path.join(ROOT, 'data-loader')


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def edit(src, table, what):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in table:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in %s, not %d' % (old[:70], k, what, n))
        s = s.replace(old, new)
    return s.replace('\n', '\r\n') if crlf else s


BUILD_NOTE = (
    "v14 (23 Dec 2026, round 136): DataLoad beta ver06, so the name that this script reads from programs/ and puts in three\n"
    "places is DataLoad_beta_ver06.  The template is v13's word for word, under the name page_template_v14.html\n"
    "(verify/round136/make_dl_v14.py).\n"
)
build = edit(rd(os.path.join(DL, 'build_page_v13.py')), [
    ('build_page_v13.py -- assembles DataLoader_v13.html from page_template_v13.html,',
     'build_page_v14.py -- assembles DataLoader_v14.html from page_template_v14.html,', 1),
    ('\nv13 (23 Dec 2026, round 134):', '\n' + BUILD_NOTE + 'v13 (23 Dec 2026, round 134):', 1),
    ("open(os.path.join(HERE, 'page_template_v13.html')", "open(os.path.join(HERE, 'page_template_v14.html')", 1),
    ("'DataLoader_v13.html'", "'DataLoader_v14.html'", 3),
    ('Written by build_page_v13.py', 'Written by build_page_v14.py', 1),
], 'build_page_v13.py')
check = edit(rd(os.path.join(DL, 'tests', 'page_check_v13.js')), [
    ('// page_check_v13.js -- DataLoader_v13.html in Chromium (Playwright).  Run: node tests/page_check_v13.js   (28 Nov 2026)\n',
     '// page_check_v14.js -- DataLoader_v14.html in Chromium (Playwright).  Run: node tests/page_check_v14.js   (28 Nov 2026)\n'
     '// v14 (round 136, 23 Dec 2026): v13\'s checks on v14, the page for DataLoad beta ver06, whose name is read from programs/.\n', 1),
    ("'DataLoader_v13.html'", "'DataLoader_v14.html'", 2),
], 'page_check_v13.js')
wr(os.path.join(DL, 'build_page_v14.py'), build)
wr(os.path.join(DL, 'page_template_v14.html'), rd(os.path.join(DL, 'page_template_v13.html')))
wr(os.path.join(DL, 'tests', 'page_check_v14.js'), check)
print('make_dl_v14: wrote data-loader/build_page_v14.py, page_template_v14.html and tests/page_check_v14.js')
