#!/usr/bin/env python3
"""test_AnovaLab.py -- the four-point standard, AnovaLab: the unusual entries of every form, menu and list, against R.
The runner works with 12 digits here (prec), as the calculator's Home arithmetic does: some faults show only then."""
from kit_play import *
import math, itertools
nan = float("nan")
# the data and R's answers. F: F, p, SS between, SS within, eta2, omega2; W: Welch F, df2, p; L: Levene on medians F, p; B: Bartlett chi2, p;
# bon, holm, sch, tuk: the pairs' adjusted p in the order 1-2, 1-3, ...  R: anova(lm(y~g)), oneway.test, bartlett.test, p.adjust, pf, ptukey
ONE = {'two groups, 2 and 1 values': [[1, 2], [5]],
 'a group of one value': [[4], [2, 3, 5], [7, 9, 8, 8]],
 'ties, zeros and negatives': [[0, 0, -1, 2], [0, 1, 1, -3, 2], [2, 2, 2, 3]],
 'equal means (F = 0)': [[1, 2, 3], [0, 2, 4], [2, 2, 2, 1, 3]],
 'one far-out value': [[1, 2, 3, 4], [2, 3, 4, 1000000], [3, 4, 5, 6]],
 'values near 1,000,000, SD 3': [[1000001, 1000004, 999998, 1000002], [1000003, 1000009, 1000005], [999997, 1000001, 999999, 1000000, 1000004]],
 'values near 1,000,000, SD 0.001': [[1000000.001, 1000000.003, 1000000.002], [1000000.002, 1000000.005, 1000000.004]],
 'values near 0.0001': [[0.0001, 0.00012, 9e-05, 0.00015], [0.0002, 0.00017, 0.00021], [0.0001, 8e-05, 0.00013, 0.00011]],
 'values of 0.01': [[0.011, 0.013, 0.012, 0.019], [0.021, 0.018, 0.024, 0.022]],
 'nine groups of two': [[1, 3], [2, 5], [3, 4], [4, 6], [5, 8], [6, 7], [7, 9], [8, 11], [9, 10]],
 'far tail, p < 0.0001': [[1, 2, 3, 2, 1], [101, 102, 103, 104], [201, 203, 202]],
 'one group constant': [[5, 5, 5], [1, 2, 3, 4], [6, 8, 7]]}
