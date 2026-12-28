#!/usr/bin/env python3
"""calculator_record.py LOGS: round 141.  Writes calculator_check.md, the account of the two passes on the Virtual
Calculator, from the passes' own logs and from pictures.json (what read_pictures.py found in the photographs).

LOGS/logb_1.txt ... logb_5.txt   the pass that made the downloads' files: Check, close, collect; nothing was run
LOGS/log_1.txt  ... log_5.txt    the pass that ran each program once, for the photograph of its first screen
LOGS/redo_b_N.txt, redo_N.txt    the same two passes made again on 28 December for a program whose file changed after
                                 25 December (ResampLab, mended on 28 December); these lines take the place of the earlier ones
A line of a log reads:  <file> | <time> | closed True | built <bytes> | written back <bytes> | <what the driver said>.
"built" is the size of the file that went onto the calculator; "written back" is its size after the calculator was
closed, which is larger when Check compiled the program and the calculator kept the result."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LOGS = sys.argv[1]
PIC = json.load(open(os.path.join(HERE, 'pictures.json'), encoding='utf-8'))['programs']
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))


def rows(pattern):
    out = {}
    for f in sorted(glob.glob(os.path.join(LOGS, pattern))):
        calc = os.path.basename(f)[-5]
        for l in open(f, encoding='utf-8-sig', errors='replace').read().split('\n'):
            m = re.match(r'(\w+_beta_ver\d\d) \| (\d\d:\d\d:\d\d) \| closed (\w+) \| built (\d+) \| written back (\d+) \|', l.strip())
            if m: out[m[1]] = (calc, m[2], m[3], int(m[4]), int(m[5]))          # a later line of the same program replaces an earlier one
    return out


CHECK, RUN = rows('logb_?.txt'), rows('log_?.txt')
AGAIN_B, AGAIN_R = rows('redo_b_?.txt'), rows('redo_?.txt'); CHECK.update(AGAIN_B); RUN.update(AGAIN_R)
assert set(AGAIN_B) == set(AGAIN_R), 'a program whose passes were made again has both'
DAY2 = '28 Dec, '
out = ['# Round 141: the 65 programs on the Virtual Calculator (25 and 28 December 2026)', '',
       'HP Prime Virtual Calculator for Windows 2.4.2 (build 2026-09-09, software revision 15751); five calculators side by '
       'side, each program alone on a factory-clean calculator, the file being the one of starter pack v54\'s first pass. Two passes:', '',
       '1. **The files of the downloads: Check, and nothing run.** The Program Catalog, Edit, Check; a photograph of the '
       'verdict; Home; the calculator closed; the file it wrote back kept. That file, with the calculator\'s compiled block, '
       'is the one in starter pack v54 and in the Prime Loader v3y (`checked_sha256.txt` has each file\'s SHA-256, and '
       '`compare_downloads.py` holds the pack to it).',
       '2. **The first screens.** Check again, then the program run from the catalog and its first screen photographed. '
       'The files of this pass were thrown away. (This pass was made first, and its files went into a first build of the '
       'pack; that build was thrown away too, because earlier rounds\' rule is that nothing has been run on a file of the '
       'downloads, and a file that has been run is larger: SampleLab\'s was 259,836 bytes after a run and %s after Check alone.)' % format(CHECK.get('SampleLab_beta_ver06', (0, 0, 0, 0, 0))[4], ','), '',
       '`read_pictures.py` read the 130 photographs (`pictures.json`): the verdict box of every Check of pass 1 is the box '
       'that says "No errors in the program", pixel for pixel (so was every one of pass 2), and the approved line stands on '
       'every first screen. Where a program draws it as one text in the small font, its letters are the same shape, pixel '
       'for pixel, as on the reference screen, which a person read. The 65 first screens are in `first_screens_1.png` to '
       '`first_screens_5.png`, in the order of this table, three to a row; all 65 were looked at.', '',
       'The passes were made on 25 December. %s changed on 28 December (the README says why), so both passes were made '
       'again for it that day, alone on a factory-clean calculator; its row gives that day\'s times and sizes, and its '
       'first screen in the sheet is the new photograph.' % ', '.join(sorted(n.split('_')[0] + '\'s file' for n in AGAIN_B)), '',
       '| Program | Calculator | Time | Bytes sent | Bytes written back | Check | First screen (pass 2): calculator, time | The line on the first screen |', '|---|---|---|---|---|---|---|---|']
bad = 0
for name in sorted(B, key=str.lower):
    stem = os.path.basename(B[name]['file'])[:-4]; p = PIC[name]
    if stem not in CHECK or stem not in RUN: bad += 1; out.append('| %s | NO LINE IN THE LOGS | | | | | | |' % stem); continue
    calc, t, closed, built, back = CHECK[stem]; c2, t2, closed2 = RUN[stem][:3]
    ok = closed == 'True' and closed2 == 'True' and back > built and not p['faults']; bad += not ok
    if stem in AGAIN_B: t, t2 = DAY2 + t, DAY2 + t2
    out.append('| %s | %s | %s | %s | %s | %s | %s, %s | %s%s |' % (stem, calc, t, format(built, ','), format(back, ','), p.get('check_pass1', '-'), c2, t2, p.get('seen', '-').replace('|', '\\|'),
                                                              '' if ok else ' **FAULT: ' + '; '.join(p['faults'] or ['the file did not grow, or a calculator did not close']) + '**'))
out += ['', '%d programs; %d with a fault. Not tried on a G1 or a G2.' % (len(B), bad), '']
open(os.path.join(HERE, 'calculator_check.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('%d programs; %d with a fault' % (len(B), bad)); sys.exit(1 if bad else 0)
