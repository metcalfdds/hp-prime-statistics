#!/usr/bin/env python3
"""make_v3x.py -- round 139 (23 Dec 2026): the Prime Loader v3x, v3w's page built from starter pack v53, which holds
one more program: PhotoGramLab beta ver02, for Volume III (Roger, 23 Dec 2026, through his other Claude session: "Put
it in downloads and on website"; "Yes, make it live"; "Yes, go live now").  The build and the template are v3w's, by
exact replacements: their names, the version note, and PhotoGramLab in the catalog (PROGRAMS), in Volume III (VOLUMES)
and in the first of Volume III's two Samples (LATER_SAMPLES, "evidence and likelihood ratios", which is Sample 5).

No sentence of the page changes, and nothing the page does has changed.  The ten Samples keep their numbers and their
titles; Sample 5 holds nine programs where it held eight.  The line that says what PhotoGramLab does is the line Roger
approved for the website, without its full stop, as the catalog's other lines have none.

Before a part of the course goes down the cable, the page takes off every older name a program has had, one every
0.3 s.  PhotoGramLab brings three (its name of today, its plain name and beta ver01), so there are 493 names now
(490 in v3w).

Run from the repository's top folder:  python3 verify/round139/make_v3x.py
Then:  python3 prime-loader/build_loader_v3x.py starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3w's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3x: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3x: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


LINE = "Estimate a person's height from a security camera photo, and map a scene to scale, each with a margin of error"

s, crlf = rd('prime-loader/build_loader_v3w.py')
s = rep(s, '"""build_loader_v3w.py -- assembles PrimeLoader_v3w.html:', '"""build_loader_v3x.py -- assembles PrimeLoader_v3x.html:', 'build name')
s = rep(s, '    python3 build_loader_v3w.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3x.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3x (23 Dec 2026, round 139): v3w\'s page built from starter pack v53, with one more program, PhotoGramLab, in\n'
        'Volume III and in its first Sample (verify/round139/make_v3x.py).\n', 'build usage and v3x')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3w.html')", "os.path.join(HERE, 'PrimeLoader_v3x.html')", 'build out')
s = rep(s, "  'loader': 'v3w',", "  'loader': 'v3x',", 'build version')
s = rep(s, "'loader_template_v3w.html'", "'loader_template_v3x.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3w.py:', '<!-- Written by build_loader_v3x.py:', 'build index note')
# the catalog: one line, in the alphabet's place
s = rep(s, "  'PowerViz':     ('PowerViz.hpprgm', 'v2.5r',",
        "  'PhotoGramLab': ('PhotoGramLab.hpprgm', 'beta ver02', %r, 'PhotoGramLab'),\n"
        "  'PowerViz':     ('PowerViz.hpprgm', 'v2.5r'," % LINE, 'catalog')
# Volume III
s = rep(s, "                                 'IDLab', 'LineupLab', 'LRLab', 'MetaLab', 'NetLab', 'ProfileLab', 'RiskLab', 'SurvLab',\n"
           "                                 'TippettLab', 'TTestLab']),",
        "                                 'IDLab', 'LineupLab', 'LRLab', 'MetaLab', 'NetLab', 'PhotoGramLab', 'ProfileLab',\n"
        "                                 'RiskLab', 'SurvLab', 'TippettLab', 'TTestLab']),", 'Volume III')
# its Sample: the first of Volume III's two (Sample 5)
s = rep(s, "  'III': [('evidence and likelihood ratios', ['DNAMixLR', 'GlassLab', 'IDLab', 'LineupLab', 'LRLab', 'NetLab',\n"
           "                                              'ProfileLab', 'TippettLab']),",
        "  # v3x (round 139): PhotoGramLab, taken in from candidates/, joins the first of the two.\n"
        "  'III': [('evidence and likelihood ratios', ['DNAMixLR', 'GlassLab', 'IDLab', 'LineupLab', 'LRLab', 'NetLab',\n"
        "                                              'PhotoGramLab', 'ProfileLab', 'TippettLab']),", 'Sample 5')
wr('prime-loader/build_loader_v3x.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3w.html')
t = rep(t, '/* PrimeLoader v3w (23 Dec 2026):', '/* PrimeLoader v3x (23 Dec 2026): v3w\'s page built from starter pack v53, with one more program, PhotoGramLab\n'
        '   beta ver02, in Volume III and in Sample 5 (round 139).  No sentence of the page changed.\n'
        '   PrimeLoader v3w (23 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3x.html', t, crlf)
print('wrote prime-loader/build_loader_v3x.py and prime-loader/loader_template_v3x.html')