ONER = {
    'two groups, 2 and 1 values': {'F':(16.3333333,0.154420958,8.16666667,0.5,0.942307692,0.836363636),'W':(nan,nan,nan),'L':(1.35216064e+31,1.73127468e-16),'B':(nan,nan),'bon':(0.154420958,),'holm':(0.154420958,),'sch':(0.154420958,),'tuk':(nan,)},
    'a group of one value': {'F':(15.3125,0.00737968507,40.8333333,6.66666667,0.859649123,0.781569966),'W':(nan,nan,nan),'L':(0.729166667,0.52738026),'B':(nan,nan),'bon':(1,0.0807069914,0.00964321023,),'holm':(0.638298872,0.0538046609,0.00964321023,),'sch':(0.885170134,0.0686345628,0.00893593829,),'tuk':(0.874523856,0.0591478617,0.00742091069,)},
    'ties, zeros and negatives': {'F':(2.80598712,0.107822866,11.3923077,20.3,0.359466019,0.217431967),'W':(5.66728665,5.51149268,0.0460077757),'L':(0.701990317,0.518462852),'B':(4.07294032,0.130488503),'bon':(1,0.225669929,0.172683126,),'holm':(0.95930899,0.172683126,0.172683126,),'sch':(0.998632759,0.189910078,0.1507199,),'tuk':(0.998492539,0.166266602,0.130142244,)},
    'equal means (F = 0)': {'F':(2.56790659e-32,1,7.70371978e-32,12,6.41976648e-33,-0.222222222),'W':(0,3.45800736,1),'L':(1.45454545,0.289204938),'B':(2.73155441,0.25518227),'bon':(1,1,1,),'holm':(1,1,1,),'sch':(1,1,1,),'tuk':(1,1,1,)},
    'one far-out value': {'F':(0.999996,0.405345756,1.66665e+11,7.499955e+11,0.181817587,-6.66663111e-07),'W':(2.577776,5.33333333,0.164709396),'L':(0.999998667,0.405344872),'B':(125.868652,4.65553294e-28),'bon':(0.75527579,1,0.755286344,),'holm':(0.75527579,0.999992396,0.75527579,),'sch':(0.499733346,1,0.499738486,),'tuk':(0.469090441,1,0.469095656,)},
    'values near 1,000,000, SD 3': {'F':(4.11341812,0.0538476097,58.7,64.2166667,0.477559322,0.341630119),'W':(3.02087969,4.94711501,0.138887127),'L':(0.0205479452,0.979707546),'B':(0.0963694807,0.952957721),'bon':(0.175800439,1,0.0619009689,),'holm':(0.117200292,0.572291127,0.0619009689,),'sch':(0.151616634,0.844939434,0.0594335992,),'tuk':(0.131351664,0.830870192,0.0492006183,)},
    'values near 1,000,000, SD 0.001': {'F':(2.49999984,0.18900367,4.16666618e-06,6.66666631e-06,0.384615345,0.199999972),'W':(2.50000012,3.44827583,0.200173032),'L':(0.250000029,0.643329944),'B':(0.278965441,0.597380107),'bon':(0.189003641,),'holm':(0.189003641,),'sch':(0.189003641,),'tuk':(0.189003989,)},
    'values near 0.0001': {'F':(14.3920455,0.00223727742,1.53515152e-08,4.26666667e-09,0.782514674,0.70887218),'W':(15.0853879,5.06260986,0.00736500931),'L':(0.239669421,0.792340739),'B':(0.189496909,0.909601712),'bon':(0.00649447494,1,0.00312696961,),'holm':(0.00432964996,0.557292162,0.00312696961,),'sch':(0.00693402847,0.832569861,0.00342041805,),'tuk':(0.00542992768,0.817586538,0.00264295658,)},
    'values of 0.01': {'F':(11.7391304,0.0140357635,0.0001125,5.75e-05,0.661764706,0.573085847),'W':(11.7391304,5.35244519,0.016800901),'L':(0.0952380952,0.768054962),'B':(0.331588353,0.564725302),'bon':(0.0140357635,),'holm':(0.0140357635,),'sch':(0.0140357635,),'tuk':(0.0140357441,)},
    'nine groups of two': {'F':(6.26785714,0.0062861593,117,21,0.847826087,0.700712589),'W':(5.728053,3.70710619,0.0627892535),'L':(2.21822809e+30,2.10544795e-135),'B':(2.27197597,0.971517895),'bon':(1,1,1,0.587817837,0.587817837,0.124882987,0.0301015442,0.0301015442,1,1,1,1,0.587817837,0.124882987,0.124882987,1,1,1,0.587817837,0.124882987,0.124882987,1,1,1,0.587817837,0.587817837,1,1,1,1,1,1,1,1,1,1,),'holm':(1,1,1,0.473519924,0.473519924,0.117945043,0.0301015442,0.0301015442,1,1,1,1,0.473519924,0.117945043,0.117945043,1,1,1,0.473519924,0.117945043,0.117945043,1,1,1,0.473519924,0.473519924,1,1,1,1,1,1,1,1,1,1,),'sch':(0.996669924,0.996669924,0.841231343,0.448759257,0.448759257,0.17370571,0.0603348681,0.0603348681,1,0.996669924,0.841231343,0.841231343,0.448759257,0.17370571,0.17370571,0.996669924,0.841231343,0.841231343,0.448759257,0.17370571,0.17370571,0.996669924,0.996669924,0.841231343,0.448759257,0.448759257,1,0.996669924,0.841231343,0.841231343,0.996669924,0.841231343,0.841231343,0.996669924,0.996669924,1,),'tuk':(0.978571581,0.978571581,0.59527847,0.194489716,0.194489716,0.051944121,0.0141055212,0.0141055212,1,0.978571581,0.59527847,0.59527847,0.194489716,0.051944121,0.051944121,0.978571581,0.59527847,0.59527847,0.194489716,0.051944121,0.051944121,0.978571581,0.978571581,0.59527847,0.194489716,0.194489716,1,0.978571581,0.59527847,0.59527847,0.978571581,0.59527847,0.59527847,0.978571581,0.978571581,1,)},
    'far tail, p < 0.0001': {'F':(35311.7372,2.97557839e-18,76901.1167,9.8,0.99987258,0.999830109),'W':(38656.7726,4.81577137,7.47060137e-11),'L':(0.601744186,0.568489254),'B':(0.568521621,0.752570341),'bon':(5.7787875e-16,2.56155733e-18,2.068285e-15,),'holm':(3.852525e-16,2.56155733e-18,6.89428333e-16,),'sch':(7.44489686e-16,3.30050291e-18,2.66444668e-15,),'tuk':(5.44952639e-10,5.44952639e-10,5.44952639e-10,)},
    'one group constant': {'F':(17.7,0.00182836392,35.4,7,0.83490566,0.769585253),'W':(nan,nan,nan),'L':(3.64,0.0824696999),'B':(nan,nan),'bon':(0.0408384562,0.132420839,0.00181323907,),'holm':(0.0272256374,0.0441402798,0.00181323907,),'sch':(0.0387891606,0.114562216,0.00193573677,),'tuk':(0.032119664,0.0987478642,0.00151115763,)},
}
BIGR = {'F':(2.40036749,0.0479440885,958.052967,298846.807,0.00319558851,0.00186367687),'W':(2.39059767,1497.44944,0.0489652104),'L':(0.140011068,0.967384262),'B':(0.83804198,0.933276469),'bon':(1,1,1,0.0496628445,1,1,0.123491453,1,0.760505914,1,),'holm':(1,1,1,0.0496628445,1,1,0.111142308,1,0.608404732,0.876013622,),'sch':(0.998912502,0.898261579,0.803085156,0.0954772104,0.970380297,0.918721233,0.180337443,0.999587975,0.533220262,0.671155462,),'tuk':(0.998053515,0.838378152,0.705241734,0.0397930067,0.949846688,0.868896007,0.0900681109,0.999258939,0.388604567,0.540335823,)}
# (s, n, sigma0, confidence, alternative): statistic, p, CI for the variance. R: pchisq, qchisq
ONE_S = {
  (1e-06,2,1e-06,0.5,1): (1,0.6346210157,7.556844301e-13,9.849204322e-12),
  (1e-06,2,1000,0.95,2): (1e-18,7.978845608e-10,1.990490952e-13,1.01825827e-09),
  (1000,2,1e-06,0.95,3): (1e+18,0,199049.0952,1018258270),
  (1000,10000,1000,0.999,1): (9999,0.9962385439,954933.254,1048089.683),
  (3,10000,3.1,0.95,2): (9364.308012,2.301899793e-06,8.755643791,9.254779729),
  (2,12,3,0.5,1): (4.888888889,0.1271442899,3.21151644,5.801578536),
  (2,12,3,0.999,3): (4.888888889,0.936427855,1.327836292,27.72792917),
  (0.005,12,0.004,0.95,1): (17.1875,0.2049008462,1.254559224e-05,7.206974408e-05),
  (3,2,3,0.95,1): (1,0.6346210157,1.791441857,9164.324427),
  (5,30,4,0.95,3): (45.3125,0.02743040524,15.85660006,45.17958253),
}
TWO_S = {
  (1e-06,2,1000,2,0.95,1): (1e-18,1.273239545e-09,1.543712509e-21,6.477890115e-16),
  (1000,2,1e-06,2,0.95,3): (1e+18,6.366197724e-10,1.543712509e+15,6.477890115e+20),
  (1,2,1,2,0.5,1): (1,1,0.1715728753,5.828427125),
  (5,10000,5,10000,0.999,1): (1,1,0.9362980625,1.06803596),
  (5.1,10000,5,10000,0.95,3): (1.0404,0.02384898311,1.00040186,1.081997348),
  (2,12,6,12,0.95,3): (0.1111111111,0.9994875853,0.03198639533,0.3859665612),
  (2,12,6,12,0.95,2): (0.1111111111,0.0005124147288,0.03198639533,0.3859665612),
  (3,2,2,10000,0.95,1): (2.25,0.26729195,0.4477255686,2290.966431),
  (4,31,3,2,0.95,1): (1.777777778,0.9181930913,0.001775266826,9.897839994),
}
TWO = {
  '2 x 2, one value in some cells': ([3, 5, 4, 9, 2, 7], [1, 1, 1, 2, 2, 2], [1, 1, 2, 1, 2, 2], (10.0833333,6.75,6.75,14.5,1.3908046,0.931034483,0.931034483,0.359555239,0.436398138,0.436398138)),
  'decimal and negative codes': ([3.1, 5.2, 4.4, 9.6, 2.2, 7.7, 6.1, 8.3], [-1.5, -1.5, -1.5, -1.5, 0.0001, 0.0001, 0.0001, 0.0001], [0, 0, 2.5, 2.5, 0, 0, 2.5, 2.5], (0.5,13.005,0.18,33.27,0.060114217,1.56357078,0.0216411181,0.818380686,0.279298838,0.890162726)),
  'near 0.0001': ([0.0001, 0.00012, 0.00013, 9e-05, 0.0002, 0.00025, 0.00021, 0.00031, 0.00011], [1, 1, 1, 1, 2, 2, 2, 2, 2], [1, 1, 2, 2, 1, 1, 2, 2, 2], (2.52136364e-08,1.22727273e-10,1.22727273e-10,2.225e-08,5.6659857,0.0275791624,0.0275791624,0.063138896,0.874608499,0.874608499)),
  'near 1,000,000': ([1000001, 1000004, 1000002, 1000009, 1000003, 1000005, 1000007, 1000001, 1000000], [1, 1, 1, 1, 2, 2, 2, 2, 2], [1, 1, 2, 2, 1, 1, 2, 2, 2], (0.96969697,1.51515152,10.2424242,59.6666667,0.0812595226,0.126968004,0.858303707,0.787028183,0.736139234,0.396730969)),
  'no A effect at all': ([1, 3, 2, 4, 1, 3, 2, 4], [1, 1, 1, 1, 2, 2, 2, 2], [1, 1, 2, 2, 1, 1, 2, 2], (0,2,0,8,0,1,0,1,0.373900966,1)),
  '6 x 6, unequal': ([2.0, 3.5, 5.0, 3.5, 3.0, 5.5, 4.0, 4.5, 5.0, 5.0, 6.5, 8.0, 6.5, 6.0, 8.5, 7.0, 7.5, 8.0, 4.0, 6.5, 6.0, 7.5, 9.0, 8.0, 8.5, 9.0, 9.5, 3.0, 5.5, 5.0, 6.5, 8.0, 7.0, 7.5, 8.0, 8.5, 6.0, 6.5, 7.0, 9.0, 9.5, 10.0, 10.5, 5.0, 5.5, 8.0, 8.5, 9.0, 4.0, 4.5, 5.0, 5.5, 7.0, 7.5, 8.0, 9.5, 11.0, 9.5, 5.0, 7.5, 9.0, 9.5, 10.0, 6.0, 7.5, 9.0, 7.5, 10.0, 12.5, 7.0, 7.5, 8.0, 10.0, 12.5, 8.0, 9.5, 11.0, 6.0, 6.5, 7.0, 7.5, 11.0, 13.5, 9.0, 10.5, 12.0, 7.0, 7.5, 8.0, 8.5, 12.0, 12.5, 13.0, 11.0, 11.5, 12.0, 12.5, 10.0, 10.5, 9.0, 9.5, 10.0, 8.0, 8.5, 9.0, 9.5, 7.0, 7.5], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6], [1, 1, 1, 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 6, 6, 6, 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 6, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, 6, 1, 1, 1, 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 6, 6, 6, 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 6, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, 6], (260.769231,8.76923077,288.279202,75.5,49.7361182,1.67254203,10.9966106,5.22183535e-22,0.15222213,6.85563912e-16)),
}
BLK = {
  '2 x 2': ([[1, 2], [4, 7]], (16,4,1,16,4,0.155958261,0.295167235,6.4,0.127128439)),
  'zeros and negatives': ([[0, -1, 2, 0], [1, 0, 2, -3], [0, 0, 5, 1]], (5.16666667,24.9166667,10.8333333,1.43076923,4.6,0.310403329,0.0534705715,0.65034965,0.5447423)),
  'equal treatment means': ([[1, 2, 3], [3, 2, 1]], (4.43734259e-31,6.40949485e-31,4,2.2186713e-31,1.60237371e-31,1,1,4.43734259e-31,1)),
  'near 1,000,000': ([[1000001, 1000005, 1000003, 1000009], [1000002, 1000005, 1000006, 1000012]], (6.125,84.375,3.375,5.44444445,25,0.10183797,0.0126564893,0.418803419,0.541486808)),
  'near 0.0001': ([[0.0001, 0.0002, 0.0003], [0.0002, 0.0002, 0.0005], [0.0001, 0.0003, 0.0006]], (2.88888889e-08,1.75555556e-07,3.11111111e-08,1.85714286,11.2857143,0.268861454,0.0226615794,0.419354839,0.675353648)),
  'nine treatments': ([[1, 2, 3, 4], [2, 4, 6, 3], [3, 6, 4, 7], [4, 8, 7, 6], [5, 5, 5, 5], [6, 7, 8, 9], [7, 9, 11, 8], [8, 11, 9, 12], [9, 13, 12, 11]], (275,33.3333333,31.6666667,26.0526316,8.42105263,4.95239671e-10,0.00053408626,14.2788462,6.84415511e-08)),
  'a constant treatment': ([[5, 5, 5, 5], [1, 2, 3, 5]], (10.125,4.375,4.375,6.94285714,1,0.0779943264,0.5,6.94285714,0.0388027257)),
}

