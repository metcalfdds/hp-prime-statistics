#!/usr/bin/env python3
"""build_page_v20.py -- assembles DataLoader_v20.html from page_template_v20.html, dl_core_v2.js and the Rossi example.

v20 (31 Dec 2026, round 152): bigger and brighter Back and Home
buttons (tools/back_home_v2.html).  Nothing the page computes or writes changed
(verify/round152/make_round152.py).
v19 (30 Dec 2026, round 151): the disclaimer of tools/disclaimer_v1.txt at the foot of the page.  Nothing the page
computes or writes changed (verify/round151/make_round151.py).
v18 (30 Dec 2026, round 150): DataLoad beta ver09, so the name that this script reads from programs/ and puts in three
places is DataLoad_beta_ver09; the lists on the page have a comma before their last "and" or "or"; and the page has a Back
button and a Home button.  Nothing the page computes or writes changed (verify/round150/make_round150.py).
v17 (29 Dec 2026, round 148): DataLoad beta ver08, so the name that this script reads from programs/ and puts in three
places is DataLoad_beta_ver08.  The template is v16's word for word, under the name page_template_v17.html
(verify/round148/make_dl_v17.py).
v16 (29 Dec 2026, round 145): the page has the icon of the Statisticles.  The 32-pixel one is written into the page
(__ICON32__, from icons/favicon-32.png), because the page must also work as one downloaded file; index.html and the
line for an iPhone or iPad name files of icons/.  Nothing the page says, computes or writes changed: the core is still
v2 (verify/round145/make_icons_on_pages.py).
v15 (25 Dec 2026, round 141): DataLoad beta ver07, so the name that this script reads from programs/ and puts in three
places is DataLoad_beta_ver07.  The template is v14's word for word, under the name page_template_v15.html
(verify/round141/make_dl_v15.py).
v14 (23 Dec 2026, round 136): DataLoad beta ver06, so the name that this script reads from programs/ and puts in three
places is DataLoad_beta_ver06.  The template is v13's word for word, under the name page_template_v14.html
(verify/round136/make_dl_v14.py).
v13 (23 Dec 2026, round 134): DataLoad beta ver05, so the name that this script reads from programs/ and puts in three
places is DataLoad_beta_ver05.  The template is v12's word for word, under the name page_template_v13.html
(verify/round134/make_dl_v13.py).
v12 (22 Dec 2026, round 128): DataLoad beta ver04, so the name that this script reads from programs/ and puts in three
places is DataLoad_beta_ver04.  The template is v11's word for word, under the name page_template_v12.html
(verify/round128/make_dl_v12.py).
v11 (20 Dec 2026, round 96): DataLoad beta ver02 (help page 4 names DrugSampLab, which was ExhibitLab), so the name
that this script reads from programs/ and puts in three places is DataLoad_beta_ver02.  The template is v10's word for
word, under the name page_template_v11.html (verify/round96/make_dl_v11.py).
v10 (9 Dec 2026, round 76): the template's v10, whose step 4 says to move the highlight to DataLoad with the arrow keys and
tap Run, because a tap on a program's name opens the program's text (verify/round76/make_round76.py).
v9 (28 Nov 2026, round 23): the template's v9.  From this round the Program Catalog lists DataLoad under its labeled name,
DataLoad_beta_ver01 (Roger: "show the _beta label in the catalog so they know what they've got"), so step 4 on the page and
two lines of the note that goes into the zip give the name as the catalog shows it.  This script reads the label from
programs/DataLoad_beta_verNN.txt and puts the name in (__DATALOAD_CALC__, three places); the Prime Loader's build stops if
this page names another version than programs/ holds.  Nothing the page computes or writes into the .hpmat file has
changed: the core is still v2.

v8 (28 Nov 2026, round 22): the template's v8, in which the steps for the Virtual Calculator, on the page and in the note
that goes into the zip, name the Prime Loader's button as it reads, "Load onto the Virtual Calculator" (they said "Load").
Nothing the page computes or writes into the .hpmat file has changed: the core is still v2.

v7 (27 Nov 2026, round 20): the template's v7, for DataLoad beta 1i, which asks how the columns go together when it loads two or
more columns and a blank cell stands above a value in any of them (beta 1h left each blank out of its own column, and paired
columns slid out of step).  The note under step 3 says so, with the two answers, when the paste has such a blank in any of the
first 9 columns; the note that goes into the zip has a sixth step with the same two answers.  Nothing the page computes or
writes into the .hpmat file has changed: the core is still v2.

v6 (21 Nov 2026): the template's v6, after the accessibility check of the two loader pages (tools/pages_a11y_v1.js;
docs/dev/pages-accessibility-2026-11-21.md).  Three things under WCAG 2.1 AA: the orange and the green used for text
are a shade deeper (contrast 5.5 to 1; they were 4.3 and 4.4), the page no longer scrolls sideways in a window 320 px
wide, and the list of warnings is announced as a live region without a role that a list may not carry.  Nothing the
page computes or writes has changed: the core is still v2.
v5 (17 Nov 2026, night): the template's v5, for the Prime Loader's v2a, whose layout is new (which calculator, which
programs, one button).  Step 4's link now ends ?data=1, which opens the Loader ready for a data file with no program
chosen, and its second line names the Loader's step 2, where the button now is.  The same two lines change in the
note that goes into the zip.  Nothing the page computes or writes has changed: the core is still v2.
v4 (17 Nov 2026, the review "they must be bullet proof and as simple as possible"): the template's v4 and the core's
v2.  The page opens with an empty box (v3 opened with the example in it, and a paste went into the middle of it);
step 2 lists everything the page did to the paste that the student did not ask for, and lets the student say whether
the first row is names and what separates the columns; a workbook opened as a file is refused with the way round it;
step 4 sends the student to the Prime Loader, which checks the file and puts DataLoad on the calculator.  The build
also writes index.html, which sends a browser on to the page, so the address .../data-loader/ stays the same.
v3 (31 Oct 2026, night): the template's v3 (the starter-pack note no longer names a pack version).
v2 (31 Oct 2026): the template's v2.  The example is read from examples/rossi.csv.
"""
import base64, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PRIMELOADER_URL = 'https://metcalfdds.github.io/hp-prime-statistics/prime-loader/'   # its index.html sends the browser on
t = open(os.path.join(HERE, 'page_template_v20.html'), encoding='utf-8').read()
# v9: DataLoad's name on the calculator, from the name of its file in programs/
_m = [re.match(r'^(DataLoad_beta_ver\d\d)\.txt$', os.path.basename(p)) for p in glob.glob(os.path.join(HERE, '..', 'programs', 'DataLoad_*.txt'))]
_m = [x for x in _m if x]
if len(_m) != 1: sys.exit('STOP: programs/ holds %d files for DataLoad' % len(_m))
DATALOAD_CALC = _m[0].group(1)
core = open(os.path.join(HERE, 'dl_core_v2.js'), encoding='utf-8').read()
ex = open(os.path.join(HERE, 'examples', 'rossi.csv'), encoding='utf-8').read()
assert t.count('/*CORE*/') == 1 and t.count('/*EXAMPLE*/') == 1 and t.count('__PRIMELOADER_URL__') == 2 and t.count('__DATALOAD_CALC__') == 3 and t.count('__ICON32__') == 1
ICON32 = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(HERE, '..', 'icons', 'favicon-32.png'), 'rb').read()).decode('ascii')   # v16
t = t.replace('/*CORE*/', core).replace('/*EXAMPLE*/', json.dumps(ex)).replace('__PRIMELOADER_URL__', PRIMELOADER_URL).replace('__DATALOAD_CALC__', DATALOAD_CALC).replace('__ICON32__', ICON32)
open(os.path.join(HERE, 'DataLoader_v20.html'), 'w', encoding='utf-8').write(t)
print('DataLoader_v20.html', len(t), 'bytes; DataLoad is named', DATALOAD_CALC)
# index.html beside the page sends a browser on to the current version, as prime-loader/index.html does, so the
# address .../data-loader/ never changes and the front page need not be edited when the version does.
SITE = 'https://metcalfdds.github.io/hp-prime-statistics/'
page = 'DataLoader_v20.html'
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(
    '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    '<title>HP Prime Data Loader</title>\n'
    '<link rel="icon" type="image/png" sizes="32x32" href="../icons/favicon-32.png">\n'
    '<link rel="icon" type="image/png" sizes="192x192" href="../icons/android-icon-192.png">\n'
    '<link rel="apple-touch-icon" sizes="180x180" href="../icons/apple-touch-icon.png">\n'
    '<meta http-equiv="refresh" content="0; url=' + page + '">\n'
    '<link rel="canonical" href="' + SITE + 'data-loader/' + page + '">\n'
    '<style>body{font:16px/1.5 system-ui,sans-serif;margin:2rem;color:#172033;background:#f6f8fb}'
    '@media (prefers-color-scheme:dark){body{color:#e8edf6;background:#0f1420}a{color:#7d9cff}}</style>\n'
    '</head>\n<body>\n<!-- Written by build_page_v20.py: sends the browser on to the current Data Loader, so the '
    'address .../data-loader/ never changes. -->\n'
    '<p>Opening the HP Prime Data Loader&hellip; If nothing happens, <a href="' + page + '">click here</a>.</p>\n'
    '</body>\n</html>\n')
print('index.html -> ' + page)
