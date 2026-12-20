#!/usr/bin/env python3
"""verify/round96/make_dl_v11.py -- round 96 (20 Dec 2026): the Data Loader v11 from v10.

DataLoad is beta ver02 from this round, and the Data Loader names it as the Program Catalog shows it, in step 4 and in
two lines of the note that goes into the zip (build_page_v10.py reads the label from programs/).  So the page's words
change, and it gets a new name, DataLoader_v11.html, as every changed page does.  The template is v10's word for word,
under the name page_template_v11.html; build_page_v11.py is v10's with the new names and a note; tests/page_check_v11.js
is v10's with the new names and a note.  Nothing the page computes or writes into the .hpmat file changes: the core is
still v2.  Run from the repository's root, then remove the v10 files:  python3 verify/round96/make_dl_v11.py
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
    "v11 (20 Dec 2026, round 96): DataLoad beta ver02 (help page 4 names DrugSampLab, which was ExhibitLab), so the name\n"
    "that this script reads from programs/ and puts in three places is DataLoad_beta_ver02.  The template is v10's word for\n"
    "word, under the name page_template_v11.html (verify/round96/make_dl_v11.py).\n"
)
build = edit(rd(os.path.join(DL, 'build_page_v10.py')), [
    ('build_page_v10.py -- assembles DataLoader_v10.html from page_template_v10.html,',
     'build_page_v11.py -- assembles DataLoader_v11.html from page_template_v11.html,', 1),
    ('\nv10 (9 Dec 2026, round 76):', '\n' + BUILD_NOTE + 'v10 (9 Dec 2026, round 76):', 1),
    ("open(os.path.join(HERE, 'page_template_v10.html')", "open(os.path.join(HERE, 'page_template_v11.html')", 1),
    ("'DataLoader_v10.html'", "'DataLoader_v11.html'", 3),
    ('Written by build_page_v10.py', 'Written by build_page_v11.py', 1),
], 'build_page_v10.py')
check = edit(rd(os.path.join(DL, 'tests', 'page_check_v10.js')), [
    ('// page_check_v10.js -- DataLoader_v10.html in Chromium (Playwright).  Run: node tests/page_check_v10.js   (28 Nov 2026)\n',
     '// page_check_v11.js -- DataLoader_v11.html in Chromium (Playwright).  Run: node tests/page_check_v11.js   (28 Nov 2026)\n'
     '// v11 (round 96, 20 Dec 2026): v10\'s checks on v11, the page for DataLoad beta ver02; the checks of v9 read the name\n'
     '// from programs/, so they now want DataLoad_beta_ver02, on the page, in the note and in the current Prime Loader.\n', 1),
    ("'DataLoader_v10.html'", "'DataLoader_v11.html'", 2),
], 'page_check_v10.js')
wr(os.path.join(DL, 'build_page_v11.py'), build)
wr(os.path.join(DL, 'page_template_v11.html'), rd(os.path.join(DL, 'page_template_v10.html')))
wr(os.path.join(DL, 'tests', 'page_check_v11.js'), check)
print('make_dl_v11: wrote data-loader/build_page_v11.py, page_template_v11.html and tests/page_check_v11.js')