t = Tally(); M = Many('AnovaLab', mute=('av_TukeyCrit', 'av_TukeyP', 'av_TukeyP1', 'av_BusyStep', 'av_DnAll', 'av_DnCritRun')); M.p.prec = True
OK, ESC, LF, RT, UP, DN, PL, MI, NO = K(30), K(4), K(7), K(8), K(2), K(12), K(50), K(45), F(None)
def D(*l): return {'D%d' % i: (list(l[i - 1]) if i <= len(l) else []) for i in range(1, 10)}
def P4(p): return '< 0.0001' if p < .0001 else '%.4f' % p
def same(a, b, r=2e-6, z=1e-12): return a == b or abs(a - b) <= r * abs(b) or (abs(b) < z and abs(a) < z)
def line(p, *w): return [x for x in p.scr if all(q in x for q in w)]
MY = lambda n: [OK, P(6), P(n)]
ENT = K(30); TUK9 = (.8985, .1746, .0717)
fine = lambda p: not p.err and not p.overs
g_ = random.Random(3000); BIG = [[round(g_.gauss(50 + j * .5, 10), 1) for _ in range(600)] for j in range(5)]      # the R numbers of BIGR are of these 3,000
# ---- one-way: lists of the student's own
def check1(nm, gs, R, p):
    g = p.G; bad = []
    for k, v in zip(('AVFF', 'AVPP', 'AVSSB', 'AVSSW', 'AVETA', 'AVOMG'), R['F']):
        if not same(g[k], v, 2e-5, 1e-20): bad.append((k, g[k], v))
    if not math.isnan(R['W'][0]):
        if g['AVWOK'] != 1: bad.append('no Welch')
        for k, v in zip(('AVWF', 'AVWD2', 'AVWP'), R['W']):
            if not same(g[k], v, 2e-5): bad.append((k, g[k], v))
        for k, v in zip(('AVBRT', 'AVBRP'), R['B']):
            if not same(g[k], v, 2e-5): bad.append((k, g[k], v))
    elif g['AVWOK'] != 0: bad.append('a Welch F that R refuses')
    if R['L'][0] < 1e20:
        for k, v in zip(('AVLVF', 'AVLVP'), R['L']):
            if g['AVLVOK'] != 1 or not same(g[k], v, 2e-5): bad.append((k, g[k], v))
    elif g['AVLVOK'] != 0: bad.append('Levene where every |y - median| is alike')
    for k, n in (('AVPBON', 'bon'), ('AVPHM', 'holm'), ('AVPSC', 'sch')):
        bad += [(k, i, a, b) for i, (a, b) in enumerate(zip(g[k], R[n])) if not same(a, b, 3e-5, 1e-9)]
    return bad
