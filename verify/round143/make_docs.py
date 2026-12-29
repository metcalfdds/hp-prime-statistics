#!/usr/bin/env python3
"""make_docs.py -- round 143 (28 Dec 2026): the documents that count the programs or name the starter pack and the
Prime Loader, changed by exact replacement (each old text must stand exactly as often as this script says, or nothing
is written), the entry of verify/README.md, candidates/README.md, the paragraph of CLAUDE.md, a dated paragraph in the
newest change note of each of the seven programs, and docs/changes/StarterPack_v56_NOTES.md.  The numbers of the tests are read from this folder's saved outputs, the counts
from loader_counts.json, and the sizes of the Samples from the build's output.
    python3 verify/round143/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
The books and the website count the programs too ("65"): those texts are ChatGPT's and the website chat's, and are not
touched here.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round143/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip'
DRY = '--dry' in sys.argv
NEW = ['BetaDistLab_beta_ver02', 'BloodLab_beta_ver03', 'DamagesLab_beta_ver03', 'DisparityLab_beta_ver03', 'EyewitnessLab_beta_ver03',
       'JuryLab_beta_ver04', 'MatchLab_beta_ver03']


def read(path):
    return io.open(path, encoding='utf-8').read()


def tally(path):
    if DRY and not os.path.exists(path):
        return 0
    last = [l for l in read(path).strip().split('\n') if re.fullmatch(r'\d+ PASS, \d+ FAIL', l.strip())][-1:]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last[0].strip()) if last else None
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


def ends(path, want):
    if want not in read(path).strip().split('\n')[-3:]:
        sys.exit('make_docs: %s does not end with %r' % (path, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v4a_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v15_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
ends(R + 'opening_check_output.txt', '72 programs; the approved line in full on the first screen of 72, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
ends(R + 'fleet_names_output.txt', '72 files, 5533 routine names, 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
ends(R + 'screen_text_output.txt', '72 programs, 38271 strings read; places against the rules: 0 in 0 programs; left alone: 1')
if read(R + 'gate_output.txt').count('RESULT: PASS') != 7 or 'RESULT: FAIL' in read(R + 'gate_output.txt'):
    sys.exit('make_docs: gate_output.txt does not say RESULT: PASS seven times')
VER = {'BetaDistLab_beta_ver02': 81, 'BloodLab_beta_ver03': 64, 'DamagesLab_beta_ver03': 23, 'DisparityLab_beta_ver03': 25, 'EyewitnessLab_beta_ver03': 24,
       'JuryLab_beta_ver04': 31, 'MatchLab_beta_ver03': 26}
for n, k in VER.items():
    last = read(R + 'verify_%s_output.txt' % n).strip().split('\n')[-1]
    if not re.match(r'%d checks, 0 failed\b' % k, last):
        sys.exit('make_docs: verify_%s_output.txt ends %r' % (n, last))
CURRENT = read(R + 'current_check_output.txt').strip().split('\n')[-1].strip()
if CURRENT != '0 failed':
    sys.exit('make_docs: current_check_output.txt does not end with 0 failed: %r' % CURRENT)
if DRY and not os.path.exists(R + 'checks.json'):
    C = dict(suite_failed=0, suite_tests=0, suite_checks=0)
else:
    C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['suite_failed']:
    sys.exit('make_docs: round 143 has failed checks')
SUITE_TESTS, SUITE_CHECKS = C['suite_tests'], C['suite_checks']
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
if (N['loader'], N['programs'], N['chars'], N['g1'], N['g2'], N['room']) != ('v4a', 72, 7964488, 252944, 15608, 589):
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('programs', 'chars', 'g1', 'g2', 'room')})
if N['volumes'] != [['I', 27], ['II', 12], ['III', 24], ['IV', 9]]:
    sys.exit('make_docs: the volumes of the built page are %r' % N['volumes'])
MB = os.path.getsize('prime-loader/PrimeLoader_v4a.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', read(R + 'build_loader_v4a_output.txt'), re.M))
if len(sizes) != 10 or (sizes['1'], sizes['5'], sizes['6'], sizes['9']) != ('1,398,251', '1,116,565', '996,362', '943,690') or max(sizes, key=lambda k: int(sizes[k].replace(',', ''))) != '1':
    sys.exit('make_docs: the Samples of the build\'s output are not the ones this script writes: %r' % sizes)
EST = read(R + 'cable_time_estimate_output.txt')
if 'Sample 1  13 programs, 1,398,251 characters: 576 names off, 2 min 53 s' not in EST or 'The floors run from 3 min 01 s to 3 min 55 s.' not in EST:
    sys.exit('make_docs: cable_time_estimate_output.txt does not give the times this script writes')

SAID = 'Roger, 28 December 2026, 19:54, to the Claude chat that wrote BetaDistLab: "Put them all in please"'
SEVEN = ('BetaDistLab beta ver02, BloodLab beta ver03, DamagesLab beta ver03, DisparityLab beta ver03, EyewitnessLab beta ver03, JuryLab beta '
         'ver04 and MatchLab beta ver03')
TESTS = ('Every saved test: %d tests, %s checks, 0 failed. The seven programs\' own verify scripts, from the new place: 81, 64, 23, 25, 24, 31 and '
         '26 checks, 0 failed. `opening_check.py`: the approved line on the first screen of all 72. The gate passes each of the seven. On a '
         'factory-clean Virtual Calculator each of the seven files of the pack ran from the Program Catalog with no Check and showed its '
         'opening page and, after a key, its first working page (14 pictures in `vc/`). The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d '
         'PASS, 0 FAIL; the Data Loader\'s page %d PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL; the downloads against the '
         'repository\'s text %d PASS, 0 FAIL. None of the seven has run on a G1, a G2, an iPhone or an iPad.'
         % (SUITE_TESTS, format(SUITE_CHECKS, ','), LOADER, CABLE, DATA, A11Y, COMPARE))

V3Z_HEAD = '### What v3z changes (28 December 2026): the three programs of round 142\n'
V4A = ('### What v4a changes (28 December 2026, night): seven more programs, 72 in all\n\n'
       'v4a is v3z\'s page built from starter pack v56, which holds seven more programs, the seven that were candidates until round 143 '
       '([round 143](../verify/round143/README.md); ' + SAID + '). BetaDistLab is in Volume IV, and a real HP Prime gets it in Sample 9, '
       'Volume IV: advanced statistics, which has eight programs now and @S9@ characters (seven and 861,403 in v3z). The other six are in '
       'Volume III. BloodLab, EyewitnessLab and MatchLab are in Sample 5, Volume III: evidence and likelihood ratios, which has twelve '
       'programs and @S5@ characters (nine and 928,814). DamagesLab, DisparityLab and JuryLab are in Sample 6, Volume III: data, error '
       'rates, and risk, which has ten programs and @S6@ characters (seven and 824,713). The ten Samples keep their numbers and their '
       'titles, and no other Sample changed. The largest is still Sample 1, @S1@ characters, and the limit is 1,500,000. Each of the seven '
       'is far under the 260,000 characters from which a program goes in a Sample by itself; the longest, BloodLab, is 88,334.\n\n'
       '**The line that says what each of the seven does is a draft.** BloodLab\'s and BetaDistLab\'s were posted in the BUS for ChatGPT, '
       'and the other five are written from each program\'s own first screen. ChatGPT may change any of them; the lines are in `PROGRAMS` '
       'in the build script.\n\n'
       'The 72 programs are 7,964,488 characters by the cable (65 and 7,522,801 in v3z): 252,944 reports of a G1 and 15,608 of a G2. They '
       'can stand on a calculator under 589 names now (561 in v3z): each of the seven brings its name of today, its plain name and its '
       'earlier labels. So making room before a Sample takes about 8 seconds longer. `verify/round143/cable_time_estimate.py` adds up the '
       'page\'s own waits: no Sample can take less than 3 minutes 1 second, and Sample 1 on a G1 no less than 3 minutes 55, before the '
       'time a calculator takes to answer. The page\'s sentence, "three to five minutes", stays. No sentence of the page changed: every '
       'count it shows is worked out from the catalog. `tests/test_loader_v4a.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. '
       '**None of the seven programs has run on a real G1 or G2, and v4a was not tried on a real calculator\'s cable.**\n\n' % (LOADER, CABLE))
TOP = '**The warning on a call from Home, and two hand-overs of wording: starter pack v55, the Prime Loader v3z** '
ENTRY = ('**All seven candidates into the main set: 72 programs, starter pack v56 and the Prime Loader v4a** (28 December 2026, night, round '
         '143; `verify/round143/`, whose README is the round\'s account). ' + SAID + '. The chat read "all" as all seven programs that were '
         'waiting in `candidates/`, told Roger so, and had no answer yet when the pull request was opened. (1) ' + SEVEN + ' moved from '
         '`candidates/` to `programs/` unchanged, and the zips with their checked files to `verify/round143/checked/`; `candidates/` holds '
         'no program now. None of the seven has run on a real calculator, so this is the author\'s exception to the rule of '
         '`candidates/README.md`, as rounds 30, 72 and 139 were. (2) Two verify scripts and one build script that read the old folder, and '
         'the seven pages of `docs/programmer-notes/`, name the new places (`move_paths.py`). (3) Starter pack v56: 72 programs and Sudoku; '
         'the seven new files are the checked files, and the other 66 files are v55\'s, byte for byte. (4) The Prime Loader v4a lists '
         'BetaDistLab in Volume IV and carries it in Sample 9; it lists the other six in Volume III and carries BloodLab, EyewitnessLab and '
         'MatchLab in Sample 5 and DamagesLab, DisparityLab and JuryLab in Sample 6. The ten Samples keep their numbers and titles, and the '
         'largest is still Sample 1 (1,398,251 characters of 1,500,000). The seven lines that say what each program does are drafts for '
         'ChatGPT. (5) The Loader\'s test and the cable\'s test count the new numbers (72 programs, 7,964,488 characters, 252,944 reports of '
         'a G1 and 15,608 of a G2, 589 names), and "65" became "72" in the repository\'s own documents and pages; the books\' and the '
         'website\'s counts were not touched. No program was changed. ' + TESTS + '\n\n')
FOLDER142 = '**`round142/`** (28 December 2026): the warning on a call from Home, the first page of Norm3\'s Help and AnovaLab\'s third'
FOLDER143 = ('**`round143/`** (28 December 2026, night): all seven candidates into the main set. The seven zips of checked files (`checked/`); '
             'the script that changed the places which named `candidates/`; the scripts that made the Loader\'s build, its test, the cable\'s '
             'test and the documents; the counts read from the built page (`loader_counts.json`) and the times by cable; the check of the 72 '
             'first screens; the comparison of the downloads with the repository and with pack v55; 14 pictures of the seven pack files '
             'running on a clean Virtual Calculator (`vc/`); and the saved outputs of every test.')

# ---- candidates/README.md: the first paragraph and its table ----
CAND = read('candidates/README.md')
c0 = CAND.find('**Since round 140 (24 December 2026) the folder holds BetaDistLab**')
c1 = CAND.find('| Candidate now | What it does | Its notes |\n')
row_b = [l for l in CAND.split('\n') if l.startswith('| `BetaDistLab_beta_ver02.txt` |') or l.startswith('| `BloodLab_beta_ver03.txt` |')]
if not DRY or c0 >= 0:
    if c0 < 0 or c1 < c0 or len(row_b) != 2:
        sys.exit('make_docs: candidates/README.md does not have the paragraph and the table that this script replaces')
CAND_OLD = CAND[c0:c1] if c0 >= 0 else ''
CAND_NEW = ('**Round 143 (28 December 2026, night) took all seven candidates into `programs/`** (' + SAID + '), so this folder holds no '
            'candidate now. The seven were ' + SEVEN + '. Each file moved unchanged; its checked file\'s zip is in `verify/round143/checked/`; '
            'the starter pack (v56) and the Prime Loader (v4a) carry all seven, the Loader with BetaDistLab in Volume IV and Sample 9, with '
            'BloodLab, EyewitnessLab and MatchLab in Volume III and Sample 5, and with DamagesLab, DisparityLab and JuryLab in Volume III and '
            'Sample 6. Each has run on a PC and on the Virtual Calculator, and none on a real Prime, so this is the author\'s exception to the '
            'rule below, as rounds 30, 72 and 139 were ([round 143](../verify/round143/README.md)). The table below says what each of the '
            'seven is; where a line of it names this folder, the file stood here until round 143.\n\n'
            '**How the seven came here.** The folder held BetaDistLab since round 140 (24 December 2026), for Volume IV (Roger, asked whether '
            'to build it from ChatGPT\'s note in the BUS: "Yes"); it was beta ver02 since 25 December, with ChatGPT\'s wording and the same '
            'math (Roger: "Well, ok we gotta do the BetaDistLab"), and Check and a whole tour were run on the Virtual Calculator with it. It '
            'held BloodLab since 24 December 2026, for Volume III (from the design suggestion of 23 December in the BUS; Roger: "Please carry '
            'on!"); BloodLab was beta ver03 since 25 December, with ChatGPT\'s wording, its sources checked by ChatGPT against the papers, and '
            'the same math, and its 16 steps were run on the Virtual Calculator with beta ver01 on 24 December and with beta ver03 on 28 '
            'December, all 16 as listed. It held the five court programs, MatchLab, EyewitnessLab, DisparityLab, DamagesLab and JuryLab, since '
            '25 December 2026, for Volume III; each got ChatGPT\'s wording and then the corrections of a check of its sources (beta ver03, and '
            'JuryLab beta ver04), and each newest version was run on the Virtual Calculator on Roger\'s PC on 28 December '
            '(`verify/court_vc/README.md`).\n\n')
ROWS5 = (
    '| `DamagesLab_beta_ver03.txt` | How much money today replaces years of lost pay? One worker, two rates (pay growth and the discount rate), '
    'and one lump sum; two honest experts with different rates; and the lump sum put in the bank and paid out, year by year. Written new. '
    '**It has run on the Virtual Calculator, and not yet on a G1 or a G2.** | the change notes of [ver03](../docs/changes/DamagesLab_beta_ver03_CHANGES.md), '
    '[ver02](../docs/changes/DamagesLab_beta_ver02_CHANGES.md) and [ver01](../docs/changes/DamagesLab_beta_ver01_CHANGES.md), the [notes for '
    'programmers](../docs/programmer-notes/DamagesLab.md), `verify/verify_DamagesLab_beta_ver03.py`, `verify/damageslab_ver03/` |\n'
    '| `DisparityLab_beta_ver03.txt` | Two groups are picked at different rates. Three checks look at the same gap, the four-fifths rule, '
    'Castaneda\'s standard deviations and Fisher\'s exact test, and they can disagree. Written new. **It has run on the Virtual Calculator, and '
    'not yet on a G1 or a G2.** | the change notes of [ver03](../docs/changes/DisparityLab_beta_ver03_CHANGES.md), '
    '[ver02](../docs/changes/DisparityLab_beta_ver02_CHANGES.md) and [ver01](../docs/changes/DisparityLab_beta_ver01_CHANGES.md), the [notes for '
    'programmers](../docs/programmer-notes/DisparityLab.md), `verify/verify_DisparityLab_beta_ver03.py`, `verify/disparitylab_ver03/` |\n'
    '| `EyewitnessLab_beta_ver03.txt` | A witness chose the suspect and says "I am sure." How much does that count? High and low confidence, '
    'under any percent before the lineup, from the counts of three published lineup studies. Written new. **It has run on the Virtual '
    'Calculator, and not yet on a G1 or a G2.** | the change notes of [ver03](../docs/changes/EyewitnessLab_beta_ver03_CHANGES.md), '
    '[ver02](../docs/changes/EyewitnessLab_beta_ver02_CHANGES.md) and [ver01](../docs/changes/EyewitnessLab_beta_ver01_CHANGES.md), the [notes for '
    'programmers](../docs/programmer-notes/EyewitnessLab.md), `verify/verify_EyewitnessLab_beta_ver03.py`, `verify/eyewitnesslab_ver03/` |\n'
    '| `JuryLab_beta_ver04.txt` | Would random picking do this? A jury pool against its community, a lawyer\'s strikes against the eligible '
    'people, and a jury against the people it was drawn from; and up to 5,000 deals at random. Written new. **It has run on the Virtual '
    'Calculator, and not yet on a G1 or a G2.** | the change notes of [ver04](../docs/changes/JuryLab_beta_ver04_CHANGES.md), '
    '[ver03](../docs/changes/JuryLab_beta_ver03_CHANGES.md), [ver02](../docs/changes/JuryLab_beta_ver02_CHANGES.md) and '
    '[ver01](../docs/changes/JuryLab_beta_ver01_CHANGES.md), the [notes for programmers](../docs/programmer-notes/JuryLab.md), '
    '`verify/verify_JuryLab_beta_ver04.py`, `verify/jurylab_ver04/` |\n'
    '| `MatchLab_beta_ver03.txt` | What does a "1 in 100,000" match actually mean? One city, one match rate, and three statements side by '
    'side: the lab\'s, the prosecutor\'s fallacy and the defender\'s fallacy. Written new, from a design by Gemini. **It has run on the Virtual '
    'Calculator, and not yet on a G1 or a G2.** | the change notes of [ver03](../docs/changes/MatchLab_beta_ver03_CHANGES.md), '
    '[ver02](../docs/changes/MatchLab_beta_ver02_CHANGES.md) and [ver01](../docs/changes/MatchLab_beta_ver01_CHANGES.md), the [notes for '
    'programmers](../docs/programmer-notes/MatchLab.md), `verify/verify_MatchLab_beta_ver03.py`, `verify/matchlab_ver03/` |\n')
BLOOD_ROW = row_b[1] + '\n' if len(row_b) == 2 else ''

CLAUDE_ANCHOR = 'so there are 65 and `candidates/` waits for the next one. Say "the main set" for `programs/`'
CLAUDE_NEW = ('so there are 65 and `candidates/` waits for the next one. Round 143 (28 Dec 2026, night) took the seven programs that '
              '`candidates/` then held into `programs/` before a real calculator had run them (Roger: "Put them all in please"): BetaDistLab '
              'beta ver02 for Volume IV, and BloodLab beta ver03, DamagesLab beta ver03, DisparityLab beta ver03, EyewitnessLab beta ver03, '
              'JuryLab beta ver04 and MatchLab beta ver03 for Volume III, with starter pack v56 and the Prime Loader v4a, so there are 72 and '
              '`candidates/` waits for the next one. Say "the main set" for `programs/`')
L = 'prime-loader/README.md'
T = 'docs/programmer-notes/TestingTools.md'
SITE = 'tools/make_site_pages_v1.py'
EDITS = [
    ('README.md', '**65 teaching programs for the HP Prime**', '**72 teaching programs for the HP Prime**', 1),
    ('README.md', '| [programs/](programs/) | The 65 programs, as plain text (PPL source) |', '| [programs/](programs/) | The 72 programs, as plain text (PPL source) |', 1),
    ('README.md', '| [starter-pack/](starter-pack/) | All 65 as ready-to-run calculator files, in one zip |',
     '| [starter-pack/](starter-pack/) | All 72 as ready-to-run calculator files, in one zip |', 1),
    ('README.md', '| [candidates/](candidates/) | Where a new program waits before it joins the 65 (now BetaDistLab, for Volume IV, and BloodLab, for Volume III) |',
     '| [candidates/](candidates/) | Where a new program waits before it joins the 72 (none waits now) |', 1),
    ('START_HERE.md', 'This repository holds **65 teaching programs** for the HP Prime,', 'This repository holds **72 teaching programs** for the HP Prime,', 1),
    ('START_HERE.md', 'puts all 65 on HP\'s free Virtual Calculator for Windows', 'puts all 72 on HP\'s free Virtual Calculator for Windows', 1),
    ('programs/README.md', '# programs/: the 65 Statisticles, as text', '# programs/: the 72 Statisticles, as text', 1),
    ('extras/README.md', 'but are not among the sixty-five *Statisticles* the book teaches with.', 'but are not among the seventy-two *Statisticles* the book teaches with.', 1),
    ('extras/games/README.md', 'they are **not among the sixty-five *Statisticles***', 'they are **not among the seventy-two *Statisticles***', 1),
    ('extras/showcase/README.md', 'they are kept apart from the 65 programs in `programs/`', 'they are kept apart from the 72 programs in `programs/`', 1),
    ('other-calculators/README.md', 'The 65 *Statisticles* in `programs/` are for the HP Prime', 'The 72 *Statisticles* in `programs/` are for the HP Prime', 1),
    ('index.html', '<span class="t">The 65 statistics programs, volume by volume</span>', '<span class="t">The 72 statistics programs, volume by volume</span>', 1),
    ('candidates/README.md', CAND_OLD, CAND_NEW, 1),
    ('candidates/README.md', '| Candidate now | What it does | Its notes |', '| Candidate (in `programs/` since round 143) | What it does | Its notes |', 1),
    ('candidates/README.md', BLOOD_ROW, BLOOD_ROW + ROWS5, 1),
    ('CLAUDE.md', 'Sixty-five teaching programs for the HP Prime calculator in PPL', 'Seventy-two teaching programs for the HP Prime calculator in PPL', 1),
    ('CLAUDE.md', CLAUDE_ANCHOR, CLAUDE_NEW, 1),
    ('CLAUDE.md', 'is not one of the 65 *Statisticles*.', 'is not one of the 72 *Statisticles*.', 1),
    ('CLAUDE.md', '"The Population: all 65 *Statisticles*" (31 until round 30, 36 until round 72, 64 until round 139)',
     '"The Population: all 72 *Statisticles*" (31 until round 30, 36 until round 72, 64 until round 139, 65 until round 143)', 1),
    ('CLAUDE.md', 'make_starter_pack_v10.py v55 --kit $HPKIT', 'make_starter_pack_v10.py v56 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3z since 28 Dec 2026, which is v3y\'s page built from starter pack v55, with the three programs of round 142; ',
     '(`prime-loader/`, v4a since 28 Dec 2026, night, which is v3z\'s page built from starter pack v56, with the seven programs that round 143 '
     'took in: BetaDistLab in Volume IV and in Sample 9, BloodLab, EyewitnessLab and MatchLab in Volume III and in Sample 5, and DamagesLab, '
     'DisparityLab and JuryLab in Volume III and in Sample 6; v3z, of 28 Dec 2026, was v3y\'s page built from starter pack v55, with the three '
     'programs of round 142; ', 1),
    (L, 'The page is one file, `PrimeLoader_v3z.html`, and', 'The page is one file, `PrimeLoader_v4a.html`, and', 1),
    (L, '| Virtual Calculator | **All 65 programs**; there is nothing to choose |', '| Virtual Calculator | **All 72 programs**; there is nothing to choose |', 1),
    (L, 'The programs ticked in a list of all 65. |', 'The programs ticked in a list of all 72. |', 1),
    (L, V3Z_HEAD, V4A + V3Z_HEAD, 1),
    (L, '| `PrimeLoader_v3z.html` | The page, built: open this one. About 4.7 MB, all 65 programs inside,',
     '| `PrimeLoader_v4a.html` | The page, built: open this one. About %.1f MB, all 72 programs inside,' % MB, 1),
    (L, '| `loader_template_v3z.html` | The page\'s source,', '| `loader_template_v4a.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3z.py` | `python3 build_loader_v3z.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip --kit',
     '| `build_loader_v4a.py` | `python3 build_loader_v4a.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip --kit', 1),
    (L, '| `tests/test_loader_v3z.js` | The Chromium test: `node tests/test_loader_v3z.js PrimeLoader_v3z.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip`',
     '| `tests/test_loader_v4a.js` | The Chromium test: `node tests/test_loader_v4a.js PrimeLoader_v4a.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v3z.js`)', '(`prime-loader/tests/test_loader_v4a.js`)', 1),
    (T, '132 tests and 12,257 checks in the saved run of 28 December 2026 (round 142).',
     '%d tests and %s checks in the saved run of 28 December 2026 (round 143).' % (SUITE_TESTS, format(SUITE_CHECKS, ',')), 1),
    (SITE, '# a program whose text is no longer in programs/.  The Loader v3z (round 142) holds today\'s programs, so every link goes',
     '# a program whose text is no longer in programs/.  The Loader v4a (round 143) holds today\'s programs, so every link goes', 1),
    (SITE, '# holds the programs of round 142.', '# holds the programs of round 143.', 1),
    ('verify/README.md', TOP, ENTRY + TOP, 1),
]

done = {}


def load(path):
    if path not in done:
        done[path] = io.open(path, encoding='utf-8', newline='').read()
    raw = done[path]
    return raw.replace('\r\n', '\n'), '\r\n' in raw


for path, old, new, n in EDITS:
    s, crlf = load(path)
    c = s.count(old) if old else 0
    if c != n:
        sys.exit('make_docs: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:90]))
    new = re.sub(r'@S(\d+)@', lambda m: sizes[m.group(1)], new)
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
# the newest change note of each of the seven: a dated paragraph before the one that calls the program a candidate
WHERE = {'BetaDistLab': 'Volume IV and Sample 9', 'BloodLab': 'Volume III and Sample 5', 'EyewitnessLab': 'Volume III and Sample 5',
         'MatchLab': 'Volume III and Sample 5', 'DamagesLab': 'Volume III and Sample 6', 'DisparityLab': 'Volume III and Sample 6',
         'JuryLab': 'Volume III and Sample 6'}
for n in NEW:
    name = n.split('_beta_')[0]; path = 'docs/changes/%s_CHANGES.md' % n
    s, crlf = load(path)
    lines = s.split('\n')
    at = [i for i, l in enumerate(lines) if l.startswith(name + ' is still a candidate for Volume')]
    if len(at) != 1 or '(round 143): taken into `programs/`' in s:
        sys.exit('make_docs: %s: %d lines say that the program is still a candidate, not 1, or the note has this round\'s paragraph already' % (path, len(at)))
    para = ('**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/%s.txt`. '
            'The zip with its checked file is now `verify/round143/checked/%s_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, '
            'the Loader in %s. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says '
            'how things stood before that round ([round 143](../../verify/round143/README.md)).' % (n, n, WHERE[name]))
    lines[at[0]:at[0]] = [para, '']
    s = '\n'.join(lines)
    done[path] = s.replace('\n', '\r\n') if crlf else s
# the folder's line goes after round 142's, which is one whole line
s, crlf = load('verify/README.md')
lines = s.split('\n')
at = [i for i, l in enumerate(lines) if l.startswith(FOLDER142)]
if len(at) != 1:
    sys.exit('make_docs: verify/README.md: %d lines begin as round 142\'s folder line does, not 1' % len(at))
lines[at[0] + 1:at[0] + 1] = ['', FOLDER143]
s = '\n'.join(lines)
done['verify/README.md'] = s.replace('\n', '\r\n') if crlf else s


# the pack's notes
def labels(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}


def from_git(path):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', c + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    sys.exit('make_docs: %s cannot be read from git' % path)


new_zip = open(PACK, 'rb').read()
a, b = labels(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip')), labels(new_zip)
assert len(a) == 66 and len(b) == 73 and sorted(set(b) - set(a)) == NEW and not set(a) - set(b), 'v56 is v55 and the seven'
assert all(a[n] == b[n] for n in a), 'the 66 files of v55 are in v56, byte for byte'
for n in NEW:
    cz = zipfile.ZipFile(R + 'checked/%s_checked.zip' % n)
    assert cz.read(n + '.hpprgm') == b[n], 'the pack holds the checked file of ' + n
rows = '\n'.join('| %s | %s | `%s` |' % (n.split('_beta_')[0], n.split('_beta_')[1].replace('ver', 'beta ver'), hashlib.sha256(b[n]).hexdigest()[:12]) for n in NEW)
notes = '''# Starter pack v56: notes (28 December 2026)

Built by `tools/make_starter_pack_v10.py v56 --kit KIT --checked FOLDER`. SHA-256 of the zip begins `%s`.

## Why

Round 143 took seven more programs into `programs/`, the seven that were candidates until then (%s). `verify/round143/README.md` is the account of the round and of the tests.

## What changed

- **Seven more program files**, in the table below. The pack holds 72 programs and the bonus, Sudoku.
- **The other 65 programs' files and Sudoku's** are v55's, byte for byte.
- **`READ_ME_FIRST.txt`** names v56, counts 72 programs, and its table lists the seven.
- **The sample data** (`M1.hpmat`) is v55's, byte for byte.

| Program | Version | SHA-256 of its file begins |
|---|---|---|
%s

## What has been tested

- No program text changed in this round, so no file had to be Checked again. Each of the seven new files is the file that a Virtual Calculator wrote back after Check while the program was a candidate, collected before anything was run on it. Those files are in the zips of `verify/round143/checked/`.
- The build, with `--checked`, read every one of the 73 checked files' source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round143/pack_v56_output.txt`). The checked files of the other 65 programs and of Sudoku were taken from pack v55.
- `verify/round143/compare_downloads.py` opened the finished zip and compared it with the repository again, 73 of 73, with the seven checked zips, and with pack v55: seven programs are new, and the other 65 and Sudoku did not change.
- The seven new files were taken out of the finished zip and put on a factory-clean Virtual Calculator. Each ran from the Program Catalog with no Check, and showed its opening page and, after one key, its first working page (`verify/round143/vc/`, 14 pictures).

**Not tried on a G1 or a G2** as this pack. None of the seven new programs has run on a real HP Prime, an iPhone or an iPad.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], SAID, rows)
# this round's README: its table of results takes the tallies read above (each mark stands once, or not at all on a second run)
RM = read(R + 'README.md')
for mark, text in (('@SUITE@', '%d tests, %s checks, 0 failed' % (SUITE_TESTS, format(SUITE_CHECKS, ','))), ('@LOADER@', '%d PASS, 0 FAIL' % LOADER),
                   ('@CABLE@', '%d PASS, 0 FAIL' % CABLE), ('@CORE@', '%d PASS, 0 FAIL' % CORE), ('@DATA@', '%d PASS, 0 FAIL' % DATA),
                   ('@A11Y@', '%d PASS, 0 FAIL' % A11Y), ('@COMPARE@', '%d PASS, 0 FAIL' % COMPARE), ('@CURRENT@', CURRENT)):
    if RM.count(mark) > 1:
        sys.exit('make_docs: README.md has %s more than once' % mark)
    RM = RM.replace(mark, text)
if DRY:
    sys.exit('make_docs --dry: every old text was found (%d changes in %d files); nothing written' % (len(EDITS) + 1 + len(NEW), len(done)))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v56_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d changes in %d files, and docs/changes/StarterPack_v56_NOTES.md' % (len(EDITS) + 1 + len(NEW), len(done)))
