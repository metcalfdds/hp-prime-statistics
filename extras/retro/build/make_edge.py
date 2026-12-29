"""make_edge.py: a program for the calculator that asks the arithmetic of a RetroRPN file for answers near the two ends of the Prime's range, and lists each one that is not mpmath's.
    python3 make_edge.py SOURCE.txt PREFIX NAME.txt"""
import re, sys
from mpmath import mp, mpf as M
mp.dps = 600; src, pre, out = sys.argv[1:4]; s = open(src, encoding='utf-8').read(); name = re.search(r'(\w+)\.txt$', out)[1].split('_')[0]
s = re.sub(r'\brt(?=[A-Z])', pre, s).replace('RPN_STK', 'RPE_' + pre.upper()); s = s.replace('EXPORT RetroRPN()', '%sMain()' % name); assert 'EXPORT RetroRPN' not in s
BIG = 'big'; Q = []
def q(op, st, want): Q.append((op, st, want))
for x in ('-1140.5', '-1141', '-1145.3', '-1148', '-1148.9', '-1149.5', '-2000', '1149', '1151', '1151.2'): q(16, [x], mp.exp(M(x)))
for x in ('-498.5', '-499', '-498.999', '-499.5', '-5000', '499', '499.5'): q(18, [x], M(10) ** M(x))
for y, x in (('0.5', '1657'), ('2', '-1657'), ('0.5', '1658'), ('-0.5', '1657'), ('-10', '-499'), ('10', '-499'), ('3', '-1045'), ('1E-250', '1.99'), ('1E-249', '2'), ('7', '590')): q(5, [y, x], M(y) ** int(x) if '.' not in x else M(y) ** M(x))
for y, x in (('1E-400', '1E-98'), ('1E-499', '50'), ('50', '1E-499'), ('1E499', '900'), ('900', '1E499'), ('1E498', '1E-498'), ('1E-498', '1E498'), ('1E300', '1E300')): q(41, [y, x], M(y) * M(x) / 100)
for y, x in (('1E498', '2E498'), ('9E499', '-9E499'), ('-9E499', '9E499'), ('1E-499', '1.5E-499'), ('2E-498', '1E-498'), ('1E-450', '1E450'), ('1E450', '1E-450'), ('80', '100')): q(42, [y, x], 100 * (M(x) - M(y)) / M(y))
for y, x in (('1E15', '7'), ('1E30', '7'), ('-1E15', '7'), ('1E15', '-7'), ('1E20', '0.7'), ('17', '-5'), ('-0.5', '3'), ('1E300', '7'), ('5.5', '2')): q(43, [y, x], M(y) - M(x) * mp.floor(M(y) / M(x)))
q(9, ['1E15'], mp.sin(mp.pi * (10 ** 15 % 360) / 180)); q(10, ['-1E12'], mp.cos(mp.pi * (-10 ** 12 % 360) / 180)); q(9, ['36000030'], M('.5')); q(9, ['-30'], M('-.5'))
q(22, ['1E-499', '3'], M('1E-499') ** (M(1) / 3)); q(7, ['1E-499'], M('1E-499') ** .5); q(6, ['1E-499'], M('1E499')); q(3, ['1E-250', '1E-249'], M('1E-499')); q(4, ['1E-499', '0.5'], M('2E-499')); q(8, ['1E-249'], M('1E-498'))
D = [('1E-499', '2E-499', '3E-499', '1E499'), ('1E499', '-1E499', '3E-499'), ('9E499', '-9E499', '2E-499', '4E-499'), ('9.1E499', '9.3E499', '1E-499', '9.7E499'), ('1E-499', '1E-499', '3E-499'), ('1E-300', '2E-300'), ('1E-499', '3E-499'), ('1E-499', '2E-499', '9E-499'), ('1E300', '2E300'), ('9E499', '-5E499'), ('9.9E499', '-9.9E499'), ('9E499', '9E499', '-9E499'), ('9E499', '9E499'), ('1E-250', '3E-250', '4E-250', '9E-250'), ('5', '5', '5'), ('1', '2', '3', '4'), ('1E499', '1E-10', '1E-10'), ('1.2', '2.4', '1.3', '1.3', '0', '1', '1.8', '0.8', '4.6', '1.4')]
def med(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
for d in D:
    v = [M(z) for z in d]; m = sum(v) / len(v)
    for op, w in ((65, sum(v)), (63, m), (64, mp.sqrt(sum((z - m) ** 2 for z in v) / (len(v) - 1))), (66, med(v)), (67, min(v)), (68, max(v))): q(op, list(d), w)
def lit(w):
    if abs(w) >= M('9.99999999999E499'): return '1E9', 0
    if abs(w) < M('0.99999999999E-499'): return '0', 1
    e = int(mp.floor(mp.log10(abs(w)))); m = mp.nstr(w / M(10) ** e, 13, strip_zeros=False); return ('%sE%d' % (m, e)), 1
P = pre.lower(); body = []
for k, (op, st, w) in enumerate(Q, 1):
    t, good = lit(w); L = '{' + ', '.join(reversed(st)) + '}'
    if op >= 63: L = '{' + ', '.join(st) + '}'
    body.append('  %sQq(%d, %d, %s, %s, %d);' % (pre, k, op, L, t, good))
s += '''
LOCAL @bad, @y;
@Pr(prS)
BEGIN
  IF @y > 210 THEN WAIT(-1); RECT_P(); @y := 0; END;
  TEXTOUT_P(prS, 2, @y, 2); @y := @y + 14;
END;
@Qq(qqK, qqN, qqL, qqW, qqG)
BEGIN
  LOCAL qqR, qqO;
  @A := 1; @X := {}; @S := {};
  IF qqN >= 63 THEN @X := qqL; qqR := @Stat(qqN); ELSE @S := qqL; qqR := @Calc(qqN); END;
  qqO := 0;
  IF qqG == 0 AND qqR(1) == 0 THEN qqO := 1; END;
  IF qqG == 1 AND qqR(1) == 1 THEN
    IF qqW == 0 THEN qqO := (qqR(2) == 0); ELSE qqO := (ABS(qqR(2) / qqW - 1) < 0.0000001); END;
  END;
  IF qqO == 0 THEN @bad := @bad + 1; @Pr(STRING(qqK) + ": op " + STRING(qqN) + " " + STRING(qqL) + " gave " + IFTE(qqR(1) == 1, STRING(qqR(2)), qqR(2)) + ", not " + IFTE(qqG == 1, STRING(qqW), "too big")); END;
END;
@Asks()
BEGIN
BODY
END;
EXPORT NAME()
BEGIN
  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;
  @bad := 0; @y := 0; RECT_P();
  @Init(); @Asks();
  @Pr("COUNT questions, " + STRING(@bad) + " wrong. end"); WAIT(-1);
  RETURN "COUNT questions, " + STRING(@bad) + " wrong";
END;
'''.replace('@', pre).replace('BODY', '\n'.join(body)).replace('NAME', name).replace('COUNT', str(len(Q)))
open(out, 'w', encoding='utf-8', newline='\n').write(s); print(out, len(Q), 'questions', len(s))
