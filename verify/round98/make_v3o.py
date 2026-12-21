#!/usr/bin/env python3
"""make_v3o.py -- round 98 (20 Dec 2026): the Prime Loader v3o, v3n's page with the Math Lab FirstDigitLab_Claude in
place of BenfordLab_Claude, and the old name as its older copy.

The Math Lab BenfordLab_Claude is FirstDigitLab_Claude 1.01 from this round (verify/round98/make_firstdigit.py), so that
it is not mixed up with BenfordLab, the Statisticle of Volume III (Roger, 20 Dec 2026).  A Math Lab had no older names
(v3j), because the Math Labs carry no version label.  This one now has one, its old name, so the page treats it as
v3l treated DrugSampLab's old names:
  - the catalog's labs entry for FirstDigitLab_Claude has older ['BenfordLab_Claude'], olderfiles
    ['BenfordLab_Claude.hpprgm'] and oldercable ['BenfordLab_Claude'], so the Virtual Calculator's load moves an old
    copy into the backup and the cable takes it off, when the Math Labs go on (olderFiles and olderNames already read
    every program the page sends, the Math Labs among them);
  - CAT.renamed carries it too, so Firefox's unpacking step and the Connectivity Kit's paragraph name it, after
    DrugSampLab's sentence: "FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude.hpprgm is an older
    copy of it too."  (renamedNote() of v3n already looks a name up in PROGS, which holds the Math Labs.)
The Math Labs' zip, math-theory-claude/MathLabs_hpprgm.zip, holds FirstDigitLab_Claude.hpprgm, checked on the Virtual
Calculator, in BenfordLab_Claude.hpprgm's place (verify/round98/make_mathlabs_zip.py).  Everything else is v3n's: the
build and the template by exact replacements.  The pack is still v45.
Run from the repository's top folder:  python3 verify/round98/make_v3o.py
Then:  python3 prime-loader/build_loader_v3o.py starter-pack/HP_Prime_Statistics_Starter_Pack_v45.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3n's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3o: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3o: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3n.py')
s = rep(s, '"""build_loader_v3n.py -- assembles PrimeLoader_v3n.html:', '"""build_loader_v3o.py -- assembles PrimeLoader_v3o.html:', 'build name')
s = rep(s, '    python3 build_loader_v3n.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3o.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3o (20 Dec 2026, round 98): v3n\'s page with the Math Lab FirstDigitLab_Claude 1.01 in place of BenfordLab_Claude,\n'
        'whose old name is its older name (LAB_RENAMED: older, olderfiles, oldercable, and CAT.renamed), so the Virtual\n'
        'Calculator\'s load and the cable take an old copy off, and the steps done by hand name it (verify/round98/make_v3o.py).\n',
        'build usage and v3o')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3n.html')", "os.path.join(HERE, 'PrimeLoader_v3o.html')", 'build out')
s = rep(s, "LAB_VERSION = {'LogicLab_Claude': '1.01'}      # the others are 1.0\n",
        "LAB_VERSION = {'FirstDigitLab_Claude': '1.01', 'LogicLab_Claude': '1.01'}      # the others are 1.0\n"
        "# v3o (round 98): a Math Lab that had another name, oldest first.  Its old copy on a calculator holds the same lab, so\n"
        "# the Virtual Calculator's load moves it into the backup and the cable takes it off, as for DrugSampLab's old names.\n"
        "LAB_RENAMED = {'FirstDigitLab_Claude': ['BenfordLab_Claude']}\n", 'lab versions and LAB_RENAMED')
s = rep(s, "  'BenfordLab_Claude':       \"Benford's law: how often each leading digit appears\",\n", '', 'labs: the old name out')
s = rep(s, "  'EuclidLab_Claude':        \"Euclid's algorithm: steps, Fibonacci worst cases, coprime pairs\",\n",
        "  'EuclidLab_Claude':        \"Euclid's algorithm: steps, Fibonacci worst cases, coprime pairs\",\n"
        "  'FirstDigitLab_Claude':    \"Benford's law: how often each leading digit appears\",\n", 'labs: the new name in')
s = rep(s, "assert _have == sorted(LABS), 'LABS names every program of %s, and no other: %s' % (LABS_DIR, _have)\n",
        "assert _have == sorted(LABS), 'LABS names every program of %s, and no other: %s' % (LABS_DIR, _have)\n"
        "assert all(k in LABS and not set(v) & set(LABS) for k, v in LAB_RENAMED.items()), 'LAB_RENAMED: a new name, and old names no lab has'\n",
        'assert LAB_RENAMED')
s = rep(s, "               'older': [], 'olderfiles': [], 'oldercable': [], 'bytes': len(packed[k + '.hpprgm']), 'src': labs_src[k]}\n",
        "               'older': LAB_RENAMED.get(k, []), 'olderfiles': [n + '.hpprgm' for n in LAB_RENAMED.get(k, [])],      # v3o\n"
        "               'oldercable': LAB_RENAMED.get(k, []), 'bytes': len(packed[k + '.hpprgm']), 'src': labs_src[k]}\n",
        'labs older')
s = rep(s, "  'renamed': {k: list(v) for k, v in RENAMED.items()},     # v3n: old names, oldest first\n"
        "  'loader': 'v3n',",
        "  'renamed': dict({k: list(v) for k, v in RENAMED.items()}, **{k: list(v) for k, v in LAB_RENAMED.items()}),     # v3n: old names, oldest first; v3o: and the Math Lab's\n"
        "  'loader': 'v3o',", 'build version and renamed')
s = rep(s, "'loader_template_v3n.html'", "'loader_template_v3o.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3n.py:', '<!-- Written by build_loader_v3o.py:', 'build index note')
wr('prime-loader/build_loader_v3o.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3n.html')
t = rep(t, '/* PrimeLoader v3n (20 Dec 2026):', '/* PrimeLoader v3o (20 Dec 2026): v3n\'s page with the Math Lab FirstDigitLab_Claude 1.01 in place of\n'
        '   BenfordLab_Claude, whose old name is its older name: the Virtual Calculator\'s load and the cable take an old\n'
        '   copy off when the Math Labs go on, and the steps done by hand name it (CAT.renamed).\n'
        '   PrimeLoader v3n (20 Dec 2026):', 'template note')
t = rep(t, "// v3j: the Math Labs (math-theory-claude/): not Statisticles, so not in NAMES; all of them go when their one box is\n"
        "// ticked, and the page never takes them off a calculator.  ?labs=1 opens the page with the box ticked.\n",
        "// v3j: the Math Labs (math-theory-claude/): not Statisticles, so not in NAMES; all of them go when their one box is\n"
        "// ticked, and the page never takes them off a calculator.  ?labs=1 opens the page with the box ticked.\n"
        "// v3o (round 98): but a lab that had another name (FirstDigitLab_Claude, which was BenfordLab_Claude) has its old name\n"
        "// as its older name, so olderFiles() and olderNames() take the old copy off when the Math Labs go on.\n",
        'labs comment')
wr('prime-loader/loader_template_v3o.html', t, crlf)
print('wrote prime-loader/build_loader_v3o.py and prime-loader/loader_template_v3o.html')
