#!/usr/bin/env python3
"""make_words.py: words.json, the first activity on each opening page as it reads now, for test_FirstRun.py. The question at the top of a page is
ChatGPT's (round 133); the steps under it are first.py's, or words_k.py's where the program wraps the text itself. Run it after build.py."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import first
W = json.load(open(os.path.join(HERE, '..', 'round133', 'wording.json'), encoding='utf-8'))['programs']
out = {n: {'opening': ' '.join(P)} for n, P in first.F.items()}


def rep(n, a, b):
    t = W[n].get('opening') or W[n].get('first'); assert a in t, (n, a, t); out[n] = {'opening': t.replace(a, b)}


rep('BurrLab', 'Change one shape setting and watch the right tail.', 'Drag on the plot to change the shape setting C, and watch the right tail.')
rep('ResampLab', 'Use the mock-jury example and tap Once, then x1000.', 'Choose Load a preset, and then MockJury: Unattr. v Beaut. Tap the Once button, and then tap x1000.')
rep('GaltonBoard', 'Drop balls through the pegs.', 'Tap Drop to drop one ball, or tap ×100 to drop 100 balls.')
rep('Sudoku', 'Tap an empty square and select a digit.', 'Tap an empty square, and then tap a digit on the pad at the right.')
# the buttons, menu items and boxes that a first activity names, as the program spells them: the test looks for each in the program's code
N = {'BayesTree': ['Enter values'], 'BiNorm3D': ['Cont'], 'Blackjack': ['Deal'], 'BurrLab': ['Explore the Burr XII'], 'CheckLab': ['Type'], 'ChiTable': ['Examples', 'Bars'],
     'CICatcher': [' known (z)', '+50'], 'CoinLab': ['A real', 'B real'], 'ConfoundLab': ['Hold'], 'DescribeLab': ['Data', 'Rossi: prior convictions', 'Table', 'Histo'],
     'DrugSampLab': ['Set up', 'Hypergeometric: n to test'], 'EpiStats': ['2×2 Table Analysis', 'Run'], 'FDAES': ['Setup: sex & ancestry', 'Willems 2001'],
     'FitCheck': ['Load a preset', 'Arizona v. Nelson: Benford'], 'GaltonBoard': ['Drop'], 'GlassLab': ['Menu', 'Refractive index: the LR'], 'GraphLab': ['The axis starts at'],
     'HotSpotLab': ['Many'], 'IDLab': ['Product'], 'Keno': ['Draw'], 'LorenzLab': ['Go'], 'MetaLab': ['Drop'], 'MontyLab': ['Stay', 'Switch'], 'NetLab': ['Eye witness says'],
     'NormExplorer': ['Probability from x', 'P(a < X < b)'], 'PowerViz': ['One-Sample Mean (z)'], 'RankLab': ['Load a preset', 'Darwin: Zea mays pairs'], 'RateLab': ['People'],
     'RegressLab': ['Data'], 'ResampLab': ['Load a preset', 'MockJury: Unattr. v Beaut.', 'Once', 'x1000'], 'RiskLab': ['ROC and cut-off'], 'RRLab': ['Truth'],
     'Roulette': ['Bet', 'Stake', 'Spin'], 'SampDist': ['Compare sample sizes'], 'ScatterLab': ['Data', 'Poverty vs crime (SYNTHETIC)'], 'StatDist': ['Discrete Distributions', 'Poisson', 'Upper tail: P(X > k)'],
     'StudRange': ['Tukey HSD calculator'], 'SurvLab': ['Kaplan-Meier plot'], 'TankLab': ['Guess'], 'TestChooser': ['Guide me: the flowchart'], 'TrendTest': ['Examples'], 'ChaosLab': ['+1,000'],
     'DataLoad': ['Which matrix?', 'Lists: D', 'Columns'], 'EuclidLab_Claude': ['Step Through Euclid'], 'FirstDigitLab_Claude': ['Fibonacci Numbers'], 'LogicLab_Claude': ['Truth Table', 'Done'],
     'PiDigitsLab_Claude': ['Choose Digits', 'Digit Frequency'], 'PrimeRaceLab_Claude': ['The Race Mod 4'], 'PrimeSpiralLab_Claude': ['The Ulam Spiral'], 'RiemannLab_Claude': ['Zeta on the Line', '>>'],
     'TwinPrimeLab_Claude': ['Twin Primes up to N']}
for n, v in N.items(): out[n]['labels'] = v
assert all(n in W for n in out), [n for n in out if n not in W]
json.dump(dict(about="Round 148 (29 December 2026): the first activity on each program's opening page, as it reads now. The question at the top is ChatGPT's (round 133); the steps under it say which button to tap, which line of the menu to choose, what to drag and what to type.", programs=out),
          open(os.path.join(HERE, 'words.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(out), 'first activities')