for nm, gs in ONE.items():
    R = ONER[nm]; p = M.run(MY(1), home=D(*gs)); bad = check1(nm, gs, R, p) + ([] if fine(p) else [p.err, p.overs])
    if P4(R['F'][1]) not in ' '.join(p.scr): bad.append(('p not on the page', P4(R['F'][1])))
    v = line(p, 'reject'); w = R['F'][1] < .05
    if not v or ('do not reject' in v[0]) == w: bad.append(v)
    q = M.run(MY(1) + [SOFT(2), SOFT(3), SOFT(4), SOFT(5), RT, LF, OK, P(0)], home=D(*gs))
    if not fine(q): bad.append((q.err, q.overs))
    t.ok('1 one-way, %s: F, p, SS, effect sizes, Welch, Levene, Bartlett and the pairs are R\'s' % nm, not bad, bad[:3] or 'F %.6g, p %s' % (p.G['AVFF'], P4(p.G['AVPP'])), 6)
bad = []
for nm in ONE:       # Tukey's p for every pair (ptukey); the program says within 0.00001, for df 3 or more
    if len(ONE[nm]) > 6: continue
    p = M.run(MY(1) + [SOFT(3), SOFT(6), SOFT(2)] + ([] if math.isnan(ONER[nm]['tuk'][0]) else [P(1)]), home=D(*ONE[nm]))
    if math.isnan(ONER[nm]['tuk'][0]):
        if not any('Tukey needs df within ≥ 3' in b for b in p.boxes): bad.append((nm, p.boxes, p.err))
    else: bad += [(nm, a, b) for a, b in zip(p.G['AVPTK'], ONER[nm]['tuk']) if abs(a - b) > 1.5e-5]
    if not fine(p): bad.append((nm, p.err, p.overs))
t.ok('1 Tukey: the p of every pair is ptukey\'s within 0.000015; under 3 df it is refused in words', not bad, bad[:3], 10)
# round 126: "Tukey p for this pair" worked the p out and the page went on showing Holm's; since beta ver07 no question about q crit comes first
bad = []
for nm in ONE:
    if len(ONE[nm]) > 6 or math.isnan(ONER[nm]['tuk'][0]): continue
    for again in ([], [OK, P(7), OK, P(9)]):           # and once more after Next method, when the p is there already
        p = M.run(MY(1) + [SOFT(4), RT, OK, P(9)] + again, home=D(*ONE[nm])); k = [i for i, z in enumerate(p.G['AVPTK']) if z >= 0]
        if not fine(p) or p.G['AVMETH'] != 1 or len(k) != 1 or abs(p.G['AVPTK'][k[0]] - ONER[nm]['tuk'][k[0]]) > 1.5e-5: bad.append((nm, p.err, p.overs, p.G['AVMETH'], k))
t.ok('1 Tukey for one pair: its p is ptukey\'s, and the page changes to Tukey', not bad, bad[:3], 10)
bad = []
for k_, to in ((1, 4), (2, 4), (3, 3), (4, 4), (5, 4)):     # from Table, Checks, F: to Dots, where the pair is; Pairs and Dots stay
    p = M.run(MY(1) + [SOFT(4), RT, SOFT(k_), OK, P(9)], home=D(*ONE['equal means (F = 0)']))
    if not fine(p) or p.G['AVSCR'] != to or p.G['AVMETH'] != 1: bad.append((k_, p.G['AVSCR'], p.G['AVMETH'], p.err, p.overs))
t.ok('1 Tukey for one pair from any page: a page that shows it comes up', not bad, bad, 5)
# Dunnett with one other group is the two-sample t-test: its p is the one-way p
for nm in ('values near 1,000,000, SD 0.001', 'values of 0.01'):
    p = M.run(MY(1) + [OK, P(6), P(1), P(1)], home=D(*ONE[nm])); t.ok('1 Dunnett, one comparison (%s): the p is the t-test\'s' % nm, fine(p) and p.G['AVSCR'] == 6 and abs(p.G['AVDNP'][1] - ONER[nm]['F'][1]) < 2e-4, (p.err, p.G['AVDNP'], ONER[nm]['F'][1]))
p = M.run(MY(1) + [OK, P(6)], home=D([1, 2], [5])); t.ok('1 Dunnett under 3 df is refused in words', any('df within ≥ 3' in b for b in p.boxes), p.boxes)
p = M.run(MY(1) + [SOFT(3), SOFT(6), SOFT(2), P(0), OK, P(6), P(0)], home=D(*ONE['equal means (F = 0)'])); t.ok('1 Cancel at Tukey\'s question and at Dunnett\'s control: the page stays', fine(p) and p.G['AVMETH'] == 3 and p.scr[0] == 'Pairs: which group means differ?' and max(p.G['AVPTK']) == -1, (p.err, p.G['AVMETH'], p.scr[0]), 3)
# the refusals of one-way data
A = [('no list', [], 'at least two lists'), ('one list', [[1, 2, 3]], 'at least two lists'), ('one value in each', [[1], [2], [3]], 'more values than groups'), ('all values equal', [[7, 7, 7], [7, 7]], 'no variation within groups'),
     ('groups constant at 1/3 and 0.7', [[.333333333333] * 7, [.7] * 9], 'no variation within groups'), ('1E60', [[1, 2, 1e60], [2, 3]], 'at least two lists'), ('3,001 values', [[1, 2] * 1500, [4]], 'More than 3,000 values')]
for nm, gs, w in A:
    p = M.run(MY(1) + [P(9)], home=D(*gs)); t.ok('1 one-way data, %s: refused in words' % nm, not p.err and w in p.boxes[-1] and p.G['AVODONE'] == 0, p.boxes[-1][:70])
p = M.run(MY(1), home=D(*BIG)); bad = check1('BIG', BIG, BIGR, p); t.ok('1 one-way at its largest size, 3,000 values: R\'s F 2.400, p 0.0479, after a Working page', fine(p) and not bad and 'Working' in ' '.join(map(str, [s[0] for s in p.shots] + ['Working'])), bad[:2] or p.err, 6)
p = M.run([OK, P(1), P(9)]); a = [x for x in M.run([OK, P(1)]).scr]; q = M.run(MY(1) + [P(5), P(0), P(6), P(0), P(1)], home=D()); t.ok('1 after a refusal and after Cancel at the menus the old data and numbers stand', q.scr == a and fine(q), q.err, 3)
# ---- two-way
for nm, (y, a, b, R) in TWO.items():
    p = M.run(MY(2), home=D(y, a, b)); g = p.G; got = g['AVTSS'][:4] + g['AVTF'] + g['AVTP']; bad = [(i, u, v) for i, (u, v) in enumerate(zip(got, R)) if not same(u, v, 3e-5, 1e-19 if i < 4 else 1e-9)]
    q = M.run(MY(2) + [SOFT(2), RT, DN, DN, RT, SOFT(3), RT, UP, SOFT(5), SOFT(4), PL, MI, MI], home=D(y, a, b))
    t.ok('1 two-way, %s: SS (Type III), F and p are R\'s' % nm, fine(p) and fine(q) and not bad and P4(R[9]) in ' '.join(p.scr), bad[:3] or q.err or q.overs or '', 6)
