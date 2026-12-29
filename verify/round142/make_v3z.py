#!/usr/bin/env python3
"""make_v3z.py -- round 142 (28 Dec 2026): the Prime Loader v3z, v3y's page built from starter pack v55, in which three
programs have a new version: Norm3 beta ver08 and EpiStats beta ver11 (the approved line in a message box when the
program is called from Home with its numbers) and AnovaLab beta ver12 (the last sentence of its first activity).  The
build and the template are v3y's, by exact replacements: their names and the version note.

Nothing the page does or says has changed.  The ten Samples keep their numbers, their titles and their programs.  Each
of the three programs brings one more older name that the page takes off a calculator before a part of the course goes
down the cable, so there are 561 names now (558 in v3y), 0.9 seconds more.  Not timed on a G1 or a G2.

Run from the repository's top folder:  python3 verify/round142/make_v3z.py
Then:  python3 prime-loader/build_loader_v3z.py starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3y's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3z: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3z: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3y.py')
s = rep(s, '"""build_loader_v3y.py -- assembles PrimeLoader_v3y.html:', '"""build_loader_v3z.py -- assembles PrimeLoader_v3z.html:', 'build name')
s = rep(s, '    python3 build_loader_v3y.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3z.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3z (28 Dec 2026, round 142): v3y\'s page built from starter pack v55, in which Norm3, EpiStats and AnovaLab have a\n'
        'new version (the warning on a call from Home; AnovaLab\'s first activity; verify/round142/make_v3z.py).\n', 'build usage and v3z')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3y.html')", "os.path.join(HERE, 'PrimeLoader_v3z.html')", 'build out')
s = rep(s, "  'loader': 'v3y',", "  'loader': 'v3z',", 'build version')
s = rep(s, "'loader_template_v3y.html'", "'loader_template_v3z.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3y.py:', '<!-- Written by build_loader_v3z.py:', 'build index note')
wr('prime-loader/build_loader_v3z.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3y.html')
t = rep(t, '/* PrimeLoader v3y (25 Dec 2026):', '/* PrimeLoader v3z (28 Dec 2026): v3y\'s page built from starter pack v55, in which Norm3, EpiStats and AnovaLab have a\n'
        '   new version (round 142).  Nothing the page does or says changed; there are 561 older names to take off now.\n'
        '   PrimeLoader v3y (25 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3z.html', t, crlf)
print('wrote prime-loader/build_loader_v3z.py and prime-loader/loader_template_v3z.html')
