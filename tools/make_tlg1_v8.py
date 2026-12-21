#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_tlg1_v8.py -- builds TTestLabG_beta_ver02, the GENERAL version of TTestLab, from TTestLab_beta_ver02 (the
advanced version), by exact replacements: every block must find its lines exactly once, or the build stops.

v8 (Round 99, 20 Dec 2026) is v7 for the next pair.  Round 99's usability check found that Esc in the second menu,
"Which test?", in the flowchart, in a data form or in the tails menus ended either program; both now ask for the test,
its numbers and its tails inside the main menu's loop, so Esc comes back to the main menu (TTestLab beta ver02,
verify/round99/make_ttestlab_ver02.py).  So:
  1. the CODE is built from TTestLab beta ver02 exactly as v7 built it from beta ver01, by the same renames;
  2. the blocks are tools/tlg1_v8_blocks.txt: v7's (tlg1_v6_blocks.txt), with block 51, the end of the main menu's loop,
     as beta ver02 writes it;
  3. the HEADER is the general version's own, beta ver01's from git, with the label beta ver02 in its title line and
     this version's entry at the head of its history (NOTE below, the lines that
     verify/round99/make_ttestlabg_ver02.py wrote; that script built beta ver02 from beta ver01 first, and this one
     gives the same file byte for byte, which verify/verify_TTestLabG_beta_ver02.py checks).

v7 (Round 23, 28 Nov 2026) was v6 for the pair under its labeled names, with v6's blocks (git show
a2e4583:tools/make_tlg1_v7.py and a2e4583:tools/tlg1_v6_blocks.txt); v6 (Round 21) and the versions before it are in git too,
and the row for this script in tools/README.md says how the blocks came to be and why the general version is always
built from the advanced one.

Run from the repository's root:   python3 tools/make_tlg1_v8.py [programs/TTestLab_beta_ver02.txt] [OUTDIR]
"""
import io, os, re, subprocess, sys, textwrap
BASE = '208096844f7c3f2cb36bfbaef6e932c20dd77276'      # the commit that holds TTestLabG beta ver01, whose header this version continues
ADV = sys.argv[1] if len(sys.argv) > 1 else os.path.join('programs', 'TTestLab_beta_ver02.txt')
OUT = sys.argv[2] if len(sys.argv) > 2 else 'programs'
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = '// ---------------- shared state ----------------'
DATE = '20 Dec 2026'


def stop(msg): sys.exit('BUILD STOPPED: ' + msg)


adv = io.open(ADV, encoding='utf-8').read()
if '// TTESTLAB - beta ver02' not in adv: stop('%s is not TTestLab_beta_ver02' % ADV)
old = subprocess.run(['git', 'show', BASE + ':programs/TTestLabG_beta_ver01.txt'], check=True, capture_output=True).stdout.decode('utf-8')

# ---------------------------------------------------------------- 1. the code, renamed
code = adv[adv.index(MARK):]
code = code.replace('TTESTLAB', 'TTESTLABG').replace('TTestLab', 'TTestLabG').replace('tt_', 'tz_')
code = re.sub(r'\btt([A-Z0-9])', r'tz\1', code).replace('beta 1k', 'beta 1h')
code = code.replace('beta 1n', 'beta 1k').replace('beta 1m', 'beta 1j')

# ---------------------------------------------------------------- 2. the blocks
blocks, cur = [], None
for ln in io.open(os.path.join(HERE, 'tlg1_v8_blocks.txt'), encoding='utf-8').read().split('\n'):
    if ln.startswith('@@'):
        cur = []; blocks.append((ln[2:].strip(), cur))
    elif cur is None or ln == '':
        continue                                                  # a note before the first block, or the file's last line
    elif ln[0] in ' -+':
        cur.append((ln[0], ln[1:]))
    else:
        stop('tlg1_v8_blocks.txt: a line that begins with %r' % ln[0])
for name, ls in blocks:
    a = ''.join(x + '\n' for m, x in ls if m in ' -'); b = ''.join(x + '\n' for m, x in ls if m in ' +')
    marks = ''.join(m for m, x in ls).strip(' ')
    if ' ' in marks: stop('block %s: an unchanged line between changed ones' % name)
    c = code.count(a)
    if c != 1: stop('block %s: %d matches (wanted 1) for %r' % (name, c, a[:90]))
    code = code.replace(a, b)

# ---------------------------------------------------------------- 3. the header: beta ver01's, with beta ver02's entry
hdr = old[:old.index(MARK)]


def rep(a, b):
    global hdr
    if hdr.count(a) != 1: stop('header: %d matches (wanted 1) for %r' % (hdr.count(a), a[:80]))
    hdr = hdr.replace(a, b)


rep('// TTESTLABG - beta ver01   (the general version of TTestLab)', '// TTESTLABG - beta ver02   (the general version of TTestLab)')
NOTE = (
    "// beta ver02 (20 Dec 2026): Round 99: ESC GOES BACK ONE STEP.  Esc in the second menu, \"Which test?\", in the\n"
    "//   flowchart, in a data form or in the tails menus ended the program (\"TTestLabG: cancelled\"); a student who\n"
    "//   opened \"Which test?\" to look lost the program (the usability check on the Virtual Calculator, 20 Dec\n"
    "//   2026).  They are now asked inside the main menu's loop, so Esc in any of them comes back to the main menu;\n"
    "//   Esc there still ends the program.  Three places in TTESTLABG(); no other statement, number or word on the\n"
    "//   screen changed.  verify/verify_TTestLabG_beta_ver02.py is the check.\n"
)
rep('// beta ver01 (28 Nov 2026): Round 23:', NOTE + '// beta ver01 (28 Nov 2026): Round 23:')

for bad in ('tt_', 'TTESTLAB(', 'TTestLab ', 'beta 1n', 'beta 1m', 'beta 1l'):
    if bad in code: stop('%r is still in the code' % bad)
s = hdr + code
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, 'TTestLabG_beta_ver02.txt'), 'w', encoding='utf-8', newline='').write(s)
print('TTestLab_beta_ver02 -> TTestLabG_beta_ver02: %d blocks, %d lines' % (len(blocks), s.count('\n')))
