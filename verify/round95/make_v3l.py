#!/usr/bin/env python3
"""make_v3l.py -- round 95 (20 Dec 2026): the Prime Loader v3l, v3k's page built from starter pack v44, in which ExhibitLab
beta ver01 is DrugSampLab beta ver02 (the name that Roger chose; it was SeizureLab until 4 Nov 2026).  The build and the
template are v3k's, by exact replacements: their names and the version note; the catalog's entry under the new name,
with the name to type; DrugSampLab's place in Volume III, after DNAMixLR, since the volumes list their programs from A to
Z; and RENAMED, the older names of a program that had another name, which go into its OLDER list, so that the page moves
SeizureLab.hpprgm, ExhibitLab.hpprgm and ExhibitLab_beta_ver01.hpprgm into the backup on a Virtual Calculator and asks a
calculator on the cable to take those programs off, as it does for any older copy.  Two copies of the program would
share every routine's name.
Run from the repository's top folder:  python3 verify/round95/make_v3l.py
Then:  python3 prime-loader/build_loader_v3l.py starter-pack/HP_Prime_Statistics_Starter_Pack_v44.zip --kit KIT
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
        raise SystemExit('make_v3l: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3k.py')
s = rep(s, '"""build_loader_v3k.py -- assembles PrimeLoader_v3k.html:', '"""build_loader_v3l.py -- assembles PrimeLoader_v3l.html:', 'build name')
s = rep(s, '    python3 build_loader_v3k.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3l.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3l (20 Dec 2026, round 95): v3k\'s page built from starter pack v44, in which ExhibitLab beta ver01 is DrugSampLab\n'
        'beta ver02; RENAMED puts ExhibitLab\'s and SeizureLab\'s names into DrugSampLab\'s older names (verify/round95/make_v3l.py).\n',
        'build usage and v3l')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3k.html')", "os.path.join(HERE, 'PrimeLoader_v3l.html')", 'build out')
s = rep(s, "  'loader': 'v3k',", "  'loader': 'v3l',", 'build version')
s = rep(s, "'loader_template_v3k.html'", "'loader_template_v3l.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3k.py:', '<!-- Written by build_loader_v3l.py:', 'build index note')
s = rep(s, "  'ExhibitLab':   ('ExhibitLab.hpprgm', 'beta 1g', 'How many units of a drug seizure to test?', 'ExhibitLab'),\n",
        "  'DrugSampLab':  ('DrugSampLab.hpprgm', 'beta ver02', 'How many units of a drug seizure to test?', 'DrugSampLab'),   # v3l: was ExhibitLab\n",
        'the catalog entry')
s = rep(s, "    PROGRAMS[_k] = (CALC[_k] + _ext, _ver) + PROGRAMS[_k][2:]\n",
        "    PROGRAMS[_k] = (CALC[_k] + _ext, _ver) + PROGRAMS[_k][2:]\n"
        "# v3l (round 95): a program that had another name.  Its older copies on a calculator may carry the old name, plain or\n"
        "# labelled, and they hold its routines under the same names, so they go into its OLDER list too.  DrugSampLab beta\n"
        "# ver02 is ExhibitLab beta ver01 (Roger's name for it, 20 Dec 2026), which was SeizureLab until beta 1d (4 Nov 2026).\n"
        "# The old names go oldest first, as a program's own older names do, so that the last is the newest.\n"
        "RENAMED = {'DrugSampLab': ['SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']}\n"
        "for _k in RENAMED:\n"
        "    OLDER[_k] = OLDER[_k] + RENAMED[_k]\n", 'RENAMED')
s = rep(s, "  ('III', 'applied statistics', ['BenfordLab', 'DNAMixLR', 'ErrorRate', 'ExhibitLab', 'FDAES', 'FinanceLab', 'GlassLab',\n",
        "  ('III', 'applied statistics', ['BenfordLab', 'DNAMixLR', 'DrugSampLab', 'ErrorRate', 'FDAES', 'FinanceLab', 'GlassLab',\n",
        'Volume III')
wr('prime-loader/build_loader_v3l.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3k.html')
t = rep(t, '/* PrimeLoader v3k (19 Dec 2026):', '/* PrimeLoader v3l (20 Dec 2026): v3k\'s page built from starter pack v44, in which\n'
        '   ExhibitLab is DrugSampLab beta ver02, whose older names include ExhibitLab\'s and SeizureLab\'s.\n'
        '   PrimeLoader v3k (19 Dec 2026):', 'template note')
wr('prime-loader/loader_template_v3l.html', t, crlf)
print('wrote prime-loader/build_loader_v3l.py and prime-loader/loader_template_v3l.html')
