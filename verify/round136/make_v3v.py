#!/usr/bin/env python3
"""make_v3v.py -- round 136 (23 Dec 2026): the Prime Loader v3v, v3u's page built from starter pack v51, with the 27
programs of round 135 (the short forms on their screens said in words).  The build and the template are v3u's, by exact
replacements: their names, the version note, and one number.  No sentence of the page changes, nothing the page does has
changed, and the ten Samples hold the programs they held.

The number: a program of more than ALONE_AT characters goes in a Sample by itself, and ALONE_AT was 250,000, "chosen,
not measured" (round 72), between StatDist (229,362 then) and FDAES (275,392 then).  StatDist has grown since, and with
the five lines of round 135 it is 250,369 characters (249,562 before).  It is a program of Volume I's first Sample and
has always travelled in it; nothing was measured at 250,000, and a Sample of its own for StatDist would change the
page, its words and the ten Samples.  So ALONE_AT is 260,000 now: StatDist stays where it was, and the three programs
that go alone are the same three (FDAES 294,003, EpiStats 322,183, FinanceLab 323,373).

Before a part of the course goes down the cable, the page takes off every older name a program has had, one every
0.3 s.  27 programs took a new version, so there are 485 names now (458 in v3u).  The page says that a part of the
course "takes three or four minutes", and that still holds (the round's README has the times).

Run from the repository's top folder:  python3 verify/round136/make_v3v.py
Then:  python3 prime-loader/build_loader_v3v.py starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3u's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3v: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3v: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3u.py')
s = rep(s, '"""build_loader_v3u.py -- assembles PrimeLoader_v3u.html:', '"""build_loader_v3v.py -- assembles PrimeLoader_v3v.html:', 'build name')
s = rep(s, '    python3 build_loader_v3u.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3v.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3v (23 Dec 2026, round 136): v3u\'s page built from starter pack v51, with the 27 programs of round 135\n'
        '(verify/round136/make_v3v.py).\n', 'build usage and v3v')
s = rep(s, 'ALONE_AT = 250000\n',
        '# v3v (round 136): 260,000, where it was 250,000 from v3a to v3u.  StatDist, a program of Volume I\'s first Sample, is\n'
        '# 250,369 characters since round 135 (249,562 before); the number was chosen, not measured, and the programs that go\n'
        '# alone are the same three, the shortest of them FDAES with 294,003 (verify/round136/make_v3v.py).\n'
        'ALONE_AT = 260000\n', 'ALONE_AT')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3u.html')", "os.path.join(HERE, 'PrimeLoader_v3v.html')", 'build out')
s = rep(s, "  'loader': 'v3u',", "  'loader': 'v3v',", 'build version')
s = rep(s, "'loader_template_v3u.html'", "'loader_template_v3v.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3u.py:', '<!-- Written by build_loader_v3v.py:', 'build index note')
wr('prime-loader/build_loader_v3v.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3u.html')
t = rep(t, '/* PrimeLoader v3u (23 Dec 2026):', '/* PrimeLoader v3v (23 Dec 2026): v3u\'s page built from starter pack v51, with the 27 programs of round 135\n'
        '   (the short forms on their screens said in words).  No sentence of the page changed.  A program of more than\n'
        '   260,000 characters goes in a Sample by itself now (250,000 until v3u): StatDist is 250,369 and stays in Sample 1.\n'
        '   PrimeLoader v3u (23 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3v.html', t, crlf)
print('wrote prime-loader/build_loader_v3v.py and prime-loader/loader_template_v3v.html')
