#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r87b.py : round 87's documents, after Roger's decision of 15 December 2026, 02:48, on the names of programs
of other volumes that `xvol_scan.py` listed: "1) let the programs point to other volumes and website; 2) dont add to
DadaLoad help page".  So BayesTree, AnovaLab, DataLoad and TestChooser keep their names of programs of other volumes, a
program may send the student to the book's website, and DataLoad's help stays as it is.  No program changes.  Lessons
Learned v7zzzu, which has not yet reached `main`, takes the decision in its first bullet and in rule 165, which now
allows such a name; the round's README, TestChooser's change note and CLAUDE.md record it.  Every replacement is exact
and counted.  Run once, from the repository's root, after make_docs_r87.py.
"""
import os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
SAID = ('Roger, 15 December 2026, 02:48: "1) let the programs point to other volumes and website; 2) dont add to '
        'DadaLoad help page"')


def sub(path, a, b, n=1):
    s = open(path, encoding='utf-8').read()
    assert s.count(a) == n, (path, a[:70], s.count(a))
    open(path, 'w', encoding='utf-8').write(s.replace(a, b))


LL = 'docs/lessons-learned_v7zzzu.md'
sub(LL, "so beta ver02 names ChiTable there first. The rest are the author's to decide.",
    "so beta ver02 names ChiTable there first. The rest stay as they are, because a program may send the student to "
    "another volume or to the book's website (%s)." % SAID)
sub(LL, "165. **When a program moves to another volume of the book, a program of the reader's volume that names it names "
    "one of its own volume where one does the job** (v7zzzu; TestChooser beta ver02): read every quoted text of the code "
    "for the names of the other volumes' programs (`verify/round87/xvol_scan.py`), because a student with one volume's "
    "Samples on a calculator does not have the others'.",
    "165. **When a program moves to another volume of the book, read every quoted text of the code for the names of the "
    "other volumes' programs** (v7zzzu; TestChooser beta ver02; `verify/round87/xvol_scan.py`), because a student with "
    "one volume's Samples on a calculator does not have the others'. A program may send the student to a program of "
    "another volume, or to the book's website (Roger, 15 Dec 2026: \"let the programs point to other volumes and "
    "website\"), so the scan's list is for the author to read, not a list of faults; TestChooser names a program of "
    "Volume I first where one does the same job (TTestLabG; ChiTable).")

RR = 'verify/round87/README.md'
sub(RR, "and DataLoad's help could name TTestLabG beside TTestLab; whether those, and the rest, should change is Roger's "
    "decision.",
    "and DataLoad's help could name TTestLabG beside TTestLab. Roger decided that all of them stay as they are, because "
    "a program may send the student to another volume or to the book's website (%s)." % SAID)

CN = 'docs/changes/TestChooser_beta_ver02_CHANGES.md'
s = open(CN, encoding='utf-8').read()
a = s.index('- Four programs of Volume I name programs of the later volumes on their screens')
b = s.index('\n', a) + 1
item = s[a:b]
assert item.count("Whether those should change is Roger's decision; this round changed only TestChooser's three lines, "
                  "which had a program of Volume I to name (TTestLabG; ChiTable).") == 1
item = item.replace("- Four programs of Volume I", "Four programs of Volume I", 1).replace(
    "Whether those should change is Roger's decision; this round changed only TestChooser's three lines, which had a "
    "program of Volume I to name (TTestLabG; ChiTable).",
    "This round changed only TestChooser's three lines, which had a program of Volume I to name (TTestLabG; ChiTable), "
    "and Roger decided that the rest stay as they are, because a program may send the student to another volume or to "
    "the book's website, and that DataLoad's help gets nothing new (%s)." % SAID)
s = s[:a] + s[b:]
s = s.replace('## Not resolved\n', '## Names of programs of other volumes\n\n' + item + '\n## Not resolved\n', 1)
open(CN, 'w', encoding='utf-8').write(s)

C = 'CLAUDE.md'
sub(C, "run `verify/round87/xvol_scan.py` (Lessons Learned v7zzzu rule 165).",
    "run `verify/round87/xvol_scan.py` (Lessons Learned v7zzzu rule 165), which lists the names of programs of other "
    "volumes that a program of Volume I puts on its screens. Such a name may stay, and a program may send the student to "
    "the book's website (Roger, 15 Dec 2026, 02:48: \"let the programs point to other volumes and website\"; \"dont add to "
    "DadaLoad help page\"), so the list is for reading, not a list of faults.")
print('done')
