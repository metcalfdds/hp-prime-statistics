"""test_TestChooser.py -- round 105: one check for each fault fixed in TestChooser beta ver03, beside what beta ver02 did.  (Since round 107 the new file is beta ver04.)"""
from play_beta import *
O, N = old('TestChooser_beta_ver02'), new('TestChooser_beta_ver09'); t = T()
# 1. the one-sample column (menu 2, then a tap on the corner key)
ev = [P(2), TAP(20, 20)]
a, b = play(O, ev), play(N, ev)
t.old('the corner key: cells that read "Cox": %d of 4' % sum(x == 'Cox' for x in a.scr))
t.ok('1 one-sample column names its four tests', b.scr.count('Cox') == 0 and all(x in b.scr for x in ('t-test', '1 sample', '1-prop.', 'z, χ²', 'or sign', 'survival', '1 group')) and not b.err, b.err or '')
c = play(N, [P(2)]); t.ok('1 the Cox cell of the other page still says Cox', 'Cox' in c.scr and 'regress.' in c.scr)
# 2. the lines and their headings, read off the details page of all 24 tests
def page(path, i):
    p = fn(path); p.f('tcInit'); p.ev = []
    try: p.f('tcDetails', i, 1, 2)
    except Done: pass
    s = p.scr; g = {}
    for h in ('What:', 'Assumes:', 'On the Prime:', 'Afterwards:', 'If an assumption fails:', 'If this test does not fit:'):
        if h in s: g[h] = s[s.index(h) + 1]
    return g, p
po, pn = {i: page(O, i) for i in range(1, 25)}, {i: page(N, i) for i in range(1, 25)}
F5, G5 = 'If an assumption fails:', 'If this test does not fit:'
t.old('ANOVA, "%s" %s' % (F5, po[2][0][F5])); t.ok('2 ANOVA names Kruskal-Wallis when the test does not fit', 'Kruskal-Wallis' in pn[2][0][G5], pn[2][0])
t.old('regression, "Afterwards:" ' + po[5][0]['Afterwards:']); t.ok('2 regression', pn[5][0]['Afterwards:'].startswith('Report the t-test') and 'Regression' in pn[5][0]['On the Prime:'], pn[5][0])
t.old('chi-square 2x2, "%s" %s' % (F5, po[6][0][F5])); t.ok('2 chi-square 2x2', 'Fisher' in pn[6][0][G5] and 'OR or RR' in pn[6][0]['Afterwards:'], pn[6][0])
soft = ('Fleet', 'Inference', 'Not on the Prime', 'Statistics 2Var')
t.ok('2 in all 24 tests the program or app stands under "On the Prime:"', all(any(w in g['On the Prime:'] for w in soft) and not any(w in g['Afterwards:'] for w in ('Fleet', 'Inference >', 'Not on the Prime', 'R: ')) for g, _ in pn.values()))
print('     old: tests whose "Afterwards:" named a program or app instead:', [i for i, (g, _) in po.items() if any(w in g['Afterwards:'] for w in ('Fleet', 'Inference >', 'Not on the Prime', 'R: '))])
# 3. not on the Prime
on = {4: ('AnovaLab', 'Randomized blocks'), 11: ('RankLab', 'Mann-Whitney'), 12: ('RankLab', 'Kruskal-Wallis + Dunn'), 13: ('RankLab', 'Wilcoxon signed-rank'), 14: ('RankLab', "Friedman + Kendall's W"), 16: ('SurvLab', 'Compare groups: log-rank'), 23: ('RankLab', 'One sample')}
import glob
srcs = {n: open(sorted(glob.glob(new(n + '_beta_ver??*')))[-1], encoding='utf-8').read() for n in ('AnovaLab', 'RankLab', 'SurvLab')}
for i, (pr, it) in on.items():
    if i in (4, 11): t.old('test %d: %s' % (i, po[i][0]['On the Prime:']))
    t.ok('3 test %d names %s and a menu item that %s has' % (i, pr, pr), pr in pn[i][0]['On the Prime:'] and it in pn[i][0]['On the Prime:'] and ('"' + it) in srcs[pr], pn[i][0]['On the Prime:'])
q = fn(N); q.f('tcInit'); hat = [i + 1 for i, v in enumerate(q.G['TCNOTP']) if v]
t.ok('3 a cell is hatched exactly when its page says "Not on the Prime"', hat == [i for i, (g, _) in pn.items() if 'Not on the Prime' in ' '.join(g.values())], hat)
t.ok('3 every line of the 24 pages is inside its 296 pixels', all(tw(x, 1) <= 296 for g, _ in pn.values() for x in g.values()), max(tw(x, 1) for g, _ in pn.values() for x in g.values()))
# 6. spelling
t.old(fn(O).f('tcQ', 17)[3]); t.ok('6 American spelling in quiz case 17', 're-offense' in fn(N).f('tcQ', 17)[3] and 're-offence' not in fn(N).f('tcQ', 17)[3])
# nothing else: the ids, names and the quiz's answers are the old ones
A, B = fn(O), fn(N); A.f('tcInit'); B.f('tcInit')
t.ok('the 24 names and the other 19 quiz answers are unchanged; case 7 also takes Mann-Whitney (round 123)', all(A.f('tcFull', i) == B.f('tcFull', i) for i in range(1, 25)) and all(A.f('tcQ', i)[:3] == B.f('tcQ', i)[:3] for i in range(1, 21) if i != 7) and A.f('tcQ', 7)[:2] == B.f('tcQ', 7)[:2])
t.end()
