"""test_BiNorm3D.py -- the four-point standard (verify/standard/README.md) for BiNorm3D. References: the density written out, the CEP from a 2,000-step sum over the angle and halving, both apart from the program's own way."""
from kit_number import *
L = Lab('programs/BiNorm3D_beta_ver06.txt', 'BINORM3D'); GO = [K(1)]; END = [K(4)]; SH = [0]
def counted(f, *a): SH[0] += 1; return f(*a)
L.wrap('bnShow', counted)
def run(ev, **k): SH[0] = 0; return L.run(GO + ev + k.pop('end', END), tmax=k.pop('tmax', 40), **k)
def dens(x, y, p): return math.exp(-(x * x - 2 * p * x * y + y * y) / (2 * (1 - p * p))) / (2 * math.pi * (1 - p * p) ** .5)
def inside(R, p):
    "P(x^2 + y^2 <= R^2): along the axes the variances are 1 + p and 1 - p; the radius is integrated by hand, the angle by a sum"
    n = 2000; s = 0
    for i in range(n):
        t = 2 * math.pi * (i + .5) / n; g = math.cos(t) ** 2 / (2 * (1 + p)) + math.sin(t) ** 2 / (2 * (1 - p)); s += (1 - math.exp(-R * R * g)) / (2 * g)
    return s / n / (1 - p * p) ** .5
def cep(p):
    a, b = .5, 1.5
    for _ in range(45): m = (a + b) / 2; a, b = (m, b) if inside(m, p) < .5 else (a, m)
    return a
C.ok('the reference itself: at ρ = 0 the CEP is sqrt(2 ln 2)', abs(cep(0) - (2 * math.log(2)) ** .5) < 1e-9)
# the same by counting: 400,000 pairs from Python's own random numbers
import random; R0 = random.Random(7); n = 0; c6 = cep(.6)
for _ in range(400000): x = R0.gauss(0, 1); y = .6 * x + .8 * R0.gauss(0, 1); n += x * x + y * y <= c6 * c6
C.ok('and at ρ = 0.6 half of 400,000 pairs lie inside it', abs(n / 400000 - .5) < .003, n / 400000)
SETR = lambda v: [K(30), P(1), F(v)]
def judge(name, r, p):
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    T = [mi(t) for t in last(r)]; w = ['ρ = ' + fx(p, 2), 'peak ' + fx(dens(0, 0, p), 3)]
    w.append('High where pairs (x, y) are common' + (': high x goes with high y.' if p > 0 else ': high x goes with low y.' if p < 0 else '. Here x tells nothing about y.'))
    C.ok(name, all(mi(x) in T for x in w) and abs(r.G['BN_RHO'] - p) < 1e-12, [x for x in w if mi(x) not in T])
RH = [0, .01, -.01, .1, .37, .6, .75, .76, .9, -.1, -.5, -.76, -.9]
for p in RH: judge('ρ = %s typed' % p, run(SETR(p)), p)
judge('0.123 typed is kept as 0.12', run(SETR(.123)), .12)
judge('ρ+ three times from 0.6: 0.9', run([S(2)] * 3), .9); r = run([S(2)] * 4); C.ok('and it says that it stops there', 'ρ stops at 0.9 here' in last(r))
judge('the minus key fifteen times: −0.9', run([K(45)] * 15), -.9); r = run([K(45)] * 16); C.ok('and it says that it stops there', 'ρ stops at −0.9 here' in last(r))
judge('down to exactly 0', run([S(1)] * 6), 0)
for v in (.91, -.901, 1, -1, 2, 60, 1e99):
    r = run(SETR(v)); C.ok('ρ = %s: refused in words, ρ stays 0.6' % v, not r.err and not r.left and len(r.msgs) == 1 and 'must be between -0.9 and 0.9' in r.msgs[0] and r.G['BN_RHO'] == .6, (r.err, r.msgs))
