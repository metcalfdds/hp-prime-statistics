#!/usr/bin/env python3
"""make_v3p.py -- round 99 (20 Dec 2026): the Prime Loader v3p, v3o's page built from starter pack v46, in which Norm3 and
TTestLabG are beta ver02 (the usability check: Norm3 opens on N(0, 1) when Run from the Program Catalog; Esc in
TTestLabG's second menu, its flowchart, a form or its tails menus comes back to the main menu).  The build and the template
are v3o's, by exact replacements: their names and the version note, and in the template the help's example of a catalog
name as a page with scripts off shows it, TTestLabG_beta_ver02 (the page's script puts the current label there anyway).
Nothing else changes.  The build reads each program's label from programs/, so the catalog's entries for the two programs need no change, and their older names now include
Norm3_beta_ver01 and TTestLabG_beta_ver01, by the build's own rule.
Run from the repository's top folder:  python3 verify/round99/make_v3p.py
Then:  python3 prime-loader/build_loader_v3p.py starter-pack/HP_Prime_Statistics_Starter_Pack_v46.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3o's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3p: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3p: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3o.py')
s = rep(s, '"""build_loader_v3o.py -- assembles PrimeLoader_v3o.html:', '"""build_loader_v3p.py -- assembles PrimeLoader_v3p.html:', 'build name')
s = rep(s, '    python3 build_loader_v3o.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3p.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3p (20 Dec 2026, round 99): v3o\'s page built from starter pack v46, in which Norm3 and TTestLabG are beta ver02\n'
        '(the usability check; verify/round99/make_v3p.py).\n',
        'build usage and v3p')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3o.html')", "os.path.join(HERE, 'PrimeLoader_v3p.html')", 'build out')
s = rep(s, "  'loader': 'v3o',", "  'loader': 'v3p',", 'build version')
s = rep(s, "'loader_template_v3o.html'", "'loader_template_v3p.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3o.py:', '<!-- Written by build_loader_v3p.py:', 'build index note')
wr('prime-loader/build_loader_v3p.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3o.html')
t = rep(t, '/* PrimeLoader v3o (20 Dec 2026):', '/* PrimeLoader v3p (20 Dec 2026): v3o\'s page built from starter pack v46, in which\n'
        '   Norm3 and TTestLabG are beta ver02 (the usability check).\n'
        '   PrimeLoader v3o (20 Dec 2026):', 'template note')
t = rep(t, '<code class="excat">TTestLabG_beta_ver01</code>', '<code class="excat">TTestLabG_beta_ver02</code>', 'template, the example without scripts')
wr('prime-loader/loader_template_v3p.html', t, crlf)
print('wrote prime-loader/build_loader_v3p.py and prime-loader/loader_template_v3p.html')