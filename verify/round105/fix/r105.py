"""r105.py -- round 105: builds a new version of a program from the old one by exact, counted replacements.

    from r105 import B
    b = B('programs/Norm3_beta_ver02.txt', 'programs/Norm3_beta_ver03.txt')
    b.r('old text', 'new text')          # must be found once; b.r(old, new, 3) for three times
    b.note('...')                        # nothing written by it: the version entry goes into the header with b.r
    b.write()

The old file is read from git at BASE, so the script runs again after the old file is gone."""
import subprocess, os, re
BASE = 'c0c778f'
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
class B:
    def __init__(s, old, new):
        s.new = new; s.t = subprocess.run(['git', 'show', BASE + ':' + old], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf-8')
        s.crlf = '\r\n' in s.t; s.n = 0
    def r(s, a, b, n=1):
        if s.crlf: a = a.replace('\r\n', '\n').replace('\n', '\r\n'); b = b.replace('\r\n', '\n').replace('\n', '\r\n')
        k = s.t.count(a)
        if k != n: raise SystemExit('STOP: found %d times, not %d: %r' % (k, n, a[:120]))
        s.t = s.t.replace(a, b); s.n += 1
    def write(s):
        open(os.path.join(ROOT, s.new), 'w', encoding='utf-8', newline='').write(s.t); print(s.new, s.n, 'replacements')
