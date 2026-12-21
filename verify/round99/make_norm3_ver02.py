#!/usr/bin/env python3
"""verify/round99/make_norm3_ver02.py -- round 99 (20 Dec 2026): Norm3 beta ver02 from beta ver01.

RUN FROM THE PROGRAM CATALOG.  Norm3 takes three numbers, Norm3(mu, sigma, x0), and the book types them in Home.  Run in
the Program Catalog shows the calculator's own form for them instead, and that form starts at 0, 0, 0: OK there gave
"sigma must be > 0", so a student who started Norm3 from the catalog met an error before any picture (the usability
check on the Virtual Calculator, 20 Dec 2026).  Three zeros now draw the standard normal, N(0, 1), with x0 = 1.  Any
other numbers, typed in Home or in the form, are taken as before.

Exact replacements, each found exactly as often as the table says, and nothing else: the banner, a new entry at the head
of the version notes, and one statement before the check of sigma.
Run from the repository's root:  python3 verify/round99/make_norm3_ver02.py [--check]
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def old_source(rel):
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        return io.open(p, encoding='utf-8', newline='').read()
    for c in subprocess.run(['git', 'log', '--format=%H', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], cwd=ROOT, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is neither in programs/ nor in git' % rel)


def make(src, table, label):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in table:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in %s, not %d' % (old[:60], k, label, n))
        s = s.replace(old, new)
    return s.replace('\n', '\r\n') if crlf else s


def main(old_rel, new_rel, table, label):
    out = make(old_source(old_rel), table, label)
    path = os.path.join(ROOT, new_rel)
    if '--check' in sys.argv:
        # line endings do not count: git may check text files out with CRLF (core.autocrlf) and keep them with LF
        same = os.path.exists(path) and \
            io.open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n') == out.replace('\r\n', '\n')
        print('the build gives %s byte for byte, line endings aside: %s' % (new_rel, same)); sys.exit(0 if same else 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('wrote %s, %d characters (%s: %d)' % (new_rel, len(out), label, len(old_source(old_rel))))
OLD, NEW = 'programs/Norm3_beta_ver01.txt', 'programs/Norm3_beta_ver02.txt'
NOTE = (
    "// beta ver02 (20 Dec 2026): Round 99: RUN FROM THE PROGRAM CATALOG.  Run there shows the calculator's form for\n"
    "//   the three numbers, and the form starts at 0, 0, 0: OK gave \"σ must be > 0\" before any picture (the\n"
    "//   usability check on the Virtual Calculator, 20 Dec 2026).  Three zeros now draw the standard normal, N(0, 1),\n"
    "//   with x₀ = 1; any other numbers are taken as before.  One statement before the check of σ; no other\n"
    "//   statement, number or word on the screen changed.  verify/verify_Norm3_beta_ver02.py is the check.\n"
)
TABLE = [
    ('// NORM3 - beta ver01\n', '// NORM3 - beta ver02\n', 1),
    ('// beta ver01 (28 Nov 2026): Round 23:', NOTE + '// beta ver01 (28 Nov 2026): Round 23:', 1),
    ('  IF sd <= 0 THEN RETURN "σ must be > 0"; END;\n',
     '  // beta ver02: three zeros are the Program Catalog\'s form left as it\n'
     '  // starts (Run there); they draw the standard normal, N(0, 1), x₀ = 1\n'
     '  IF mu == 0 AND sd == 0 AND n3X0 == 0 THEN sd := 1; n3X0 := 1; END;\n'
     '  IF sd <= 0 THEN RETURN "σ must be > 0"; END;\n', 1),
]

if __name__ == '__main__':
    main(OLD, NEW, TABLE, 'Norm3 beta ver01')