#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r76.py -- round 76 (9 Dec 2026, afternoon): the documents, by exact, counted replacements; every file is
written at the end, so a failed replacement writes nothing.

It writes Lessons Learned v7zzzl (the file must have been renamed first), the links to it, CLAUDE.md, the front README,
the READMEs of the two pages, of the cable, of tools/ and of verify/, docs/test-status.md, the pack's notes and this
round's README.  It reads the last line of the Loader's test, of the two Data Loader tests and of the accessibility check,
so it runs after them.  tools/current_check_v1.py runs after this script, because that check reads the front README's
link to the pack, which this script changes; the documents say "0 failed", and the round is not committed until it is:

    git mv docs/lessons-learned_v7zzzk.md docs/lessons-learned_v7zzzl.md
    python3 verify/round76/make_docs_r76.py
    python3 tools/current_check_v1.py > verify/round76/current_check_output.txt
"""
import io, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
WRITES = {}


def rd(p):
    return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    WRITES[p] = s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        sys.exit('make_docs_r76: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:100]))
    return s.replace(a, b)


def last(p, pat):
    ls = [l for l in rd(p).splitlines() if re.match(pat, l)]
    if not ls:
        sys.exit('make_docs_r76: %s has no line like %s' % (p, pat))
    return ls[-1]


TEST = last('prime-loader/tests/test_loader_v3c_output.txt', r'^\d+ PASS, \d+ FAIL$')
DLPAGE = last('data-loader/tests/page_check_v10_output.txt', r'^\d+ PASS, \d+ FAIL$')
DLCORE = last('verify/round76/test_core_v2_output.txt', r'^\d+ PASS, \d+ FAIL$')
A11Y = last('verify/round76/pages_a11y_output.txt', r'.*\b0 FAIL\b')
for t in (TEST, DLPAGE, DLCORE):
    assert t.endswith(' 0 FAIL'), t
PACKSHA = last('verify/round76/pack_v36_sha256.txt', r'^[0-9a-f]{64}  ')[:12]

ROGER1 = 'in the Programs list if i select the program with up/down arrows and click Run it runs. If I just tap on the screen it goes to Check'
ROGER2 = 'tapping on a progam not highlighted seems to go to Check'
ROGER3 = 'Replace it--woo hoo! we figured it out!'
OLDLINE = ('Occasionally a program will start on the Check screen, showing its text, instead of running. Tap Check; when that is finished (it says "No errors in '
           'the program"), tap OK, press Esc, and tap Run: it will run normally from then on. Right now we\'re not sure why it does that, but we\'re working on it.')
NEWLINE = ('Do not tap a program\'s name to choose it, because a tap opens the program\'s text, with Check at the bottom right, instead of running the program. '
           'If that happens, press Esc, and then tap Run: the program is highlighted now, and it runs. That tap is why a program sometimes seemed to start on the '
           'Check screen. If Run ever does nothing, move the highlight to the program, tap Edit, tap Check (it says "No errors in the program"), tap OK, press Esc, '
           'and tap Run; once is enough.')
# What the Virtual Calculator showed (verify/round76/vc_record_r76.txt)
VC1 = ('on the Virtual Calculator 2.4.2 (build 2026-09-09), at 13:02, one tap on the name AnovaLab_beta_ver01, which was not highlighted, opened AnovaLab\'s text '
       'in the editor, whose soft keys are Cmds, Tmplt, Page, More and Check; Esc went back to the Program Catalog with AnovaLab highlighted, and Run then ran it '
       'with no Check')
VC2 = ('A second test at 13:37, by `verify/round76/vc_tap_test.py`, which keeps a record (`verify/round76/vc_record_r76.txt`) and a capture of each step, '
       'showed the same with IconProbe_beta1, and it showed that one tap on a name that is already highlighted opens the text too.')
VC2SHORT = ('One tap on a name opened that program\'s text in the editor, whose soft keys are Cmds, Tmplt, Page, More and Check, whether the name was '
            'highlighted or not, and so did Enter with the name highlighted (`verify/round76/vc_record_r76.txt`).')
VCENTER = ('**Enter does what a tap does**: with a program highlighted, Enter opened the program\'s text on the Virtual Calculator, as the guide says, so no '
           'instruction of ours says to press Enter in the Program Catalog.')
CREDIT = ('*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author\'s; the reading of the '
          'sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*')

# ------------------------------------------------------------------------------------------------ Lessons Learned v7zzzl
LL = 'docs/lessons-learned_v7zzzl.md'
s = rd(LL)
s = rep(s, '*Roger Metcalf & Claude · v7zzzk · 9 December 2026, rounds 74 and 75: a picture inside a program, and SpatterLab beta ver01 and beta ver02 (v7zzzj · ',
        '*Roger Metcalf & Claude · v7zzzl · 9 December 2026, afternoon, round 76: a tap on a program\'s name opens the program\'s text (v7zzzk · 9 December 2026, '
        'rounds 74 and 75: a picture inside a program, and SpatterLab beta ver01 and beta ver02 (v7zzzj · ', 'LL head')
s = rep(s, 'v3 rewritten 28 September 2026))))))))*', 'v3 rewritten 28 September 2026)))))))))*', 'LL head end')
s = rep(s, '\n**What changed in v7zzzk** (9 Dec 2026; round 74, `verify/round74/README.md`).',
        '\n**What changed in v7zzzl** (9 Dec 2026, afternoon; round 76, `verify/round76/README.md`). One fact, which explains a thing that had puzzled us since '
        '18 November. No program changed.\n\n'
        '- **A tap on a program\'s name in the Program Catalog opens the program\'s text; it does not choose the program, and it does not run it** (§16; §14 rule 141). '
        'Roger had three programs on his iPad (HP Prime Pro) and wrote, at 13:01: "' + ROGER1 + '." So we tried it: ' + VC1 + '. ' + VC2 + ' Roger again, at 13:05: "'
        + ROGER2 + '". That explains the sentence that the Prime Loader page had carried since 18 November, "Occasionally a program will start on '
        'the Check screen ... Right now we\'re not sure why it does that, but we\'re working on it": a reader who tapped the name saw the program\'s text, with '
        'Check at the bottom right, and a reader who found the program already highlighted, or moved the highlight with the arrow keys, saw the program run. Our own '
        'note of October in §16 already said "tap the program (it opens in the editor)", for the Check before a first run, and nobody connected that note with '
        'the sentence on the Loader page, which itself said, a few lines above, "Tap the one you want, then tap Run". **The calculator did what its User Guide '
        'says**: the guide\'s section on editing a program says to tap the program, or to highlight it with the arrow keys and press Enter, and that the Program '
        'Editor then opens, and its section on running a program says to highlight the program in the Program Catalog and tap Run (HP Prime User Guide, the chapter '
        'on programming; read in `D:\\HP-Prime` on 9 December 2026). ' + VCENTER + ' Roger, of his sentence on the page: "' + ROGER3 + '"\n'
        '- **So every instruction says "move the highlight to the program with the up and down arrow keys, then tap Run"**, and the first place that sends a reader '
        'to the Program Catalog also says what to do after a tap on a name: press Esc, and then tap Run. `verify/round76/make_round76.py` changed the starter '
        'pack\'s instructions (v36), step 4 of the Data Loader (v10) and every such sentence of the Prime Loader (v3c), where the sentences that take a program off '
        'the calculator ("tap its name, tap More, then Delete") were wrong in the same way: Delete is in the menu of the catalog\'s More key, and a tap on the name leaves the '
        'catalog for the editor, where More opens a different menu. The line that replaced Roger\'s sentence gives the reason.\n'
        '- **What is not known.** Whether a G1 and a G2 do the same has not been tried; they run the same firmware as the Virtual Calculator, so we expect that they '
        'do. And how each program was chosen in the runs of 18 and 19 November (a tap or the arrow keys) was not written down, so the tap is the likely reason for '
        'the programs that "opened the editor at Run" then, and it is not a proved one. EpiStats, which reset the G1 at Run when two programs were sent behind it, '
        'is a different matter and stays as it was.\n\n'
        '**What changed in v7zzzk** (9 Dec 2026; round 74, `verify/round74/README.md`).', 'LL what changed')
s = rep(s, '\n\n## 15 · Current fleet\n',
        '\n141. **To run a program from the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run; a tap on its name opens its text** '
        '(v7zzzl). Seen on Roger\'s iPad and on the Virtual Calculator on 9 December 2026. ' + VC2SHORT + ' After such a tap, Esc goes back to the catalog with that '
        'program highlighted, and Run runs it; no Check is needed. So no page, README, note in a zip, device checklist or sentence of the book says "tap the '
        'program, then tap Run" or "tap its name, tap More, then Delete". **When a thing happens "occasionally", write down what the hands did each time**: this one '
        'stood on the Loader page for three weeks as a thing that the calculator did "occasionally", and the calculator was doing what its User Guide says a tap '
        'does. **Read the User Guide\'s own steps before writing ours**: its steps say "highlight" for running a program and "tap" for editing one. The device '
        'checklists of the change notes written before round 76 say "tap it, tap Run" and are left as the records they are; read them as "move the highlight to it, '
        'tap Run".\n\n## 15 · Current fleet\n', 'LL rule 141')
s = rep(s, '\n## 16 · Testing on the Virtual Calculator (v7h, v7i)\n\n',
        '\n## 16 · Testing on the Virtual Calculator (v7h, v7i)\n\n'
        '- **A tap on a program\'s name in the Program Catalog opens the program\'s text** (v7zzzl, rule 141). ' + VC2SHORT + ' Esc goes back with that program '
        'highlighted. To run a program, move the highlight with the up and down arrow keys and tap Run. `tools/vc_cloud_v2/vcdrive.py` has always moved the '
        'highlight with the arrow keys, which is why no tour of ours ever met this.\n', 'LL section 16')
s = rep(s, '- **Check before running** a new or changed program: Program Catalog (Shift + Program) → tap the program (it opens in the editor) → Check.',
        '- **Check before running** a new or changed program: Program Catalog (Shift + Program) → tap the program (it opens in the editor; v7zzzl: that is what a '
        'tap on a name always does, rule 141) → Check.', 'LL section 16 October note')
wr(LL, s)

for p, n in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    wr(p, rep(rd(p), 'lessons-learned_v7zzzk.md', 'lessons-learned_v7zzzl.md', p + ' link', n))

# ------------------------------------------------------------------------------------------------ CLAUDE.md
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'its records and a README; round 75\'s (9 Dec 2026, afternoon: SpatterLab beta ver02,',
        'its records and a README; round 76\'s (9 Dec 2026, afternoon: no program changed; a tap on a program\'s name in the Program Catalog opens the program\'s '
        'text and does not run the program, seen on Roger\'s iPad and on the Virtual Calculator, so `verify/round76/make_round76.py` made the starter pack\'s tool '
        'v9, the Data Loader v10 and the Prime Loader v3c, whose every instruction says to move the highlight with the up and down arrow keys and tap Run, '
        '`make_showcase_readme.py` wrote the notes inside three showcase zips again, `pack_compare.py` found every file of starter pack v36 but its instructions '
        'equal to v35\'s, and Lessons Learned v7zzzl has rule 141) is the newest, round 75\'s (9 Dec 2026, afternoon: SpatterLab beta ver02,', p + ' round list')
s = rep(s, 'found every pixel of every picture equal to its PNG file\'s) is the newest, round 74\'s (9 Dec 2026:',
        'found every pixel of every picture equal to its PNG file\'s) the one before it, round 74\'s (9 Dec 2026:', p + ' round 75 no longer newest')
s = rep(s, '(`python3 tools/make_starter_pack_v8.py v36 --kit $HPKIT`)', '(`python3 tools/make_starter_pack_v9.py v37 --kit $HPKIT`)', p + ' pack command')
s = rep(s, '(`BONUS` in `tools/make_starter_pack_v8.py`)', '(`BONUS` in `tools/make_starter_pack_v9.py`)', p + ' pack bonus')
s = rep(s, '(`BONUS` in `prime-loader/build_loader_v3b.py`)', '(`BONUS` in `prime-loader/build_loader_v3c.py`)', p + ' loader bonus')
s = rep(s, '(`build_loader_v3b.py`: `CHAPTERS`,', '(`build_loader_v3c.py`: `CHAPTERS`,', p + ' loader build')
s = rep(s, 'Its test (`tests/test_loader_v3b.js`, about twenty minutes)', 'Its test (`tests/test_loader_v3c.js`, about twenty-five minutes)', p + ' loader test')
s = rep(s, '`PrimeLoader_v3b.html`, which needs nothing beside it', '`PrimeLoader_v3c.html`, which needs nothing beside it', p + ' loader page')
s = rep(s, 'edit `page_template_v9.html` or `dl_core_v2.js` under a new version number', 'edit `page_template_v10.html` or `dl_core_v2.js` under a new version number', p + ' dl template')
s = rep(s, 'and `node tests/page_check_v9.js` (the page in Chromium; Playwright)', 'and `node tests/page_check_v10.js` (the page in Chromium; Playwright)', p + ' dl test')
s = rep(s, 'which `build_page_v9.py` reads from `programs/`.\n',
        'which `build_page_v10.py` reads from `programs/`. Since v10 (9 Dec 2026, round 76) its step 4 says to move the highlight to DataLoad with the up and down '
        'arrow keys and tap Run.\n', p + ' dl v10')
s = rep(s, 'and `tests/page_check_v9.js` reads the current Prime Loader', 'and `tests/page_check_v10.js` reads the current Prime Loader', p + ' dl test 2')
s = rep(s, '- **The Prime Loader** (`prime-loader/`, v3b since 9 Dec 2026, which is v3a with TTestLabG in Chapter 15,',
        '- **To run a program from the Program Catalog, a reader moves the highlight to it with the up and down arrow keys and taps Run** (9 Dec 2026, round 76; '
        'Roger, on his iPad: "' + ROGER1 + '"). A tap on a program\'s name opens the program\'s text in the editor, whose soft keys are Cmds, Tmplt, Page, More and '
        'Check, and does not run the program; Esc goes back to the catalog with that program highlighted, and Run then runs it with no Check (the Virtual '
        'Calculator, 9 Dec 2026; Lessons Learned v7zzzl rule 141). A tap on the name that is already highlighted opens the text too, and so does Enter with a name '
        'highlighted, as the HP Prime User Guide\'s steps for editing a program say. So no page, README, note in a zip, device checklist or sentence of the book says "tap the '
        'program, then tap Run", and none says "tap its name, tap More, then Delete" either, because Delete is in the menu of the catalog\'s More key, and a tap on the '
        'name leaves the catalog for the editor: each says "move the highlight to ... with the up and down arrow keys". The first place that sends a reader to the catalog also says what to do after a tap on a name '
        '(press Esc, then tap Run). The device checklists of the change notes written before this round say "tap it, tap Run" and are left as the records they '
        'are. Whether a G1 and a G2 do the same has not been tried; they run the same firmware.\n'
        '- **The Prime Loader** (`prime-loader/`, v3c since 9 Dec 2026, afternoon, which is v3b\'s page built from starter pack v36, with every sentence that told a '
        'reader to tap a program\'s name changed to the highlight and the arrow keys (round 76); v3b, of 9 Dec 2026, morning, was v3a with TTestLabG in Chapter 15,',
        p + ' loader head and the new convention')
s = rep(s, '**Where the programs are on, the page says his line**: "Occasionally a program will start on the Check screen ... Right now we\'re not sure why it does '
        'that, but we\'re working on it."',
        '**Where the programs are on, the page says why a program seemed to start on the Check screen** (round 76; Roger, 9 Dec 2026: "' + ROGER3 + '"): "Do not '
        'tap a program\'s name to choose it, because a tap opens the program\'s text, with Check at the bottom right, instead of running the program. If that '
        'happens, press Esc, and then tap Run ... That tap is why a program sometimes seemed to start on the Check screen." His line of 18 Nov 2026 stood there '
        'until v3b: "Occasionally a program will start on the Check screen ... Right now we\'re not sure why it does that, but we\'re working on it."', p + ' his line')
wr(p, s)

# ------------------------------------------------------------------------------------------------ the front README
p = 'README.md'
s = rd(p)
s = rep(s, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip)', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip)', p + ' pack link')
s = rep(s, 'which came only with Sample 4 (Chapters 10–12) until then)',
        'which came only with Sample 4 (Chapters 10–12) until then; v3c since 9 December, afternoon, which says to move the highlight to a program with the up and '
        'down arrow keys and then tap Run, because a tap on a program\'s name opens the program\'s text instead of running the program)', p + ' loader v3c')
wr(p, s)

# ------------------------------------------------------------------------------------------------ prime-loader/README.md
p = 'prime-loader/README.md'
s = rd(p)
s = rep(s, 'Then start the calculator, tap a program, tap Run. Nothing needs checking or compiling first.',
        'Then start the calculator, open the Program Catalog, move the highlight to a program with the up and down arrow keys, and tap Run. Nothing needs checking '
        'or compiling first.', p + ' line 3')
s = rep(s, '### What v3b changes (9 December 2026): TTestLabG in Sample 5\n',
        '### What v3c changes (9 December 2026, afternoon): how to run a program\n\n'
        'A tap on a program\'s name in the Program Catalog opens the program\'s text in the editor, the screen with **Check** at the bottom right, and it does not '
        'run the program. Roger saw it on his iPad ("' + ROGER1 + '"), the Virtual Calculator did the same, and the page had told the student, in several '
        'places, to tap the program and then tap Run. So the sentence that the page had carried since 18 November, "Occasionally a program will start on the Check screen '
        '... Right now we\'re not sure why it does that, but we\'re working on it", described what the page\'s own instruction caused, and Roger said of it: "'
        + ROGER3 + '"\n\n'
        'v3c is v3b\'s page with those sentences set right, and nothing else is different:\n\n'
        '- **To run a program**, each place now says "Move the highlight to the one you want with the up and down arrow keys, then tap **Run**", and the first '
        'place adds: "Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, press **Esc**, then '
        'tap **Run**."\n'
        '- **Where Roger\'s sentence stood**, the page says: "' + NEWLINE + '"\n'
        '- **To take a program off the calculator**, each place now says to move the highlight to its name with the up and down arrow keys, and then tap **More** '
        'and **Delete**, because **Delete** is in the menu of the Program Catalog\'s **More** key, and a tap on the name leaves the catalog for the editor, '
        'where **More** opens a different menu.\n'
        '- **The Check, where the page still gives it** (a pack that is not checked; "Run does nothing"), begins with "move the highlight to the program" and not '
        'with a tap.\n\n'
        'The page is built from starter pack v36, whose 68 files other than its instructions are v35\'s, byte for byte. The test, '
        '`tests/test_loader_v3c.js`, is v3b\'s with the new sentences: ' + TEST + '. **Not tried on a G1 or a G2:** whether a tap on a name opens the text there '
        'too. They run the same firmware as the Virtual Calculator, so we expect that it does, and the instruction to move the highlight is right either way.\n\n'
        '### What v3b changes (9 December 2026): TTestLabG in Sample 5\n', p + ' v3c section')
s = rep(s, '| `PrimeLoader_v3b.html` |', '| `PrimeLoader_v3c.html` |', p + ' files page')
s = rep(s, '| `loader_template_v3b.html` |', '| `loader_template_v3c.html` |', p + ' files template')
s = rep(s, '| `build_loader_v3b.py` | `python3 build_loader_v3b.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip ',
        '| `build_loader_v3c.py` | `python3 build_loader_v3c.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip ', p + ' files build')
s = rep(s, '| `tests/test_loader_v3b.js` | The Chromium test: `node tests/test_loader_v3b.js PrimeLoader_v3b.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip` (Playwright; about twenty minutes,',
        '| `tests/test_loader_v3c.js` | The Chromium test: `node tests/test_loader_v3c.js PrimeLoader_v3c.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip` (Playwright; about twenty-five minutes,', p + ' files test')
wr(p, s)

# ------------------------------------------------------------------------------------------------ prime-loader/usb/README.md
p = 'prime-loader/usb/README.md'
s = rd(p)
s = rep(s, '# A real HP Prime on its USB cable, from a web page\n\n',
        '# A real HP Prime on its USB cable, from a web page\n\n'
        '**Status, 9 December 2026: why a program "opened the editor".** A tap on a program\'s name in the Program Catalog opens the program\'s text in the editor, '
        'and does not run the program (Roger\'s iPad and the Virtual Calculator, 9 December 2026; `../../verify/round76/README.md`). Until Loader v3b the page told '
        'the student to "tap the one you want, then tap Run", so a student who did as the page said saw the program\'s text, with Check at the bottom right. That '
        'is very likely what happened in the runs below where a program "opened the editor at Run" and ran after a Check, and where Shift-Program "showed PowerViz '
        'in the editor": after the Check the student pressed Esc, the program was highlighted, and Run ran it. It cannot be proved for those runs, because how each '
        'program was chosen, by a tap or by the arrow keys, was not written down. Nothing about the cable changed: the code is `prime_usb_v3d.js` as before, the '
        'rest after each program stays, and the counts of "What ran afterwards" stand as they were. EpiStats, which reset the G1 at Run with two programs sent '
        'behind it, is a different matter. Loader v3c says to move the highlight with the up and down arrow keys and tap Run. Whether a G1 and a G2 open the text '
        'at a tap has not been tried since.\n\n', p + ' status')
wr(p, s)

# ------------------------------------------------------------------------------------------------ data-loader/README.md
p = 'data-loader/README.md'
s = rd(p)
s = rep(s, 'Or download `DataLoader_v9.html` (on GitHub:', 'Or download `DataLoader_v10.html` (on GitHub:', p + ' step 1')
s = rep(s, '**28 November 2026, night, v9: DataLoad by the name the Program Catalog shows (round 23).**',
        '**9 December 2026, afternoon, v10: how to run DataLoad (round 76).** Step 4 told the student to tap DataLoad\'s name and then tap Run, and a tap on a '
        'program\'s name in the Program Catalog opens the program\'s text instead of running the program (Roger\'s iPad and the Virtual Calculator, 9 December '
        '2026). Step 4 now says: "press Shift, then Program, move the highlight to DataLoad_beta_ver01 with the up and down arrow keys (it is DataLoad: the end of '
        'its name is its version label), tap Run, and choose Columns or Scores by group." Nothing that the page writes changed: `dl_core_v2.js` is the same file, '
        'and `node tests/test_core_v2.js` gives ' + DLCORE + '. The page\'s own check, `node tests/page_check_v10.js`, which reads the new step 4, gives ' + DLPAGE
        + '.\n\n**28 November 2026, night, v9: DataLoad by the name the Program Catalog shows (round 23).**', p + ' v10 entry')
s = rep(s, '| `DataLoader_v9.html` | The page, built; open this one. |', '| `DataLoader_v10.html` | The page, built; open this one. |', p + ' files page')
s = rep(s, '| `page_template_v9.html` |', '| `page_template_v10.html` |', p + ' files template')
s = rep(s, '| `build_page_v9.py` | Puts the template, the encoder, `examples/rossi.csv` and DataLoad\'s labeled name (read from `programs/`) together into `DataLoader_v9.html`,',
        '| `build_page_v10.py` | Puts the template, the encoder, `examples/rossi.csv` and DataLoad\'s labeled name (read from `programs/`) together into `DataLoader_v10.html`,', p + ' files build')
s = rep(s, '| `tests/page_check_v9.js` |', '| `tests/page_check_v10.js` |', p + ' files test')
s = rep(s, 'and (v9) DataLoad named as the Program Catalog shows it. `node tests/page_check_v9.js` |',
        '(v9) DataLoad named as the Program Catalog shows it, and (v10) step 4 saying to move the highlight to DataLoad with the up and down arrow keys. '
        '`node tests/page_check_v10.js` |', p + ' files test what')
wr(p, s)

# ------------------------------------------------------------------------------------------------ tools/README.md
p = 'tools/README.md'
s = rd(p)
s = rep(s, '| `make_starter_pack_v8.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v8 of the tool, 29 November 2026, for round 30: v7\'s,',
        '| `make_starter_pack_v9.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v9 of the tool, 9 December 2026, for round 76: v8\'s, with the two '
        'sentences of its instructions on how to run a program, which said "tap the program, then tap Run" and now say to move the highlight to the program with '
        'the up and down arrow keys and tap Run, because a tap on a program\'s name opens the program\'s text (`verify/round76/make_round76.py` made it from v8); '
        'v8, 29 November 2026, for round 30: v7\'s,', p + ' pack tool row')
s = rep(s, '`python3 make_starter_pack_v8.py v36 --kit PATH --checked FOLDER` builds every program in `programs/` into `starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip` (the next pack\'s number; v35 is the current one, round 72)',
        '`python3 make_starter_pack_v9.py v37 --kit PATH --checked FOLDER` builds every program in `programs/` into `starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip` (the next pack\'s number; v36 is the current one, round 76)', p + ' pack tool command')
wr(p, s)

# ------------------------------------------------------------------------------------------------ verify/README.md and docs/test-status.md
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**Round 73: TTestLabG in Sample 5**',
        '**Round 76: a tap on a program\'s name opens the program\'s text** (9 December 2026, afternoon; `verify/round76/README.md`). No program changed. '
        '`round76/make_round76.py` made the starter pack\'s tool v9, the Data Loader v10 and the Prime Loader v3c from the versions before, each by counted '
        'replacements, so that every instruction says to move the highlight with the up and down arrow keys and tap Run; `round76/pack_compare.py` compares '
        'starter pack v36 with v35 file for file; `round76/make_showcase_readme.py` wrote the notes inside three showcase zips again and kept each program\'s file '
        'byte for byte; `round76/make_docs_r76.py` wrote these documents and Lessons Learned v7zzzl.\n\n'
        '**Round 73: TTestLabG in Sample 5**', p)
wr(p, s)

p = 'docs/test-status.md'
s = rd(p)
s = rep(s, '- **9 December 2026, morning: round 73.',
        '- **9 December 2026, afternoon: round 76. A tap on a program\'s name opens the program\'s text, so starter pack v36, the Data Loader v10 and the Prime '
        'Loader v3c say to move the highlight and tap Run (`verify/round76/README.md`).** Roger, with three programs on his iPad: "' + ROGER1 + '." The Virtual '
        'Calculator did the same. No program changed, and every file of pack v36 but its instructions is v35\'s, byte for byte. The Loader\'s test: ' + TEST
        + '; the Data Loader\'s: ' + DLCORE + ' and ' + DLPAGE + '; the accessibility check of the two pages: 0 FAIL; `tools/current_check_v1.py`: 0 failed. '
        'Whether a G1 and a G2 open the text at a tap has not been tried.\n'
        '- **9 December 2026, morning: round 73.', p)
wr(p, s)

# ------------------------------------------------------------------------------------------------ the pack's notes
wr('docs/changes/StarterPack_v36_NOTES.md',
   '# Starter pack v36: notes (9 December 2026)\n\n'
   'Built by `tools/make_starter_pack_v9.py v36 --kit KIT --checked FOLDER`, with the 64 checked files of v35 as the folder. SHA-256 of the zip begins `'
   + PACKSHA + '`.\n\n'
   '## Why\n\n'
   'Round 76 (9 December 2026, afternoon). The pack\'s instructions said "In the Program Catalog, tap the program, then tap Run", and a tap on a program\'s '
   'name opens the program\'s text in the editor instead of running the program. Roger saw it on his iPad ("' + ROGER1 + '"), and the Virtual Calculator did '
   'the same. `verify/round76/README.md` is the round\'s account.\n\n'
   '## What changed\n\n'
   '- **Two sentences of `READ_ME_FIRST.txt`, and of the pack\'s page, `starter-pack/README.md`.** "In the Program Catalog, move the highlight to the program '
   'with the up and down arrow keys, then tap Run. Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if '
   'that happens, press Esc, then tap Run." And, for a program that ever says Syntax Error: "move the highlight to it, tap Edit, tap Check, tap OK, press Esc, '
   'then tap Run."\n'
   '- **The first line of `READ_ME_FIRST.txt`**: v36, 2026-12-09.\n'
   '- **Nothing else.** The other 68 files of the zip (the 63 programs, the app\'s three files, the bonus and `Sample data (optional)/M1.hpmat`) are v35\'s, '
   'byte for byte (`verify/round76/pack_compare.py`, whose output is beside it). The builder is v9, which is v8 with those two sentences.\n\n'
   '## What has been tested\n\n'
   'The builder read every checked file\'s source back, found each equal to its file in `programs/`, and found a compiled block in each: "checked files: 64 of '
   '64" (`verify/round76/pack_v36_output.txt`). No program was Checked again, because no program changed: each file is the one that the Virtual Calculator '
   'wrote back in the program\'s own round. On the Virtual Calculator a tap on a name opened the program\'s text, Esc went back with the program highlighted, '
   'and Run ran it (`verify/round76/vc_record_r76.txt`). **Not tried on a G1 or a G2:** whether a tap on a name opens the text there too.\n\n'
   '## What the version means for someone who copies the pack by hand\n\n'
   'Nothing on the calculator changes: every program file of v36 is the file of v35. Only the instructions are different, so a person who has v35 on a '
   'calculator needs nothing from v36 but the new way to start a program.\n')

# ------------------------------------------------------------------------------------------------ this round's README
wr('verify/round76/README.md',
   '# Round 76: a tap on a program\'s name opens the program\'s text (9 December 2026, afternoon)\n\n' + CREDIT + '\n\n'
   'Roger had put three *Statisticles* on his iPad, and at 13:01 he wrote: "' + ROGER1 + '. Does that sound right?" It is right. We tried it at once: '
   + VC1 + '. At 13:05 Roger wrote: "' + ROGER2 + '", and, of the sentence about the Check screen that the Prime Loader page had carried since 18 November: "'
   + ROGER3 + '"\n\n'
   'So this round sets the instructions right wherever a page of ours told a reader to tap a program\'s name. **No program changed.**\n\n'
   '## What was wrong, and what the pages say now\n\n'
   'The old instruction, in the starter pack, on both pages and in the notes inside the showcase zips, was "tap the program, then tap Run". A reader who did '
   'that saw the program\'s text in the editor, with **Check** at the bottom right, and not the program. The Loader page explained that screen with Roger\'s '
   'sentence of 18 November:\n\n> ' + OLDLINE + '\n\n'
   'The new instruction is "move the highlight to the program with the up and down arrow keys, then tap **Run**", and the first place on each page adds "Do '
   'not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, press Esc, then tap Run." Where '
   'Roger\'s sentence stood, the Loader page now says:\n\n> ' + NEWLINE + '\n\n'
   'The sentences that take a program off a calculator ("tap its name, tap More, then Delete") were wrong in the same way: **Delete** is in the menu '
   'of the Program Catalog\'s **More** key, and a tap on the name leaves the catalog for the editor, where **More** opens a different menu. They now begin with "move the highlight to its name with the up and down arrow '
   'keys".\n\n'
   '**The calculator was doing what its User Guide says.** The guide\'s section on editing a program says to tap the program, or to highlight it with the arrow '
   'keys and press Enter, and that the Program Editor then opens; its section on running a program says to highlight the program in the Program Catalog and tap '
   'Run. Our own Lessons Learned, §16, has said since October "tap the program (it opens in the editor)", for the Check before a first run.\n\n'
   '## The files\n\n'
   '| File | What it is |\n| --- | --- |\n'
   '| `make_round76.py` | makes `tools/make_starter_pack_v9.py`, the Data Loader v10 (template, build and test) and the Prime Loader v3c (template, build and '
   'test) from the versions before, each by exact, counted replacements, and removes the versions before; it stops if a page still says "tap its name" |\n'
   '| `pack_v36_output.txt`, `pack_v36_sha256.txt` | the build of starter pack v36: "checked files: 64 of 64", and the zip\'s SHA-256 |\n'
   '| `pack_compare.py`, `pack_compare_output.txt` | starter pack v36 beside v35, file for file: 68 files the same byte for byte, and `READ_ME_FIRST.txt` '
   'different in its first line and in the two sentences |\n'
   '| `build_loader_v3c_output.txt` | the build of the Prime Loader v3c from pack v36 |\n'
   '| `../../prime-loader/tests/test_loader_v3c_output.txt` | the Loader\'s test in Chromium: ' + TEST + ' |\n'
   '| `test_core_v2_output.txt`, `../../data-loader/tests/page_check_v10_output.txt` | the Data Loader\'s two tests: ' + DLCORE + ', and ' + DLPAGE + ' |\n'
   '| `pages_a11y_output.txt` | `tools/pages_a11y_v1.js` on the two pages: 0 FAIL |\n'
   '| `current_check_output.txt` | `tools/current_check_v1.py`: 0 failed |\n'
   '| `make_showcase_readme.py`, `make_showcase_readme_output.txt` | writes the `READ_ME_FIRST.txt` inside the checked zips of FieldLab, TrussLab and SpatterLab '
   'again, with the new instruction, and keeps each `.hpprgm` byte for byte (MandelLab\'s zip holds no such note) |\n'
   '| `vc_tap_test.py`, `vc_record_r76.txt`, `vc_tap/` | the test on the Virtual Calculator, step by step, with a capture of each step |\n'
   '| `make_docs_r76.py` | the round\'s documents: Lessons Learned v7zzzl (rule 141), `CLAUDE.md`, the READMEs, the pack\'s notes and this page |\n\n'
   '## What the Virtual Calculator showed\n\n'
   'The first test was made at 13:02, and it is the one described above; `vc_tap/0_first_test_1302_editor.png` is its capture of AnovaLab\'s text. ' + VC2 + ' '
   + VCENTER + ' The record\'s last line: a tap on a name that is not highlighted, the editor; Esc, the catalog, with that program highlighted; a tap on the '
   'highlighted name, the editor; Enter on the highlighted row, the editor; Run, the program\'s first page.\n\n'
   '## What was tested, and what was not\n\n'
   '- **Tested on the Virtual Calculator** 2.4.2 (build 2026-09-09): the tap, Esc and Run, as above.\n'
   '- **Seen by Roger on his iPad** (HP Prime Pro): a tap on a name that is not highlighted goes to the screen with Check; the arrow keys and Run run the '
   'program.\n'
   '- **Not tried on a G1 or a G2.** They run the same firmware as the Virtual Calculator, so we expect the same, and the new instruction is right either way.\n'
   '- **The two pages** were opened in Chromium by their tests, which read the new sentences on the page; the accessibility check found nothing.\n'
   '- **No program was Checked again**, because no program changed: every program file of pack v36 is v35\'s.\n\n'
   '## What was left as it was\n\n'
   '- **The device checklists of the change notes written before this round** say "tap it, tap Run". They are records, and they stay; Lessons Learned rule 141 '
   'says how to read them.\n'
   '- **The checked zips of round 72** (`verify/round72/checked/`) carry the old sentence in their `READ_ME_FIRST.txt`. They are that round\'s records, and the '
   'programs inside them reach a reader through the starter pack and the Loader, whose instructions are the new ones.\n'
   '- **The counts of "What ran afterwards"** in `prime-loader/usb/README.md` stand. How each program was chosen on 18 and 19 November, by a tap or by the '
   'arrow keys, was not written down, so the tap is the likely reason for the programs that "opened the editor at Run", and it is not a proved one.\n'
   '- **The book** says "tap the program ... and tap Run" in most chapters. The manuscript is in the private repository, and its prose is ChatGPT\'s to edit; a '
   'note there gives the rule and a sentence to adapt.\n')

for _p, _s in WRITES.items():
    if '@@VC' in _s:
        sys.exit('make_docs_r76: %s still holds a slot' % _p)
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r76: wrote %d documents; Loader test %s; Data Loader %s and %s; a11y: %s.  Now run tools/current_check_v1.py: it must end 0 failed' % (len(WRITES), TEST, DLCORE, DLPAGE, A11Y.strip()))
