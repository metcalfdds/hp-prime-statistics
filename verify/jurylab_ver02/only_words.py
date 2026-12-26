#!/usr/bin/env python3
"""only_words.py -- what differs between JuryLab beta ver01 and beta ver02 besides the words?
1. Code: each text between quotes and each comment is taken out of both files, and a text joined to another with "+" goes too.  The Help pages,
   the pages about the cases and the statements of the quiz are left out, because their number of lines follows the words.  Only the lines of
   the two repairs on the page of deals may differ: the width of a bar, and the place of the two lines under the plot.
2. Numbers: both versions get the same taps, keys, typed numbers and random numbers, 400 random sessions; everything they keep and JB_VALS must agree."""
import io, multiprocessing, os, random, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(REPO, 'verify', 'standard', 'tests'))
from kit_lab import Lab, K, S, P, F, TAP  # noqa: E402
OLD = os.path.join(REPO, 'verify', 'jurylab_ver01', 'JuryLab_beta_ver01.txt')
NEW = next(p for p in (os.path.join(REPO, d, 'JuryLab_beta_ver02.txt') for d in ('candidates', 'programs', 'verify/jurylab_ver02')) if os.path.exists(p))


def bones(p):
    out = []
    for l in io.open(p, encoding='utf-8'):
        l = re.sub(r'"[^"]*"', '""', l.rstrip('\n')).split('//')[0].rstrip(); l = re.sub(r'\b(jbMn|jbTi|jbDv|jbQu)\b', '""', l)
        while True:
            n = re.sub(r'""\s*\+\s*""', '""', l)
            if n == l: break
            l = n
        if l.strip(): out.append(l)
    for a, b in (('jbHlpPg(', 'jbHelp('), ('jbCsPg(', 'jbMath1('), ('jbQSet(', 'jbQNew(')):
        i = next(k for k, x in enumerate(out) if x.startswith(a)); j = next(k for k, x in enumerate(out) if x.startswith(b) and k > i); out = out[:i] + out[j:]
    return out


REPAIRS = {('  brW := MIN(24, IP(290 / brT));', '  brW := MIN(24, MAX(1, IP(290 / brT)));'), ('    jbSay(ddS, 201, jbDGRN);', '    jbSay(ddS, 195, jbDGRN);')}
MOVED = ('  IF DIM(jbNote) > 0 THEN jbRt(jbNote, 314, 201, jbORNG); END;', '    jbSay(jbNote, 207, jbORNG);')
KEEP = 'JBST JBHAS JBPA JBPB JBPN JBPX JBCI JBPR JBLO JBEX JBP1 JBP2 JBUP JBTL JBND JBLS JBQO JBQI JBQA JBQR JBQN JB_VALS'.split()


def session(sd):
    r = random.Random(sd); ev = [K(30)]
    for _ in range(r.randint(4, 14)):
        ev += r.choice([lambda: [S(r.randint(1, 3))], lambda: [K(r.choice((2, 12, 7, 8)))] * r.randint(1, 6), lambda: [S(4), S(r.randint(1, 3)), S(r.randint(1, 4)), K(4)], lambda: [S(6), P(1), P(r.randint(1, 6)), K(30)],
                        lambda: [S(1), S(6), P(3), F(r.choice((.1, 7.28, 33.33, 50, 99.9, 0)), r.choice((10, 60, 101, 9)), r.randint(0, 10))], lambda: [S(r.randint(2, 3)), S(6), P(3), F(r.randint(0, 60), r.randint(1, 60), r.randint(1, 20), r.randint(0, 8))],
                        lambda: [S(6), P(5), S(r.randint(1, 2)), S(4), S(r.randint(1, 2)), K(4)], lambda: [TAP(r.randint(0, 319), r.randint(0, 140))], lambda: [S(6), P(6)]])()
    out = []
    for L in LABS: L.p.ticks = sd; q = L.run(ev + [K(4)] * 2, seed=sd); out.append((q.err, q.ended, len(q.msgs), len(q.forms), len(q.screens), [q.G.get(k) for k in KEEP]))
    return sd if out[0] != out[1] or out[0][0] else None


if __name__ == '__main__':
    import difflib
    a, b = bones(OLD), bones(NEW); d = [x for x in difflib.ndiff(a, b) if x[0] in '-+']; gone, come = [x[2:] for x in d if x[0] == '-'], [x[2:] for x in d if x[0] == '+']
    ok = {x for x, _ in REPAIRS} | {MOVED[0]} == set(gone) and {y for _, y in REPAIRS} | {MOVED[1]} == set(come)
    print('%s  %d lines of code in beta ver01, %d in beta ver02: %d lines differ, all of the two repairs on the page of deals' % ('PASS' if ok else 'FAIL', len(a), len(b), len(come)))
    if not ok: print('\n'.join(d[:20]))
    LABS = [Lab(p, 'JURYLAB', quiet=('jbMany',)) for p in (OLD, NEW)]
    with multiprocessing.get_context('fork').Pool(min(4, os.cpu_count() or 1)) as pool: bad = [x for x in pool.map(session, range(1, 401)) if x]
    print('%s  400 random sessions, the same for both versions: every number kept, every deal, every quiz score and JB_VALS agree' % ('PASS' if not bad else 'FAIL'), bad[:5] or '')
    sys.exit(not ok or bool(bad))
