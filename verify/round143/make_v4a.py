#!/usr/bin/env python3
"""make_v4a.py -- round 143 (28 Dec 2026): the Prime Loader v4a, v3z's page built from starter pack v56, which holds
seven more programs: BetaDistLab beta ver02, BloodLab beta ver03, DamagesLab beta ver03, DisparityLab beta ver03,
EyewitnessLab beta ver03, JuryLab beta ver04 and MatchLab beta ver03.  They were candidates until this round (Roger,
28 Dec 2026, 19:54: "Put them all in please"), so the Population is 72 where it was 65.

The build and the template are v3z's, by exact replacements, each old text found exactly as often as this file says:
their names, the version note, seven lines of the catalog, the lists of Volume III and Volume IV, and the two Samples
of Volume III.

Where the seven go:
  - BetaDistLab is in Volume IV (advanced statistics) and so in Sample 9, which has no list of its own.
  - The other six are in Volume III (applied statistics).  BloodLab, EyewitnessLab and MatchLab join Sample 5,
    "evidence and likelihood ratios", and DamagesLab, DisparityLab and JuryLab join Sample 6, "data, error rates, and
    risk".
The ten Samples keep their numbers and their titles.  The build stops if a Sample is over 1,500,000 characters; the
largest after this round is Sample 5 (verify/round143/loader_counts.json has every count).

The seven lines that say what a program does are drafts.  BloodLab's is the line that the Code & Testing chat posted in
the shared log for ChatGPT to approve, BetaDistLab's is the line that this chat posted there, and the other five are
written from each program's own first screen, which ChatGPT approved.  ChatGPT may change any of them.

Run from the repository's top folder:  python3 verify/round143/make_v4a.py
Then:  python3 prime-loader/build_loader_v4a.py starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3z's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v4a: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v4a: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3z.py')
s = rep(s, '"""build_loader_v3z.py -- assembles PrimeLoader_v3z.html:', '"""build_loader_v4a.py -- assembles PrimeLoader_v4a.html:', 'build name')
s = rep(s, '    python3 build_loader_v3z.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v4a.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v4a (28 Dec 2026, round 143): v3z\'s page built from starter pack v56, which holds seven more programs, the seven\n'
        'that were candidates until this round: BetaDistLab in Volume IV, and BloodLab, DamagesLab, DisparityLab,\n'
        'EyewitnessLab, JuryLab and MatchLab in Volume III.  The Population is 72 (verify/round143/make_v4a.py).\n', 'build usage and v4a')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3z.html')", "os.path.join(HERE, 'PrimeLoader_v4a.html')", 'build out')
s = rep(s, "  'loader': 'v3z',", "  'loader': 'v4a',", 'build version')
s = rep(s, "'loader_template_v3z.html'", "'loader_template_v4a.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3z.py:', '<!-- Written by build_loader_v4a.py:', 'build index note')

# ---- the catalog: seven more lines, after the last line of round 72's ----
LAST = ("  'TippettLab':   ('TippettLab.hpprgm', 'beta ver01', \"Can a method's likelihood ratios be trusted? The Tippett plot\", 'TippettLab'),\n"
        "}\n")
NEW = ("  'TippettLab':   ('TippettLab.hpprgm', 'beta ver01', \"Can a method's likelihood ratios be trusted? The Tippett plot\", 'TippettLab'),\n"
       "  # v4a (round 143): the seven that were candidates until round 143 (their versions come from programs/ below)\n"
       "  'BetaDistLab':  ('BetaDistLab.hpprgm', 'beta ver02', 'Compare a normal curve and a beta curve for test scores that have a lowest and a highest value, and see how far the two disagree at a cutoff', 'BetaDistLab'),\n"
       "  'BloodLab':     ('BloodLab.hpprgm', 'beta ver03', 'Estimate the angle at which one drop of blood landed from the width and length of its stain, with an approximate 95% range', 'BloodLab'),\n"
       "  'DamagesLab':   ('DamagesLab.hpprgm', 'beta ver03', 'How much money today replaces years of lost pay? Pay growth, the discount rate, and one lump sum', 'DamagesLab'),\n"
       "  'DisparityLab': ('DisparityLab.hpprgm', 'beta ver03', 'Two groups are picked at different rates: three checks of the same gap, and why they can disagree', 'DisparityLab'),\n"
       "  'EyewitnessLab':('EyewitnessLab.hpprgm', 'beta ver03', 'A witness chooses the suspect from a lineup and says they are sure: how much does that count?', 'EyewitnessLab'),\n"
       "  'JuryLab':      ('JuryLab.hpprgm', 'beta ver04', \"How often would a random draw do this? A jury pool, a lawyer's strikes, and the jury itself\", 'JuryLab'),\n"
       "  'MatchLab':     ('MatchLab.hpprgm', 'beta ver03', \"What does a 1 in 100,000 match mean? The lab's statement beside the prosecutor's fallacy and the defender's fallacy\", 'MatchLab'),\n"
       "}\n")
s = rep(s, LAST, NEW, 'catalog')

# ---- the volumes ----
s = rep(s, "  ('III', 'applied statistics', ['BenfordLab', 'DNAMixLR', 'DrugSampLab', 'ErrorRate', 'FDAES', 'FinanceLab', 'GlassLab',\n"
           "                                 'IDLab', 'LineupLab', 'LRLab', 'MetaLab', 'NetLab', 'PhotoGramLab', 'ProfileLab',\n"
           "                                 'RiskLab', 'SurvLab', 'TippettLab', 'TTestLab']),\n",
        "  ('III', 'applied statistics', ['BenfordLab', 'BloodLab', 'DamagesLab', 'DisparityLab', 'DNAMixLR', 'DrugSampLab',\n"
        "                                 'ErrorRate', 'EyewitnessLab', 'FDAES', 'FinanceLab', 'GlassLab', 'IDLab', 'JuryLab',\n"
        "                                 'LineupLab', 'LRLab', 'MatchLab', 'MetaLab', 'NetLab', 'PhotoGramLab', 'ProfileLab',\n"
        "                                 'RiskLab', 'SurvLab', 'TippettLab', 'TTestLab']),\n", 'Volume III')
s = rep(s, "  ('IV',  'advanced statistics', ['BayesLab', 'BiNorm3D', 'BurrLab', 'EpiStats', 'OCLab', 'RegressLab', 'StudRange',\n"
           "                                  'TrendTest']),\n",
        "  ('IV',  'advanced statistics', ['BayesLab', 'BetaDistLab', 'BiNorm3D', 'BurrLab', 'EpiStats', 'OCLab', 'RegressLab',\n"
        "                                  'StudRange', 'TrendTest']),\n", 'Volume IV')

# ---- Volume III's two Samples ----
s = rep(s, "  # v3x (round 139): PhotoGramLab, taken in from candidates/, joins the first of the two.\n"
           "  'III': [('evidence and likelihood ratios', ['DNAMixLR', 'GlassLab', 'IDLab', 'LineupLab', 'LRLab', 'NetLab',\n"
           "                                              'PhotoGramLab', 'ProfileLab', 'TippettLab']),\n"
           "          ('data, error rates, and risk', ['BenfordLab', 'DrugSampLab', 'ErrorRate', 'MetaLab', 'RiskLab', 'SurvLab',\n"
           "                                           'TTestLab'])],\n",
        "  # v3x (round 139): PhotoGramLab, taken in from candidates/, joins the first of the two.\n"
        "  # v4a (round 143): BloodLab, EyewitnessLab and MatchLab join the first, and DamagesLab, DisparityLab and JuryLab\n"
        "  # the second.\n"
        "  'III': [('evidence and likelihood ratios', ['BloodLab', 'DNAMixLR', 'EyewitnessLab', 'GlassLab', 'IDLab', 'LineupLab',\n"
        "                                              'LRLab', 'MatchLab', 'NetLab', 'PhotoGramLab', 'ProfileLab',\n"
        "                                              'TippettLab']),\n"
        "          ('data, error rates, and risk', ['BenfordLab', 'DamagesLab', 'DisparityLab', 'DrugSampLab', 'ErrorRate',\n"
        "                                           'JuryLab', 'MetaLab', 'RiskLab', 'SurvLab', 'TTestLab'])],\n", "Volume III's Samples")
wr('prime-loader/build_loader_v4a.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3z.html')
t = rep(t, '/* PrimeLoader v3z (28 Dec 2026):',
        '/* PrimeLoader v4a (28 Dec 2026): v3z\'s page built from starter pack v56, which holds seven more programs, the seven\n'
        '   that were candidates until round 143: BetaDistLab in Volume IV (Sample 9), BloodLab, EyewitnessLab and MatchLab\n'
        '   in Volume III\'s first Sample (Sample 5), and DamagesLab, DisparityLab and JuryLab in its second (Sample 6).  The\n'
        '   Population is 72.  Nothing else that the page does or says changed.\n'
        '   PrimeLoader v3z (28 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v4a.html', t, crlf)
print('wrote prime-loader/build_loader_v4a.py and prime-loader/loader_template_v4a.html')
