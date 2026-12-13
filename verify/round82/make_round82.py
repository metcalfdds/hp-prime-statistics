#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round82.py -- round 82 (13 Dec 2026): "probability" and "proportion" on the screens of two showcase programs.

Round 81 gave the 48 programs of the main set whose screens said "chance" or "share" the book's words (Roger, 12 and
13 Dec 2026: "I don't like the use of the word "share" instead of "proportion"", "I don't like the reference to
"chances" instead of probability", "Well,change the wording in the programs").  Two showcase programs said the same
two words, ChaosLab and LorenzLab, and this round changes them in the same way: only text inside quotation marks
changes, comments keep their wording (but the header's title line, its two lines that name the verify script, and
its new entry), and no number, formula, key or layout changes.

Each program is built from its file on main (BASE) by exact replacements (each old text must stand exactly as many
times as the table says, or the build stops), written as extras/showcase/<Name>_beta_ver02.txt, and its old file is
removed (git keeps it).  Every new line is measured at its widest with the glyph widths that GlyphProbe measured on
the Virtual Calculator (verify/round81/fit.py), in the room of its place.

    python3 verify/round82/make_round82.py            (build both)
    python3 verify/round82/make_round82.py --check    (build in memory and compare with extras/showcase/)
"""
import io, os, subprocess, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'verify', 'round81'))
from fit import width
BASE = os.environ.get('R82_BASE', '823b8f3')       # main once rounds 77 to 80 (#96) were merged
DAY = '13 Dec 2026'
SHOW = 'extras/showcase'


def old_source(old):
    s = subprocess.run(['git', 'show', BASE + ':%s/%s.txt' % (SHOW, old)], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, old
    return s


def q(old, new, n=1):
    """a whole text between quotation marks"""
    return ('"%s"' % old, '"%s"' % new, n)


WHY = ('"PROBABILITY" AND "PROPORTION" ON THE SCREEN, as in the 48 programs of round 81.  Roger, 12 and 13 Dec 2026, '
       'of the book and then of the programs: "I don\'t like the use of the word "share" instead of "proportion"", '
       '"I don\'t like the reference to "chances" instead of probability", "Well,change the wording in the programs".  ')


def entry(label, what, wrap=64):
    """a "What changed" entry of the header, in lines of the header's width"""
    lines = textwrap.wrap('beta %s (%s): %s%s  No number, no formula and no key changed; only words on the screen did.'
                          % (label, DAY, WHY, what), wrap)
    return ''.join('// ' + l + '\n' if i == 0 else '//   ' + l + '\n' for i, l in enumerate(lines))


