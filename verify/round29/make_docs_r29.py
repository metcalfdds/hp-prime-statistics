#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r29.py -- round 29 (29 Nov 2026): the documents that name the round's versions, by exact replacements (each
old text must stand exactly once, or as many times as it says, or the run stops): the front README (the pack's link,
the four programs' entries and the Lessons Learned link), CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md,
docs/test-status.md, prime-loader/README.md and prime-loader/usb/README.md.  It reads each from main once pull request #47 was merged (R29_BASE,
e2f1aae), so a second run gives the same files.  The counts of the verify script and of the Loader's test are set below
once they have run, and the script stops while one is not set.

Run from the repository's root:   python3 verify/round29/make_docs_r29.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R29_BASE', 'e2f1aae')
NCHECKS = '18'          # verify/round29/verify_round29_boxes_v1_output.txt
LOADER = '188 PASS, 0 FAIL'            # prime-loader/tests/test_loader_v2v_output.txt: "N PASS, 0 FAIL"
if '@' in NCHECKS or '@' in LOADER:
    sys.exit('STOPPED: set NCHECKS and LOADER from the outputs first')


def edit(path, reps):
    s = subprocess.run(['git', 'show', BASE + ':' + path], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, path
    for r in reps:
        a, b = r[0], r[1]
        n = r[2] if len(r) > 2 else 1
        c = s.count(a)
        if c != n:
            sys.exit('STOPPED: %s: %d matches, not %d: %r' % (path, c, n, a[:90]))
        s = s.replace(a, b)
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', path)


R29 = '[round 29](verify/round29/README.md)'

# ---- the front README ----
edit('README.md', [
    ('starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v31.zip'),
    ('docs/lessons-learned_v7zzg.md', 'docs/lessons-learned_v7zzh.md', 3),
    ('**PowerViz** (beta ver01, which was v2.5v until every program took the fleet\'s label on 28 November;',
     '**PowerViz** (beta ver02, 29 November: the box at its end is two boxes, the result in five lines and the names it puts in Home in a '
     'sentence of four, because a message box shows five lines and the one box needed six, so the calculator dropped three of the five '
     'names (' + R29 + '); beta ver01 was v2.5v until every program took the fleet\'s label on 28 November;'),
    ('**BiNorm3D** (beta ver01, which was beta 1h until every program took the fleet\'s label on 28 November;',
     '**BiNorm3D** (beta ver02, 29 November: the box of Frame timing gives one time a line, so that it takes five lines even when a frame '
     'takes 1,000 ms or more, where the old box, as the model sets it, needs six (' + R29 + '); beta ver01 was beta 1h until every program took the fleet\'s '
     'label on 28 November;'),
    ('**DNAMixLR** (beta ver01, which was beta 3k until every program took the fleet\'s label on 28 November;',
     '**DNAMixLR** (beta ver02, 29 November: the note of the worked example ends "..., as Results shows.", because with a small θ it took '
     'six lines and the calculator dropped "the plots." (' + R29 + '); beta ver01 was beta 3k until every program took the fleet\'s label '
     'on 28 November;'),
    ('**AgreeLab** (beta ver01, which was beta 1j until every program took the fleet\'s label on 28 November;',
     '**AgreeLab** (beta ver02, 29 November: a tap on an ICC\'s row shows what the ICC measures and then its F-test as a sentence, in two '
     'boxes, because, as the model sets it, the one box needs six lines with a larger F (' + R29 + '); beta ver01 was beta 1j until every program took the fleet\'s '
     'label on 28 November;'),
])

# ---- CLAUDE.md ----
edit('CLAUDE.md', [
    ('then `docs/lessons-learned_v7zzg.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzh.md` (or the newest letter)'),
    ('- **Message boxes** (since 29 Nov 2026, round 28): a MSGBOX wraps its own words, at 223 pixels of its 14-pixel font, and shows five lines;',
     '- **Message boxes** (since 29 Nov 2026, round 28): a MSGBOX wraps its own words, at 225 pixels of its 14-pixel font (round 29: '
     'AgreeLab\'s note on ICC(2,1) showed a line of 225 whole; round 28 had 223), and shows five lines;'),
    ('and a new program\'s verify script checks every MSGBOX of its source with its numbers at their widest '
     '(`verify/verify_DescribeLab_beta_ver01.py`, D11).',
     'and a new program\'s verify script checks every MSGBOX of its source with its numbers at their widest '
     '(`verify/verify_DescribeLab_beta_ver01.py`, D11). For the fleet, `verify/round29/msgbox_static.py` reads every MSGBOX of '
     '`programs/`, the bonus and `candidates/` with every number taken as 12 digits and a power of ten, and lists each that would then '
     'need six lines (17 of 648 after round 29); round 29\'s verify script (T12) sets each of those again with the widest values its '
     'program allows, so a box it lists that the script does not know is one to look at. Say "needs six lines" for what the model sets, '
     'and "took" or "showed" only for what a screen showed.'),
    ('round 23\'s (28 Nov 2026, evening) is the newest of the fleet\'s, round 24\'s (28 Nov 2026, night) is the first candidate\'s,',
     'round 29\'s (29 Nov 2026, late morning: the message boxes of AgreeLab, BiNorm3D, DNAMixLR and PowerViz, now beta ver02) is the '
     'newest of the fleet\'s, round 23\'s (28 Nov 2026, evening) the one before it, round 24\'s (28 Nov 2026, night) is the first candidate\'s,'),
    ('build without `--checked` (`python3 tools/make_starter_pack_v7.py v31 --kit $HPKIT`)',
     'build without `--checked` (`python3 tools/make_starter_pack_v7.py v32 --kit $HPKIT`)'),
    ('- **The Prime Loader** (`prime-loader/`, v2u since 28 Nov 2026, night, which is v2t\'s page for the labeled names,',
     '- **The Prime Loader** (`prime-loader/`, v2v since 29 Nov 2026, which is v2u\'s page built from starter pack v31, whose AgreeLab, '
     'BiNorm3D, DNAMixLR and PowerViz are beta ver02, the first programs with two older names; v2u, of 28 Nov 2026, night, was v2t\'s page '
     'for the labeled names,'),
    ('(60 less the programs sent, in deletes 0.3 s apart, where it was 30 less them)',
     '(64 less the programs sent since v2v, when four programs gained a second older name, 60 less them in v2u, and 30 before that; '
     'deletes 0.3 s apart)'),
    ('Its test (`tests/test_loader_v2u.js`, about thirteen minutes)', 'Its test (`tests/test_loader_v2v.js`, about thirteen minutes)'),
])

# ---- START_HERE.md and docs/README.md ----
edit('START_HERE.md', [('docs/lessons-learned_v7zzg.md', 'docs/lessons-learned_v7zzh.md', 2)])
edit('docs/README.md', [('| `lessons-learned_v7zzg.md` |', '| `lessons-learned_v7zzh.md` |')])

# ---- verify/README.md ----
VR = ('\n\n**Round 29, the message boxes of four programs** (29 November 2026; `verify/round29/`, whose README is the round\'s account): '
      '`round29/verify_round29_boxes_v1.py` and its saved output, ' + NCHECKS + ' checks, 0 failures, one script for AgreeLab, BiNorm3D, '
      'DNAMixLR and PowerViz beta ver02, as round 17\'s was for a round of words: the build from ver01 on main (T1, T1b), the label (T2), '
      'each changed box at its widest and each claim of the new headers and comments counted (T3 to T6b), the model against every box the '
      'calculator showed (T7), the monkey with every box set by the model (T8, T9), a run to its end (T10), the Virtual Calculator\'s tours '
      '(T11) and every MSGBOX of the fleet read at its widest (T12). The program\'s own earlier scripts still hold its arithmetic and '
      'dialog checks: only boxes and comments changed.')
edit('verify/README.md', [('**DescribeLab beta ver01, the fifth candidate** (29 November 2026, round 28;',
                           '**DescribeLab beta ver01, the fifth candidate** (29 November 2026, round 28;')])
s = io.open(os.path.join(ROOT, 'verify/README.md'), encoding='utf-8').read()
i = s.index('**DescribeLab beta ver01, the fifth candidate** (29 November 2026, round 28;')
j = s.index('\n\n', i)
s = s[:j] + VR + s[j:]
io.open(os.path.join(ROOT, 'verify/README.md'), 'w', encoding='utf-8', newline='\n').write(s)

# ---- docs/test-status.md ----
TS = ('- **29 November 2026, late morning: round 29. The message boxes of four programs, starter pack v31, the Prime Loader v2v and '
      'Lessons Learned v7zzh (`verify/round29/README.md`).** A message box shows five lines and drops the rest without a mark (round 28). '
      'Every box of the fleet was set as the calculator sets it, by the monkey and by reading each MSGBOX at its widest, and four programs '
      'that students get had a box that could need six lines: PowerViz\'s box at its end (six lines with every test; the Virtual Calculator '
      'dropped "EP_ALPHA EP_DELTA EP_ZCRIT"), DNAMixLR\'s note on the worked example with a small θ (it dropped "the plots."), AgreeLab\'s '
      'note on an ICC with a larger F, and BiNorm3D\'s timing box once a frame takes 1,000 ms. Each is beta ver02, with its boxes in five '
      'lines: two boxes, a clause, two boxes, one time a line. `verify/round29/verify_round29_boxes_v1.py`: ' + NCHECKS + ' checks, 0 '
      'failed. On the Virtual Calculator each new file was Checked and toured, and every box it changed showed whole, as the model sets it '
      '(51 boxes). Starter pack v31 holds the four Checked files; the Prime Loader v2v is built from it, and its test gives ' + LOADER + '. '
      'Not on a G1 or a G2 yet.\n')
edit('docs/test-status.md', [('**Test status, 29 November 2026.**\n\n', '**Test status, 29 November 2026.**\n\n' + TS)])

# ---- prime-loader/README.md ----
V2V = ('### What v2v changes (29 November 2026): starter pack v31, and a program with two older names\n\n'
       'v2u\'s page, word for word, built from starter pack v31, whose AgreeLab, BiNorm3D, DNAMixLR and PowerViz are beta ver02: their '
       'message boxes now take five lines or fewer, where the calculator dropped the end of a box that needed six ([round 29](../verify/round29/README.md)). '
       'They are the first programs with a version before them, so each can stand on a calculator under three names: its plain name, '
       '`_beta_ver01` and `_beta_ver02`. v2u\'s build already gave each program every earlier label among its `older` names, and the page '
       'already took away every name in that list, so the page needed no change: on the Virtual Calculator both older copies go into the '
       'backup, and by the cable both are taken off. What changed is the count: the cable now takes off **(64 − c) names before a Sample of '
       'c programs**, where it was (60 − c), 0.3 s apart, about 18 s for a Sample of four.\n\n'
       '`verify/round29/make_v2v.py` made the build, the page\'s source and the test from v2u\'s, each by exact replacements. '
       '`loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change. `tests/test_loader_v2v.js`: **' + LOADER + '** '
       '(`tests/test_loader_v2v_output.txt`), v2u\'s checks with the page\'s new name and two changes: what the cable takes off before a '
       'Sample is read from the catalog\'s older names (`ROOM`, 64 names), so the check now names PowerViz under all three of its names; and '
       'one check is new, that a program\'s older copies under both of its older names (`PowerViz_beta_ver01.hpprgm`, as starter pack v30 '
       'put it on a calculator, and `PowerViz.hpprgm`) are moved into the backup, and that the report names both, in the plural. The 30 '
       'programs that travel by cable are 4,116,890 characters, 130,738 reports of a G1 and 8,066 of a G2.\n\n'
       '**Not yet seen on a calculator:** a version 02 on a G1 or a G2, by the cable or by the Kit, and a calculator with two older copies of '
       'one program.\n\n')
edit('prime-loader/README.md', [
    ('The page is one file, `PrimeLoader_v2u.html`,', 'The page is one file, `PrimeLoader_v2v.html`,'),
    ('### What v2u changes (28 November 2026, night): the label, and the older copy', V2V + '### What v2u changes (28 November 2026, night): the label, and the older copy'),
    ('| `PrimeLoader_v2u.html` | The page, built: open this one.', '| `PrimeLoader_v2v.html` | The page, built: open this one.'),
    ('| `loader_template_v2u.html` | The page\'s source,', '| `loader_template_v2v.html` | The page\'s source,'),
    ('| `build_loader_v2u.py` | `python3 build_loader_v2u.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip --kit PATH_TO_hp-prime-kit`.',
     '| `build_loader_v2v.py` | `python3 build_loader_v2v.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v31.zip --kit PATH_TO_hp-prime-kit`.'),
    ('| `tests/test_loader_v2u.js` | The Chromium test: `node tests/test_loader_v2u.js PrimeLoader_v2u.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v30.zip`',
     '| `tests/test_loader_v2v.js` | The Chromium test: `node tests/test_loader_v2v.js PrimeLoader_v2v.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v31.zip`'),
])
edit('prime-loader/usb/README.md', [
    ('and since the Loader\'s v2u (28 November 2026, the labeled names) a Sample of four begins with 56, which is 17 s: each program that is '
     'not in the Sample goes under its name of today and under its older name, and each program sent loses its older copy.',
     'and since the Loader\'s v2u (28 November 2026, the labeled names) a Sample of four begins with 56, which is 17 s: each program that is '
     'not in the Sample goes under its name of today and under its older name, and each program sent loses its older copy. Since v2v '
     '(29 November 2026) it begins with 60, which is 18 s, because four programs have two older names (64 names in all, less the four sent).'),
])
print('make_docs_r29: done')
