#!/usr/bin/env python3
"""make_v3t.py -- round 130 (23 Dec 2026): the Prime Loader v3t, v3s's page built from starter pack v49, with the
programs and Math Labs of rounds 127 and 129.  The build and the template are v3s's, by exact replacements: their names
and the version note.  Nothing the page does has changed, and the ten Samples hold the programs they held.

Run from the repository's top folder:  python3 verify/round130/make_v3t.py
Then:  python3 prime-loader/build_loader_v3t.py starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3s's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3t: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3t: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3s.py')
s = rep(s, '"""build_loader_v3s.py -- assembles PrimeLoader_v3s.html:', '"""build_loader_v3t.py -- assembles PrimeLoader_v3t.html:', 'build name')
s = rep(s, '    python3 build_loader_v3s.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3t.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3t (23 Dec 2026, round 130): v3s\'s page built from starter pack v49, with the programs and Math Labs of rounds\n'
        '127 and 129 (verify/round130/make_v3t.py).\n', 'build usage and v3t')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3s.html')", "os.path.join(HERE, 'PrimeLoader_v3t.html')", 'build out')
s = rep(s, "  'loader': 'v3s',", "  'loader': 'v3t',", 'build version')
s = rep(s, "'loader_template_v3s.html'", "'loader_template_v3t.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3s.py:', '<!-- Written by build_loader_v3t.py:', 'build index note')
wr('prime-loader/build_loader_v3t.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3s.html')
t = rep(t, '/* PrimeLoader v3s (22 Dec 2026):', '/* PrimeLoader v3t (23 Dec 2026): v3s\'s page built from starter pack v49, with the programs and Math Labs of rounds\n'
        '   127 and 129.\n'
        '   PrimeLoader v3s (22 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3t.html', t, crlf)
print('wrote prime-loader/build_loader_v3t.py and prime-loader/loader_template_v3t.html')
