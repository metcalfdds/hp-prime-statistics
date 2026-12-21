#!/usr/bin/env python3
"""make_v3q.py -- round 100 (21 Dec 2026): the Prime Loader v3q, v3p's page built from starter pack v47, in which EpiStats
is beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03 (the labels of their forms, whole: a form shows about 100
pixels of a label and cut theirs to "...").  The build and the template are v3p's, by exact replacements: their names
and the version note.  Nothing else changes.  The build reads each program's label from programs/, so the catalog's
entries for the three programs need no change, and their older names now include EpiStats_beta_ver02,
DNAMixLR_beta_ver03 and BurrLab_beta_ver02, by the build's own rule.
Run from the repository's top folder:  python3 verify/round100/make_v3q.py
Then:  python3 prime-loader/build_loader_v3q.py starter-pack/HP_Prime_Statistics_Starter_Pack_v47.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3p's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3q: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3q: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3p.py')
s = rep(s, '"""build_loader_v3p.py -- assembles PrimeLoader_v3p.html:', '"""build_loader_v3q.py -- assembles PrimeLoader_v3q.html:', 'build name')
s = rep(s, '    python3 build_loader_v3p.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3q.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3q (21 Dec 2026, round 100): v3p\'s page built from starter pack v47, in which EpiStats is beta ver03, DNAMixLR\n'
        'beta ver04 and BurrLab beta ver03 (the labels of their forms, whole; verify/round100/make_v3q.py).\n',
        'build usage and v3q')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3p.html')", "os.path.join(HERE, 'PrimeLoader_v3q.html')", 'build out')
s = rep(s, "  'loader': 'v3p',", "  'loader': 'v3q',", 'build version')
s = rep(s, "'loader_template_v3p.html'", "'loader_template_v3q.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3p.py:', '<!-- Written by build_loader_v3q.py:', 'build index note')
wr('prime-loader/build_loader_v3q.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3p.html')
t = rep(t, '/* PrimeLoader v3p (20 Dec 2026):', '/* PrimeLoader v3q (21 Dec 2026): v3p\'s page built from starter pack v47, in which\n'
        '   EpiStats is beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03 (the labels of their forms, whole).\n'
        '   PrimeLoader v3p (20 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3q.html', t, crlf)
print('wrote prime-loader/build_loader_v3q.py and prime-loader/loader_template_v3q.html')