BAND, LN, WEL, TTL = 312, 296, 292, 296      # the rooms: kgBand; kgLn and zxLn; the welcome page's lines; a help page's title (font 2)
# name: (old file, new file, where the entry goes ('last' = after the last one), [(old, new, count)], what the entry
#        says, FIT [(text at its widest, font, pixels of room)], BOX [the text of a message box: none here]), in the
#        shape of round 81's table, so that round 81's check serves this round too (verify/verify_round82_v1.py)
PROGRAMS = {
  'ChaosLab': ('ChaosLab_beta_ver01', 'ChaosLab_beta_ver02', 'last', [
    ('// CHAOSLAB - beta ver01\n', '// CHAOSLAB - beta ver02\n', 1),
    ('//   verify_ChaosLab_beta_ver01.py checks', '//   verify_ChaosLab_beta_ver02.py checks', 2),       # the header names its verify script twice
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, kgGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, kgGRAY, 64);', 1),
    q('No points yet.  Each black line marks a chance.', 'No points yet.  Each black line marks a probability.'),
    q('.  Bars are shares, and black lines are chances.', '.  Bars show proportions; black lines, probabilities.'),
    q(' of the fern came up.  Its chance was ', ' of the fern came up.  Its probability was '),
    q(' came up.  Its chance was ', ' came up.  Its probability was '),
    q('.  Corner A\'s chance is 1/2.', '.  Corner A has the probability 1/2.'),
    ('DRAWMENU({"Step", "+1,000", "Rule", IFTE(kgView == 2, "Game", "Shares"), "Help", "Menu"});',
     'DRAWMENU({"Step", "+1,000", "Rule", IFTE(kgView == 2, "Game", "Bars"), "Help", "Menu"});', 1),
    q('The fern\'s four moves keep their own chances, so nothing changed.', 'The fern\'s moves keep their own probabilities, so nothing changed.'),
    q('With no corner twice the chances stay equal, so nothing changed.', 'With no corner twice, probabilities stay equal, so nothing changed.'),
    q('Chance alone chooses every corner, and still a pattern appears.', 'Every corner is chosen at random, and still a pattern appears.'),
    q('ChaosLab help 3/5: Chance and the long run', 'ChaosLab help 3/5: Probability and the long run'),
    q('Each corner of the triangle has the chance 1/3. After a few', 'Each corner of the triangle has the probability 1/3. After a few'),
    q('moves the shares of the three corners are uneven, and after', 'moves the proportions of the three corners are uneven, and'),
    q('thousands of moves each share is close to 1/3. Soft key Shares', 'after thousands of moves each is close to 1/3. Soft key Bars'),
    q('shows the shares as bars, with a black line at each chance.', 'shows the proportions as bars, with a line at each probability.'),
    q('Menu, Chances: load corner A gives corner A the chance 1/2.', 'Menu, Probabilities: load corner A gives A the probability 1/2.'),
    q('the points. Chance decides how often a place is visited, and the', 'the points. A random draw decides how often a place is visited,'),
    q('rule decides which places can be visited.', 'and the rule decides which places can be visited.'),
    q('The chances are 0.01, 0.85, 0.07 and 0.07. The move with the', 'The probabilities are 0.01, 0.85, 0.07 and 0.07. The move with'),
    q('chance 0.85 covers most of the fern, so it gets most of the', 'probability 0.85 covers most of the fern, so it gets most of the'),
    q('points. With equal chances, a quarter of the points would land', 'points. With equal probabilities, a quarter of the points would'),
    q('on the stem, and the rest of the fern would be thin.', 'land on the stem, and the rest of the fern would be thin.'),
    q('A corner is drawn with RANDINT when the chances are equal,', 'A corner is drawn with RANDINT when the probabilities are'),
    q('and with RANDOM and the summed chances when they are not.', 'equal, and with RANDOM and their running sums when not.'),
    ('IFTE(kgLoad == 1, "Chances: make them equal", "Chances: load corner A")', 'IFTE(kgLoad == 1, "Probabilities: make equal", "Probabilities: load corner A")', 1),
    q('A point jumps toward a corner that chance picks, again and', 'A point jumps toward a corner drawn at random, again and'),
    q('Chance alone chooses each corner, and still a pattern appears.', 'Each corner is chosen at random, and still a pattern appears.'),
  ], 'The band, the soft key of the page of bars ("Bars" where it was "Shares"), the menu\'s second item, the welcome page and help pages 1, 3, 4 and 5 say '
     '"probability" and "proportion" where they said "chance" and "share", and a corner is "drawn at random" or "chosen at random" where chance picked it.',
  [('No points yet.  Each black line marks a probability.', 1, BAND),
   ('20,000 points.  Bars show proportions; black lines, probabilities.', 1, BAND),
   ('Move 20,000: rule 4 of the fern came up.  Its probability was 0.85.', 1, BAND),
   ('Move 20,000: corner H came up.  Its probability was 1/14.', 1, BAND),
   ('Your own rule: 20,000 points.  Corner A has the probability 1/2.', 1, BAND),
   ('The fern\'s moves keep their own probabilities, so nothing changed.', 1, BAND),
   ('With no corner twice, probabilities stay equal, so nothing changed.', 1, BAND),
   ('Every corner is chosen at random, and still a pattern appears.', 1, LN),
   ('ChaosLab help 3/5: Probability and the long run', 2, TTL),
   ('Each corner of the triangle has the probability 1/3. After a few', 1, LN),
   ('moves the proportions of the three corners are uneven, and', 1, LN),
   ('after thousands of moves each is close to 1/3. Soft key Bars', 1, LN),
   ('shows the proportions as bars, with a line at each probability.', 1, LN),
   ('Menu, Probabilities: load corner A gives A the probability 1/2.', 1, LN),
   ('the points. A random draw decides how often a place is visited,', 1, LN),
   ('and the rule decides which places can be visited.', 1, LN),
   ('The probabilities are 0.01, 0.85, 0.07 and 0.07. The move with', 1, LN),
   ('probability 0.85 covers most of the fern, so it gets most of the', 1, LN),
   ('points. With equal probabilities, a quarter of the points would', 1, LN),
   ('land on the stem, and the rest of the fern would be thin.', 1, LN),
   ('A corner is drawn with RANDINT when the probabilities are', 1, LN),
   ('equal, and with RANDOM and their running sums when not.', 1, LN),
   ('A point jumps toward a corner drawn at random, again and', 1, WEL),
   ('Each corner is chosen at random, and still a pattern appears.', 1, WEL)], []),

  'LorenzLab': ('LorenzLab_beta_ver01', 'LorenzLab_beta_ver02', 'last', [
    ('// LORENZLAB - beta ver01\n', '// LORENZLAB - beta ver02\n', 1),
    ('//   verify_LorenzLab_beta_ver01.py checks every step', '//   verify_LorenzLab_beta_ver02.py checks every step', 1),   # the header names its verify script twice
    ('//   line of the plot); verify_LorenzLab_beta_ver01.py measures', '//   line of the plot); verify_LorenzLab_beta_ver02.py measures', 1),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, zxGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, zxGRAY, 64);', 1),
    q('changes. There is no chance anywhere in the rules.', 'changes. Nothing in the rules is random.'),
    q('LorenzLab help 3/5: A forecast is a chance', 'LorenzLab help 3/5: A forecast is a probability'),
    q('From then on the only honest forecast is a chance: the share of', 'From then on the only honest forecast is a probability: the'),
    q('the 20 points on each wing. Weather services run many', 'proportion of the 20 points on each wing. Weather services run'),
    q('forecasts from starts that differ a little, and when 7 in 10 of the', 'many forecasts from starts that differ a little, and when 7 in 10'),
    q('runs have rain, the forecast is a 70 percent chance of rain.', 'of the runs have rain, the probability of rain is 70 percent.'),
    q('So chance can come from rules with no chance in them, when a', 'So probability can come from rules with nothing random in'),
    q('small error at the start grows.', 'them, when a small error at the start grows.'),
    q('Three short rules move a point, with no chance in them, and', 'Three short rules with nothing random in them move a point,'),
    q('the point draws two wings.', 'and the point draws two wings.'),
    q('chance. Tap the picture to start the paths where you touch.', 'probability. Tap the picture to start the paths where you touch.'),
  ], 'The welcome page and help pages 1 and 3 say "a forecast is a probability" and "the proportion of the 20 points" where they said "a chance" and '
     '"the share", and the rules have "nothing random in them" where they had "no chance in them".',
  [('changes. Nothing in the rules is random.', 1, LN),
   ('LorenzLab help 3/5: A forecast is a probability', 2, TTL),
   ('From then on the only honest forecast is a probability: the', 1, LN),
   ('proportion of the 20 points on each wing. Weather services run', 1, LN),
   ('many forecasts from starts that differ a little, and when 7 in 10', 1, LN),
   ('of the runs have rain, the probability of rain is 70 percent.', 1, LN),
   ('So probability can come from rules with nothing random in', 1, LN),
   ('them, when a small error at the start grows.', 1, LN),
   ('Three short rules with nothing random in them move a point,', 1, WEL),
   ('and the point draws two wings.', 1, WEL),
   ('probability. Tap the picture to start the paths where you touch.', 1, WEL)], []),
}


