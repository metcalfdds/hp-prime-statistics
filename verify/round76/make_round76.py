#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round76.py -- round 76 (9 Dec 2026, afternoon): a tap on a program's name opens the program's text, so no page of ours
may tell a reader to tap a name in order to run a program.

Roger, on his iPad, 13:01: "in the Programs list if i select the program with up/down arrows and click Run it runs. If I just
tap on the screen it goes to Check."  The Virtual Calculator did the same at 13:02 (one tap on a name that was not highlighted
opened the editor; Esc, and Run ran it), and Roger again at 13:05: "tapping on a progam not highlighted seems to go to Check",
and of his sentence on the Prime Loader page ("Occasionally a program will start on the Check screen ... we're not sure why"):
"Replace it--woo hoo! we figured it out!"

This script makes, each by exact, counted replacements from the version before, which it then removes:
  tools/make_starter_pack_v9.py                                  from v8: the instructions' two sentences
  data-loader/page_template_v10.html, build_page_v10.py,
      tests/page_check_v10.js                                    from v9: step 4's sentence
  prime-loader/loader_template_v3c.html, build_loader_v3c.py,
      tests/test_loader_v3c.js                                   from v3b: every sentence that said to tap a name, Roger's line among them

Run from the repository's top folder:  python3 verify/round76/make_round76.py
Then build the pack (v36), the Data Loader (v10) and the Prime Loader (v3c), and run their tests (verify/round76/README.md).
"""
import io, os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
HL = 'move the highlight to'
ARROWS = 'with the up and down arrow keys'
NOTAP = ('Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, '
         'press <kbd>Esc</kbd>, then tap <b>Run</b>.')


def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n: raise SystemExit('make_round76: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ================================================================ the starter pack's tool
s = rd('tools/make_starter_pack_v8.py')
s = rep(s, '"""make_starter_pack_v8.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n',
        '"""make_starter_pack_v9.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n\n'
        'v9 (9 Dec 2026, round 76): HOW TO RUN A PROGRAM.  The instructions said "In the Program Catalog, tap the program, then tap\n'
        'Run", and a tap on a program\'s name opens the program\'s text (the editor, with Check at the bottom right) instead of\n'
        'running it (Roger\'s iPad and the Virtual Calculator, 9 Dec 2026).  They now say to move the highlight with the up and down\n'
        'arrow keys and tap Run, and what to do after a tap on the name.  Nothing else is different\n'
        '(verify/round76/make_round76.py made this file from v8).\n', 'pack tool head')
s = rep(s, "              '- In the Program Catalog, tap the program, then tap Run. Or type its name in Home (the list below;'\n",
        "              '- In the Program Catalog, move the highlight to the program with the up and down arrow keys, then tap'\n"
        "              ' Run. Do not tap the program\\'s name, because a tap opens the program\\'s text instead of running the'\n"
        "              ' program; if that happens, press Esc, then tap Run. Or type its name in Home (the list below;'\n", 'pack tool run')
s = rep(s, "' Calculator may want to compile it again): tap it, tap Edit, tap Check, tap OK, press Esc, then tap'",
        "' Calculator may want to compile it again): move the highlight to it, tap Edit, tap Check, tap OK, press Esc, then tap'", 'pack tool check')
s = rep(s, 'tools/make_starter_pack_v8.py', 'tools/make_starter_pack_v9.py', 'pack tool own name', 2)
wr('tools/make_starter_pack_v9.py', s)
os.remove('tools/make_starter_pack_v8.py')

# ================================================================ the Data Loader
s = rd('data-loader/page_template_v9.html')
s = rep(s, 'Then press <kbd>Shift</kbd>, then <kbd>Program</kbd>, tap <b>__DATALOAD_CALC__</b> (which is DataLoad: the end of its name is its version label), tap <b>Run</b>, and choose',
        'Then press <kbd>Shift</kbd>, then <kbd>Program</kbd>, ' + HL + ' <b>__DATALOAD_CALC__</b> ' + ARROWS + ' (it is DataLoad: the end of its name is its version label), tap <b>Run</b>, and choose',
        'data loader step 4')
