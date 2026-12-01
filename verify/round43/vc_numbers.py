# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 43: the texts of the final file's captures on the Virtual Calculator (verify/round43/vc/) set
beside the texts that the exact numbers give for the same page, as IDLab writes them (verify/round43/idlab_ref.py: mpmath,
from the paper's formulas).  tesseract reads each capture whole; vcdrive.norm keeps its letters and digits, and each
expected text, normalized the same way, must be found in it.  Round 42's vc_numbers.py was the model.

  the chart: its title and its three lines, on every capture of the chart;
  the pages of the five pieces: every line with a number, for each femur, number of matches and sample that the tour set;
  the prior page: its three lines for each N;
  the LRs that diagnostics/IdSeedA_beta1.txt and IdSeedZ_beta1.txt put into D1 (verify/round43/make_idseed.py);
  the help pages: every line with a digit, as the source writes it; the message boxes and the returned lines.

A text that tesseract cannot read is counted and listed, never skipped in silence.

    python3 verify/round43/vc_numbers.py [--dir verify/round43/vc]
"""
import os, sys, re, io
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import mpmath as mp  # noqa: E402
import idlab_ref as REF  # noqa: E402
import vcdrive as V  # noqa: E402
D = sys.argv[sys.argv.index('--dir') + 1] if '--dir' in sys.argv else os.path.join(HERE, 'vc')
SRC = io.open(os.path.join(ROOT, 'candidates', 'IDLab_beta_ver01.txt'), encoding='utf-8').read()
MINUS, TIMES = chr(8722), chr(215)
FOUND, MISSED, SEEN = [0], [], set()
NM = ['Sex', 'Age', 'Stature', 'Teeth', 'Fracture']
FR = REF.FRAC


def n(t): return V.norm(t).lower()


def boxtext(path):
    """the words of a message box alone: the capture cut to the extent of the box's fill, RGB(232,241,246)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


def ocr(name, box=False):
    p = os.path.join(D, name + '.png')
    if not os.path.exists(p): return None
    t = n(V.ocr(p, None, 6))
    if box: t += ' ' + n(boxtext(p))
    return t


def expect(name, texts, box=False):
    t = ocr(name, box)
    SEEN.add(name)
    if t is None:
        MISSED.append((name, '(no capture)')); return
    for x in texts:
        # tesseract reads the times sign as a letter x, or drops it: in a line with the sign, the letter x is set aside
        if n(x) in t or (TIMES in x and n(x).replace('x', '') in t.replace('x', '')): FOUND[0] += 1
        else: MISSED.append((name, x))


def chart(lrs, use, names, sel, setn, nn, extra=(476, 0, 1)):
    """the chart's title and three lines, from the reference"""
    p = REF.prod(lrs, use); ku = sum(use)
    title = '%s: %d of %d in use' % ("W. Johnson's case" if setn == 1 else 'My LRs in D1', ku, len(lrs))
    l1 = 'Product of %d: LR %s, %s' % (ku, REF.big(p), REF.words(p))
    if setn == 2:
        l2 = '%s of D1: %s, %s' % (names[sel - 1], REF.big(lrs[sel - 1]), REF.words(lrs[sel - 1]))
    else:
        fem, mt, fr = extra
        s_ = FR[fr - 1]
        g_ = 'Korean War MIAs' if fr == 1 else s_[0]
        l2 = {1: 'Sex: male by the pelvis; LR %s' % REF.big(lrs[0]),
              2: 'Age: both joints of the pelvis at stage 2; LR %s' % REF.big(lrs[1]),
              3: 'Stature: a femur %d mm long; LR %s' % (fem, REF.big(lrs[2])),
              4: 'Teeth: %s of 29,152 people matched; LR %s' % (REF.F(mt, 0), REF.big(lrs[3])),
              5: 'Fracture: %s of %s (%s); LR %s' % (REF.F(s_[3], 0), REF.F(s_[2], 0), g_, REF.big(lrs[4]))}[sel]
    if not use[sel - 1]: l2 += ', left out'
    l3 = 'If he is 1 of %s, the chance that it is him: %s' % (REF.F(nn, 0), REF.pct(REF.post(p, nn)))
    return [title, l1, l2, l3]


def case(fem=476, mt=0, fr=1):
    return [REF.lr_sex(), REF.lr_age(), REF.lr_stat(fem), REF.lr_teeth(mt), REF.lr_frac(fr)]


C0 = case()
U5 = [1] * 5
# ---- start and chart
expect('start_case', chart(C0, U5, NM, 1, 1, 40479))
for nm, use, sel in (('age', U5, 2), ('sex', U5, 1), ('fracture', U5, 5), ('teeth', U5, 4), ('drop_teeth', [1, 1, 1, 0, 1], 4),
                     ('putin_teeth', U5, 4), ('minus', [1, 1, 1, 0, 1], 4), ('plus', U5, 4), ('one_left', [0, 0, 0, 0, 1], 4),
                     ('after_refuse', [0, 0, 0, 0, 1], 5), ('case_again', U5, 1)):
    expect('chart_' + nm, chart(C0, use, NM, sel, 1, 40479))
expect('chart_refuse_drop', ['At least one piece of evidence must stay in use, so Fracture was not left out.'], box=True)
# ---- the pages of the pieces
sa, sb = mp.mpf(427) / 432, mp.mpf(7) / 361
f4 = lambda x: REF.fixed(x, 4)
expect('detail_sex', ['Scored male among 793 skeletons of known sex:', '427 (%s%%)' % REF.fixed(100 * sa, 1), '7 (%s%%)' % REF.fixed(100 * sb, 1),
                      'If it is him, the chance of male is 427/432 = %s.' % f4(sa),
                      '(%s + %s)/2 = %s.' % (f4(sa), f4(sb), f4((sa + sb) / 2)),
                      'LR = %s/%s = %s: %s.' % (f4(sa), f4((sa + sb) / 2), REF.big(REF.lr_sex()), REF.words(REF.lr_sex())),
                      'Even a perfect method gives at most 1/(1/2) = 2, because'])
ag, au = mp.mpf('0.38') / mp.mpf('0.2916'), mp.mpf('0.0958') / mp.mpf('0.0635')
expect('detail_age', ['0.38', '0.2916', '0.0958', '0.0635', '0.0381', '0.0237',
                      'Each joint alone: LR %s and %s; their product,' % (REF.big(ag), REF.big(au)),
                      '%s, would overstate the evidence, because the two' % REF.big(ag * au),
                      'joints age together: their correlation at a fixed age is 0.37.',
                      'So both were taken together: LR = 0.0381/0.0237 = %s.' % REF.big(REF.lr_age()),
                      'are 32,628 people, 20 or older, reported missing in October'])
for nm, fem in (('stature', 476), ('stature477', 477), ('stature487', 487), ('stature_tap', 470), ('stature500', 500)):
    a_, b_ = REF.stat_d(fem)
    expect('detail_' + nm, ['Femur %d mm: %s if him, %s if someone else' % (fem, REF.num(a_), REF.num(b_)),
                            'LR = %s/%s = %s: %s' % (REF.num(a_), REF.num(b_), REF.big(a_ / b_), REF.words(a_ / b_)),
                            "The case's femur: 476 mm.  From 476 to 543 mm the LR is over 1."])
C1 = case(500)
expect('detail_stature_chart', chart(C1, U5, NM, 3, 1, 40479, (500, 0, 1)))
for nm, mt in (('teeth', 0), ('teeth1', 1), ('teeth11', 11)):
    expect('detail_' + nm, ['Of 29,152 people, %s had this pattern, so its frequency is' % REF.F(mt, 0),
                            '(%s + 1)/(29,152 + 1), and LR = %s: %s.' % (REF.F(mt, 0), REF.big(REF.lr_teeth(mt)), REF.words(REF.lr_teeth(mt))),
                            '1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16'])
C2 = case(500, 11)
expect('detail_teeth_chart', chart(C2, U5, NM, 4, 1, 40479, (500, 11, 1)))
rows = []
for k_, s_ in enumerate(FR):
    g_ = 'Korean War MIAs' if k_ == 0 else s_[0]
    rows += [g_, REF.F(s_[2], 0) + ' ' + REF.F(s_[3], 0) + ' ' + REF.big(REF.lr_frac(k_ + 1))]
for nm in ('fracture', 'fracture3'):
    expect('detail_' + nm, rows)
C3 = case(500, 11, 3)
expect('detail_fracture_chart', chart(C3, U5, NM, 5, 1, 40479, (500, 11, 3)))
expect('detail_case_again', chart(C0, U5, NM, 1, 1, 40479))


# ---- the prior page
def prior(lrs, nn):
    pr = REF.prod(lrs); odds = pr / (nn - 1)
    os_ = (REF.big(odds) + ' to 1') if odds >= 1 else ('1 to ' + REF.big(1 / odds))
    return ['N = %s: prior odds 1 to %s; LR %s' % (REF.F(nn, 0), REF.F(nn - 1, 0), REF.big(pr)),
            'Posterior odds = LR ' + TIMES + ' prior odds = ' + os_, 'The chance that it is him: ' + REF.pct(REF.post(pr, nn))]


for nm, nn in (('prior', 40479), ('n50000', 50000), ('n2', 2), ('n105847', 105847), ('n1e9', 1000000000), ('n10000', 10000), ('n40479', 40479)):
    expect('prior_' + nm, prior(C0, nn))
expect('prior_chart', chart(C0, U5, NM, 1, 1, 40479))
# ---- the help pages: every line with a digit, as the source writes it
body = re.search(r'^idHelp\(\)\s*BEGIN(.*?)^END;', SRC, re.S | re.M).group(1)
for i, pg in enumerate(re.split(r'idPgEnd\(', body)[:12]):
    lines = [x.replace('" + idMn + "', MINUS) for x in re.findall(r'idLn\("((?:[^"]|" \+ idMn \+ ")*)"', pg)]
    expect('help_help_%d' % (i + 1), [x for x in lines if re.search(r'\d', x)])
expect('help_chart', chart(C0, U5, NM, 1, 1, 40479))


# ---- the returned lines, and the seeded LRs
def returned(lrs, use, nn):
    p = REF.prod(lrs, use)
    return 'IDLab: LR %s from %d of %d; with N = %s, the chance that it is him is %s; see ID_VALS' % (
        REF.big(p), sum(use), len(lrs), REF.F(nn, 0), REF.pct(REF.post(p, nn)))


expect('quit_returned', [returned(C0, U5, 40479)], box=True)
GA = [mp.mpf(2), mp.mpf(15), mp.mpf('0.5'), mp.mpf(1000)]
NA = ['LR 1', 'LR 2', 'LR 3', 'LR 4']
expect('seeded_idseeda_beta1', ['IdSeedA: D1 holds 4 LRs: 2, 15, 0.5 and 1,000'], box=True)
expect('seeded_mine', chart(GA, [1] * 4, NA, 1, 2, 40479))
expect('seeded_lr3', chart(GA, [1] * 4, NA, 3, 2, 40479))
expect('seeded_drop3', chart(GA, [1, 1, 0, 1], NA, 3, 2, 40479))
expect('seeded_refuse_detail', ["LR 3 came from D1, so it has no page of its own; only the five pieces of W. Johnson's case have one (Menu)."], box=True)
expect('seeded_after_refuse', chart(GA, [1, 1, 0, 1], NA, 3, 2, 40479))
expect('seeded_returned_a', [returned(GA, [1, 1, 0, 1], 40479)], box=True)
GZ = [mp.mpf('1e20')] * 10
expect('seeded_idseedz_beta1', ['IdSeedZ: D1 holds 10 LRs of 1E20'], box=True)
expect('seeded_mine_z', chart(GZ, [1] * 10, ['LR %d' % i for i in range(1, 11)], 1, 2, 40479))
expect('seeded_prior_z', prior(GZ, 1000000000))
expect('seeded_chart_z', chart(GZ, [1] * 10, ['LR %d' % i for i in range(1, 11)], 1, 2, 1000000000))
expect('seeded_returned_z', [returned(GZ, [1] * 10, 1000000000)], box=True)
caps = sorted(f[:-4] for f in os.listdir(D) if f.endswith('.png'))
print('%d captures; %d of them set beside the exact numbers\' texts; the others: %s' % (len(caps), len([c for c in caps if c in SEEN]),
                                                                                    ', '.join(c for c in caps if c not in SEEN)))
print('%d texts found on the captures, %d not found' % (FOUND[0], len(MISSED)))
for x in MISSED:
    print('  NOT FOUND  %-26s %s' % x)
