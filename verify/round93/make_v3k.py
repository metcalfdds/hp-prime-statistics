#!/usr/bin/env python3
"""make_v3k.py -- round 93 (19 Dec 2026): the Prime Loader v3k, v3j's page built from starter pack v43, in which
ErrorRate is beta ver03 (help page 10 names the G1 that it ran on).  Nothing else about the page changes: the build
and the template are v3j's with their names and the version note changed, by exact replacements.
Run from the repository's top folder:  python3 verify/round93/make_v3k.py
Then:  python3 prime-loader/build_loader_v3k.py starter-pack/HP_Prime_Statistics_Starter_Pack_v43.zip --kit KIT
"""
import io, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3k: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s = rd('prime-loader/build_loader_v3j.py')
s = rep(s, '"""build_loader_v3j.py -- assembles PrimeLoader_v3j.html:', '"""build_loader_v3k.py -- assembles PrimeLoader_v3k.html:', 'build name')
s = rep(s, '    python3 build_loader_v3j.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3k.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3k (19 Dec 2026, round 93): v3j\'s page built from starter pack v43, in which ErrorRate is beta ver03; nothing\n'
        'else changed (verify/round93/make_v3k.py).\n', 'build usage and v3k')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3j.html')", "os.path.join(HERE, 'PrimeLoader_v3k.html')", 'build out')
s = rep(s, "  'loader': 'v3j',", "  'loader': 'v3k',", 'build version')
s = rep(s, "'loader_template_v3j.html'", "'loader_template_v3k.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3j.py:', '<!-- Written by build_loader_v3k.py:', 'build index note')
wr('prime-loader/build_loader_v3k.py', s)

t = rd('prime-loader/loader_template_v3j.html')
t = rep(t, '/* PrimeLoader v3j (18 Dec 2026).', '/* PrimeLoader v3k (19 Dec 2026): v3j\'s page built from starter pack v43, in which\n'
        '   ErrorRate is beta ver03.  PrimeLoader v3j (18 Dec 2026).', 'template note')
wr('prime-loader/loader_template_v3k.html', t)
print('wrote prime-loader/build_loader_v3k.py and prime-loader/loader_template_v3k.html')
