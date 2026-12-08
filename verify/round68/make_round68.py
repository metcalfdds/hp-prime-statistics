#!/usr/bin/env python3
"""make_round68.py -- round 68 (7 Dec 2026): caps that make five candidates' long jobs faster.

Roger, 7 Dec 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the
values accepted because we are not producing these to calculate every real-world problem---you may need yo go back and
apply some caps if it will make calculations run faster".

verify/round68/action_cost_v1.py drove every program and candidate at random in the PC harness and counted the PPL
statements after each key, tap, menu pick and typed value (verify/round68/cost/); verify/round68/run_cost_v1.py counted
the long jobs at chosen settings.  At SpeedProbe's 0.17 ms a statement on a G1 (a floor), the pages of many runs of four
games took from 13 s to 52 s at their usual numbers and from 75 s to 11 minutes at their largest, and TippettLab, at its
1,000 values a list, took about 15 s for each change of the LRs and up to 65 s for its best shift and stretch.  The rule
this round keeps: about 10 s or less on a G1 at the usual number, and about a minute or less at the largest.

Each new file is built from the version before by exact replacements, each found exactly as often as the build says.
    python3 verify/round68/make_round68.py          (writes the five new files into candidates/)
"""
import os, sys, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = '890b541'                 # main when round 68 began (the merge of pull request #89)
SEP = "// ============================================================\n"


def note(lines):
    return ''.join('// ' + l + '\n' for l in lines)


ROGER = ["  Roger, 7 Dec 2026, 18:14: the programs are demos for students, so",
         "  the values they accept may be capped where the caps make the",
         "  calculations run faster.  The times below come from counts of the",
         "  program's steps in the PC harness at 0.17 ms a step, the speed of a",
         "  G1 that SpeedProbe measured; a calculator takes at least that long",
         "  (verify/round68/run_cost_v1.py)."]