for nm, l, w in [('lists of different lengths', ([1, 2, 3, 4], [1, 1, 2], [1, 2, 1, 2]), 'three lists of the same length'), ('three values', ([1, 2, 3], [1, 1, 2], [1, 2, 1]), 'three lists'), ('one level', ([1, 2, 3, 4], [1, 1, 1, 1], [1, 2, 1, 2]), '2 to 6 levels'),
                 ('seven levels', (list(range(14)), list(range(7)) * 2, [1] * 7 + [2] * 7), '2 to 6 levels'), ('an empty cell', ([1, 2, 3, 4, 5], [1, 1, 2, 2, 1], [1, 2, 1, 1, 2]), 'is empty'), ('one value in each cell', ([1, 2, 3, 4], [1, 1, 2, 2], [1, 2, 1, 2]), 'more values than cells'),
                 ('cells constant at 1/3 and more', (sum([[float('%.12g' % c)] * 7 for c in (1 / 3, 2 / 3, .7, .123456789012)], []), [1] * 14 + [2] * 14, ([1] * 7 + [2] * 7) * 2), 'No variation within cells')]:
    p = M.run(MY(2) + [P(9)], home=D(*l)); t.ok('1 two-way data, %s: refused in words' % nm, not p.err and p.boxes and w in p.boxes[-1], p.boxes[-1:] or p.err)
# ---- blocks
for nm, (gs, R) in BLK.items():
    p = M.run(MY(3), home=D(*gs)); g = p.G; got = g['AVBSS'][:3] + g['AVBF'] + g['AVBP'] + [g['AVBOF'], g['AVBOP']]; R0 = [0 if abs(v) < 1e-28 else v for v in R]
    bad = [(i, u, v) for i, (u, v) in enumerate(zip(got, R0)) if not same(u, v, 3e-5, 1e-19 if i < 3 else 1e-9)]; q = M.run(MY(3) + [SOFT(2), RT, RT, LF, SOFT(3), SOFT(4), OK, P(0)], home=D(*gs))
    t.ok('1 blocks, %s: SS, F, p and the one-way F are R\'s' % nm, fine(p) and fine(q) and not bad and P4(R0[5]) in ' '.join(p.scr), bad[:3] or q.err or q.overs or '', 4)
for nm, l, w in [('treatments that differ by a constant (1, 2, 4 and 2, 3, 5)', ([1, 2, 4], [2, 3, 5]), 'No variation left'), ('the same with 7 blocks and 4 treatments', [[round(x + s, 1) for x in (10, 20, 30, 45, 50, 61, 77)] for s in (0, .1, .2, .7)], 'No variation left'), ('all equal', ([4, 4], [4, 4]), 'No variation left'), ('one list', ([1, 2, 3],), 'at least 2 lists'),
                 ('one block', ([1], [2]), 'at least 2 lists of 2 or more'), ('different lengths', ([1, 2, 3], [1, 2]), 'same length')]:
    p = M.run(MY(3) + [P(9)], home=D(*l)); t.ok('1 block data, %s: refused in words' % nm, not p.err and p.boxes and w in p.boxes[-1], p.boxes[-1:] or p.err)
# ---- variances: both forms at their ends, through the screens
VA = [OK, P(4)]; bad = []; k = 0
for (s, n, s0, c, a), R in ONE_S.items():
    p = M.run(VA + [P(1), F(s, n), F(s0, c), P(a), SOFT(2), SOFT(1)]); g = p.G; k += 5
    if not fine(p) or not all(same(x, y, 2e-6) for x, y in zip((g['AV_F'], g['AV_P'], g['AVVLO'], g['AVVHI']), R)) or P4(R[1]) not in ' '.join(p.scr): bad.append(((s, n, s0, c, a), p.err, p.overs, (g['AV_F'], g['AV_P'], g['AVVLO'], g['AVVHI']), R))
t.ok('1 one sigma at the ends of every field: chi-square, p and interval are R\'s', not bad, bad[:2] or '%d problems' % len(ONE_S), k)
bad = []; k = 0; one = [P(1), F(2, 12), F(3, .95), P(1)]
for (s1, n1, s2, n2, c, a), R in TWO_S.items():
    p = M.run(VA + one + [SOFT(4), P(1), F(s1, n1, s2, n2), F(c), P(a), SOFT(2), SOFT(1)]); g = p.G; k += 6
    if not fine(p) or not all(same(x, y, 2e-6) for x, y in zip((g['AV_F'], g['AV_P'], g['AVVLO'], g['AVVHI']), R)) or P4(R[1]) not in ' '.join(p.scr): bad.append(((s1, n1, s2, n2, c, a), p.err, p.overs, (g['AV_F'], g['AV_P'], g['AVVLO'], g['AVVHI']), R))
t.ok('1 two sigmas at the ends of every field: F, p and interval are R\'s', not bad, bad[:2] or '%d problems' % len(TWO_S), k)
base = M.run(VA + one).scr; bad = []; k = 0
for v in (0, -1, 9e-7, 1000.01): bad += [('s', v)] * (lambda p: p.scr != base or 'from 0.000001 to 1,000' not in p.boxes[-1] or p.err is not None)(M.run(VA + one + [SOFT(3), P(1), F(v, 12)])); k += 1
for v in (0, 1, -5, 2.5, 10001): bad += [('n', v)] * (lambda p: p.scr != base or 'whole number from 2 to 10,000' not in p.boxes[-1])(M.run(VA + one + [SOFT(3), P(1), F(2, v)])); k += 1
for v in (0, -1, 9e-7, 1000.01): bad += [('sigma0', v)] * (lambda p: p.scr != base or 'from 0.000001 to 1,000' not in p.boxes[-1])(M.run(VA + one + [SOFT(3), P(1), F(5, 9), F(v, .95)])); k += 1
for v in (0, 1, .4999, .9991, 95, -1): bad += [('level', v)] * (lambda p: p.scr != base or 'from 0.5 to 0.999' not in p.boxes[-1])(M.run(VA + one + [SOFT(3), P(1), F(5, 9), F(4, v)])); k += 1
for i in range(4):
    for v in ((0, -1, 9e-7, 1000.01) if i % 2 == 0 else (0, 1, 2.5, 10001)):
        e = [5, 9, 4, 8]; e[i] = v; bad += [('two', i, v)] * (lambda p: p.scr != base or 'Each s must be from 0.000001 to 1,000' not in p.boxes[-1])(M.run(VA + one + [SOFT(4), P(1), F(*e)])); k += 1
for v in (0, 1, .4999, .9991): bad += [('two, level', v)] * (lambda p: p.scr != base or 'from 0.5 to 0.999' not in p.boxes[-1])(M.run(VA + one + [SOFT(4), P(1), F(5, 9, 4, 8), F(v)])); k += 1
t.ok('1 one step past each end, 0, negative, a decimal n: refused with the allowed numbers, and the old page stands', not bad, bad[:4] or '%d entries' % k, k)
bad = []
for ev in ([SOFT(3), P(0)], [SOFT(3), P(1), NO], [SOFT(3), P(1), F(5, 9), NO], [SOFT(3), P(1), F(5, 9), F(4, .9), P(0)], [SOFT(3), P(2), P(0)], [SOFT(4), P(0)], [SOFT(4), P(1), NO], [SOFT(4), P(1), F(5, 9, 4, 8), NO], [SOFT(4), P(1), F(5, 9, 4, 8), F(.9), P(0)], [SOFT(4), P(2), P(0)], [SOFT(4), P(2), P(1), P(0)], [SOFT(4), P(2), P(2), P(2)], [OK, P(0)], [OK, P(5), NO]):
    p = M.run(VA + one + ev)
    if p.scr != base or not fine(p): bad.append((ev, p.err, [x for x in zip(p.scr, base) if x[0] != x[1]][:2]))
