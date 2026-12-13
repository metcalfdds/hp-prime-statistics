#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""reflow_check.py -- round 81: the pages that a program breaks into lines itself, in the old file and in the new one.

FitCheck's long texts (its help, the page "test", the page of the binomial test) go through fc_TL, which breaks a
paragraph into lines of at most 46 characters and puts 14 lines on a page.  A longer word can move the break of a
line, add a line to a paragraph, and so move the last line of a full page onto a page of its own (round 17: two more
characters made a thirteenth help page of one word).  The same keys cannot show that when they do not reach the
page, so this script builds each of those texts in the PC harness from the old file and from the new one and
compares them:
  R1  the words are the same in both, once the new words are read back as the old ones (the spaces taken out);
  R2  the number of lines, the number of pages (14 lines each) and the first line of every section are compared, and
      every page of the new file that ends with a line of one or two words is listed;
  R3  no line of the new file is wider than the 306 pixels that fc_TextPage gives a line.
ResampLab's rs_Para breaks at 45 characters and draws at once; its three changed paragraphs are compared by the model
of r81lib.para: as many lines as before, each inside 296 pixels.

    python3 verify/round81/reflow_check.py
"""
import io, os, re, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.setrecursionlimit(20000)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
import tempfile
import ppl_run_v3e as R
import make_round81 as B
from fit import width
from r81lib import para
os.chdir(ROOT)
FAILS, COUNT = [], [0]


def check(ok, label, detail=''):
    COUNT[0] += 1
    print('  %s  %s%s' % ('PASS' if ok else 'FAIL', label, ('  -- ' + str(detail)[:600]) if detail else ''), flush=True)
    if not ok:
        FAILS.append(label)


def squeeze(x):
    return re.sub(r'\s+', '', x)


def pairs(name):
    ps = []
    for a, b, k in B.PROGRAMS[name][3]:
        if a.startswith('// '):
            continue
        qa = re.findall(r'"([^"]*)"', a); qb = re.findall(r'"([^"]*)"', b)
        if a.count('"') % 2 == 0 and qa and len(qa) == len(qb):
            ps += [(y, x) for x, y in zip(qa, qb) if x != y]
        else:
            ps.append((b.strip('"'), a.strip('"')))
    return sorted(set((squeeze(n), squeeze(o)) for n, o in ps if len(squeeze(n)) >= 12), key=lambda p: -len(p[0]))


def back(name, x):
    for n, o in pairs(name):
        x = x.replace(n, o)
    return x


# ------------------------------------------------------------------------------------------------------ FitCheck
print('FitCheck: the texts that fc_TL breaks into lines, built from the old file and from the new one')
old, new = B.PROGRAMS['FitCheck'][0], B.PROGRAMS['FitCheck'][1]
TMP = tempfile.mkdtemp(prefix='r81f_')
p_old = os.path.join(TMP, old + '.txt'); io.open(p_old, 'w', encoding='utf-8', newline='').write(B.old_source(old))
p_new = os.path.join('programs', new + '.txt')
D = {'D1': [18.0, 22.0, 31.0, 14.0, 15.0], 'D2': [0.2, 0.3, 0.3, 0.1, 0.3]}          # five counts, and proportions that add up to 1.2
SCENES = [('the help', None, ['fc_Help()']), ('the help on your own data', None, ['fc_HelpData()']),
          ('draft lottery, test', None, ['fc_PreDraft()', 'fc_TestLines()']),
          ('Castaneda, test', None, ['fc_PreCast()', 'fc_CastSrc()', 'fc_TestLines()']),
          ('Castaneda, binomial test', None, ['fc_PreCast()', 'fc_CastSrc()', 'fc_BtChi()', 'fc_BtLines()']),
          ('my counts, equally likely, test', D, ['fc_MyD(4)', 'fc_TestLines()']),
          ('my counts with proportions in D2, test', D, ['fc_MyD(5)', 'fc_TestLines()'])]
for pre in ('fc_PreNelson()', 'fc_PreRich()', 'fc_PreHorse()', 'fc_PreCrim()', 'fc_PreRossi()'):
    SCENES.append((pre[3:-2] + ', test', None, [pre, 'fc_TestLines()']))


def build(path, data, calls):
    h = R.Harness([path], idle_key=4, app_data=data) if data else R.Harness([path], idle_key=4)
    err = None
    for c in calls:
        try:
            h.execute(c)
        except BaseException as e:      # noqa: B902
            err = '%s in %s: %s' % (type(e).__name__, c, str(e)[:80])
    g = h.globals_
    return [str(x) for x in (g.get('fcTL') or [])], list(g.get('fcTS') or []), err


for title, data, calls in SCENES:
    a, sa, ea = build(p_old, data, calls); b, sb, eb = build(p_new, data, calls)
    if ea or eb:
        print('      %s: old %s; new %s' % (title, ea, eb))
    wa, wb = squeeze(''.join(a)), back('FitCheck', squeeze(''.join(b)))
    pa, pb = -(-len(a) // 14), -(-len(b) // 14)
    widest = max([(width(x.rstrip()), x) for x in b] or [(0, '')])
    lonely = [(k // 14 + 1, b[k].strip()) for k in range(len(b)) if k % 14 == 0 and k == len(b) - 1 and len(b[k].split()) <= 2]
    changed = sum(1 for x, y in zip(a, b) if x != y) + abs(len(a) - len(b))
    check(len(a) > 0 and wa == wb and ea == eb, 'R1 %s: the same words in both (%d lines of the old file, %d of the new; %d lines differ)'
          % (title, len(a), len(b), changed), (ea, eb) if (ea or eb) else [(x, y) for x, y in zip(a, b) if x != y][:2])
    check(pa == pb and sa == sb and not lonely, 'R2 %s: %d pages in both, the sections start on the same pages%s'
          % (title, pb, '' if len(a) == len(b) else ' (%d lines, where there were %d)' % (len(b), len(a))), (pa, pb, sa, sb, lonely))
    check(widest[0] <= 306, 'R3 %s: the widest line of the new file is %d pixels of 306' % (title, widest[0]), widest[1])

# ------------------------------------------------------------------------------------------------------ ResampLab
print('\nResampLab: the three paragraphs that rs_Para breaks at 45 characters')
H0 = 'H₀'; Z0 = 'z₀'
PARAS = [('A permutation test asks: if the group labels did not matter (' + H0 + '), how often would chance alone give a difference as big as the one we saw?',
          'A permutation test asks: if the group labels did not matter (' + H0 + '), how often would random shuffling alone give a difference as big as the one we saw?')]
for v in ('0.0000', '0.5000', '1.0000'):
    PARAS.append(('share = (below + half the ties)/B = ' + v, 'proportion = (below + ties/2)/B = ' + v))
for v in ('-0.1234', '+2.3456', '-12.3456'):
    PARAS.append((Z0 + ' = the normal quantile of the share = ' + v + ' (0 = no bias)', Z0 + ' = the normal quantile of the proportion = ' + v + ' (0 = no bias)'))
src = io.open(os.path.join('programs', B.PROGRAMS['ResampLab'][1] + '.txt'), encoding='utf-8').read()
for o, n in PARAS:
    lo, ln = para(o), para(n)
    piece = n.split(H0)[-1][:40] if H0 in n else n.split(' = ')[0]
    check(len(lo) == len(ln) and max(width(x) for x in ln) <= 296,
          'ResampLab: "%s...": %d lines before and %d now, the widest %d pixels of 296' % (n[:44], len(lo), len(ln), max(width(x) for x in ln)), ln)
check('random shuffling alone give a difference' in src and 'proportion = (below + ties/2)/B = ' in src and ' = the normal quantile of the proportion = ' in src,
      'ResampLab: the three texts stand in the new file as this script has them')

print('\n%d checks, %d failed%s' % (COUNT[0], len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