BUILDS = {
    'CorrLab': ('CorrLab_beta_ver01.txt', 'CorrLab_beta_ver02.txt', [
        ("// CORRLAB - beta ver01\n", "// CORRLAB - beta ver02\n", 1),
        ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, gqGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, gqGRAY, 64);', 1),
        ('"From 20 to 2,000; 500 is usual"', '"From 20 to 200; 100 is usual"', 1),
        ("IF msP < 20 OR msP > 2000 OR FP(msP) <> 0 THEN", "IF msP < 20 OR msP > 200 OR FP(msP) <> 0 THEN", 1),
        ('"The plots must be a whole number from 20 to 2,000, so nothing was changed."',
         '"The plots must be a whole number from 20 to 200, so nothing was changed."', 1),
        ("gqKR := 0.6; gqKN := 30; gqKP := 500;", "gqKR := 0.6; gqKN := 30; gqKP := 100;", 1),
        ("//      plots: 500 plots of 30 points from a population whose r is\n",
         "//      plots: 100 plots of 30 points from a population whose r is\n", 1),
        ('gqLn("At the start, Many draws 500 plots of 30 points each from", 30, gqBLK);',
         'gqLn("At the start, Many draws 100 plots of 30 points each from", 30, gqBLK);', 1),
        ("    IF mrI MOD 50 == 1 THEN\n      gqBusy(", "    IF mrI MOD 10 == 1 THEN\n      gqBusy(", 1),
        ('with the correlation game".\n' + SEP, 'with the correlation game".\n' + note([
            "beta ver02 (7 Dec 2026): what changed.  Round 68: faster pages."] + ROGER + [
            "  The page of many plots took about 10 s on a G1 for 100 plots of 30",
            "  points, so 500 plots, the old usual number, took about 50 s, and",
            "  2,000 plots of 100 points, the old largest, about 11 minutes.  The",
            "  plots are now from 20 to 200, with 100 usual and at the start",
            "  (about 10 s; 200 plots of 100 points take about 65 s), and the box",
            "  that says which plot is being drawn, where Esc is read, comes every",
            "  10 plots instead of every 50, so Esc stops the job sooner.  Help",
            "  page 4 says 100 plots.  Nothing else changed."]) + SEP, 1),
    ]),
    'DiceLab': ('DiceLab_beta_ver01.txt', 'DiceLab_beta_ver02.txt', [
        ("// DICELAB - beta ver01\n", "// DICELAB - beta ver02\n", 1),
        ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, dzGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, dzGRAY, 64);', 1),
        ('"Of each kind, from 20 to 500; 200 is usual"', '"Of each kind, from 20 to 100; 50 is usual"', 1),
        ("IF msR < 20 OR msR > 500 OR FP(msR) <> 0 THEN", "IF msR < 20 OR msR > 100 OR FP(msR) <> 0 THEN", 1),
        ('"The dice of each kind must be a whole number from 20 to 500, so nothing was changed."',
         '"The dice of each kind must be a whole number from 20 to 100, so nothing was changed."', 1),
        ("dzMK := 60; dzMa := 0.05; dzMR := 200;", "dzMK := 60; dzMa := 0.05; dzMR := 50;", 1),
        ("//      dice every time; many dice: 60 rolls, alpha 0.05, 200 of each\n",
         "//      dice every time; many dice: 60 rolls, alpha 0.05, 50 of each\n", 1),
        ('dzLn("200 fair dice and 200 loaded dice, and counts the fair dice", 56, dzBLK);',
         'dzLn("50 fair dice and 50 loaded dice, and counts the fair dice", 56, dzBLK);', 1),
        ("    IF mrI MOD 20 == 1 THEN\n      dzBusy(", "    IF mrI MOD 5 == 1 THEN\n      dzBusy(", 1),
        # an Esc read before die 21 is remembered, as CorrLab, CoinLab, FishLab and MontyLab do: with the box every 5
        # dice, an Esc pressed at die 3 is read at die 6, and the old line would have thrown it away
        ("      IF mrK == 4 AND mrI > 20 THEN BREAK; END;\n    END;\n",
         "      IF mrK == 4 THEN mrEsc := 1; END;\n    END;\n    IF mrEsc == 1 AND mrI > 20 THEN BREAK; END;\n", 1),
        ("  LOCAL mrI, mrJ, mrL, mrF, mrK, mrD;\n  LOCAL mrR;\n  dzMP := 0;",
         "  LOCAL mrI, mrJ, mrL, mrF, mrK, mrD;\n  LOCAL mrR, mrEsc;\n  dzMP := 0;", 1),
        ("  dzMP := 0; dzMF := 0; dzML := 0;\n  RECT_P(G0, 0, 0, 319, 239, dzWHT, dzWHT);",
         "  dzMP := 0; dzMF := 0; dzML := 0; mrEsc := 0;\n  RECT_P(G0, 0, 0, 319, 239, dzWHT, dzWHT);", 1),
        ('them all".  The second game, after TankLab.\n' + SEP, 'them all".  The second game, after TankLab.\n' + note([
            "beta ver02 (7 Dec 2026): what changed.  Round 68: faster pages."] + ROGER + [
            "  The page of many dice took about 28 s on a G1 for 200 dice of each",
            "  kind rolled 60 times, the old usual numbers, and about 5.6 minutes",
            "  for 500 of each rolled 300 times, the old largest.  The dice of",
            "  each kind are now from 20 to 100, with 50 usual and at the start",
            "  (about 7 s; 100 of each rolled 300 times take about 67 s), and the",
            "  box that says which die is being rolled, where Esc is read, comes",
            "  every 5 dice instead of every 20, so Esc is read sooner.  An Esc",
            "  read before die 21 is kept now, and the job still stops at die 21:",
            "  the old line threw such an Esc away, which mattered little when",
            "  Esc was read only at dice 1, 21, 41 and so on.  Help page 4 says",
            "  50 fair dice and 50 loaded dice.  Nothing else changed."]) + SEP, 1),
    ]),
    'CoinLab': ('CoinLab_beta_ver01.txt', 'CoinLab_beta_ver02.txt', [
        ("// COINLAB - beta ver01\n", "// COINLAB - beta ver02\n", 1),
        ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, xqGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, xqGRAY, 64);', 1),
        ('"From 20 to 500; 100 is usual"', '"From 20 to 100; 50 is usual"', 1),
        ("IF msR < 20 OR msR > 500 OR FP(msR) <> 0 THEN", "IF msR < 20 OR msR > 100 OR FP(msR) <> 0 THEN", 1),
        ('"The pairs must be a whole number from 20 to 500, so nothing was changed."',
         '"The pairs must be a whole number from 20 to 100, so nothing was changed."', 1),
        ("xqMK := 200; xqMR := 100;", "xqMK := 200; xqMR := 50;", 1),
        ("//      flips, 100 pairs ----\n", "//      flips, 50 pairs ----\n", 1),
        ('them all".  The third game, after TankLab and DiceLab.\n' + SEP,
         'them all".  The third game, after TankLab and DiceLab.\n' + note([
            "beta ver02 (7 Dec 2026): what changed.  Round 68: faster pages."] + ROGER + [
            "  The page of many lists took about 21 s on a G1 for 100 pairs of",
            "  lists of 200 flips, the old usual numbers, and about 3.5 minutes",
            "  for 500 pairs of 400 flips, the old largest.  The pairs are now",
            "  from 20 to 100, with 50 usual and at the start (about 10 s; 100",
            "  pairs of 400 flips take about 42 s).  Nothing else changed."]) + SEP, 1),
    ]),
    'FishLab': ('FishLab_beta_ver02.txt', 'FishLab_beta_ver03.txt', [
        ("// FISHLAB - beta ver02\n", "// FISHLAB - beta ver03\n", 1),
        ('TEXTOUT_P("beta ver02", G1, 244, 14, 1, fjGRAY, 64);', 'TEXTOUT_P("beta ver03", G1, 244, 14, 1, fjGRAY, 64);', 1),
        ('"From 20 to 2,000; 500 is usual"', '"From 20 to 1,000; 200 is usual"', 1),
        ("IF msP < 20 OR msP > 2000 OR FP(msP) <> 0 THEN", "IF msP < 20 OR msP > 1000 OR FP(msP) <> 0 THEN", 1),
        ('"The ponds must be a whole number from 20 to 2,000, so nothing was changed."',
         '"The ponds must be a whole number from 20 to 1,000, so nothing was changed."', 1),
        ("fjKN := 300; fjKP := 500;", "fjKN := 300; fjKP := 200;", 1),
        ("//      40 and 40, new ponds every time; many ponds: 500 ponds of 300\n",
         "//      40 and 40, new ponds every time; many ponds: 200 ponds of 300\n", 1),
        ('  MontyLab.\n' + SEP, '  MontyLab.\n' + note([
            "beta ver03 (7 Dec 2026): what changed.  Round 68: a faster page."] + ROGER + [
            "  The page of many ponds took about 13 s on a G1 for 500 ponds, the",
            "  old usual number, and about 75 s for 2,000 ponds with nets of 50",
            "  and 50, the old largest.  The ponds are now from 20 to 1,000, with",
            "  200 usual and at the start (about 5 s; 1,000 ponds with nets of 50",
            "  and 50 take about 38 s).  Nothing else changed."]) + SEP, 1),
    ]),
    'TippettLab': ('TippettLab_beta_ver02.txt', 'TippettLab_beta_ver03.txt', [
        ("// TIPPETTLAB - beta ver02\n", "// TIPPETTLAB - beta ver03\n", 1),
        ('TEXTOUT_P("beta ver02", G1, 244, 14, 1, tpGRAY, 64);', 'TEXTOUT_P("beta ver03", G1, 244, 14, 1, tpGRAY, 64);', 1),
        ("IF SIZE(f2A) > 1000 OR SIZE(f2B) > 1000 THEN", "IF SIZE(f2A) > 500 OR SIZE(f2B) > 500 THEN", 1),
        ('"TippettLab takes at most 1,000 values in each list, so that it answers quickly.  Nothing was changed."',
         '"TippettLab takes at most 500 values in each list, so that it answers quickly.  Nothing was changed."', 1),
        ("//   One help page says 2021.  No other line changed but the version on the opening page.\n" + SEP,
         "//   One help page says 2021.  No other line changed but the version on the opening page.\n" + note([
            "beta ver03 (7 Dec 2026): what changed.  Round 68: lists of at most",
            "  500 values."] + ROGER + [
            "  With two lists of 1,000 LRs, the old largest, each change of the",
            "  LRs (a new list, a shift, a stretch) took about 15 s on a G1, and",
            "  the best shift and stretch up to about 65 s.  Each list now holds",
            "  at most 500 values, as many as the practice sets' larger list and",
            "  a few more: a change then takes about 8 s, and the best shift and",
            "  stretch up to about 29 s.  Nothing else changed."]) + SEP, 1),
    ]),
}


def build(name):
    old, new, reps = BUILDS[name]
    p = os.path.join(ROOT, 'candidates', old)
    if os.path.exists(p):
        src = open(p, encoding='utf-8').read()
    else:                                   # the version before, as it was on main when round 68 began
        src = subprocess.run(['git', 'show', BASE + ':candidates/' + old], capture_output=True, text=True,
                             cwd=ROOT).stdout
    for a, b, n in reps:
        c = src.count(a)
        if c != n:
            sys.exit('%s: %r found %d times, expected %d' % (name, a[:70], c, n))
        src = src.replace(a, b)
    open(os.path.join(ROOT, 'candidates', new), 'w', encoding='utf-8', newline='').write(src)
    return old, new, len(reps)


if __name__ == '__main__':
    for nm in BUILDS:
        o, n, k = build(nm)
        print('%-26s -> %-26s %d replacements' % (o, n, k))