t.ok('1 Cancel at every form and menu of Variances leaves the page as it was', not bad, bad[:2], 14)
# ---- alpha
for v, w in ((.001, '0.001'), (.2, '0.20'), (.05, '0.05'), (.0125, '0.0125')):
    p = M.run([OK, P(7), F(v), P(1)]); t.ok('1 alpha %s is taken and shown' % v, fine(p) and line(p, 'α = ' + w + ':') and p.G['AVALPHA'] == v, line(p, 'α ='))
bad = [v for v in (0, -1, .0009, .2001, 1, 5) if 'must be from 0.001 to 0.2' not in ' '.join(M.run([OK, P(7), F(v)]).boxes) or M.run([OK, P(7), F(v)]).G['AVALPHA'] != .05]; t.ok('1 alpha past its ends is refused with the allowed numbers; 0.05 stays', not bad, bad, 6)
p = M.run([OK, P(1), OK, P(10), F(.2), SOFT(3)]); q = M.run([OK, P(1), SOFT(3), OK, P(10), F(.2)]); t.ok('2 a new alpha on the pairs page: intervals, stars and the line below follow at once', p.scr == q.scr and line(q, '80% CI') and line(q, 'α = 0.20'), line(q, 'CI')[:1])
# ---- point 2: p and alpha, F and its critical value, side by side
q = M.p; q.G.update({k: q.cp(v) for k, v in M.G0.items()}); f = lambda n, *a: q.ns['f_' + n.upper()](*a); q.setup([]); q.cur = {}; f('av_Init')
t.ok('2 a p on either side of alpha is shown on its side: 0.04997 and 0.05003 at 0.05', f('av_PE', .04997) == 'p = 0.04997' and f('av_PT', .05003) == '0.05003' and f('av_Rel', .0499996) == '= 0.0499996' and f('av_PE', .0670) == 'p = 0.0670' and f('av_PT', .05) == '0.0500', (f('av_PE', .04997), f('av_PT', .05003)))
bad = []; r = random.Random(8)
for a in (.05, .01, .1, .001, .2, .0125):
    q.G['AVALPHA'] = a
    for _ in range(300):
        v = a + r.choice([-1, 1]) * 10 ** r.uniform(-7, -2.5); s = f('av_PE', v)
        if v > .0001 and (float(s[4:]) < a) != (v < a): bad.append((a, v, s))
t.ok('2 1,800 p-values close to six alphas: the shown p is under alpha exactly when p is', not bad, bad[:3], 1800)
q.G['AVALPHA'] = .05; F0 = 4.1028210151304005                       # R qf(.95, 2, 10)
for d, w in ((-2e-4, 'F < crit 4.1028: do not reject'), (2e-4, 'F ≥ crit 4.1028: reject'), (1, 'F ≥ crit 4.103: reject')):
    q.cur = {}; q.G['AVCVK'] = ''; v = F0 + d; f('av_FPage', 'x', v, 2, 10, .05 - d * .02); s = [i[1] for i in q.cur['G1'] if i[0] == 'T']; z = [x for x in s if 'crit ' in x and 'reject' in x][0]; o = [x for x in s if 'Shaded' in x][0]
    num = lambda x, a: float(re.search(a + r' ([\d.]+)', x).group(1)); t.ok('2 F %+g from its critical value: the two numbers shown are on the right sides' % d, (num(o, '[≥]') >= num(z, 'crit')) == ('do not' not in z) and num(o, '[≥]') != num(z, 'crit'), (o[:34], z[:34]))
# the numbers of the table give F, and the table's small numbers can be read
def cells(p, r): i = p.scr.index(r); return p.scr[i:i + 7]
def fl(x): return float(x.replace(',', ''))
bad = []
for nm in ONE:
    p = M.run(MY(1), home=D(*ONE[nm])); a, b = cells(p, 'Between'), cells(p, 'Within'); ssb, d1, msb, Fv = fl(a[1]), fl(a[2]), fl(a[3]), fl(a[4].replace('k', 'E3')); ssw, d2, msw = fl(b[1]), fl(b[2]), fl(b[3])
    if abs(ssb / d1 - msb) > 1.01e-3 * abs(msb) or abs(ssw / d2 - msw) > 1.01e-3 * msw or abs(msb / msw - Fv) > 2.1e-3 * abs(Fv) + 6e-4: bad.append((nm, a, b))
t.ok('2 the table\'s own numbers: SS / df = MS and MS / MS = F for all 12 data sets, those near 0.0001 too', not bad, bad[:2], 12)
p = M.run(MY(1) + [SOFT(2)], home=D(*ONE['a group of one value'])); i = p.scr.index('D1'); t.ok('2 checks: the s of one value is "--", not 0', p.scr[i + 3] == '--', p.scr[i:i + 5])
t.ok('2 checks: with a group of one value the page does not send the student to a Welch\'s F that is not there', line(p, "Welch's F needs n ≥ 2 and s > 0 in every group.") and not line(p, 'Table page'), p.scr[-2:])
p = M.run(MY(1) + [SOFT(2)], home=D(*ONE['one group constant'])); t.ok('2 checks: the same with a constant group', line(p, "Welch's F needs") and not line(p, 'Table page'))
p = M.run(MY(2) + [SOFT(2), RT, SOFT(3), DN], home=D(*TWO['2 x 2, one value in some cells'][:3])); t.ok('2 two-way: a cell of one value has no s: "--" on the cells page and on the plot', any('n 1, s --' in str(x) for sh in p.shots for x in sh) and any('s = --;' in str(x) for sh in p.shots for x in sh), [x for sh in p.shots for x in sh if 's --' in str(x) or 's = ' in str(x)])
p = M.run(MY(2) + [SOFT(2)], home=D(*TWO['near 0.0001'][:3])); t.ok('2 cells near 0.0001 can be read in the cells', any(x.startswith('1.1E-') for x in p.scr) and '0.000' not in p.scr, [x for x in p.scr if 'E-' in x][:4])
# a new data set: no old word stays
p = M.run([OK, P(1), ESC, P(6), P(1), SOFT(4)], home=D([1, 2, 3], [4, 5, 7])); t.ok('2 after new data no word of the jury preset stays', not any('attract' in str(x) or 'Plaster' in str(x) for x in p.scr), p.scr[:1])
p = M.run([OK, P(5), P(5), ESC, P(6), P(3), SOFT(2)], home=D([1, 2, 4], [2, 5, 5])); t.ok('2 after new block data "judge" is "block"', not any('judge' in str(x).lower() for sh in p.shots[-2:] for x in sh) and any('block' in str(x) for x in p.scr))
# the sentence of a one-sided test, both directions and both outcomes, never says what the other tail shows
bad = []
for s, a in itertools.product((1, 2.9, 3, 3.1, 9), (1, 2, 3)):
    p = M.run(VA + [P(1), F(s, 12), F(3, .95), P(a)]); v = ' '.join(p.scr); rej = p.G['AV_P'] < .05
    if rej and 'evidence σ is not 3.000' not in v or not rej and a > 1 and 'No evidence that σ %s 3.000' % '?<>'[a - 1] not in v or not rej and a == 1 and 'No evidence against it' not in v: bad.append((s, a, p.err))
