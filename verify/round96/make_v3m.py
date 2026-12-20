#!/usr/bin/env python3
"""make_v3m.py -- round 96 (20 Dec 2026): the Prime Loader v3m, v3l's page built from starter pack v45, in which DataLoad
is beta ver02 (help page 4 names DrugSampLab, which was ExhibitLab).  The build and the template are v3l's, by exact
replacements: their names and the version note, and nothing else.  The build reads each program's label from programs/
and the newest Data Loader page from data-loader/ (now DataLoader_v11.html, which names DataLoad_beta_ver02), so the
catalog's entry for DataLoad needs no change, and its older names now include DataLoad_beta_ver01, by the build's own rule.
Run from the repository's top folder:  python3 verify/round96/make_v3m.py
Then:  python3 prime-loader/build_loader_v3m.py starter-pack/HP_Prime_Statistics_Starter_Pack_v45.zip --kit KIT
"""
import io, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    s = io.open(p, encoding='utf-8', newline='').read()
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3m: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3l.py')
s = rep(s, '"""build_loader_v3l.py -- assembles PrimeLoader_v3l.html:', '"""build_loader_v3m.py -- assembles PrimeLoader_v3m.html:', 'build name')
s = rep(s, '    python3 build_loader_v3l.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3m.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3m (20 Dec 2026, round 96): v3l\'s page built from starter pack v45, in which DataLoad is beta ver02, with the\n'
        'Data Loader v11 (verify/round96/make_v3m.py).\n',
        'build usage and v3m')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3l.html')", "os.path.join(HERE, 'PrimeLoader_v3m.html')", 'build out')
s = rep(s, "  'loader': 'v3l',", "  'loader': 'v3m',", 'build version')
s = rep(s, "'loader_template_v3l.html'", "'loader_template_v3m.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3l.py:', '<!-- Written by build_loader_v3m.py:', 'build index note')
wr('prime-loader/build_loader_v3m.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3l.html')
t = rep(t, '/* PrimeLoader v3l (20 Dec 2026):', '/* PrimeLoader v3m (20 Dec 2026): v3l\'s page built from starter pack v45, in which\n'
        '   DataLoad is beta ver02, with the Data Loader v11.\n'
        '   PrimeLoader v3l (20 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3m.html', t, crlf)
print('wrote prime-loader/build_loader_v3m.py and prime-loader/loader_template_v3m.html')
