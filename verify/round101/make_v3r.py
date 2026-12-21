#!/usr/bin/env python3
"""make_v3r.py -- round 101 (21 Dec 2026): the Prime Loader v3r, v3q's page with the Math Labs whose screens now say
"probability" and "proportion" where they said "chance" and "share" (pull request #120): EuclidLab_Claude,
PerfectNumberLab_Claude, PiDigitsLab_Claude and PrimeRaceLab_Claude 1.01, FirstDigitLab_Claude and LogicLab_Claude
1.02, each Checked on the Virtual Calculator (verify/round101/vc/vc_record.txt) and in math-theory-claude/
MathLabs_hpprgm.zip.  The build and the template are v3q's, by exact replacements: their names, the version note and
the build's LAB_VERSION.  Nothing else changes; the starter pack is v47, as for v3q.
Run from the repository's top folder:  python3 verify/round101/make_v3r.py
Then:  python3 prime-loader/build_loader_v3r.py starter-pack/HP_Prime_Statistics_Starter_Pack_v47.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3q's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3r: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3r: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3q.py')
s = rep(s, '"""build_loader_v3q.py -- assembles PrimeLoader_v3q.html:', '"""build_loader_v3r.py -- assembles PrimeLoader_v3r.html:', 'build name')
s = rep(s, '    python3 build_loader_v3q.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3r.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3r (21 Dec 2026, round 101): v3q\'s page with six Math Labs whose screens say "probability" and "proportion"\n'
        'where they said "chance" and "share": EuclidLab_Claude, PerfectNumberLab_Claude, PiDigitsLab_Claude and\n'
        'PrimeRaceLab_Claude 1.01, FirstDigitLab_Claude and LogicLab_Claude 1.02 (LAB_VERSION; verify/round101/make_v3r.py).\n',
        'build usage and v3r')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3q.html')", "os.path.join(HERE, 'PrimeLoader_v3r.html')", 'build out')
s = rep(s, "  'loader': 'v3q',", "  'loader': 'v3r',", 'build version')
s = rep(s, "'loader_template_v3q.html'", "'loader_template_v3r.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3q.py:', '<!-- Written by build_loader_v3r.py:', 'build index note')
s = rep(s, "LAB_VERSION = {'FirstDigitLab_Claude': '1.01', 'LogicLab_Claude': '1.01'}      # the others are 1.0\n",
        "LAB_VERSION = {'EuclidLab_Claude': '1.01', 'FirstDigitLab_Claude': '1.02', 'LogicLab_Claude': '1.02',\n"
        "               'PerfectNumberLab_Claude': '1.01', 'PiDigitsLab_Claude': '1.01', 'PrimeRaceLab_Claude': '1.01'}\n"
        "# the others are 1.0 (v3r: the six of round 101, whose screens say \"probability\" and \"proportion\")\n",
        'build LAB_VERSION')
wr('prime-loader/build_loader_v3r.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3q.html')
t = rep(t, '/* PrimeLoader v3q (21 Dec 2026):', '/* PrimeLoader v3r (21 Dec 2026): v3q\'s page with six Math Labs whose screens say "probability"\n'
        '   and "proportion" where they said "chance" and "share" (EuclidLab_Claude, PerfectNumberLab_Claude,\n'
        '   PiDigitsLab_Claude and PrimeRaceLab_Claude 1.01, FirstDigitLab_Claude and LogicLab_Claude 1.02).\n'
        '   PrimeLoader v3q (21 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3r.html', t, crlf)
print('wrote prime-loader/build_loader_v3r.py and prime-loader/loader_template_v3r.html')
