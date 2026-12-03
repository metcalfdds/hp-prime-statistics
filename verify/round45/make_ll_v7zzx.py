#!/usr/bin/env python3
"""make_ll_v7zzx.py -- round 45 (1 Dec 2026, night): Lessons Learned v7zzx from v7zzw, by exact replacements.

    python3 verify/round45/make_ll_v7zzx.py        (after git mv docs/lessons-learned_v7zzw.md docs/lessons-learned_v7zzx.md)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'docs', 'lessons-learned_v7zzx.md')
s = io.open(P, encoding='utf-8').read()

R = [
    ('*Roger Metcalf & Claude · v7zzw · 1 December 2026, round 44: the Handbook of Forensic Statistics cited by the year on ',
     '*Roger Metcalf & Claude · v7zzx · 1 December 2026, round 45: FDAES joins the Statisticles as a candidate, a tenth '
     'program for the second volume, built from v3.9d by exact replacements and checked beside it, and the Program '
     'Catalog\'s Clear on the Virtual Calculator (v7zzw 1 December 2026, round 44: the Handbook of Forensic Statistics '
     'cited by the year on ', 1),
    ('\n**What changed in v7zzw** (1 Dec 2026, afternoon;',
     '\n**What changed in v7zzx** (1 Dec 2026, night; round 45, `verify/round45/README.md`: FDAES beta ver01, Roger\'s '
     'Forensic Dental Age Estimation System, a candidate for the second volume of the Statisticles books, whose Chapter 12 '
     'uses it; Roger: "yes please add FDAES"; `verify/verify_FDAES_beta_ver01.py`, 54 checks, 0 failed; the monkey, '
     '1,000 runs, 1,000 OK; Checked and toured on the Virtual Calculator):\n\n'
     '- **Before Shift and Esc on the Virtual Calculator, read the title** (§16, §14 rule 97). Shift and Esc clear Home\'s '
     'history when Home is in front. During this round, before FDAES went onto the calculator, they were pressed to clear '
     'Home while the Program Catalog was open, and the calculator deleted every program, and every program\'s file in its '
     'folder, at once. The 45 files were put back with the calculator closed, from starter pack v34, the bonus and the nine '
     'candidates\' checked files; the diagnostics were not.\n'
     '- **An older program joins the fleet by exact replacements, checked beside its last version** (§14 rule 98). FDAES '
     'v3.9d (4 Nov 2026) came before the label (round 23), the four Home settings (round 18), case_scan_v3 (round 35) and '
     'the rule on commas (round 5). `verify/round45/make_fdaes.py` gives it each of them and nothing else; the verify '
     'script reads every replacement back to v3.9d, draws the changed lines, walks both files, and runs the same 60 seeds '
     'of random keys on both, which drew the same screens and returned the same line. case_scan_v3 found three pairs of '
     'names that differ only in case (`lsT` and `lst`, `lpl` and `lpL`, `pok` and `poK`), which v3.9d\'s gate had passed.\n'
     '- **A tight row is not an overlap** (§16). `text_overlap_v1` reports FDAES\'s rows, 14 pixels apart at font 2 and 11 '
     'at font 1, as tight rows: 1 pixel under its 2-pixel clearance, with no ink overlapping. They are v3.9d\'s own (34 in '
     'the generic walk, 52 under random use, the same in both files), and the opening page on the Virtual Calculator '
     'shows them readable.\n'
     '\n**What changed in v7zzw** (1 Dec 2026, afternoon;', 1),
    ('\n\n## 15 · Current fleet',
     '\n97. **Read the title before Shift and Esc on the Virtual Calculator** (v7zzx). Shift and Esc clear Home\'s '
     'history in Home, and in the Program Catalog they delete every program with its file. Press them only when the '
     'title reads Home (or the current app\'s name over Home\'s history), and keep a copy of the calculator\'s folder to put '
     'back.\n'
     '98. **An older program joins the fleet by exact replacements, checked beside its last version** (v7zzx). Give it '
     'every rule that came after its last version (the label, the Home settings, the names that differ only in case, the '
     'commas) by replacements that must each match as often as the build says, and nothing else; read every replacement '
     'back to the old file, and run the same keys on both files.\n'
     '\n## 15 · Current fleet', 1),
    ('\n**A ninth candidate, not one of the 36** (round 43,',
     '\n**A tenth candidate, not one of the 36** (round 45, v7zzx, 1 Dec 2026): **FDAES** beta ver01 '
     '(`candidates/FDAES_beta_ver01.txt`), Roger\'s Forensic Dental Age Estimation System, for the second volume\'s '
     'Chapter 12: age from the teeth by seven methods of the literature (Willems 2001 and Liversidge 2006 for children, '
     'tapped on a drawing of the teeth; the third molar\'s chance of being at least 18 by Mincer, Harris and Berryman 1993, '
     'with the erratum; Lamendin 1992 and Prince and Ubelaker 2002 for adults; Johanson 1971; Bang and Ramm 1970), and a '
     'pool weighted by one over the square of each SD, widened by 1.25 and never narrower than its best method. Built from '
     'v3.9d by exact replacements (the label, the Home settings, three names, nine commas). Its verify script: 54 checks, '
     '0 failed; the monkey: 1,000 runs, 1,000 OK. Checked and toured on the Virtual Calculator; not yet run on a G1 or a '
     'G2.\n'
     '\n**A ninth candidate, not one of the 36** (round 43,', 1),
    ('| **FDAES** | v3.9d | **4 Nov (round 7):** typed fields, 977 → 1,000 of 1,000 random runs; the menu item OK reads Go on. Held back from this repository. |',
     '| **FDAES** | v3.9d | **4 Nov (round 7):** typed fields, 977 → 1,000 of 1,000 random runs; the menu item OK reads Go on. '
     'In `extras/fdaes/` since then; **since round 45 (1 Dec 2026) the candidate FDAES beta ver01** (above). |', 1),
    ('- **PC Esc after the skin\'s Shift is Shift+Esc**, which clears the Home history.',
     '- **PC Esc after the skin\'s Shift is Shift+Esc**, which clears the Home history. **In the Program Catalog it deletes '
     'every program, with its file** (round 45, v7zzx, rule 97): read the title first.', 1),
    ('\n**IDLab beta ver01 on the Virtual Calculator (v7zzv;',
     '\n**FDAES beta ver01 on the Virtual Calculator (v7zzx; 1 Dec 2026, 22:11 to 22:18, `verify/round45/vc_record.txt`).** '
     'Checked at 22:11 ("No errors in the program") and collected before anything ran, then toured twice from the Program '
     'Catalog (37 captures): Setup (a white male), Lamendin and Prince-Ubelaker with the example of the program\'s own '
     'comment (46.82 years by Prince and Ubelaker, 45.93 by Lamendin), the pool with a second tooth by Bang and Ramm (53.46 years, the pooled SD raised to the better method\'s), the '
     'posterior\'s numbers, curve (a tap moved its red line to 40 years) and forest plot, the report, the third molar at stage G in the lower jaw (56.0% for males), and the returned line, whole in five '
     'lines. Every number was worked again in Python and agrees. The virtual display reached its time limit in the '
     'workspace after the last capture and took the calculator with it: the checked file had been collected before '
     'anything ran, so nothing was lost, but a tour that ends so writes nothing back.\n'
     '\n**IDLab beta ver01 on the Virtual Calculator (v7zzv;', 1),
]
for a, b, n in R:
    c = s.count(a)
    if c != n:
        sys.exit('make_ll_v7zzx: %r matched %d times, not %d' % (a[:70], c, n))
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8').write(s)
print('wrote', P)
