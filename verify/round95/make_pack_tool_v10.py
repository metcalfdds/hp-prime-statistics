#!/usr/bin/env python3
"""make_pack_tool_v10.py -- round 95 (20 Dec 2026): tools/make_starter_pack_v10.py from v9, by exact replacements, and v9
removed (as round 76 did with v8).

Why: DrugSampLab beta ver02 is ExhibitLab beta ver01 under a new name.  The pack's step 2 tells a student who copies the
files by hand to move the older copies out first, and it says what an older copy is: "a file with no label in its name
... or with a lower number in its label".  ExhibitLab_beta_ver01.hpprgm is neither, for DrugSampLab, and it holds every
routine of DrugSampLab under the same names, the case that step 2 is there for.  v10 names the older copies of a program
that had another name: the table RENAMED, whose one entry is DrugSampLab's (ExhibitLab from 4 Nov 2026, SeizureLab
before).  The Prime Loader v3l takes those names off by itself.  Nothing else is different.
Run from the repository's top folder:  python3 verify/round95/make_pack_tool_v10.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = os.path.join(ROOT, 'tools', 'make_starter_pack_v9.py'), os.path.join(ROOT, 'tools', 'make_starter_pack_v10.py')
s = io.open(OLD, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s          # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_pack_tool_v10: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('"""make_starter_pack_v9.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n\n',
    '"""make_starter_pack_v10.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n\n'
    'v10 (20 Dec 2026, round 95): A PROGRAM WITH A NEW NAME.  DrugSampLab beta ver02 is ExhibitLab beta ver01 under the name\n'
    'that Roger chose (it was SeizureLab until 4 Nov 2026).  Step 2 of the instructions says what an older copy is, "a file\n'
    'with no label in its name ... or with a lower number in its label", and ExhibitLab_beta_ver01.hpprgm is neither for\n'
    'DrugSampLab, though it holds every one of its routines under the same names.  So step 2 now also names the older\n'
    'copies of each program in RENAMED, the programs that had another name.  Nothing else is different\n'
    '(verify/round95/make_pack_tool_v10.py made this file from v9).\n\n', 'the docstring')
rep("'*%s, %s. Built by `tools/make_starter_pack_v9.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*'",
    "'*%s, %s. Built by `tools/make_starter_pack_v10.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*'",
    'the page\'s footer')
rep("'`python3 tools/make_starter_pack_v9.py %s --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next '",
    "'`python3 tools/make_starter_pack_v10.py %s --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next '",
    'building it again')
rep("          ' or with a lower number in its label, and the folder %s. (The Prime Loader page does this step for you,'\n"
    "          ' and keeps the older copies in a backup folder.)' % (c('TTestLabG.hpprgm'), c('CentralLimit.hpappdir')),\n",
    "          ' or with a lower number in its label, and the folder %s.%s (The Prime Loader page does this step for you,'\n"
    "          ' and keeps the older copies in a backup folder.)' % (c('TTestLabG.hpprgm'), c('CentralLimit.hpappdir'),\n"
    "                                                              renamed_sentence(c)),\n", 'step 2')
rep('\ndef main():\n',
    '\n# v10: a program that had another name, and its older names, newest first, as files in a Prime folder\n'
    "RENAMED = {'DrugSampLab': ('ExhibitLab', ['ExhibitLab_beta_ver01.hpprgm', 'ExhibitLab.hpprgm', 'SeizureLab.hpprgm'])}\n\n\n"
    'def renamed_sentence(c):\n'
    '    """v10: step 2\'s sentence on the older copies of a program that had another name, or nothing"""\n'
    '    out = \'\'\n'
    '    for new in sorted(RENAMED):\n'
    '        was, files = RENAMED[new]\n'
    '        out += (\' %s was called %s, so %s are older copies of it too.\'\n'
    '                % (new, was, \', \'.join(c(f) for f in files[:-1]) + \' and \' + c(files[-1])))\n'
    '    return out\n\n\n'
    'def main():\n', 'the table and its sentence')
io.open(NEW, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
os.remove(OLD)
print('make_pack_tool_v10: wrote tools/make_starter_pack_v10.py and removed v9')
