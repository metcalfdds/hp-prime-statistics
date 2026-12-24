#!/usr/bin/env python3
"""make_v3w.py -- round 138 (23 Dec 2026): the Prime Loader v3w, v3v's page built from starter pack v52, with the five
programs that round 138 gave a new version (StatDist, AgreeLab, BayesTree, FinanceLab and ScatterLab: a short form on
a screen said in words).  The build and the template are v3v's, by exact replacements: their names and the version
note.  No sentence of the page changes, nothing the page does has changed, no number of the build has changed, and the
ten Samples hold the programs they held.

Before a part of the course goes down the cable, the page takes off every older name a program has had, one every
0.3 s.  Five programs took a new version, so there are 490 names now (485 in v3v).

Run from the repository's top folder:  python3 verify/round138/make_v3w.py
Then:  python3 prime-loader/build_loader_v3w.py starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3v's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3w: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3w: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3v.py')
s = rep(s, '"""build_loader_v3v.py -- assembles PrimeLoader_v3v.html:', '"""build_loader_v3w.py -- assembles PrimeLoader_v3w.html:', 'build name')
s = rep(s, '    python3 build_loader_v3v.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3w.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3w (23 Dec 2026, round 138): v3v\'s page built from starter pack v52, with the five programs of round 138\n'
        '(verify/round138/make_v3w.py).\n', 'build usage and v3w')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3v.html')", "os.path.join(HERE, 'PrimeLoader_v3w.html')", 'build out')
s = rep(s, "  'loader': 'v3v',", "  'loader': 'v3w',", 'build version')
s = rep(s, "'loader_template_v3v.html'", "'loader_template_v3w.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3v.py:', '<!-- Written by build_loader_v3w.py:', 'build index note')
wr('prime-loader/build_loader_v3w.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3v.html')
t = rep(t, '/* PrimeLoader v3v (23 Dec 2026):', '/* PrimeLoader v3w (23 Dec 2026): v3v\'s page built from starter pack v52, with the five programs of round 138\n'
        '   (StatDist, AgreeLab, BayesTree, FinanceLab, ScatterLab: a short form on a screen said in words).  No sentence\n'
        '   of the page changed, and no number of the build.\n'
        '   PrimeLoader v3v (23 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3w.html', t, crlf)
print('wrote prime-loader/build_loader_v3w.py and prime-loader/loader_template_v3w.html')