wr('data-loader/page_template_v10.html', s)
os.remove('data-loader/page_template_v9.html')
s = rd('data-loader/build_page_v9.py')
s = rep(s, '"""build_page_v9.py -- assembles DataLoader_v9.html from page_template_v9.html,', '"""build_page_v10.py -- assembles DataLoader_v10.html from page_template_v10.html,', 'dl build head')
s = rep(s, '\nv9 (28 Nov 2026, round 23):',
        '\nv10 (9 Dec 2026, round 76): the template\'s v10, whose step 4 says to move the highlight to DataLoad with the arrow keys and\n'
        'tap Run, because a tap on a program\'s name opens the program\'s text (verify/round76/make_round76.py).\n'
        'v9 (28 Nov 2026, round 23):', 'dl build v10')
s = rep(s, "'page_template_v9.html'", "'page_template_v10.html'", 'dl build template')
s = rep(s, "'DataLoader_v9.html'", "'DataLoader_v10.html'", 'dl build out', 3)
s = rep(s, '<!-- Written by build_page_v9.py:', '<!-- Written by build_page_v10.py:', 'dl build index note')
wr('data-loader/build_page_v10.py', s)
os.remove('data-loader/build_page_v9.py')
s = rd('data-loader/tests/page_check_v9.js')
s = rep(s, '// page_check_v9.js -- DataLoader_v9.html in Chromium (Playwright).  Run: node tests/page_check_v9.js ',
        '// page_check_v10.js -- DataLoader_v10.html in Chromium (Playwright).  Run: node tests/page_check_v10.js ', 'dl test head')
s = rep(s, "'DataLoader_v9.html'", "'DataLoader_v10.html'", 'dl test page', 2)
s = rep(s, "howto.includes('press Shift, then Program, tap ' + calc + ' (which is DataLoad: the end of its name is its version label), tap Run, and choose Columns or Scores by group.')",
        "howto.includes('press Shift, then Program, move the highlight to ' + calc + ' with the up and down arrow keys (it is DataLoad: the end of its name is its version label), tap Run, and choose Columns or Scores by group.')",
        'dl test step 4')
wr('data-loader/tests/page_check_v10.js', s)
os.remove('data-loader/tests/page_check_v9.js')
for f in ('data-loader/DataLoader_v9.html', 'data-loader/tests/page_check_v9_output.txt'):
    if os.path.exists(f): os.remove(f)

# ================================================================ the Prime Loader
NEWLINE = ('Do not tap a program\\\'s name to choose it, because a tap opens the program\\\'s text, with <b>Check</b> at the bottom right, instead of '
           'running the program. If that happens, press <kbd>Esc</kbd>, and then tap <b>Run</b>: the program is highlighted now, and it runs. That '
           'tap is why a program sometimes seemed to start on the Check screen. If <b>Run</b> ever does nothing, move the highlight to the program, '
           'tap <b>Edit</b>, tap <b>Check</b> (it says "No errors in the program"), tap <b>OK</b>, press <kbd>Esc</kbd>, and tap <b>Run</b>; once is enough.')
s = rd('prime-loader/loader_template_v3b.html')
s = rep(s, '/* PrimeLoader v3b (9 Dec 2026, round 73).',
        '/* PrimeLoader v3c (9 Dec 2026, round 76).  v3b\'s page with one thing set right wherever a sentence said to tap a name: a tap on a program\'s\n'
        '   name in the Program Catalog opens the program\'s text (the editor, with Check at the bottom right) and does not run it.\n'
        '   Roger saw it on his iPad ("if i select the program with up/down arrows and click Run it runs. If I just tap on the\n'
        '   screen it goes to Check"), the Virtual Calculator did the same, and of his line about the Check screen he said:\n'
        '   "Replace it--woo hoo! we figured it out!"  So the page says to move the highlight with the up and down arrow keys\n'
        '   and tap Run, wherever it said to tap a name, and his line gives the reason. */\n'
        '/* PrimeLoader v3b (9 Dec 2026, round 73).', 'template comment')
s = rep(s, ' Tap the one you want, then tap <b>Run</b>, and that\'s all there is to it.',
        ' Move the highlight to the one you want ' + ARROWS + ', then tap <b>Run</b>, and that\'s all there is to it. ' + NOTAP, 't424')
