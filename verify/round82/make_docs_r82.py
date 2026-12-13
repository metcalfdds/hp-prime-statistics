#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r82.py -- round 82 (13 Dec 2026): the two change notes, the round's README and record of the Virtual
Calculator, and the places of four documents that name ChaosLab and LorenzLab.  Every count is read from the round's own
records, and each edit of a document is an exact replacement that must match once.  It runs after round 81's
make_docs_r81.py, because two of its anchors in CLAUDE.md are texts that that script writes.

    python3 verify/round82/make_docs_r82.py [--dry]
"""
import difflib, io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import make_round82 as B  # noqa: E402
os.chdir(ROOT)
DRY = '--dry' in sys.argv
R82_COMMIT = '3caa252'      # round 82, part 1: the two programs as this round made them
WROTE = []


def rd(p): return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    WROTE.append(p)
    if not DRY:
        io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        sys.exit('make_docs_r82: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


def last(p): return rd(p).strip().split('\n')[-1].strip()


# ---- the round's records ----
V82 = rd('verify/verify_round82_v1_output.txt')
m = re.search(r'(\d+) checks, 0 failed', last('verify/verify_round82_v1_output.txt'))
if not m: sys.exit('make_docs_r82: verify_round82_v1_output.txt does not end "N checks, 0 failed"')
N82 = int(m.group(1))
OWN, MONKEY, T4, T3, CHECK, NOTDRAWN = {}, {}, {}, {}, {}, {}
CHK = rd('verify/round82/check_log.txt')
for n in B.PROGRAMS:
    new = B.PROGRAMS[n][1]
    m = re.match(r'(\d+) checks, 0 failed', last('verify/verify_%s_output.txt' % new))
    if not m: sys.exit('make_docs_r82: verify_%s_output.txt does not end "N checks, 0 failed"' % new)
    OWN[n] = int(m.group(1))
    mk = rd('verify/round82/monkey_%s.txt' % new)
    m = re.search(r'(\d+) runs, (\d+) events each', mk); k = re.search(r'^\s*OK\s+(\d+)\s*$', mk, re.M)
    bad = [l for l in mk.split('\n') if re.match(r'\s*(ERROR|STATE|HANG|FAIL|CRASH|TIMEOUT)\b', l)]
    if not (m and k and m.group(1) == k.group(1) and not bad): sys.exit('make_docs_r82: the monkey test of %s did not end all OK: %s' % (new, bad[:2]))
    MONKEY[n] = int(m.group(1))
    m = re.search(r'%s: (\d+) seeds in \d+ s; (\d+) the same in both, (\d+) not; (\d+) stopped \(the same in both\); (\d+) ended by the 60-second clock '
                  r'\(not compared\); (\d+) of the (\d+) changed texts were drawn' % n, V82)
    if not m or int(m.group(3)): sys.exit('make_docs_r82: no clean T4 line for %s' % n)
    T4[n] = [int(x) for x in m.groups()]
    i = V82.index(m.group(0)); blk = V82[i:V82.index('  PASS  %s: every seed' % n, i)]
    NOTDRAWN[n] = [l.split('not drawn by these runs:')[1].strip() for l in blk.split('\n') if 'not drawn by these runs:' in l]
    m = re.search(r'%s: (\d+) new lines measured at their widest, each inside its room; the least room left is (\d+) pixels' % n, V82)
    T3[n] = (int(m.group(1)), int(m.group(2)))
    m = re.search(r'^%s \| editor title [^\n]*\| box \'[^\']*No errors in the program\' \| (\d\d:\d\d)' % re.escape(new), CHK, re.M)
    if not m: sys.exit('make_docs_r82: no Check of %s in check_log.txt' % new)
    CHECK[n] = m.group(1)
    g = rd('verify/round82/gate_%s.txt' % new)
    if 'RESULT: PASS' not in g or '1. hp-prime-kit lint: 0 error(s)' not in g: sys.exit('make_docs_r82: the gate of %s' % new)
OTHERS = {}
for f in ('FieldLab_beta_ver01', 'TrussLab_beta_ver01', 'MandelLab_beta_ver01', 'SpatterLab_beta_ver02'):
    m = re.match(r'(\d+) checks, 0 failed', last('verify/verify_%s_output.txt' % f))
    if not m: sys.exit('make_docs_r82: verify_%s_output.txt does not end "N checks, 0 failed"' % f)
    OTHERS[f] = int(m.group(1))
CAPS = sorted(x for x in os.listdir('verify/round82/vc') if x.endswith('.png'))
SEEDS = sum(T4[n][0] for n in T4); SAME = sum(T4[n][1] for n in T4); CLOCK = sum(T4[n][4] for n in T4)

WHY = ('Round 82 of 13 December 2026. Round 81, the same day, gave the book\'s words to the screens of the 48 programs of the main set that said "chance" or '
       '"share" (Roger, of the book, 12 December 2026: "I don\'t like the use of the word "share" instead of "proportion"" and "I don\'t like the reference to '
       '"chances" instead of probability"; of the programs, 13 December 2026, 07:40: "Well,change the wording in the programs"). Two showcase programs said the '
       'same two words, ChaosLab and LorenzLab, and this round changes them in the same way: "probability" for the chance of something, a plain statement of '
       'what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header (its title line, the '
       'two lines that name the verify script, and a new entry): no number, no formula, no key and no layout.')
BOOK = {
  'ChaosLab': 'The fourth soft key of the game\'s page reads "Bars" (it was "Shares"); on the page of bars it reads "Game", as before. The menu\'s second item '
              'reads "Probabilities: load corner A", and "Probabilities: make equal" once corner A is loaded (they were "Chances: load corner A" and "Chances: make '
              'them equal"), in the same place. Help page 3 is titled "Probability and the long run".',
  'LorenzLab': 'Help page 3 is titled "A forecast is a probability" (it was "A forecast is a chance").',
}
LOOK = {
  'ChaosLab': 'It was then run there from the Program Catalog (the highlight on its name, then Run), and each changed place was looked at: the opening page; the band '
              'after Step ("Move 1: corner A came up.  Its probability was 1/3."); the soft key "Bars" and the page of bars ("1,001 points.  Bars show proportions; '
              'black lines, probabilities."); the menu with "Probabilities: load corner A" and, after loading, "Probabilities: make equal"; the band with corner A '
              'loaded ("Triangle: 1,000 points.  Corner A has the probability 1/2."); a step of the fern ("Its probability was 0.85."); the two refusals of the '
              'loading, by the fern and by the square with no corner twice; help pages 1, 3, 4 and 5; and the box with the returned line. Every text showed whole '
              '(`verify/round82/vc_record_r82.txt`, with the captures in `verify/round82/vc/`).',
  'LorenzLab': 'It was then run there from the Program Catalog (the highlight on its name, then Run), and each changed place was looked at: the opening page, help '
               'page 1, help page 3 and the box with the returned line. Every text showed whole (`verify/round82/vc_record_r82.txt`, with the captures in '
               '`verify/round82/vc/`).',
}
SEE = {
  'ChaosLab': ['the opening page says "beta ver02" and "A point jumps toward a corner drawn at random, again and"',
               'soft key Step: the band says "Move 1: corner ... came up.  Its probability was 1/3."',
               'soft key +1,000, then soft key Bars: the band says "1,001 points.  Bars show proportions; black lines, probabilities.", and the fourth soft key reads "Game"',
               'soft key Menu: the second item reads "Probabilities: load corner A"',
               'soft key Help, to page 3: "ChaosLab help 3/5: Probability and the long run"'],
  'LorenzLab': ['the opening page says "beta ver02" and "Three short rules with nothing random in them move a point,"',
                'soft key Help: page 1 says "Nothing in the rules is random."',
                'two pages on: "LorenzLab help 3/5: A forecast is a probability", with "the probability of rain is 70 percent."'],
}


def note(name):
    old, new, where, reps, what, fit, box = B.PROGRAMS[name]
    a = B.old_source(old).split('\n')
    pn = '%s/%s.txt' % (B.SHOW, new)
    if os.path.exists(pn):
        b = rd(pn).split('\n')
    else:                                # a later version took the file's place the same day (round 83: ChaosLab beta ver03): read it from round 82's commit
        import subprocess
        b = subprocess.run(['git', 'show', '%s:%s' % (R82_COMMIT, pn)], capture_output=True).stdout.decode('utf-8').split('\n')
        assert len(b) > 100, pn
    items = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        if tag == 'insert':
            items.append('**The header\'s history** (lines %d to %d): a new entry, round 82\'s, which says what changed and why.' % (j1 + 1, j2)); continue
        ol, nl = a[i1:i2], b[j1:j2]
        for k in range(max(len(ol), len(nl))):
            o = ol[k].strip() if k < len(ol) else ''; n_ = nl[k].strip() if k < len(nl) else ''
            if o == n_: continue
            kind = 'The title line' if n_.startswith('// ') and ' - beta ver' in n_ else 'Line'
            items.append('**%s %s**: `%s` became `%s`.' % (kind, '{:,}'.format(j1 + k + 1), o.replace('`', "'"), n_.replace('`', "'")))
    seeds, same, notsame, stopped, clock, drawn, changed = T4[name]
    L = ['# %s: changes (13 December 2026)\n' % new, WHY + '\n', what + '\n', '## What changed\n']
    L += ['%d. %s' % (i, it) for i, it in enumerate(items, 1)]
    L.append('\nNo other line changed. The file has %s lines (%s had %s). Where a line grew, the words at its end moved to the next line, so that every line stays inside '
             'the room of its place; no paragraph gained or lost a line.\n' % ('{:,}'.format(len(b) - 1), old, '{:,}'.format(len(a) - 1)))
    L.append('## For the book\n')
    L.append(BOOK[name] + ' No menu item, soft key or page moved, and no number on any page changed. A picture of a changed page needs a new capture.\n')
    L.append('## Checks\n')
    L.append('- `verify/verify_round82_v1.py`, which is round 81\'s check written again for the two showcase programs by `verify/round82/make_verify_round82.py` (its output '
             'is beside it: %d checks, 0 failed). For %s: the file is `verify/round82/make_round82.py`\'s build of %s as main had it, read back it is that file, and every '
             'line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); the gate passed, '
             '`tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/fleet_names_v2.py` finds nothing in `programs/` and `extras/showcase/` '
             'together, `tools/screen_text_v1.py` passes, and no text on a screen of any showcase program says "chance" or "share" (T2); %d new lines were measured at their '
             'widest, each inside the room of its place, with %d pixels left at the least (T3); and %d runs of the same random keys on the old file and on the new one drew '
             'the same texts at the same places, opened the same menus and forms, showed the same soft keys, returned the same line and left the same Home variable, once '
             'the new words are read back as the old ones (T4)%s.'
             % (N82, name, old, T3[name][0], T3[name][1], same, (' (%d more runs were ended by the 60-second clock of the computer and were not compared)' % clock) if clock else ''))
    L.append('- `verify/verify_%s.py` (its output is beside it): %d checks, 0 failed, the checked file included. It was written from beta ver01\'s script by '
             '`verify/round82/make_verify_ver02.py`, which changed the names and the words that the script expects on the screen, so it checks on beta ver02 what round '
             '%s checked on beta ver01: the source, the arithmetic against a replica in Python, whole runs with every key, tap, menu item and refusal, the work of the '
             'longest jobs, and the layout.' % (new, OWN[name], '77' if name == 'ChaosLab' else '78'))
    L.append('- The monkey test (`verify/round82/monkey_%s.txt`): %s runs of random keys, %s OK.%s' % (new, '{:,}'.format(MONKEY[name]), '{:,}'.format(MONKEY[name]),
             ' That run allowed 60 seconds for one run of the keys. A first run, with the usual 20 seconds and with other jobs on the same two processors, ended 991 OK '
             'and 9 that did not end in time (`monkey_LorenzLab_beta_ver02_first_run.txt`); one of the nine, run again alone with its seed, ended OK in 17 seconds. '
             'LorenzLab\'s longest runs take 16 to 18 seconds on this computer when nothing else runs, so 20 seconds leave them no room.' if name == 'LorenzLab' else ''))
    L.append('- `tools/ppl_gate_v1e.py` (`verify/round82/gate_%s.txt`): PASS, the kit\'s lint 0 errors.' % new)
    L.append('- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at %s under the name %s: '
             '"No errors in the program". That Checked file was collected before anything ran (`extras/showcase/%s_checked.zip`). %s' % (CHECK[name], new, new, LOOK[name]))
    L.append('\n## On a G1 or a G2\n')
    L.append('Not yet on a G1 or a G2. The check, which takes a minute or two:\n')
    L.append('1. Put `%s.hpprgm` on the calculator (the file from `extras/showcase/%s_checked.zip`, with the Connectivity Kit), and take %s off first if it is there, '
             'because two copies share one pool of routine names.' % (new, new, old))
    L.append('2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.')
    L += ['%d. Look: %s.' % (i, t) for i, t in enumerate(SEE[name], 3)]
    L.append('\n## Unresolved\n')
    L.append('- Not yet on a G1 or a G2.')
    if NOTDRAWN[name]:
        L.append('- The %d runs of the same keys did not draw %d of the %d changed texts (%s); the program\'s own verify script drives each of those places and expects the '
                 'new words there, and the tour on the Virtual Calculator showed them.' % (seeds, len(NOTDRAWN[name]), changed, '; '.join('"%s"' % t for t in NOTDRAWN[name])))
    L.append('- The comments of the file keep their wording, as in round 81, so the header\'s account of the program still says "chance" and "share" in places.')
    if name == 'ChaosLab':
        L.append('- **Seen on the page of bars, and not a matter of words:** a bar\'s percent stands 13 pixels above the top of its bar, and the black line at the '
                 'corner\'s probability is drawn after it, so when a bar ends a little under its black line the line runs through the percent. On the tour the '
                 'third bar stood at 31.5%, under its line at 33.3%, and the line cut through "31.5%" (`verify/round82/vc/chaos_bars.png`). The code of that page '
                 'is beta ver01\'s, line for line, so beta ver01 does the same. Mending it moves a label, which is a change of layout and not of words, so it is '
                 'left for the next version, with its own checks.')
    wr('docs/changes/%s_CHANGES.md' % new, '\n'.join(L) + '\n')
    return len(items)


PLACES = sum(note(n) for n in B.PROGRAMS)

# ---- the record of the Virtual Calculator ----
wr('verify/round82/vc_record_r82.txt', '''Round 82: ChaosLab and LorenzLab beta ver02, with new words on their screens, on the cloud Virtual Calculator (HP Prime Virtual
Calculator 2.4.2, build 2026-09-09, under Wine), 13 December 2026

Before: the two new files were written as .hpprgm by hp-prime-kit (each reads back) and copied into Documents\\HP Prime\\Calculators\\Prime
while the calculator was closed; ChaosLab_beta_ver01 and LorenzLab_beta_ver01 were moved out of that folder first.

%s, %s  Program Catalog, Edit, Check (tools/vc_cloud_v2/check_all.py; check_log.txt): "No errors in the program" for ChaosLab_beta_ver02 and
       for LorenzLab_beta_ver02.  Nothing was run.
11:12  Calculator > Exit; the two Checked files collected before anything was run (make_checked_zip.py: each holds its program's
       source and a compiled block; the zips are beside the programs in extras/showcase/).

11:14 to 11:18  The tour (vc_tour.py; its log, with the text that OCR read at every step, is vc_tour_output.txt), each program from the
       Program Catalog with the highlight on its labeled name, then Run.  The captures are in vc/.  What each showed, every text whole:
  chaos_welcome        ChaosLab's opening page: "beta ver02"; "A point jumps toward a corner drawn at random, again and again, and every
                       place where it lands is marked."; "Each corner is chosen at random, and still a pattern appears."
  chaos_first          The game's page before a move; the fourth soft key reads "Bars".
  chaos_step           Soft key Step: the band "Move 1: corner A came up.  Its probability was 1/3."
  chaos_1001           Soft key +1,000: "Triangle: 1,001 points.  A finger drags a corner."
  chaos_bars           Soft key Bars: the band "1,001 points.  Bars show proportions; black lines, probabilities."; three bars, 32.6%%, 36.0%%
                       and 31.5%%, each with its black line at 1/3; the fourth soft key reads "Game".  SEEN, AND NOT A MATTER OF WORDS: the
                       black line of the third bar runs through that bar's percent, "31.5%%", because the percent stands above the top of
                       its bar and the bar ends a little under the line.  The code of this page is beta ver01's, line for line.  Left for
                       the next version (the change note's "Unresolved").
  chaos_menu           Soft key Menu: the second item reads "Probabilities: load corner A", whole in the menu's box.
  chaos_loaded         That item, then +1,000: the band "Triangle: 1,000 points.  Corner A has the probability 1/2.", and more points near A.
  chaos_menu2          Menu again: the second item reads "Probabilities: make equal".
  chaos_fern_step      Rule, Fern, Step: the band "Move 1: rule 2 of the fern came up.  Its probability was 0.85."
  chaos_note_fern      Menu, item 2, on the fern: "The fern's moves keep their own probabilities, so nothing changed."
  chaos_note_norepeat  Rule, Square with no corner twice, then Menu, item 2: "With no corner twice, probabilities stay equal, so nothing changed."
  chaos_help1 to 5     The five help pages.  Page 1: "Every corner is chosen at random, and still a pattern appears."  Page 3, "ChaosLab help 3/5:
                       Probability and the long run": "Each corner of the triangle has the probability 1/3. After a few moves the proportions of
                       the three corners are uneven, and after thousands of moves each is close to 1/3. Soft key Bars shows the proportions as
                       bars, with a line at each probability."; "Menu, Probabilities: load corner A gives A the probability 1/2."; "A random draw
                       decides how often a place is visited, and the rule decides which places can be visited."  Page 4: "The probabilities are
                       0.01, 0.85, 0.07 and 0.07. The move with probability 0.85 covers most of the fern ... With equal probabilities, a quarter of
                       the points would land on the stem".  Page 5: "A corner is drawn with RANDINT when the probabilities are equal, and with
                       RANDOM and their running sums when not."
  chaoslab_returned    Esc: the returned line "ChaosLab: Square, no corner twice, 0 points; see KG_VALS", whole in the box.
  lorenz_welcome       LorenzLab's opening page: "beta ver02"; "Three short rules with nothing random in them move a point, and the point draws
                       two wings."; "... it is why a forecast is given as a probability. Tap the picture to start the paths where you touch."
  lorenz_first         The first page of the wings.
  lorenz_help1 to 3    Help page 1: "Nothing in the rules is random."  Page 3, "LorenzLab help 3/5: A forecast is a probability": "From then on
                       the only honest forecast is a probability: the proportion of the 20 points on each wing. Weather services run many
                       forecasts from starts that differ a little, and when 7 in 10 of the runs have rain, the probability of rain is 70
                       percent."; "So probability can come from rules with nothing random in them, when a small error at the start grows."
  lorenzlab_returned   Esc: the returned line "LorenzLab: twins at time 0.0, gap 0.0010; see ZX_VALS", whole in the box.
11:19  Calculator > Exit.

The calculator's random numbers are its own, so the corner of move 1, the bars' percents and the fern's first rule are what this run
drew; the words are what the round changed.  Nothing here ran on a G1 or a G2.
''' % (CHECK['ChaosLab'], CHECK['LorenzLab']))

# ---- the round's README ----
wr('verify/round82/README.md', '''# Round 82: "probability" and "proportion" on the screens of two showcase programs (13 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Round 81, the same day, changed the words on the screens of the 48 programs of the main set that said "chance" or "share" (Roger, 12 and 13 December 2026: "I don't like the use of the word "share" instead of "proportion"", "I don't like the reference to "chances" instead of probability", "Well,change the wording in the programs"). Round 81's check reads `programs/`. Two showcase programs in `extras/showcase/` said the same two words: ChaosLab (the chaos game) and LorenzLab (the Lorenz attractor). This round changes them in the same way, so that no program of the repository says either word on a screen. ChaosLab and LorenzLab are beta ver02 now. The other four showcase programs and the bonus, Sudoku, never said the words.

Only text inside quotation marks changed, and each header's title line, its two lines that name the verify script, and a new entry of its history. No number, formula, key or layout changed. That is %d changed places in the two files.

| Program | What its screens say now |
| --- | --- |
| ChaosLab beta ver02 | %s |
| LorenzLab beta ver02 | %s |

## The files

| File | What it is |
| --- | --- |
| `make_round82.py` | the build: each new file from its file on `main` by exact, counted replacements, with every new line measured in the room of its place (a band of 312 pixels, a help line of 296, a line of the opening page of 292, a menu item of 30 characters, a soft key of 50 pixels) |
| `gate_ChaosLab_beta_ver02.txt`, `gate_LorenzLab_beta_ver02.txt` | the gate: PASS, the kit's lint 0 errors |
| `make_verify_round82.py`, `../verify_round82_v1.py`, `../verify_round82_v1_output.txt`, `verify_record.json` | round 81's check written again for the two programs, and its output: %d checks, 0 failed |
| `make_verify_ver02.py`, `make_verify_ver02_output.txt`, `../verify_ChaosLab_beta_ver02.py`, `../verify_LorenzLab_beta_ver02.py` and their outputs | each program's own verify script, written from beta ver01's by changing the names and the words that it expects on the screen: %d and %d checks, 0 failed |
| `monkey_ChaosLab_beta_ver02.txt`, `monkey_LorenzLab_beta_ver02.txt`, `monkey_LorenzLab_beta_ver02_first_run.txt` | the monkey test: %s runs each, all OK. LorenzLab's run allowed 60 seconds for one run of the keys: its first run, with the usual 20 seconds while other jobs shared the two processors, ended 991 OK and 9 not in time, and one of the nine, run again alone, ended OK in 17 seconds |
| `check_log.txt`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the Check of each on the Virtual Calculator, and the zips of the Checked files, which are beside the programs |
| `vc_tour.py`, `vc_tour_output.txt`, `vc/`, `vc_record_r82.txt` | the tour of the changed places on the Virtual Calculator: %d captures, and what each showed |
| `make_docs_r82.py` | this README, the record, the two change notes and the edits of four documents |

## What was checked, and what was found

- **Only words changed (T1 of `verify_round82_v1.py`).** Each new file is the build of its file on `main`; read back, with each replacement undone, it is that file; and every line that differs has the same code once the text inside its quotation marks is blanked, or is a comment of the header.
- **No showcase program says the two words on a screen (T2).** The check reads every quoted text of the six programs of `extras/showcase/`. The names of the fleet were checked over `programs/` and `extras/showcase/` together.
- **Every new line fits (T3).** %d lines were measured at their widest; the least room left is %d pixels.
- **The same keys give the same pages (T4).** %d runs of random keys, the same on the old file and on the new one: %d were the same in both, once the new words are read back as the old ones%s.
- **Each program still does what it did.** Its own verify script, with the new words expected on the screen, passed every check that beta ver01's script had, the checked file included. The four other showcase scripts were run again, because each reads the other programs' names: FieldLab %d, TrussLab %d, MandelLab %d and SpatterLab %d checks, 0 failed.
- **The Virtual Calculator.** Each was Checked ("No errors in the program") and then toured: every changed place showed whole (`vc_record_r82.txt`).

## What a showcase version does not have

The showcase programs are in no starter pack and in no Sample of the Prime Loader, so neither was built again, and `tools/current_check_v1.py` does not read them.

## Seen, and left for the next version

On ChaosLab's page of bars the black line at a corner's probability runs through the bar's percent when the bar ends a little under the line (`vc/chaos_bars.png`: "31.5%%" under a line at 33.3%%). The code of that page is beta ver01's, line for line, so this is not from this round. Mending it moves a label, which is a change of layout and not of words, so it is the next version's work.

## Not yet done

No G1 or G2 has run either program. The comments of the two files keep their wording, as in round 81.
''' % (PLACES, B.PROGRAMS['ChaosLab'][4], B.PROGRAMS['LorenzLab'][4], N82, OWN['ChaosLab'], OWN['LorenzLab'], '{:,}'.format(MONKEY['ChaosLab']), len(CAPS),
       T3['ChaosLab'][0] + T3['LorenzLab'][0], min(T3['ChaosLab'][1], T3['LorenzLab'][1]), SEEDS, SAME,
       (' (%d more were ended by the 60-second clock of the computer and were not compared)' % CLOCK) if CLOCK else '',
       OTHERS['FieldLab_beta_ver01'], OTHERS['TrussLab_beta_ver01'], OTHERS['MandelLab_beta_ver01'], OTHERS['SpatterLab_beta_ver02']))

# ---- extras/showcase/README.md ----
p = 'extras/showcase/README.md'
s = rd(p)
s = rep(s, '| `ChaosLab_beta_ver01.txt` | **The chaos game**: a point jumps part of the way toward a corner that is drawn at random, again and again, and every place where it '
        'lands is marked. Chance alone chooses each corner, and still a pattern appears:',
        '| `ChaosLab_beta_ver02.txt` | **The chaos game**: a point jumps part of the way toward a corner that is drawn at random, again and again, and every place where it '
        'lands is marked. Each corner is chosen at random, and still a pattern appears:', p + ' ChaosLab')
s = rep(s, 'A second page shows, as bars, how the share of the moves that went toward each corner settles near that corner\'s chance. Help page 5 tells how the picture is '
        'drawn. | Checked and toured on the Virtual Calculator (round 77); not yet on a G1 or a G2. Change note: `docs/changes/ChaosLab_beta_ver01_CHANGES.md`. |',
        'A second page shows, as bars, how the proportion of the moves that went toward each corner settles near that corner\'s probability. Help page 5 tells how the '
        'picture is drawn. Beta ver02 (13 December 2026) has the book\'s words on its screens, "probability" and "proportion". | Checked and toured on the Virtual '
        'Calculator (beta ver01 in round 77, beta ver02 in round 82); not yet on a G1 or a G2. Change notes: `docs/changes/ChaosLab_beta_ver02_CHANGES.md` and, for the '
        'program as a whole, `docs/changes/ChaosLab_beta_ver01_CHANGES.md`. |', p + ' ChaosLab status')
s = rep(s, '| `LorenzLab_beta_ver01.txt` | **The Lorenz attractor**: three short rules, with no chance in them, move a point,',
        '| `LorenzLab_beta_ver02.txt` | **The Lorenz attractor**: three short rules, with nothing random in them, move a point,', p + ' LorenzLab')
s = rep(s, 'which is why a forecast is given as a chance. A tap on the picture', 'which is why a forecast is given as a probability. A tap on the picture', p + ' LorenzLab forecast')
s = rep(s, 'Help page 5 tells how the picture is drawn. | Checked and toured on the Virtual Calculator (round 78); not yet on a G1 or a G2. Change note: '
        '`docs/changes/LorenzLab_beta_ver01_CHANGES.md`. |',
        'Help page 5 tells how the picture is drawn. Beta ver02 (13 December 2026) has the book\'s words on its screens. | Checked and toured on the Virtual Calculator '
        '(beta ver01 in round 78, beta ver02 in round 82); not yet on a G1 or a G2. Change notes: `docs/changes/LorenzLab_beta_ver02_CHANGES.md` and, for the program as a '
        'whole, `docs/changes/LorenzLab_beta_ver01_CHANGES.md`. |', p + ' LorenzLab status')
wr(p, s)

# ---- the front README ----
p = 'README.md'
s = rd(p)
s = rep(s, 'ChaosLab (beta ver01, 9 December 2026) plays the chaos game:', 'ChaosLab (beta ver02, 13 December 2026) plays the chaos game:', p + ' ChaosLab')
s = rep(s, 'and a second page shows each corner\'s share of the moves settling near its chance. LorenzLab (beta ver01, 9 December 2026) draws the Lorenz attractor: three '
        'rules with no chance in them move a point,',
        'and a second page shows each corner\'s proportion of the moves settling near its probability. LorenzLab (beta ver02, 13 December 2026) draws the Lorenz '
        'attractor: three rules with nothing random in them move a point,', p + ' the two programs')
s = rep(s, 'spreads over both wings, which is why a forecast is given as a chance. All six have been Checked',
        'spreads over both wings, which is why a forecast is given as a probability. Both have the book\'s words on their screens since 13 December 2026 '
        '([round 82](verify/round82/README.md)). All six have been Checked', p + ' the forecast')
wr(p, s)

# ---- verify/README.md ----
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**LorenzLab, the sixth showcase program** (9 December 2026, round 78;',
        '**ChaosLab and LorenzLab beta ver02** (13 December 2026, round 82; `extras/showcase/`; `verify/round82/`, whose README is the round\'s account): the book\'s '
        'words on their screens, as round 81 gave them to 48 programs. `verify_round82_v1.py` and its saved output, %d checks, 0 failed, is round 81\'s check written '
        'again for the two programs by `round82/make_verify_round82.py` (the build read back, the files\' checks, every new line in its room, and %d runs of the same '
        'random keys on the old file and on the new one). `verify_ChaosLab_beta_ver02.py` and `verify_LorenzLab_beta_ver02.py`, with their saved outputs, %d and %d '
        'checks, 0 failed, the checked files included, were written from beta ver01\'s scripts by `round82/make_verify_ver02.py`, which changed the names and the words '
        'that each script expects on the screen. The monkey test: %s runs each, all OK. The Check and the tour are `round82/vc_record_r82.txt`, with %d captures in '
        '`round82/vc/`. The four other showcase scripts were run again and passed. The scripts of beta ver01 name files that are no longer in `extras/showcase/`; each '
        'runs again at the commit that it was written for.\n\n'
        '**LorenzLab, the sixth showcase program** (9 December 2026, round 78;'
        % (N82, SEEDS, OWN['ChaosLab'], OWN['LorenzLab'], '{:,}'.format(MONKEY['ChaosLab']), len(CAPS)), p)
wr(p, s)

# ---- CLAUDE.md ----
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'ChaosLab beta ver01, the chaos game (round 77, 9 Dec 2026), is the fifth: a point jumps toward a corner drawn at random, a finger drags a corner, and a page of '
        'bars shows each corner\'s share beside its chance. LorenzLab beta ver01, the Lorenz attractor (round 78, 9 Dec 2026), is the sixth',
        'ChaosLab, the chaos game (beta ver01 in round 77, 9 Dec 2026; beta ver02 in round 82, 13 Dec 2026, with the book\'s words on its screens), is the fifth: a point '
        'jumps toward a corner drawn at random, a finger drags a corner, and a page of bars shows each corner\'s proportion of the moves beside its probability. '
        'LorenzLab, the Lorenz attractor (beta ver01 in round 78, 9 Dec 2026; beta ver02 in round 82), is the sixth', p + ' the showcase paragraph')
s = rep(s, 'its records and a README; round 81\'s (13 Dec 2026: new words on the screens of 48 programs,',
        'its records and a README; round 82\'s (13 Dec 2026: the same new words on the screens of two showcase programs, ChaosLab and LorenzLab beta ver02, built by '
        '`verify/round82/make_round82.py` and checked by round 81\'s check written again for `extras/showcase/`, `verify/verify_round82_v1.py`, by each program\'s own '
        'verify script written from beta ver01\'s, by the monkey test, and by a Check and a tour on the Virtual Calculator) is the newest, round 81\'s (13 Dec 2026: new '
        'words on the screens of 48 programs,', p + ' round list')
s = rep(s, 'and Lessons Learned v7zzzp with rules 152 to 157) is the newest, round 80\'s', 'and Lessons Learned v7zzzp with rules 152 to 157) the one before it, round 80\'s',
        p + ' round 81 no longer newest')
s = rep(s, 'reads every quoted text of `programs/` for the two words, and a new program\'s verify script does the same.',
        'reads every quoted text of `programs/` for the two words, and a new program\'s verify script does the same. Round 82, the same day, gave the same words to '
        'the two showcase programs that said the old ones, ChaosLab and LorenzLab, and `verify/verify_round82_v1.py` reads `extras/showcase/` as round 81\'s check '
        'reads `programs/`.', p + ' the convention')
wr(p, s)
print('make_docs_r82%s: %d documents %s; %d changed places in the two programs; round check %d checks; own scripts %s; %d runs of the same keys, %d the same'
      % (' --dry' if DRY else '', len(WROTE), 'would be written' if DRY else 'written', PLACES, N82, OWN, SEEDS, SAME))
