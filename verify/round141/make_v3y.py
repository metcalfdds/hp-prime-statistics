#!/usr/bin/env python3
"""make_v3y.py -- round 141 (25 Dec 2026): the Prime Loader v3y, v3x's page built from starter pack v54, in which every
one of the 65 programs has a new version (the approved line on the first screen: "Teaching aid only. Not validated for
clinical, forensic or legal use.").  The build and the template are v3x's, by exact replacements: their names, the
version note, and one sentence.

Nothing the page does has changed.  The ten Samples keep their numbers, their titles and their programs.  Each program
brings one more older name that the page takes off a calculator before a part of the course goes down the cable (its
label of round 139), so there are 558 names now (493 in v3x), and making room takes 2 minutes 44 seconds or more
(2 minutes 24 in v3x).  The one sentence: the page said that a part of the course "takes three or four minutes"; it
says "three to five minutes" now (verify/round141/cable_time_estimate.py works the times out from the page's own
waits: no Sample can take less than 2 minutes 52 seconds, and the largest on a G1 no less than 3 minutes 46, before
the time a calculator takes to answer).  Not timed on a G1 or a G2.

Run from the repository's top folder:  python3 verify/round141/make_v3y.py
Then:  python3 prime-loader/build_loader_v3y.py starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3x's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3y: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3y: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3x.py')
s = rep(s, '"""build_loader_v3x.py -- assembles PrimeLoader_v3x.html:', '"""build_loader_v3y.py -- assembles PrimeLoader_v3y.html:', 'build name')
s = rep(s, '    python3 build_loader_v3x.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3y.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3y (25 Dec 2026, round 141): v3x\'s page built from starter pack v54, in which all 65 programs have a new version\n'
        '(the same warning on every first screen; verify/round141/make_v3y.py).\n', 'build usage and v3y')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3x.html')", "os.path.join(HERE, 'PrimeLoader_v3y.html')", 'build out')
s = rep(s, "  'loader': 'v3x',", "  'loader': 'v3y',", 'build version')
s = rep(s, "'loader_template_v3x.html'", "'loader_template_v3y.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3x.py:', '<!-- Written by build_loader_v3y.py:', 'build index note')
wr('prime-loader/build_loader_v3y.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3x.html')
t = rep(t, '/* PrimeLoader v3x (23 Dec 2026):', '/* PrimeLoader v3y (25 Dec 2026): v3x\'s page built from starter pack v54, in which all 65 programs have a new version\n'
        '   (round 141: the same warning on every first screen).  One sentence changed: a part of the course "takes three to\n'
        '   five minutes" by the cable ("three or four" before): there are 558 older names to take off now, 0.3 s each.\n'
        '   PrimeLoader v3x (23 Dec 2026):', 'template note')
t = rep(t, 'so, with making room first, a part of the course takes three or four minutes, and the bar shows',
        'so, with making room first, a part of the course takes three to five minutes, and the bar shows', 'the time a part takes')
wr('prime-loader/loader_template_v3y.html', t, crlf)
print('wrote prime-loader/build_loader_v3y.py and prime-loader/loader_template_v3y.html')