r = run(SETR([.1, .2])); C.ok('a list is not taken', not r.err and r.G['BN_RHO'] == .6, r.msgs)
judge('the form left with Esc: nothing changed', run([K(30), P(1), CANCEL]), .6)
# the heights that the pictures are drawn from
for p in (0, .6, -.9):
    r = run(SETR(p)); z = L.p.G['BNZ']; ok = True
    for nn, of, st in ((15, 0, 6 / 14), (11, 225, .6)): ok &= all(abs(z[of + j * nn + i] - dens(-3 + i * st, -3 + j * st, p)) < 1e-9 for j in range(nn) for i in range(nn))
    C.ok('346 heights of the surface at ρ = %s' % p, ok)
    e = [((L.p.G['BNEX'][i] - 103) / 27, (99 - L.p.G['BNEY'][i]) / 27) for i in range(122)]
    C.ok('the two ellipses at ρ = %s are levels k = 1 and k = 2, to a pixel' % p, all(abs(min(math.dist(q, (k * math.cos(a), k * (p * math.cos(a) + (1 - p * p) ** .5 * math.sin(a)))) for a in [j * math.pi / 720 for j in range(1440)])) < .035 for i, q in enumerate(e) for k in [1 + i // 61]))
C.ok('39 % and 86 %: 1 − e^(−1/2) and 1 − e^(−2)', fx(100 * (1 - math.exp(-.5)), 0) == '39' and fx(100 * (1 - math.exp(-2)), 0) == '86')
# from above
for p in RH:
    r = run(SETR(p) + [S(3)]); T = [mi(t) for t in last(r)]
    w = 'The average y (magenta) ' + ('rises only %s when x rises 1' % fx(p, 2) if p > 0 else 'falls only %s when x rises 1' % fx(-p, 2) if p < 0 else 'is 0 at every x')
    C.ok('from above, ρ = %s: what the magenta line says' % p, not r.err and w in T and ('Circles: x tells nothing about y' in T) == (p == 0), T[-9:])
def slice_(p, n):
    "n presses of Right (or Left) from 1.50"
    r = run(SETR(p) + [S(3)] + [K(8 if n > 0 else 7)] * abs(n)); x = max(-2.9, min(2.9, 1.5 + .25 * n)); T = [mi(t) for t in last(r)]; e = p * x
    dg = 3 if abs(x) < .1 else 2; ey = fx(e, dg) if abs(e) >= .5 * 10 ** -dg else '0'; ea = ey
    a = 'x₀ = %s: the average y is ρx₀ = %s, its SD %s' % (fx(x, 2), ey, fx((1 - p * p) ** .5, 2))
    if abs(1.5 + .25 * n) > 2.95: b = 'x₀ stops at %s2.9 here' % ('' if n > 0 else '−')
    elif p == 0: b = 'ρ = 0: x tells nothing about y. The average y is 0 at every x.'
    elif x == 0: b = 'x₀ = 0 is the mean of x. The average y there is the mean of y.'
    else: b = 'REGRESSION TO THE MEAN: x is at %s, average y only at %s.' % (fx(x, 2), ea)
    # a product that ends in 5 may go either way here: the runner counts in binary, the calculator in decimals
    alt = lambda t: t if abs(abs(e) * 10 ** dg % 1 - .5) > 1e-6 else t.replace(fx(abs(e), dg), fx(abs(e) - 1e-9, dg))
    C.ok('slice at %s, ρ = %s' % (fx(x, 2), p), not r.err and (mi(a) in T or mi(alt(a)) in T) and (mi(b) in T or mi(alt(b)) in T) and abs(r.G['BNX0'] - x) < 1e-9, (a, b, T[-6:]))
for p in (.6, 0, -.7, .9, .01):
    for n in (1, 5, 6, -4, -5, -6, -7, -17, -18): slice_(p, n)
for px, x in ((103, 0), (22, -2.9), (184, 2.9), (130, 1), (104, .05), (102, -.05), (76, -1)):
    r = run([S(3), TAP(px, 90)]); C.ok('a tap at x = %s puts the slice there' % x, not r.err and abs(r.G['BNX0'] - x) < 1e-9 and any('x₀ = ' + fx(x, 2) in mi(t) or mi('x₀ = ' + fx(x, 2)) in mi(t) for t in last(r)), (r.G['BNX0'], last(r)[-6:]))
r = run([S(3), TAP(104, 90)]); C.ok('next to the mean the average has a third decimal, so it differs from x', any('x is at 0.05, average y only at 0.030.' in t for t in last(r)), last(r)[-4:])
r = run([S(4)]); T = last(r); C.ok('3-D with the slice', 'cut at x₀ = 1.50' in T and 'top at y = 0.90' in T and 'REGRESSION TO THE MEAN: x is at 1.50, average y only at 0.90.' in T, T[-6:])
# the target
for p in RH:
    r = run(SETR(p) + [S(3), S(3)]); T = [mi(t) for t in last(r)]; c = cep(p)
    w = ['R = ' + fx(c, 3)] + (['is that same circle.', 'ρ = 0: a round pattern, as wide as it is long'] if p == 0 else ['too, in less area.', 'Pattern %s times as long as wide.  At ρ = 0, R = 1.177' % fx(((1 + abs(p)) / (1 - abs(p))) ** .5, 2)])
    C.ok('target, ρ = %s: R = %s' % (p, fx(c, 3)), not r.err and all(mi(x) in T for x in w) and abs(r.G['BN_CEP'] - c) < 1e-8, (w, T[-8:]))
    C.ok('  and Home gets it', fx(c, 3) in r.ret, r.ret)
r = run([S(3), S(3)] + [S(4)] * 10); T = last(r); k = L.p.G['BNSHIN']; C.ok('500 shots, about half inside', 'Shots: 500' in T and 'inside: %d (%s %%)' % (k, fx(k / 5, 0)) in T and 200 < k < 300, T[-8:])
sh = [((x - 103) / 27, (99 - y) / 27, i) for x, y, i in zip(L.p.G['BNSHX'], L.p.G['BNSHY'], L.p.G['BNSHI']) if x > 0]
C.ok('  each dot is green or orange as its place says', all(i == (math.hypot(x, y) <= c6) for x, y, i in sh if abs(math.hypot(x, y) - c6) > .04)); m = lambda f: sum(f(x, y) for x, y, _ in sh) / len(sh)
C.ok('  and they follow ρ = 0.6', abs(m(lambda x, y: x * y) / (m(lambda x, y: x * x) * m(lambda x, y: y * y)) ** .5 - .6) < .1)
r = run([S(3), S(3)] + [S(4)] * 11); C.ok('the eleventh time: 500 is the most', '500 shots is the most: Clear starts again' in last(r))
r = run([S(3), S(3), S(4), S(5)]); C.ok('Clear', 'No shots yet.' in last(r)); r = run([S(3), S(3), TAP(100, 100), S(2)]); C.ok('a tap fires 50; a new ρ clears them and says so', 'No shots yet.' in last(r) and 'A new ρ: the shots are cleared' in last(r) and has(r, 'Shots: 50'))
# drawing only when something changed
for w, ev, k in (('surface', [K(33)] * 3 + [TAP(100, 100)], 1), ('from above', [S(3), K(33), K(2), TAP(300, 100)], 2), ('target', [S(3), S(3), K(33), K(7), TAP(300, 100)], 3)):
    r = run(ev); C.ok('%s: keys and taps without a job draw nothing' % w, not r.err and not r.left and SH[0] == k, SH[0])
bad = []; deg = set()
for t in range(8):
    r = run([S(4)] + [K(12)] * 2 + [K(2)] * t + [K(8)] * 36, tmax=60)
    if r.err or r.left: bad.append(r.err)
    for i in pages(r)[t + 4:]:
        T = last(r) if i is None else txt(r, i); a = [re.fullmatch(r'turned (\d+)°', x) for x in T]; b = [re.fullmatch(r'seen from (\d+)° up', x) for x in T]; deg |= {(x[1], y[1]) for x in a if x for y in b if y}
        if not {'ρ = 0.60', 'peak 0.199', 'top at y = 0.90'} <= set(T): bad.append(T)
C.ok('36 turns at 8 heights of the eye: all words there every time', not bad and len(deg) == 288, (len(deg), bad[:1]))
r = run([K(7), K(2), S(1), S(3), K(8), S(5)]); C.ok('Reset: ρ 0.60, the slice back at 1.50', 'x₀ = 1.50: the average y is ρx₀ = 0.90, its SD 0.80' in last(r), last(r)[-4:])
# menu, timing, help, opening, end
r = run([K(8), K(30), P(6)]); C.ok('Frame timing: three times, and the surface as it was', not r.err and not r.left and '3-D frame' in r.msgs[0] and 'turned 45°' in last(r), r.msgs)
for nm, ev, pg in (('surface', [], 1), ('from above', [S(3)], 2), ('from above with the slice', [S(3), S(4)], 3), ('target', [S(3), S(3)], 5)):
    r = run(ev + [K(30), P(8)] + [K(1)] * (9 - pg)); q = [m[1] for i in pages(r) for t in txt(r, i) for m in [re.match(r'BiNorm3D help (\d)/8', t)] if m]; q = [x for i, x in enumerate(q) if i == 0 or q[i - 1] != x]
    C.ok('help from the %s opens at page %d and runs to 8' % (nm, pg), not r.err and not r.left and q == [str(i) for i in range(pg, 9)], (q, r.left))
r = run([K(30), P(8), K(1), K(4), K(30), P(9)], end=[]); C.ok('Esc leaves the help, Quit ends', not r.err and not r.left and r.ended)
r = run([K(30), P(8)] + [K(1)] * 8); C.ok('help: the numbers in it', has(r, 'f(0, 0) is 0.159 at ρ = 0, 0.199 at 0.6 and 0.365 at 0.9.') and [fx(dens(0, 0, p), 3) for p in (0, .6, .9)] == ['0.159', '0.199', '0.365'] and has(r, '1.101 at ρ = 0.6 and 0.988 at ρ = 0.9.') and [fx(cep(p), 3) for p in (.6, .9)] == ['1.101', '0.988'])
r = L.run([K(1), K(4)]); C.ok('the opening page: what it is for, what to do first, the version', has(r, 'What to do: press ρ+ and ρ− and watch the bell change shape.', 'The surface is high where pairs (x, y) are common.', 'BiNorm3D beta ver06'))
C.ok('Home gets the summary', r.ret == 'BiNorm3D: ρ = 0.60, E[Y | X = x] = 0.60 x; ρ in BN_RHO', r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
r = run([])
for a, b, w in ((1.5, -.75, 'x is at 1.50, average y only at −1.13.'), (-1.5, .75, 'x is at −1.50, average y only at −1.13.'), (-2, -.5, 'x is at −2.00, average y only at 1.00.')):
    L.p.G['BNX0'] = a; L.p.G['BNRHO'] = b; s = mi(L.f('bnReg')); C.ok('x₀ = %s, ρ = %s: the sentence has the signs' % (a, b), s == 'REGRESSION TO THE MEAN: ' + w and tw(s, 1) <= 312, (s, tw(s, 1)))
print("HP's published examples (beta ver06, round 129)")
def hpf(x, y): return dens((x + 1) / 1.5, (y - 1) / .5, .7) / .75
MA = [70, 75, 80, 80, 97, 99, 101]; RD = [88, 70, 90, 81, 91, 95, 93]; mean = lambda v: sum(v) / len(v); sd = lambda v: (sum((x - mean(v)) ** 2 for x in v) / len(v)) ** .5
rr = sum((x - mean(MA)) * (y - mean(RD)) for x, y in zip(MA, RD)) / 7 / sd(MA) / sd(RD); pr = mean(RD) + rr * sd(RD) / sd(MA) * (70 - mean(MA))
C.ok("HP's own numbers once more: .0400399 and .2971487; r .6477, SDs 11.7352 and 8.0255, prediction 79.77; t .65 and z .64", fx(hpf(1, 2), 7) == '0.0400399' and fx(hpf(-1, 1), 7) == '0.2971487' and (fx(rr, 4), fx(sd(MA), 4), fx(sd(RD), 4), fx(mean(RD), 4), fx(pr, 2)) == ('0.6477', '11.7352', '8.0255', '86.8571', '79.77') and fx(.12 * 29 ** .5 / (1 - .0144) ** .5, 2) == '0.65' and fx(28 ** .5 * math.log(1.12 / .88) / 2, 2) == '0.64', (hpf(1, 2), hpf(-1, 1), rr, pr))
for i, (bk, hp, mine, p, vw, tail) in enumerate((('program II-14, page 50; also for the HP-55 and the HP-65:', 'f(1, 2) = .0400399 and f(−1, 1) = .2971487', ['f(1, 2) = 0.0400399 and f(−1, 1) = 0.2971487'], .7, 1, ['cut at x₀ = 1.35', 'peak 0.223']),
        ('00075-90067, pages 55 and 56: the scores of 7 students,', 'r = .6477; the math score 70 predicts the reading 79.77', ['math 70 is −1.36 SD from its mean; times r = −0.88 SD', 'reading = 86.8571 − 8.0255 × 0.88 = 79.77'], .65, 2, ['REGRESSION TO THE MEAN: x is at −1.35, average y only at −0.88.']),
        ('pages 96 and 97: is a sample correlation r = 0.12 from', 't = .65, and z = .64 for a true correlation of 0', ['t = r√(n − 2)/√(1 − r²) = 0.651 with 29 df', 'z = √(n − 3) LN((1 + r)/(1 − r))/2 = 0.638'], .12, 2, ['The average y (magenta) rises only 0.12 when x rises 1'])), 1):
    r = run([K(30), P(7), P(i), K(1)]); T = [mi(t) for t in last(r)]; c = next(([mi(t) for t in txt(r, j)] for j in pages(r) if any(t.startswith("HP's example: ") for t in txt(r, j))), [])
    C.ok("HP's example %d: its book, HP's numbers and the same numbers here" % i, not r.err and not r.left and not r.msgs and all(mi(x) in c for x in [bk, hp] + mine), ([x for x in [bk, hp] + mine if mi(x) not in c], c))
    C.ok('  then the picture with ρ = %s' % p, abs(r.G['BN_RHO'] - p) < 1e-12 and r.G['BNVIEW'] == vw and all(any(mi(x) in t for t in T) for x in tail), T[-9:])
C.ok('  t must pass 2.05 with 29 df', abs(2.0452296 - 2.05) < .005); r = run([S(3), S(3), S(4), K(30), P(7), P(2), K(1)]); C.ok('  from the target view with shots: the view from above with the slice', not r.err and not r.left and r.G['BNVIEW'] == 2 and r.G['BNSLC'] == 1, r.err)
r = run([K(30), P(7), P(0)]); C.ok('  Cancel in the list: the picture as it was', not r.err and not r.left and r.G['BN_RHO'] == .6 and r.G['BNVIEW'] == 1, r.err)
layout(L); C.end()