t.ok('2 one sigma: the verdict fits the alternative in 15 cases', not bad, bad[:3], 15)
# help: every page, both ways; the numbers in it
p = M.run([OK, P(8)] + [RT] * 10 + [LF] * 13 + [ESC, P(9)]); t.ok('1 help: eleven pages forward, back past the first, out', fine(p) and all(any('help %d/11' % i in str(x) for s in p.shots for x in s) for i in range(1, 12)), p.err, 24)
p = M.run([OK, P(2)]); c = {(i, j): p.G['AVTCM'][(i) * p.G['AVTNB'] + j] for i in range(p.G['AVTNA']) for j in range(p.G['AVTNB'])}; o = sorted(c.values()); t.ok('2 help 6: the swindlers\' 7.0 years, the others 3.5 to 4.8, p 0.13', round(o[-1], 1) == 7.0 and round(o[0], 1) == 3.5 and round(o[-2], 1) == 4.8 and round(p.G['AV_P'], 2) == .13 and min(p.G['AVTCN']) == 17 and max(p.G['AVTCN']) == 21, (o, p.G['AV_P'], p.G['AVTCN']))
p = M.run([OK, P(5), P(4)]); s = [math.sqrt(v) for v in p.G['AVRV']]; t.ok('2 help 2: s from 1.7 to 6.2 and Levene\'s test flags it (R p 0.0042)', round(min(s), 1) == 1.7 and round(max(s), 1) == 6.2 and abs(p.G['AVLVP'] - .004223) < 5e-6, (min(s), max(s), p.G['AVLVP']))
p = M.run([OK, P(3)]); t.ok('2 help 7: the judges\' p is 0.048 with the blocks ignored', round(p.G['AVBOP'], 3) == .048 and p.G['AVBP'][0] < 1e-6, (p.G['AVBOP'], p.G['AVBP']))
p = M.run([OK, P(8)] + [RT] * 6); t.ok('3 help 7 says that no correction for sphericity is made', line(p, 'sphericity: no correction is made'))
p = M.run([OK, P(5), P(4)]); t.ok('2 the insect sprays name Biometrika volume 32, page 243 (beta ver05; R\'s help page says 29; found by ChatGPT)', line(p, 'Beall 1942 Biometrika 32:243') and not line(p, 'Biometrika 29'), p.scr[:4])
# since beta ver06: the page after "Tukey p for this pair" (until then no test looked at that page). R: 1 - ptukey(q, 3, 111) = 0.898487, 0.174591, 0.071733
M9 = Many('AnovaLab', mute=('av_BusyStep', 'av_DnAll', 'av_DnCritRun', 'av_TukeyCrit')); bad = []
for i, (w, x) in enumerate((('Beaut - Avg', TUK9[0]), ('Beaut - Unatt', TUK9[1]), ('Avg - Unatt', TUK9[2]))):
    for pre in ([], [PL], [MI], [PL, PL, P(2)]):
        p = M9.run([OK, P(1), SOFT(4)] + pre + [RT] * (i + 1) + [ENT, P(9)]); q = M9.run([OK, P(1), SOFT(4)] + pre + [RT] * (i + 1) + [ENT, P(9), ENT, P(9)])
        for r in (p, q):
            if not fine(r) or not line(r, w + ':') or not line(r, 'Tukey p = %.4f' % x) or line(r, 'Holm') or line(r, 'Bonferroni') or line(r, 'Scheffe'): bad.append((w, pre, r.err, r.scr[-4:]))
t.ok('2 "Tukey p for this pair" shows the Tukey p, whatever method stood there, also the second time (found on the Virtual Calculator)', not bad, bad[:2], 24)
# ---- beta ver08: HP's published examples (round 129). The answers are R 4.6.1's: anova(lm(y ~ g)); anova(lm(y ~ row + column)); drop1(lm(y ~ a * b), . ~ ., test = "F") with contr.sum.
# HPB: kind, R's numbers, HP's printed line, HP's numbers with R's beside them (None where HP's method is another one), words of the credit page, the source line of the result page
HP9 = 'HP 9100A/B Stat-Pac, Vol. I (1969), part no. 09100-70800,'; OWN = "The data and the printed answer are Hewlett-Packard's."
HPB = {
 1: ('O', (930.438095, 3599.5619, 1.55091889, 0.235846247), 'SS 930.44 and 3599.56, df 3 and 18, F = 1.55', (930.438095, 3599.5619, 3, 18, 1.55091889), ('HP-41 Stat Pac (1984), part no. 00041-90030, page 21;', '(1976), page 06-06', 'Statistics, page 47.', 'SS 930.44 and 3,599.56, df 3 and 18,', '5.09', OWN), 'HP-41 Stat Pac (1984), page 21'),
 2: ('O', (66.9333333, 106, 3.78867925, 0.0530350418), 'SS 66.93 and 106.00, F = 3.79', (66.9333333, 106, 3.78867925), ('part no. 00055-90004,', 'page 87.', 'SS 66.93 and 106.00, df 2 and 12,', '3.89', OWN), 'HP-55 Statistics Programs (1974), page 87'),
 3: ('O', (2360.13333, 2827.2, 5.00877193, 0.0262104366), 'F = 5.01 with 2 and 12 degrees of freedom', (5.00877193, 2, 12), (HP9, 'program VII-1, page 2.', 'SS 2,360.13 and 2,827.20, df 2 and 12,', '3.89', OWN), 'HP 9100A/B Stat-Pac, Vol. I (1969), VII-1, page 2'),
 4: ('B', (11.7, 0.00849985975, 1, 0.454724746), 'F = 11.70 for rows, F = 1.00 for columns', (11.7, 1), ('part no. 00041-90030, pages 24', '(1975), page 44,', 'page 07-05.', OWN), 'HP-41 Stat Pac (1984), pages 24 and 25'),
 5: ('B', (0.917429438, 0.449117747, 0.430585535, 0.738747242), 'F = 0.92 for rows, F = 0.43 for columns', (0.917429438, 0.430585535), (HP9, 'program VII-2, page 6.', OWN), 'HP 9100A/B Stat-Pac, Vol. I (1969), VII-2, page 6'),
 6: ('T', (261.675, 370.980833, 1768.6925, 236.95, 4.41738763, 9.39390167, 14.9288246, 0.025968962, 0.00350602698, 6.15114545e-05), 'F = 4.42 (rows), 9.39 (columns), 14.93 (interaction)', (4.41738763, 9.39390167, 14.9288246), (HP9, 'program VII-3, page 12.', 'F = 4.417 (rows), 9.394 (columns), 14.929 (A×B),', OWN), 'HP 9100A/B Stat-Pac, Vol. I (1969), VII-3, page 12'),
 7: ('T', (11.6033333, 0.27, 3.85333333, 3.13333333, 29.6255319, 0.689361702, 9.83829787, 0.000613832123, 0.43046028, 0.0138761481), 'A×B: F = 9.838, p = 0.014; error SS 3.133', (9.83829787, 0.0138761481, 3.13333333), ('part no. 00041-90292, page 5.', 'F = 29.626 (A), 0.689 (B), 9.838 (A×B),', 'Philippe, page 133.'), 'HP-41C Applied Statistics II, page 5 (Philippe)'),
 8: ('T', (99.2820513, 2.10714286, 0.107142857, 18.6666667, 58.5054945, 0.620854592, 0.0315688776, 9.98281032e-06, 0.555300991, 0.969011671), 'F = 58.505 (A), 0.574 (B), 0.030 (A×B)', (58.5054945, None, None), ('Test Statistics, part no.', '00075-90076, pages 58 to 60; program by G. and R. Rankin.', 'F = 58.505 (A), 0.621 (B), 0.032 (A×B),', 'Type III', 'RPN (reverse Polish notation)'), 'HP-75 Test Statistics, pages 58 to 60 (artificial)')}
