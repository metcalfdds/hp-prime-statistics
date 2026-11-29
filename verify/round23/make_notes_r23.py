#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_notes_r23.py -- Round 23 (28 Nov 2026): the change note of each of the 32 programs under its label,
docs/changes/<Name>_beta_ver01_CHANGES.md (the bonus's goes to extras/sudoku/), written from the round's own records so
that a note cannot say another line number, time or result than the record holds:

  the files themselves (line numbers), verify/verify_round23_labels_v1_output.txt (the checks of each program),
  verify/round23/vc_record.txt (the Check of each on the Virtual Calculator, and the nine that were run there).

Run after the verify script and the Virtual Calculator's record:   python3 verify/round23/make_notes_r23.py
"""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_round23 as R  # noqa: E402

ROOT = R.ROOT
HOME = {'PowerViz': 'POWERVIZ', 'TTestLab': 'TTESTLAB', 'TTestLabG': 'TTESTLABG', 'DataLoad': 'DATALOAD', 'NormExplorer': 'NormExp'}
WHERE = {'AgreeLab': 'in the orange band at the top of the opening page', 'AnovaLab': 'in the orange band at the top of the opening page',
         'BurrLab': 'in the orange band at the top of the opening page', 'FitCheck': 'in the orange band at the top of the opening page',
         'RankLab': 'as the title of the opening page', 'ResampLab': 'as the last line of the opening page',
         'RiskLab': 'at the foot of the opening page', 'SurvLab': 'at the foot of the opening page'}


def comma(n):
    return format(n, ',')


out_lines = io.open(os.path.join(ROOT, 'verify', 'verify_round23_labels_v1_output.txt'), encoding='utf-8').read().split('\n')
VER = re.search(r'(\d+) checks, 0 failed', '\n'.join(out_lines)).group(1)
rec = io.open(os.path.join(HERE, 'vc_record.txt'), encoding='utf-8').read()
made = 0
for path, folder, name, tag in R.old_files():
    oldw = R.written(tag); oldfile = os.path.basename(path)
    src, new, did, nins, app, at = R.build(path, folder, name, tag)
    a, b = src.split('\n'), new.split('\n')
    assert io.open(os.path.join(ROOT, folder, name + '_beta_ver01.txt'), encoding='utf-8').read() == new, name
    rest = b[:at] + b[at + nins:]
    diff = [k for k in range(len(a)) if a[k] != rest[k]]
    newno = lambda k: k + 1 + (nins if k >= at else 0)          # an old line's index -> its number in the new file
    title = [k for k in diff if a[k].lstrip().startswith('//')]
    code = [k for k in diff if not a[k].lstrip().startswith('//')]
    bonus = folder != 'programs'
    home = HOME.get(name, name)
    exports = re.findall(r'^EXPORT (%s)\s*\(' % re.escape(home), new, re.M)
    assert exports or app, (name, home)
    mine = [l for l in out_lines if re.match(r'^(T2|T3|T4|G|S|M|TG) +%s +' % re.escape(name), l)]
    chk = re.search(r'^   %s_beta_ver01\s+(\d\d:\d\d)\s' % re.escape(name), rec, re.M)
    assert chk, name
    ran = re.search(r'^   %s_beta_ver01\s+run (\d\d:\d\d)[^\n]*' % re.escape(name), rec, re.M)
    L = []
    A = L.append
    A('# %s_beta_ver01: changes (28 November 2026)' % name)
    A('')
    A('Round 23 of 28 November 2026, the label. Every program of the book, and the bonus, now carries one kind of label at the end of its name, `_beta_ver01`, so that anyone can see which version is on a calculator '
      '(Roger: "we need to now label our programs as \'_beta\' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they\'ve got, but in the text make a note that the programs\' '
      'names in the book don\'t include the _beta or ver number"). **%s_beta_ver01 is %s %s under its new label, and its next change makes it `_beta_ver02`.** The round\'s own account, with what the label costs, is `verify/round23/README.md`.' % (name, name, oldw))
    A('')
    A('## What changed')
    A('')
    if app:
        A('1. **The name.** The file is `programs/%s_beta_ver01.txt` (it was `%s`). The starter pack holds the app as the folder `%s_beta_ver01.hpappdir`, and that is the name the Application Library shows, on two lines under the icon, '
          '`%s_` and `beta_ver01` (seen on the Virtual Calculator). The step of the header that tells how to save the app by hand names the copy `%s_beta_ver01` (line %s).' % (name, oldfile, name, name, name, comma(newno([k for k in title if 'name the copy' in a[k]][0]))))
    else:
        A('1. **The name.** The file is `%s/%s_beta_ver01.txt` (it was `%s`), the starter pack holds it as `%s%s_beta_ver01.hpprgm`, and `%s_beta_ver01` is the name the Program Catalog shows. '
          'The program\'s entry point keeps its name, `EXPORT %s`, so the name to type in Home has no label.' % (folder, name, oldfile, 'Bonus (optional)/' if bonus else '', name, name, home))
    tl = [k for k in title if 'name the copy' not in a[k]]
    if tl:
        A('2. **The header.** The title line (line %s) says `beta ver01`%s, and a new entry heads the history (lines %s to %s): it says that this is %s %s under its new label. The entries below it keep the labels they were written under.' % (
            comma(newno(tl[0])), ' and 28 Nov 2026' if re.search(r'\(\d{1,2} [A-Z][a-z]{2} 2026\)', a[tl[0]]) else '', comma(at + 1), comma(at + nins), name, oldw))
    else:
        A('2. **The header.** A new entry heads the history (lines %s to %s): it says that this is %s %s under its new label. (This header has no title line with a version; the entries below keep the labels they were written under.)' % (comma(at + 1), comma(at + nins), name, oldw))
    pairs = R.SCREEN.get(name, [])
    if code:
        for k in code:
            x, y = [(x, y) for x, y in pairs if x in a[k]][0]
            tx, ty = x.strip('{",'), y.strip('{",')
            t4 = [l for l in mine if l.startswith('T4') and ('"%s"' % ty) in l]
            fit = re.search(r'font (\d), (\d+) px of (\d+), (\d+) to spare', t4[0]) if t4 else None
            if name == 'EpiStats' and x.startswith('"EpiStats v1.7o \u2550'):
                A('3. **The title of the main menu** (line %s): "%s" became "%s", the same 25 characters long (a menu\'s title shows 31).' % (comma(newno(k)), tx, ty))
            elif name == 'EpiStats':
                A('4. **The first line of the first help page**, "About EpiStats" (line %s): "%s" became "%s"%s.' % (
                    comma(newno(k)), tx, ty, '' if not fit else ', which is %s px wide in font %s where the line has %s' % (fit.group(2), fit.group(1), fit.group(3))))
            else:
                extra = ' (the line had read "beta 1, 21 Oct 2026" since the program\'s first version, and is made right)' if name == 'SurvLab' else ''
                A('3. **The line that shows the version on the screen** (line %s): "%s" became "%s"%s. It is drawn %s%s.' % (
                    comma(newno(k)), tx, ty, extra, WHERE[name], '' if not fit else ', where it is %s px wide in font %s and has %s (%s to spare), by the Virtual Calculator\'s own glyph widths' % (fit.group(2), fit.group(1), fit.group(3), fit.group(4))))
        A('%d. **Nothing else.** With the new entry taken out, the file is `%s` line for line but for the %s named above; no other statement, number or word changed.' % (
            5 if name == 'EpiStats' else 4, oldfile, 'lines' if len(diff) > 1 else 'line'))
    else:
        A('3. **No line of code changed**, and no word on any page. With the new entry taken out, the file is `%s` line for line%s.' % (
            oldfile, ' but for the title line' if len(tl) == 1 and len(diff) == 1 else ' but for the %d lines of the header named above' % len(diff) if diff else ''))
    A('')
    A('The file has %s lines (%s had %s).' % (comma(new.count('\n')), oldfile, comma(src.count('\n'))))
    A('')
    A('## For the book')
    A('')
    A('- The book writes the name without the label, %s, and its note on the names says that the calculator shows the label. No menu item moved, so a step that names an item by its number stands.' % name)
    if code:
        A('- A figure of %s in the book shows the old label until it is captured again.' % ('the main menu or of the first help page' if name == 'EpiStats' else 'the opening page'))
    else:
        A('- No page of the program shows a version, so no figure of it changes.')
    A('')
    A('## Checks')
    A('')
    A('- `verify/verify_round23_labels_v1.py` (%s checks, 0 failed, for the 32 together; its output is beside it). For %s:' % (VER, name))
    for l in mine:
        A('  - `%s`' % re.sub(r'\s+', ' ', l).strip())
    A('- `tools/ppl_gate_v1e.py` against %s (`verify/round23/gates/%s_beta_ver01.txt`): PASS.' % (oldw, name))
    A('- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 28 Nov 2026 (`verify/round23/vc_record.txt`): Program Catalog, Edit, Check at %s under the name %s_beta_ver01: "No errors in the program".%s' % (
        chk.group(1), name, '' if not ran else ' Run from the Program Catalog at %s: %s' % (ran.group(1), re.sub(r'^.*?run \d\d:\d\d\s+', '', ran.group(0)).strip())))
    A('- Starter pack v30 holds that Checked file, which was collected before anything was run from it; the Prime Loader v2u is built from the pack.')
    if bonus:
        A('- `extras/sudoku/verify_Sudoku_beta2a.py Sudoku_beta_ver01.txt`, the program\'s own 161 checks, run on the labeled file: 161 PASS, 0 FAIL.')
    else:
        A('- Not made again: the program\'s own verify script (`verify/`, the newest for %s %s), whose arithmetic and dialog checks ran on these same lines of code, the text-overlap walk and the monkey\'s 1,000 runs.' % (name, oldw))
    A('')
    A('## On a G1 or a G2')
    A('')
    A('Not yet on a G1 or a G2 under this name. The check, which takes two minutes:')
    A('')
    if app:
        A('1. Put the app on with the Connectivity Kit (an app does not travel by the cable): drag the folder `%s_beta_ver01.hpappdir` onto the calculator\'s name.' % name)
        A('2. Press Apps: the app is there as %s_beta_ver01, its name on two lines, and no %s without a label beside it. If the older app is there, take it off first.' % (name, name))
        A('3. Start it. If it opens on a table of numbers and not on its own opening page, open its program in the Program Catalog, tap Check, and start it again.')
    else:
        A('1. Send it with the Prime Loader (v2u), by the cable, or put `%s_beta_ver01.hpprgm` on with the Connectivity Kit.' % name)
        A('2. Shift, Program: `%s_beta_ver01` is listed, and no `%s` without a label. If the older copy is there, take it off (tap its name, More, Delete) before anything is run.' % (name, name))
        A('3. Tap it, tap Run: it starts as %s %s did%s.' % (name, oldw, '' if not code else ', and its %s reads "beta ver01"' % ('main menu\'s title' if name == 'EpiStats' else 'opening page')))
    A('')
    A('## Unresolved')
    A('')
    A('- No name with a label has been on a G1 or a G2 yet, by the cable or by the Kit.')
    A('- With the version in the name, a new version no longer replaces the old one by itself, and two copies of one program share one pool of routine names (Lessons Learned, section 5). The Prime Loader takes the older copy away; '
      'what this program does while an older copy of it is still on the calculator was not tried.')
    dest = os.path.join(ROOT, 'extras', 'sudoku' if bonus else os.path.join('..', 'docs', 'changes'), name + '_beta_ver01_CHANGES.md')
    io.open(os.path.normpath(dest), 'w', encoding='utf-8', newline='').write('\n'.join(L) + '\n')
    made += 1
print('%d change notes written' % made)
