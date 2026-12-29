#!/usr/bin/env python3
"""make_v4b.py -- round 144 (28 Dec 2026, night): the Prime Loader v4b, v4a's page built from starter pack v57, which
holds one program fewer: DisparityLab went back to candidates/ (Roger, as the BUS relays his words to his main Claude
chat: "Hold DisparityLab back", 20:28, and, after round 143 had been merged with it, "Take DisparityLab out", 22:13).
The Population is 71 where it was 72.

The build and the template are v4a's, by exact replacements, each old text found exactly as often as this file says:
their names, the version note, DisparityLab's line of the catalog, the list of Volume III, and Volume III's second
Sample, which has nine programs again.  Nothing else changes: the other six programs of round 143 stay where round 143
put them, and the ten Samples keep their numbers and their titles.

The page gets a new name, v4b, because v4a was public with 72 programs from 21:46 on 28 December 2026.

Run from the repository's top folder:  python3 verify/round144/make_v4b.py
Then:  python3 prime-loader/build_loader_v4b.py starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v4a's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v4b: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v4b: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v4a.py')
s = rep(s, '"""build_loader_v4a.py -- assembles PrimeLoader_v4a.html:', '"""build_loader_v4b.py -- assembles PrimeLoader_v4b.html:', 'build name')
s = rep(s, '    python3 build_loader_v4a.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v4b.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v4b (28 Dec 2026, night, round 144): v4a\'s page built from starter pack v57, without DisparityLab, which went back to\n'
        'candidates/ (Roger: "Take DisparityLab out").  The Population is 71 (verify/round144/make_v4b.py).\n', 'build usage and v4b')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v4a.html')", "os.path.join(HERE, 'PrimeLoader_v4b.html')", 'build out')
s = rep(s, "  'loader': 'v4a',", "  'loader': 'v4b',", 'build version')
s = rep(s, "'loader_template_v4a.html'", "'loader_template_v4b.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v4a.py:', '<!-- Written by build_loader_v4b.py:', 'build index note')

# ---- the catalog: DisparityLab's line goes ----
s = rep(s, "  # v4a (round 143): the seven that were candidates until round 143 (their versions come from programs/ below)\n",
        "  # v4a (round 143): the seven that were candidates until round 143 (their versions come from programs/ below)\n"
        "  # v4b (round 144): six of them; DisparityLab went back to candidates/, and its line went with it\n", 'catalog note')
s = rep(s, "  'DisparityLab': ('DisparityLab.hpprgm', 'beta ver03', 'Two groups are picked at different rates: three checks of the same gap, and why they can disagree', 'DisparityLab'),\n",
        "", 'catalog line')

# ---- Volume III ----
s = rep(s, "  ('III', 'applied statistics', ['BenfordLab', 'BloodLab', 'DamagesLab', 'DisparityLab', 'DNAMixLR', 'DrugSampLab',\n"
           "                                 'ErrorRate', 'EyewitnessLab', 'FDAES', 'FinanceLab', 'GlassLab', 'IDLab', 'JuryLab',\n"
           "                                 'LineupLab', 'LRLab', 'MatchLab', 'MetaLab', 'NetLab', 'PhotoGramLab', 'ProfileLab',\n"
           "                                 'RiskLab', 'SurvLab', 'TippettLab', 'TTestLab']),\n",
        "  ('III', 'applied statistics', ['BenfordLab', 'BloodLab', 'DamagesLab', 'DNAMixLR', 'DrugSampLab', 'ErrorRate',\n"
        "                                 'EyewitnessLab', 'FDAES', 'FinanceLab', 'GlassLab', 'IDLab', 'JuryLab', 'LineupLab',\n"
        "                                 'LRLab', 'MatchLab', 'MetaLab', 'NetLab', 'PhotoGramLab', 'ProfileLab', 'RiskLab',\n"
        "                                 'SurvLab', 'TippettLab', 'TTestLab']),\n", 'Volume III')

# ---- Volume III's second Sample ----
s = rep(s, "  # v4a (round 143): BloodLab, EyewitnessLab and MatchLab join the first, and DamagesLab, DisparityLab and JuryLab\n"
           "  # the second.\n",
        "  # v4a (round 143): BloodLab, EyewitnessLab and MatchLab join the first, and DamagesLab, DisparityLab and JuryLab\n"
        "  # the second.\n"
        "  # v4b (round 144): DisparityLab leaves the second.\n", "Volume III's Samples, the note")
s = rep(s, "          ('data, error rates, and risk', ['BenfordLab', 'DamagesLab', 'DisparityLab', 'DrugSampLab', 'ErrorRate',\n"
           "                                           'JuryLab', 'MetaLab', 'RiskLab', 'SurvLab', 'TTestLab'])],\n",
        "          ('data, error rates, and risk', ['BenfordLab', 'DamagesLab', 'DrugSampLab', 'ErrorRate', 'JuryLab',\n"
        "                                           'MetaLab', 'RiskLab', 'SurvLab', 'TTestLab'])],\n", "Volume III's second Sample")
wr('prime-loader/build_loader_v4b.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v4a.html')
t = rep(t, '/* PrimeLoader v4a (28 Dec 2026):',
        '/* PrimeLoader v4b (28 Dec 2026, night): v4a\'s page built from starter pack v57, without DisparityLab, which went back\n'
        '   to the candidates (round 144).  The Population is 71, and Volume III\'s second Sample (Sample 6) has nine programs\n'
        '   again.  Nothing else that the page does or says changed.\n'
        '   PrimeLoader v4a (28 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v4b.html', t, crlf)
print('wrote prime-loader/build_loader_v4b.py and prime-loader/loader_template_v4b.html')