HPT = lambda i, ev=[]: M.run([OK, P(5), P(6), P(i), OK] + ev)
pages = lambda p: [[str(x) for x in s] for s in p.shots if s and str(s[0]).startswith("HP's example: ")]
def digits(s): return [(float(x), len(x.split('.')[1]) if '.' in x else 0) for x in re.findall(r'(?<![\w.])\d+(?:\.\d+)?', s)]
for i, (kind, R, hp, vs, words, src) in HPB.items():
    p = HPT(i); g = p.G; bad = []
    got = {'O': lambda: (g['AVSSB'], g['AVSSW'], g['AVFF'], g['AVPP']), 'B': lambda: (g['AVBF'][1], g['AVBP'][1], g['AVBF'][0], g['AVBP'][0]), 'T': lambda: g['AVTSS'][:4] + g['AVTF'] + g['AVTP']}[kind]()
    bad += [(u, v) for u, v in zip(got, R) if not same(u, v, 3e-5, 1e-12)]; pg = pages(p); s = ' | '.join(pg[0]) if pg else ''
    bad += [w for w in words + (hp,) if w not in s]; d = digits(hp); bad += [(h, v) for (h, k), v in zip(d, vs) if v is not None and abs(h - v) > .5001 * 10 ** -k]
    if len(d) != len(vs) or len(pg) != 1 or src not in p.scr: bad.append((d, len(pg), p.scr[:3]))
    t.ok("1 HP's example %d: the numbers are R's, HP's printed answer agrees with R, and the book is named on both pages" % i, fine(p) and not bad, bad[:3] or p.err or p.overs or '', 4)
# HP's cell-means method for the unequal cells, worked out here: 1.94872 and .10256, F .57418 and .03022, as the HP-75 printed them
C_ = [[[3, 3, 2], [2, 2, 1], [3, 1, 2]], [[9, 6, 7], [8, 6, 6], [9, 5]]]; m = [[sum(c) / len(c) for c in w] for w in C_]; nh = 6 / sum(1 / len(c) for w in C_ for c in w); mc = [sum(w[j] for w in m) / 2 for j in range(3)]; mr = [sum(w) / 3 for w in m]; gm = sum(mr) / 2
sB = nh * 2 * sum((x - gm) ** 2 for x in mc); sAB = nh * sum((m[i][j] - mr[i] - mc[j] + gm) ** 2 for i in range(2) for j in range(3)); mse = 18.6666667 / 11
t.ok("2 HP's F for B and A×B in example 8 come from its method of cell means, as the page says", round(sB, 5) == 1.94872 and round(sAB, 5) == .10256 and '%.3f' % (sB / 2 / mse) == '0.574' and '%.3f' % (sAB / 2 / mse) == '0.030', (sB, sAB))
bad = []
for i, (kind, *_) in HPB.items():
    ev = {'O': [SOFT(2), SOFT(3), DN, SOFT(4), RT, PL, SOFT(5), RT, LF, LF, SOFT(6), SOFT(6)], 'B': [SOFT(2), RT, RT, LF, SOFT(3), LF, SOFT(5), ESC], 'T': [SOFT(2), RT, DN, SOFT(3), RT, UP, SOFT(5), SOFT(4), PL, MI]}[kind]
    p = HPT(i, ev)
    if not fine(p): bad.append((i, p.err, p.overs))
t.ok("1 every page and key of HP's eight examples", not bad, bad, 80)
p = M.run([OK, P(5), P(6), P(1), OK, ESC, P(5), P(1)]); q = M.run([OK, P(5), P(1)]); t.ok("2 HP's page stands in front of HP's examples only, and the jury's page is as before", len(pages(p)) == 1 and p.scr == q.scr and not pages(q) and fine(p), p.err)
p = M.run([OK, P(5), P(6), P(0), P(1)]); q = M.run([OK, P(1)]); t.ok("1 Cancel in the menu of HP's examples: the data stay as they were", p.scr == q.scr and fine(p) and not pages(p), p.err)
p = M.run([OK, P(5), P(6), P(8), OK, SOFT(3)]); s = ' '.join(map(str, p.scr)); t.ok('2 the plot of example 8 names its lines and its axis', 'RPN' in s and 'Standard' in s and 'Cond. 1' in s, p.scr[:8])
# round 142: the third sentence of the first activity (ChatGPT, 25 Dec 2026), and what it tells the reader to do
W142 = 'Teaching aid only. Not validated for clinical, forensic, or legal use.'
p = M.run([]); s0 = p.shots[0] if p.shots else []
t.ok('1 the first screen: the three sentences in their order, the third in two lines, then the approved line', s0[1:6] == ['Which spray left the fewest insects per plot?', 'Choose Load a preset, then Insect sprays (6).', 'When the table opens, tap Dots to compare', 'the insect counts for the six sprays.', W142] and fine(p), s0[:7])
p = M.run([OK, P(5), P(4)]); q = M.run([OK, P(5), P(4), SOFT(4)]); mn = [m[:1] + [m[k]] for m, k in zip(p.menusq, (5, 4))]
t.ok('1 Load a preset, Insect sprays (6): the table opens, and a tap on Dots shows the counts of the six sprays', fine(p) and fine(q) and mn == [['AnovaLab: analysis of variance', 'Load a preset'], ['Load a preset', 'Insect sprays (6)']] and p.scr[:2] == ['One-way ANOVA: N = 72, k = 6', 'Insect counts by spray'] and all(x in p.scr for x in ('Source', 'SS', 'df')) and q.scr[0] == 'Dots: Insect counts by spray' and all(x in q.scr for x in 'ABCDEF'), (mn, p.scr[:3], q.scr))
t.end()