s = rep(s, 'If one ever says Syntax Error, or Run does nothing: tap it, tap <b>Edit</b>,', 'If one ever says Syntax Error, or Run does nothing: move the highlight to it, tap <b>Edit</b>,', 't425')
s = rep(s, 'every download verified. Occasionally a program starts on the Check screen the first time; when your programs are on, the page says what to do.</p>',
        'every download verified. When your programs are on, the page says how to run one.</p>', 't440')
s = rep(s, ' Tap one, then tap <b>Run</b>.', ' Move the highlight to one ' + ARROWS + ', then tap <b>Run</b>. ' + NOTAP, 't499')
s = rep(s, 'open the Program Catalog, tap its name, tap <b>More</b>, then <b>Delete</b>.', 'open the Program Catalog, ' + HL + ' its name ' + ARROWS + ', tap <b>More</b>, then <b>Delete</b>.', 't502')
s = rep(s, 'Press <kbd>Shift</kbd>, then <kbd>Program</kbd>. Tap the program, tap <b>Edit</b>, tap <b>Check</b> (bottom right).',
        'Press <kbd>Shift</kbd>, then <kbd>Program</kbd>. Move the highlight to the program ' + ARROWS + ', tap <b>Edit</b>, tap <b>Check</b> (bottom right).', 't538')
s = rep(s, "(in the calculator\\'s Program Catalog, tap its name, then More, then Delete), ", "(in the calculator\\'s Program Catalog, " + HL + " its name " + ARROWS + ", then tap More, then Delete), ", 't773')
s = rep(s, "in the calculator\\'s Program Catalog, tap a name, then More, then Delete. You can leave", "in the calculator\\'s Program Catalog, " + HL + " a name " + ARROWS + ", then tap More, then Delete. You can leave", 't776')
s = rep(s, 'take off programs you are not using (tap a name, tap <b>More</b>, then <b>Delete</b>).', 'take off programs you are not using (' + HL + ' a name ' + ARROWS + ', tap <b>More</b>, then <b>Delete</b>).', 't1087')
s = rep(s, "Tap <b>' + esc(f.name) + '</b> (it shows 0 KB), tap <b>More</b>, then <b>Delete</b>.", "Move the highlight to <b>' + esc(f.name) + '</b> " + ARROWS + " (it shows 0 KB), tap <b>More</b>, then <b>Delete</b>.", 't1101')
s = rep(s, 'the same way (tap the name, tap <b>More</b>, then <b>Delete</b>).', 'the same way (' + HL + ' the name, tap <b>More</b>, then <b>Delete</b>).', 't1102')
s = rep(s, '<b>The first time you run each one:</b> tap its name, tap <b>Edit</b>, tap <b>Check</b> (it says "No errors in the program"), tap <b>OK</b>, press <kbd>Esc</kbd>, then tap <b>Run</b>. After that, just tap it and tap <b>Run</b>.',
        '<b>The first time you run each one:</b> ' + HL + ' its name ' + ARROWS + ', tap <b>Edit</b>, tap <b>Check</b> (it says "No errors in the program"), tap <b>OK</b>, press <kbd>Esc</kbd>, then tap <b>Run</b>. After that, just highlight it and tap <b>Run</b>.', 't809 and t919', 2)
s = rep(s, "(ready ? ' Tap the one you want, then tap <b>Run</b> at the bottom right, and that is all there is to it.' : ''));",
        "(ready ? ' Move the highlight to the one you want " + ARROWS + ", then tap <b>Run</b> at the bottom right, and that is all there is to it. " + NOTAP.replace("'", "\\'") + "' : ''));", 't915')