# CHARS  name: [(a text that is counted in characters, the most that show)]: an item of a CHOOSE menu shows 30
# KEYS   name: [a soft key's label]: at most 50 pixels at font 1, of a slot of about 53
# The other tables are round 81's, empty here: no text stays, no program breaks its own lines, no returned line changed.
CHARS = {'ChaosLab': [('Probabilities: make equal', 30), ('Probabilities: load corner A', 30)]}
KEYS = {'ChaosLab': ['Bars']}
KEEP, LINES, WRAP, RETURNED, REFLOW, SELFWRAP = {}, {}, {}, {}, {}, {}


def entry_for(name):
    return entry(PROGRAMS[name][1].split('_beta_')[1], PROGRAMS[name][4])


def make(name, s):
    old, new, where, reps, what, fit, box = PROGRAMS[name]
    for a, b, n in reps:
        c = s.count(a)
        if c != n:
            raise SystemExit('BUILD STOPPED: %s: %d matches (wanted %d): %r' % (name, c, n, a[:80]))
        s = s.replace(a, b)
    for text, font, room in fit:
        w = width(text, font)
        if w > room:
            raise SystemExit('BUILD STOPPED: %s: %d pixels in a room of %d: %r' % (name, w, room, text))
    for text, most in CHARS.get(name, []):
        if len(text) > most:
            raise SystemExit('BUILD STOPPED: %s: %d characters where %d show: %r' % (name, len(text), most, text))
    for text in KEYS.get(name, []):
        if width(text, 1) > 50:
            raise SystemExit('BUILD STOPPED: %s: a soft key of %d pixels: %r' % (name, width(text, 1), text))
    head = s.index('\nEXPORT ')
    i = s.rindex('\n// beta ver', 0, head)
    j = s.index('// ====', i)                      # the entry goes after the last one, before the header's closing line
    return s[:j] + entry_for(name) + s[j:]


if __name__ == '__main__':
    check = '--check' in sys.argv
    bad = 0
    for name, (old, new, where, reps, what, fit, box) in PROGRAMS.items():
        s = make(name, old_source(old))
        p = os.path.join(ROOT, SHOW, new + '.txt')
        if check:
            later = [x for x in os.listdir(os.path.join(ROOT, SHOW)) if x.startswith(name + '_beta_ver') and x.endswith('.txt') and x[:-4] > new]
            if not os.path.exists(p) and later:
                # a later version took this file's place (round 83: ChaosLab beta ver03); git keeps the file, and the other program is still compared
                print('%-10s %s is no longer in %s/ (%s replaced it): not compared' % (name, new, SHOW, later[-1][:-4]))
                continue
            same = os.path.exists(p) and io.open(p, encoding='utf-8', newline='').read() == s
            bad += not same
            print('%-10s %s %s' % (name, new, 'SAME' if same else 'DIFFERS'))
        else:
            io.open(p, 'w', encoding='utf-8', newline='').write(s)
            o = os.path.join(ROOT, SHOW, old + '.txt')
            if os.path.exists(o):
                os.remove(o)
            print('%-10s %s written, %d lines, %d replacements, %d lines measured; %s removed' % (name, new, s.count('\n'), len(reps), len(fit), old))
    sys.exit(1 if bad else 0)
