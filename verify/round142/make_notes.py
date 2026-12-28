#!/usr/bin/env python3
"""make_notes.py [--dry]: the three change notes of round 142 in docs/changes (Norm3 beta ver08, EpiStats beta ver11,
AnovaLab beta ver12).  From edits.json (what changed, in words), built.json (every drawn text that is new, measured in
the calculator's letter widths), checks.json (the counts of the saved tests), pictures.json (what the photographs of
the Virtual Calculator show) and the saved outputs of this round's checks, each of which must end as this script says
it does.  A second run changes nothing."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
T = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()
B, E, PIC = J('built.json'), J('edits.json'), J('pictures.json')['programs']
C = J('checks.json') if os.path.exists(os.path.join(HERE, 'checks.json')) or not DRY else dict(suite_tests=0, suite_checks=0, suite_failed=0, tests={})
assert not C['suite_failed'], 'the saved tests have failures'
W = E['line']; E = E['programs']; made = []
HC, ST, RU, RP = T('home_call_check_output.txt'), T('static_checks_output.txt'), T('random_use_output.txt'), T('read_pictures_output.txt')
assert HC.strip().endswith('15 checks, 0 failed') and RP.strip().endswith('9 checks, 0 failed')
assert ST.strip().endswith('3 programs; 0 with a difference or a tool that did not run')
assert '5 of 5 starts: the new file and the old one end their 60 sessions the same way.' in RU
assert '"Teaching aid only. Not validated" (203 dots) / "for clinical, forensic or legal use." (210 dots)' in HC


def has(text, *parts):
    "each part must stand in the saved output: a sentence of a note is only as good as the line it rests on"
    for p in parts:
        assert p in text, p
    return True


GEMINI = ('On 28 December 2026 Gemini, who arbitrates between the project\'s assistants, recorded Roger\'s decision in the project\'s work log: '
          '"Add the approved opening warning (\\"' + W + '\\") even when called directly from Home with arguments."').replace('\\"', '"')
BOX = ('The box holds the line in two rows, "Teaching aid only. Not validated" and "for clinical, forensic or legal use.", 203 and 210 '
       'pixels wide in the calculator\'s letter widths; a row of a message box holds 225, and a box shows five rows.')


def code(s):
    return '`' + s.strip().replace('`', "'").replace('|', '\\|') + '`'


def table(b):
    rows = ['| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |', '|---|---|---|---|---|---|']
    for t in b['texts']:
        rows.append('| %s | %d | %d | %d | %d | up to %d |' % (code(t['text']), t['font'], t['x'], t['pixels'], t['ends_at'], t['x'] + t['room']))
    return '\n'.join(rows)


def tests(name):
    return ['- `%s`: %d checks, 0 failed.' % t for t in sorted(C['tests'].items()) if os.path.basename(t[0]) == 'test_%s.py' % name]


def common(name, stem, v):
    m = re.search(r'^%s .*\n.*\n    the same findings in both: (\w+)' % re.escape(stem), ST, re.M); assert m and m[1] == 'yes', stem
    return ['- Every saved test: %d tests, %s checks, 0 failed (`verify/round142/all_tests_output.txt`).' % (C['suite_tests'], format(C['suite_checks'], ',')),
            '- `verify/round142/opening_check.py`: the first screen of each of the 65 programs still carries the approved line in full, and each of the two calls with numbers opens with one message box that holds it (`opening_check_output.txt`).',
            '- The gate, the case scan and the screen-text check give this file what they gave beta ver%02d (`verify/round142/static_checks_output.txt`).' % (v - 1)]


def put(path, text):
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text and not DRY: open(path, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


HEAD = '''# %s: changes (28 December 2026)

Round 142: %s. Everything in the note of beta ver%02d still holds, except where a line here says otherwise. `python3 verify/round142/build.py` builds this version from beta ver%02d; `verify/round142/edits.json` holds every changed line.
'''
NOT = '**Not tried on a G1 or a G2.**'

# ---- Norm3 beta ver08
has(HC, '30 sessions with numbers (6 calls, 5 runs of keys): the new version opens with one box that holds the line, the old with none; pictures, pages and the sentence that comes back are the same',
    'three zeros (Run in the Program Catalog): no box; the first page carries the line; the same in both', '7 calls that are refused: the sentence comes back, no box, no picture, as before',
    'it shows its title, the nine approved lines in their order, and "Any key or tap = Help pages"', 'each line ends inside the page (its frame is at dot 315): the widest ends at dot 261',
    'Help opens with the page "Help: reading the result" in both versions')
has(RU, 'Norm3_beta_ver08.txt, started as Norm3(0,0,0)  (new)\n  Norm3(0,0,0): 60 runs, 120 events each\n  OK       60\nNorm3_beta_ver07.txt  (old)\n  -> the same, line for line',
    'Norm3_beta_ver08.txt, started as Norm3(100,15,115)  (new)\n  Norm3(100,15,115): 60 runs, 120 events each\n  OK       60\nNorm3_beta_ver07.txt  (old)\n  -> the same, line for line')
has(RP, 'the page at x0 = 124 is the page at x0 = 115, dot for dot', 'each row ends within 4 dots of where the PC runner\'s letter widths put it, and none past dot 306 (the frame is at dot 315)',
    '(170, 205, 255) (light blue) and right of it (255, 235, 235) (light red)', "Norm3's box: its black frame runs from dot (50, 100) to (267, 136), so the box is 218 dots wide and 37 high")
b = B['Norm3']; stem = 'Norm3_beta_ver08'; assert b['file'].endswith(stem + '.txt') and len(b['texts']) == 9 and PIC['Norm3']['check'] == 'No errors in the program' and not PIC['Norm3']['faults']
norm3 = (HEAD % (stem, 'the warning on a call from Home, and new words on the first page of Help', 7, 7)) + '''
## Why

- **The warning.** Round 141 put the same warning on every program's first screen: "%s" `Norm3(100,15,115)`, typed in Home with its three numbers, goes straight to the picture. It shows no first screen, and so it showed no warning. %s
- **The page of Help.** On 25 December 2026 ChatGPT, who writes the project's prose, posted nine approved lines for the page "Help: reading the result" in the work log, with these instructions: "Keep the existing title and navigation. Test the default, change the dividing value, reopen Help and check the colors and line widths on the Virtual Calculator."

## What changed

1. **A call with numbers opens with the warning in a message box.** `Norm3(100,15,115)` in Home: the numbers are looked at first, as before; if they are accepted, a message box says "%s", one key closes it, and the picture follows as it always did. %s
   - A call that is refused (a standard deviation of 0 or less, for example) gives its sentence back to Home as before, with no box and no picture.
   - A start with three zeros, which is what Run in the Program Catalog sends when nothing is typed, still opens with the page "try this first". That page carries the line, so no box comes.
   - The box comes once for each call: the menu, Help and a change of x₀ do not bring it back.
2. **The first page of Help ("Help: reading the result") has ChatGPT's nine lines.** Its title and its last line, "Any key or tap = Help pages", are as they were. The nine lines that stood there before are gone (`verify/round142/home_call_check_output.txt` prints them).

Every text that is new, measured in the calculator's letter widths (the screen is 320 pixels wide; the page's frame is at 315):

%s

No calculation, key, picture or value that comes back to Home was changed. The page "try this first" and Help's pages 1/2 and 2/2 were not changed.

## One thing for the writer of the page to look at

The page says "Red shows the share of scores above x₀. Blue shows the share at or below x₀." In the picture the area at or below x₀ is light blue, (170, 205, 255), and the area above it is a pale pink, (255, 235, 235), with a red line at x₀; the two boxes at the top that hold P(X ≤ x₀) and P(X > x₀) are filled with the same two colours, the first in a blue frame and the second in a red one. Page 1/2 of Help says "Blue = P(X ≤ x₀), light red = P(X > x₀)." The words are ChatGPT's and were put in as approved; whether "Red" should read "Light red" is ChatGPT's to say. It is in the round's README and in the work log.

## Checks

- `verify/round142/home_call_check.py` (the PC runner, this file beside beta ver07): in 30 sessions that start with numbers (6 calls, 5 runs of keys each) this version opens with one box that holds the line and beta ver07 with none, and the pictures, the pages and the sentence that comes back are the same; a start with three zeros shows no box, and its first page carries the line; 7 refused calls give their sentence back with no box and no picture. Help opens with the page in both versions; the page shows its title, the nine lines in their order and its last line; the widest line ends at pixel 261; nothing lies on another text or runs past an edge (`home_call_check_output.txt`: 15 checks, 0 failed).
%s
%s
- Random use, 60 sessions of 120 keys and taps from each of two starts, `Norm3(0,0,0)` and `Norm3(100,15,115)`: all 120 sessions end well, and this file and beta ver07 end every one the same way (`verify/round142/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then `Norm3(100,15,115)` was typed in Home: the box with the line in two rows, the picture, the menu, the first page of Help with the nine lines; x₀ was moved from 115 to 124 with the + key and Help opened again, and the page is the same, dot for dot; Esc, and Home shows the sentence that comes back. `verify/round142/read_pictures.py` measures the photographs: each of the page's rows ends within one dot of where the letter widths put it, the last at dot 260 (`verify/round142/calculator_check.md`, `read_pictures_output.txt`, eight pictures in `verify/round142/calculator/`). %s
''' % (W, GEMINI, W, BOX, table(b), '\n'.join(tests('Norm3')), '\n'.join(common('Norm3', stem, 8)), NOT)

# ---- EpiStats beta ver11
has(HC, '18 sessions with counts (6 tables, 3 runs of keys): the new version opens with one box that holds the line, the old with none; every page and the value that comes back are the same',
    '5 calls that are refused: the refusal alone in its box, -1 comes back, as before', 'EpiStats itself: no box; its first page carries the line; the same pages in both')
has(RU, 'EpiStats_beta_ver11.txt, started as EpiStats()  (new)\n  EpiStats(): 60 runs, 120 events each\n  OK       56\n  HARNESS  4', 'EpiStats_beta_ver10.txt  (old)\n  -> the same, line for line',
    'EpiStats_beta_ver11.txt, started as EpiStats2x2(20,80,10,90)  (new)\n  EpiStats2x2(20,80,10,90): 60 runs, 120 events each\n  OK       60')
has(RP, "EpiStats2x2's box is the same picture there, dot for dot")
b = B['EpiStats']; stem = 'EpiStats_beta_ver11'; assert b['file'].endswith(stem + '.txt') and not b['texts'] and PIC['EpiStats']['check'] == 'No errors in the program' and not PIC['EpiStats']['faults']
epi = (HEAD % (stem, 'the warning on a call from Home', 10, 10)) + '''
## Why

Round 141 put the same warning on every program's first screen: "%s" `EpiStats2x2(20,80,10,90)`, typed in Home with its four counts, goes straight to the results. It shows no first screen, and so it showed no warning. %s

## What changed

**A call with counts opens with the warning in a message box.** `EpiStats2x2(20,80,10,90)` in Home: the four counts are looked at first, as before; if they are accepted, a message box says "%s", one key closes it, and the seven pages of results follow as they always did. %s

- A call that is refused (something that is not a number, a count above 100,000 or below 0, a count that is not a whole number, four zeros) shows its refusal in a box and gives -1 back to Home, as before, with no second box.
- `EpiStats` itself, started from the Program Catalog or typed without counts, still opens with the page "try this first". That page carries the line, so no box comes.
- The box comes once for each call.

No calculation, key, page or value that comes back to Home was changed, and no text that the program draws on its pages.

## Checks

- `verify/round142/home_call_check.py` (the PC runner, this file beside beta ver10): in 18 sessions that start with counts (6 tables, 3 runs of keys each) this version opens with one box that holds the line and beta ver10 with none, and every page and the value that comes back are the same; 5 refused calls show the refusal alone and give -1 back; `EpiStats` itself shows no box, and its first page carries the line (`home_call_check_output.txt`: 15 checks, 0 failed).
%s
%s
- Random use, 60 sessions of 120 keys and taps from each of two starts. From `EpiStats2x2(20,80,10,90)` all 60 end well. From `EpiStats()` 56 end well and 4 stop where the PC runner cannot go on (the program asks the calculator's CAS for a value, and the runner on this PC has no CAS); beta ver10 stops in the same 4 sessions at the same places. This file and beta ver10 end all 120 sessions the same way (`verify/round142/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then `EpiStats2x2(20,80,10,90)` was typed in Home: the box with the line in two rows, which is the same picture as Norm3's box, dot for dot; page 1 of 7 with a = 20, b = 80, c = 10, d = 90, RR = 2.000 and OR = 2.250; pages 2 and 3; Esc, and Home shows the value that comes back, 7.34275898972E-2 (`verify/round142/calculator_check.md`, `read_pictures_output.txt`, five pictures in `verify/round142/calculator/`). %s
''' % (W, GEMINI, W, BOX, '\n'.join(tests('EpiStats')), '\n'.join(common('EpiStats', stem, 11)), NOT)

# ---- AnovaLab beta ver12
has(HC, 'the screens differ in the third sentence alone', '"When the table opens, tap Dots to compare" at (10, 62), 198 dots, ends at dot 208; "the insect counts for the six sprays." at (10, 74), 163 dots, ends at dot 173',
    'Load a preset, Insect sprays (6): the table opens; a tap on Dots shows the dots of the six sprays')
has(RU, 'AnovaLab_beta_ver12.txt, started as AnovaLab()  (new)\n  AnovaLab(): 60 runs, 120 events each\n  OK       60\nAnovaLab_beta_ver11.txt  (old)\n  -> the same, line for line')
has(RP, 'four rows of text above the red box; the third and fourth end at dots 207 and 171 (208 and 173 by the PC runner\'s widths)')
b = B['AnovaLab']; stem = 'AnovaLab_beta_ver12'; assert b['file'].endswith(stem + '.txt') and len(b['texts']) == 2 and PIC['AnovaLab']['check'] == 'No errors in the program' and not PIC['AnovaLab']['faults']
anova = (HEAD % (stem, 'the last sentence of the first activity', 11, 11)) + '''
## Why

The first screen sends a student to the preset "Insect sprays (6)" and then said: "On the one-way ANOVA plot, compare counts for the six sprays." The preset opens at the table, and the picture of the six sprays' counts is behind the soft key Dots. On 25 December 2026 ChatGPT, who writes the project's prose, posted the new sentence in the project's work log: "AnovaLab opening, final sentence of the first activity in ver10: “When the table opens, tap Dots to compare the insect counts for the six sprays.” Keep the first two sentences. Recheck the fit and confirm the preset opens at Table."

## What changed

The first screen's third sentence reads "When the table opens, tap Dots to compare the insect counts for the six sprays.", in two lines. The first two sentences, the red box with the warning under them and the rest of the screen are as they were.

Every text that is new, measured in the calculator's letter widths (the screen is 320 pixels wide):

%s

The second line stands 12 pixels under the first, at y = 74, and the red box begins at y = 124, where it was. No calculation, key or other page was changed.

## Checks

- `verify/round142/home_call_check.py` (the PC runner, this file beside beta ver11): the two first screens differ in the third sentence alone; the two new lines end at pixels 208 and 173; nothing on the screen lies on another text or runs past an edge; "Load a preset", then "Insect sprays (6)", opens the table, and a tap on Dots shows the dots of the six sprays (`home_call_check_output.txt`: 15 checks, 0 failed).
%s
%s
- Random use, 60 sessions of 120 keys and taps: all 60 end well, and this file and beta ver11 end every one the same way (`verify/round142/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then the program was run: the first screen with the two new lines above the red box; the main menu; "Load a preset"; "Insect sprays (6)" opens "One-way ANOVA: N = 72, k = 6", the table, with the soft keys Table, Checks, Pairs, Dots, F and More; a tap on Dots shows "Dots: Insect counts by spray". So the preset opens at the table, as the sentence says. In the photograph the two lines end at dots 207 and 171 (`verify/round142/calculator_check.md`, `read_pictures_output.txt`, five pictures in `verify/round142/calculator/`). %s
''' % (table(b), '\n'.join(tests('AnovaLab')), '\n'.join(common('AnovaLab', stem, 12)), NOT)

for stem, text in (('Norm3_beta_ver08', norm3), ('EpiStats_beta_ver11', epi), ('AnovaLab_beta_ver12', anova)):
    if put(os.path.join(REPO, 'docs', 'changes', stem + '_CHANGES.md'), text): made.append(stem)
print(len(made), 'written' if not DRY else 'would be written', 'of 3')