s = rep(s, 'If one ever says Syntax Error, or <b>Run</b> does nothing: tap it, tap <b>Edit</b>,', 'If one ever says Syntax Error, or <b>Run</b> does nothing: move the highlight to it, tap <b>Edit</b>,', 't917')
s = rep(s, 'is in the list, take it off: tap its name, tap <b>More</b>, then <b>Delete</b>.', 'is in the list, take it off: ' + HL + ' its name ' + ARROWS + ', tap <b>More</b>, then <b>Delete</b>.', 't1105')
s = rep(s, "li('Tap the program you want, and then tap <b>Run</b> to start it.');", "li('Move the highlight to the program you want " + ARROWS + ", and then tap <b>Run</b> to start it.');", 't1127')
s = rep(s, 'take it off yourself (tap its name, tap <b>More</b>, then <b>Delete</b>), ', 'take it off yourself (' + HL + ' its name ' + ARROWS + ', tap <b>More</b>, then <b>Delete</b>), ', 't1129')
s = rep(s, "li('<span class=\"note\" style=\"color:inherit\">Occasionally a program will start on the Check screen, showing its text, instead of running. Tap <b>Check</b>; when that is finished (it says \"No errors in the program\"), tap <b>OK</b>, press <kbd>Esc</kbd>, and tap <b>Run</b>: it will run normally from then on. Right now we\\'re not sure why it does that, but we\\'re working on it.</span>');",
        "li('<span class=\"note\" style=\"color:inherit\">" + NEWLINE + "</span>');", 't1130')
for gone in ('Tap the one you want', 'Tap one, then', 'tap its name', 'tap a name', 'tap the name', "Tap <b>' + esc", 'Tap the program', ': tap it,', 'just tap it', 'we\\\'re not sure why it does that, but we\\\'re working on it.</span>'):
    if gone in s.split('PrimeLoader v3b (9 Dec 2026, round 73)')[0].split('*/')[-1] or gone in s[s.index('</style>'):]:
        raise SystemExit('make_round76: the page still says: ' + gone)
wr('prime-loader/loader_template_v3c.html', s)
os.remove('prime-loader/loader_template_v3b.html')

s = rd('prime-loader/build_loader_v3b.py')
s = rep(s, '"""build_loader_v3b.py -- assembles PrimeLoader_v3b.html:', '"""build_loader_v3c.py -- assembles PrimeLoader_v3c.html:', 'build name')
s = rep(s, '    python3 build_loader_v3b.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3c.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3c (9 Dec 2026, round 76): v3b\'s build for the template\'s v3c, which no longer tells a reader to tap a program\'s name in\n'
        'order to run it (a tap opens the program\'s text), and for the Data Loader\'s v10 (verify/round76/make_round76.py).\n', 'build usage and v3c')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3b.html')", "os.path.join(HERE, 'PrimeLoader_v3c.html')", 'build out')
s = rep(s, "  'loader': 'v3b',", "  'loader': 'v3c',", 'build version')
s = rep(s, "'loader_template_v3b.html'", "'loader_template_v3c.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3b.py:', '<!-- Written by build_loader_v3c.py:', 'build index note')
wr('prime-loader/build_loader_v3c.py', s)
os.remove('prime-loader/build_loader_v3b.py')

s = rd('prime-loader/tests/test_loader_v3b.js')
s = rep(s, '// test_loader_v3b.js -- drives PrimeLoader_v3b.html in Chromium', '// test_loader_v3c.js -- drives PrimeLoader_v3c.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3b.js PrimeLoader_v3b.html PACK.zip\n//\n',
        'node tests/test_loader_v3c.js PrimeLoader_v3c.html PACK.zip\n//\n'
        '// v3c (9 Dec 2026, round 76): test_loader_v3b.js with the page\'s new name and the page\'s new sentences: to run a program the\n'
        '// reader moves the highlight with the up and down arrow keys and taps Run, and the line that began "Occasionally a program\n'
        '// will start on the Check screen" now gives the reason (a tap on a program\'s name opens its text).  Every other check is\n'
        '// v3b\'s.  verify/round76/make_round76.py made this file.\n', 'test usage and v3c')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3b'", "CAT0.loader === 'v3c'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3b\\.html\\?data=1$', 'PrimeLoader_v3c\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3b\\.html"', 'url=PrimeLoader_v3c\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3b, straight down the cable\\. /', '/^HP Prime Loader, v3c, straight down the cable\\. /', 'test log')
b = rep(b, '/Tap the one you want, then tap Run at the bottom right, and that is all there is to it\\./.test(nx)',
        '/Move the highlight to the one you want with the up and down arrow keys, then tap Run at the bottom right, and that is all there is to it\\. '
        'Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, press Esc, then tap Run\\./.test(nx)', 'test 314')
