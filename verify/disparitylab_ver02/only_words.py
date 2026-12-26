#!/usr/bin/env python3
"""only_words.py -- does DisparityLab beta ver02 differ from beta ver01 in its words only, and are they the approved ones?
  1. The inputs: ver01's words.py and template with the 138 replacements of approved_wording.json, applied by line and by place in
     the line, must be ver02's, apart from the lines that carry the version, the date of the copyedit and a source.
  2. The code: each text between quotes and each comment is taken out of both programs, and the lines that are left must be the same.
     The pages that the maker wraps (Help, the examples, the quiz) are left out, because their number of lines follows the words.
  3. The runs: both programs get the same 300 random sessions of keys, taps and numbers, with the same random draws.  What they
     keep in Home, the numbers that they refuse and the count of right quiz answers must be the same.
It needs only Python and takes about 20 seconds."""
import io, json, os, random, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); V1 = os.path.join(REPO, 'verify', 'disparitylab_ver01')
OLD = os.path.join(V1, 'DisparityLab_beta_ver01.txt'); NEW = next(p for p in (os.path.join(REPO, d, 'DisparityLab_beta_ver02.txt') for d in ('candidates', 'programs', 'verify/disparitylab_ver02')) if os.path.exists(p))
rd = lambda p: io.open(p, encoding='utf-8').read().split('\n'); bad = 0
def say(name, good, detail=''):
    global bad; bad += not good; print(('PASS ' if good else 'FAIL ') + name + ('' if good else '   ' + str(detail)[:600]), flush=True)
W = json.load(io.open(os.path.join(HERE, 'approved_wording.json'), encoding='utf-8'))['files']; n = 0; left = []
for f, rs in W.items():
    a, b = rd(os.path.join(V1, f)), rd(os.path.join(HERE, f))
    for r in sorted(rs, key=lambda r: (r['line'], -r.get('literal', 0))):
        l = a[r['line'] - 1]
        if 'literal' in r: m = list(re.finditer(r'"[^"]*"', l))[r['literal'] - 1]; good = m.group(0) == '"%s"' % r['old']; l = l[:m.start()] + '"%s"' % r['new'] + l[m.end():]
        else: good = l.count(r['old']) == 1; l = l.replace(r['old'], r['new'])
        a[r['line'] - 1] = l; n += good
    q = lambda l: re.sub(r"\\'", "'", re.sub(r"(?<![\w\\])'|'(?=[,)\]])", '"', l))            # a title may change its kind of quotation mark
    aa, bb = {q(l) for l in a}, {q(l) for l in b}; left += [l for l in list(aa - bb) + list(bb - aa) if not (re.match(r'\s*//', l) or 'ver0' in l or 'copyedit' in l)]
say('1. %d of 138 replacements fit their places in beta ver01, and nothing else in the inputs changed but version, date and source lines' % n, n == 138 and not left, left)
def bones(p):
    t = io.open(p, encoding='utf-8').read()
    for r in ('dyHlpPg', 'dyCSet', 'dyCsPg', 'dyQSet'): t, k = re.subn(r'(?ms)^%s\(.*?^END;' % r, r, t); assert k == 1, r
    out = []
    for l in t.split('\n'):
        l = re.sub(r'"[^"]*"', '""', l).split('//')[0].rstrip()
        if l.strip(): out.append(l)
    return out
a, b = bones(OLD), bones(NEW); d = [(x, y) for x, y in zip(a, b) if x != y]; say('2. %d lines of code are the same in both programs' % len(a), not d and len(a) == len(b), d or (len(a), len(b)))
sys.path.insert(0, os.path.join(REPO, 'verify', 'standard', 'tests')); from kit_lab import Lab, K, S, P, F, TAP  # noqa: E402
L1, L2 = Lab(OLD, 'DISPARITYLAB'), Lab(NEW, 'DISPARITYLAB'); rng = random.Random(3); d = []; quiz = ref = 0
for i in range(300):
    ev = [K(30)]
    for _ in range(rng.randrange(3, 14)):
        c = rng.random()
        if c < .3: ev += [K(rng.choice((2, 12, 8, 7, 45, 50)))]
        elif c < .5: m, k = rng.randrange(1, 400), rng.randrange(1, 400); ev += [S(2), F(rng.randrange(0, m + 2), m, rng.randrange(0, k + 2), rng.choice((k, k + .5)) if rng.random() < .1 else k)]
        elif c < .65: ev += [S(3), P(rng.randrange(0, 6))]; ev += [K(4)] if ev[-1][1] else []
        elif c < .8: ev += [S(4)] + sum(([S(rng.randrange(1, 4)), S(4)] for _ in range(rng.randrange(1, 7))), []) + [K(4)]
        elif c < .9: ev += [S(1), TAP(160, rng.randrange(45, 200)), K(4)]
        else: ev += [K(rng.choice((42, 43, 44))), K(4)]
    ev += [K(4)]; r1, r2 = L1.run(ev, seed=i), L2.run(ev, seed=i); quiz += r1.G['DYQN']; ref += len(r1.msgs)
    k = [r.G[z] for r in (r1, r2) for z in ('DY_VALS', 'DYQO', 'DYCS', 'DYFL')]
    if r1.err or r2.err or k[:4] != k[4:] or len(r1.msgs) != len(r2.msgs) or r1.ret != r2.ret or r1.left or r2.left or len(r1.screens) != len(r2.screens): d.append((i, r1.err, r2.err, k))
say('3. 300 random sessions with %d quiz answers and %d refused entries end the same in both, with the same number of pages and the same returned line' % (quiz, ref), not d and quiz > 100 and ref > 5, d[:2])
sys.exit(bool(bad))
