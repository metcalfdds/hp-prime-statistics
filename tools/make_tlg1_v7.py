#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_tlg1_v7.py -- builds TTestLabG_beta_ver01, the GENERAL version of TTestLab, from TTestLab_beta_ver01 (the
advanced version), by exact replacements: every block must find its lines exactly once, or the build stops.

v7 (Round 23, 28 Nov 2026) is v6 for the pair under its new names.  Round 23 gave every program the label
_beta_ver01 and changed no line of either program's code, so the CODE is built exactly as v6 built it, by the same
renames and the same blocks (tools/tlg1_v6_blocks.txt, which is unchanged and keeps its name), and the HEADER is the
general version's own, beta 1k's from git, with the label in its title line and the label's entry at the head of its
history (ENTRY below, the lines that verify/round23/make_round23.py wrote).  The next change to TTestLab makes both
programs _beta_ver02, and the next version of this script is written for those lines.

v6 (Round 21, 28 Nov 2026) is v5 for the next pair of versions.  Round 21 made every step that works the arithmetic out
check from the numbers it shows (the book's read-through of its Draft 127, item A10), so:
  1. the CODE is the advanced version's, from "// ---- shared state ----" on, renamed as before: EXPORT TTESTLABG,
     routines tz_, file-level variables tz; "beta 1k" (the advanced version that brought the one-sample tests) still
     becomes "beta 1h", and then the advanced "beta 1n" and "beta 1m", which round 21's comments name, become this
     version's own "beta 1k" and "beta 1j";
  2. then the blocks of tools/tlg1_v6_blocks.txt are applied in order: v5's, with blocks 15, 16 and 42 in round 21's
     lines and blocks 27 to 29 gone (their notes say why);
  3. the HEADER is the general version's own: beta 1j's, from git, with this version's line and history note.

How the blocks came to be, and why the general version is always built from the advanced one: make_tlg1_v3.py to
make_tlg1_v5.py, which left tools/ with their versions (git keeps them), and the row for this script in tools/README.md.

Run from the repository's root:   python3 tools/make_tlg1_v7.py [programs/TTestLab_beta_ver01.txt] [OUTDIR]
"""
import io, os, re, subprocess, sys, textwrap
BASE = '348f447ad7f015427ceda219de7e3fbada3d6a68'      # the commit that holds TTestLabG beta 1k, whose header this version continues
ADV = sys.argv[1] if len(sys.argv) > 1 else os.path.join('programs', 'TTestLab_beta_ver01.txt')
OUT = sys.argv[2] if len(sys.argv) > 2 else 'programs'
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = '// ---------------- shared state ----------------'
DATE = '28 Nov 2026'


def stop(msg): sys.exit('BUILD STOPPED: ' + msg)


adv = io.open(ADV, encoding='utf-8').read()
if '// TTESTLAB - beta ver01' not in adv: stop('%s is not TTestLab_beta_ver01' % ADV)
old = subprocess.run(['git', 'show', BASE + ':programs/TTestLabG_beta1k.txt'], check=True, capture_output=True).stdout.decode('utf-8')

# ---------------------------------------------------------------- 1. the code, renamed
code = adv[adv.index(MARK):]
code = code.replace('TTESTLAB', 'TTESTLABG').replace('TTestLab', 'TTestLabG').replace('tt_', 'tz_')
code = re.sub(r'\btt([A-Z0-9])', r'tz\1', code).replace('beta 1k', 'beta 1h')
code = code.replace('beta 1n', 'beta 1k').replace('beta 1m', 'beta 1j')

# ---------------------------------------------------------------- 2. the blocks
blocks, cur = [], None
for ln in io.open(os.path.join(HERE, 'tlg1_v6_blocks.txt'), encoding='utf-8').read().split('\n'):
    if ln.startswith('@@'):
        cur = []; blocks.append((ln[2:].strip(), cur))
    elif cur is None or ln == '':
        continue                                                  # a note before the first block, or the file's last line
    elif ln[0] in ' -+':
        cur.append((ln[0], ln[1:]))
    else:
        stop('tlg1_v6_blocks.txt: a line that begins with %r' % ln[0])
for name, ls in blocks:
    a = ''.join(x + '\n' for m, x in ls if m in ' -'); b = ''.join(x + '\n' for m, x in ls if m in ' +')
    marks = ''.join(m for m, x in ls).strip(' ')
    if ' ' in marks: stop('block %s: an unchanged line between changed ones' % name)
    c = code.count(a)
    if c != 1: stop('block %s: %d matches (wanted 1) for %r' % (name, c, a[:90]))
    code = code.replace(a, b)

# ---------------------------------------------------------------- 3. the header: beta 1k's, with the label
hdr = old[:old.index(MARK)]


def rep(a, b):
    global hdr
    if hdr.count(a) != 1: stop('header: %d matches (wanted 1) for %r' % (hdr.count(a), a[:80]))
    hdr = hdr.replace(a, b)


rep('// TTESTLABG - beta 1k   (the general version of TTestLab)', '// TTESTLABG - beta ver01   (the general version of TTestLab)')
ENTRY = [
    "// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.  Every one of the book's programs now",
    "//   carries the same kind of label, _beta_ver01, at the end of its file's name and of the name that the Program",
    '//   Catalog shows, so that anyone can see which version is on a calculator (Roger, 28 Nov 2026: "we need to now',
    '//   label our programs as \'_beta\' with a version number so we can start keeping up with them"; "show the _beta',
    '//   label in the catalog so they know what they\'ve got").  This program is TTestLabG beta 1k under its new',
    '//   label: no line of its code changed.  Its next change makes it _beta_ver02.  The entries below keep the',
    '//   labels that they were written under.',
]
old_hist = re.search(r'^// beta 1k \([^)]*\):', hdr, re.M).group(0)
rep(old_hist, '\n'.join(ENTRY) + '\n' + old_hist)

for bad in ('tt_', 'TTESTLAB(', 'TTestLab ', 'beta 1n', 'beta 1m', 'beta 1l'):
    if bad in code: stop('%r is still in the code' % bad)
s = hdr + code
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, 'TTestLabG_beta_ver01.txt'), 'w', encoding='utf-8', newline='').write(s)
print('TTestLab_beta_ver01 -> TTestLabG_beta_ver01: %d blocks, %d lines' % (len(blocks), s.count('\n')))
