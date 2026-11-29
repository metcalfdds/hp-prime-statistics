#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_pack_tool_v8.py -- round 30 (29 Nov 2026): tools/make_starter_pack_v8.py from v7, by exact replacements (each
old text must stand exactly once, or the build stops), and v7 removed (git keeps it).

Why a new version: the instructions that v7 writes into the pack say "a bonus that is not one of the 31 Statisticles",
a number typed into the tool, and with the five programs of round 30 the pack holds 36.  v8 counts them.  Its page's
"Building it again" also named pack v31 whatever pack it was building; v8 names the next number after the one it
builds.  Nothing else is different: every file of the pack is built, read back and checked as v7 did it.

    python3 verify/round30/make_pack_tool_v8.py
"""
import io, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = os.path.join(ROOT, 'tools', 'make_starter_pack_v7.py'), os.path.join(ROOT, 'tools', 'make_starter_pack_v8.py')
s = io.open(OLD, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


rep('"""make_starter_pack_v7.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n',
    '"""make_starter_pack_v8.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n'
    '\n'
    'v8 (29 Nov 2026, round 30): THE COUNT.  The instructions told the student that the bonus is "not one of the 31\n'
    'Statisticles", a number typed into v7, and round 30 took five programs into programs/ (OCLab, BayesLab, RegressLab,\n'
    'SampleLab and DescribeLab), so the pack holds 36.  v8 counts the programs it packs.  The page\'s "Building it again"\n'
    'named pack v31 whatever pack it built; v8 names the number after the one it builds.  Nothing else is different\n'
    '(verify/round30/make_pack_tool_v8.py made this file from v7).\n', 'the docstring')
rep("    bon = [t for t in table if t.get('bonus')]                 # v5: the bonus programs, told apart from the 31\n",
    "    bon = [t for t in table if t.get('bonus')]                 # v5: the bonus programs, told apart from the Statisticles\n",
    'the comment on bon')
rep("              '*%s, %s. Built by `tools/make_starter_pack_v7.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*'",
    "              '*%s, %s. Built by `tools/make_starter_pack_v8.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*'",
    'the tool named on the page')
rep("          ] + bonus_lines(hd, c, bon) + [\n",
    "          ] + bonus_lines(hd, c, bon, len(table)) + [\n", 'the call of bonus_lines')
rep("              '`python3 tools/make_starter_pack_v7.py v31 --kit PATH_TO_hp-prime-kit --checked FOLDER` after a '\n"
    "              'program changes. The tool names each file,",
    "              '`python3 tools/make_starter_pack_v8.py %s --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next '\n"
    "              'number, after a program changes. The tool names each file,' % next_ver(ver) + '", 'building it again')
rep('def bonus_lines(hd, c, bon):\n    """v5: what the bonus folder is."""\n',
    'def next_ver(ver):\n'
    '    """v8: the version after ver (v32 -> v33; v32a -> v33)"""\n'
    "    return 'v%d' % (int(re.match(r'^v(\\d+)', ver).group(1)) + 1)\n"
    '\n\n'
    'def bonus_lines(hd, c, bon, count):\n    """v5: what the bonus folder is; v8: count is the number of programs, which v7 typed as 31."""\n',
    'bonus_lines, its head')
rep("            '- The folder %s holds %s, a bonus that is not one of the 31 %s: %s. Copy it into the Prime'\n"
    "            ' folder too if you want it, in the same way (calculator closed).' % (\n"
    "                c(BONUS_FOLDER), ', '.join(c(t['name'] + '.hpprgm') for t in bon),\n",
    "            '- The folder %s holds %s, a bonus that is not one of the %d %s: %s. Copy it into the Prime'\n"
    "            ' folder too if you want it, in the same way (calculator closed).' % (\n"
    "                c(BONUS_FOLDER), ', '.join(c(t['name'] + '.hpprgm') for t in bon), count,\n",
    'bonus_lines, the count')
for gone in ('make_starter_pack_v7.py v31', 'one of the 31 %s'):
    assert gone not in s, gone
io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
os.remove(OLD)
print('wrote tools/make_starter_pack_v8.py; removed tools/make_starter_pack_v7.py')