b = rep(b, "LABELNOTE + ' Tap one, then tap Run.')",
        "LABELNOTE + ' Move the highlight to one with the up and down arrow keys, then tap Run. Do not tap the program\\'s name, because a tap opens the "
        "program\\'s text instead of running the program; if that happens, press Esc, then tap Run.')", 'test 589')
b = rep(b, "every download verified. Occasionally a program starts on the Check screen the first time; when your programs are on, the page says what to do.' &&",
        "every download verified. When your programs are on, the page says how to run one.' &&", 'test 774')
b = rep(b, "take it off yourself (tap its name, tap More, then Delete), ' + WHYOLD + '.' && /^Occasionally a program will start on the Check screen, showing its text, instead of running\\. Tap Check; when that is finished \\(it says \"No errors in the program\"\\), tap OK, press Esc, and tap Run: it will run normally from then on\\. Right now we're not sure why it does that, but we're working on it\\.$/.test(st.next[4]) &&",
        "take it off yourself (move the highlight to its name with the up and down arrow keys, tap More, then Delete), ' + WHYOLD + '.' && "
        "st.next[4] === 'Do not tap a program\\'s name to choose it, because a tap opens the program\\'s text, with Check at the bottom right, instead of running the program. "
        "If that happens, press Esc, and then tap Run: the program is highlighted now, and it runs. That tap is why a program sometimes seemed to start on the Check screen. "
        "If Run ever does nothing, move the highlight to the program, tap Edit, tap Check (it says \"No errors in the program\"), tap OK, press Esc, and tap Run; once is enough.' &&", 'test 817')
b = rep(b, "in the calculator\\'s Program Catalog, tap a name, then More, then Delete. You can leave", "in the calculator\\'s Program Catalog, move the highlight to a name with the up and down arrow keys, then tap More, then Delete. You can leave", 'test 564')
b = rep(b, 'take off programs you are not using \\(tap a name, tap More, then Delete\\)\\.$/', 'take off programs you are not using \\(move the highlight to a name with the up and down arrow keys, tap More, then Delete\\)\\.$/', 'test 1017')
b = rep(b, "new RegExp('Tap ' + CN(ch12[2]) + ' \\\\(it shows 0 KB\\\\), tap More, then Delete\\\\.')", "new RegExp('Move the highlight to ' + CN(ch12[2]) + ' with the up and down arrow keys \\\\(it shows 0 KB\\\\), tap More, then Delete\\\\.')", 'test 1093a')
b = rep(b, 'the same way \\(tap the name, tap More, then Delete\\)\\./', 'the same way \\(move the highlight to the name, tap More, then Delete\\)\\./', 'test 1093b')
b = rep(b, "check(allChecked ? 'checked pack: tap and Run, Check only as a fallback' :", "check(allChecked ? 'checked pack: highlight and Run, no tap on a name, Check only as a fallback' :", 'test 317 label')
b = rep(b, "Shift, Program; tap, Run; Check if Run opens the program\\'s text, as it did on his G2) and what happened",
        "Shift, Program; highlight, Run; no tap on a name, because a tap opens the program\\'s text) and what happened", 'test 818 label')
b = rep(b, '/^Occasionally a program will start on the Check screen/.test(st.next[5]) &&', '/^Do not tap a program\'s name to choose it, because a tap opens the program\'s text/.test(st.next[5]) &&', 'test 868')
for gone in ("CAT0.loader === 'v3b'", 'PrimeLoader_v3b\\.html', 'Occasionally a program', 'Tap one, then tap Run', 'tap its name', 'tap a name', 'tap the name', "'Tap ' + CN", 'tap and Run', 'tap, Run'):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3c.js', head + b)
os.remove('prime-loader/tests/test_loader_v3b.js')
for f in ('prime-loader/tests/test_loader_v3b_output.txt', 'prime-loader/PrimeLoader_v3b.html'):
    if os.path.exists(f): os.remove(f)
print('make_round76: wrote tools/make_starter_pack_v9.py; data-loader v10 (template, build, test); prime-loader v3c (template, build, test); removed the versions before')
