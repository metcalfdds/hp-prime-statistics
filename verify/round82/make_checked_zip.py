#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_zip.py -- round 82 (13 Dec 2026): extras/showcase/<Name>_beta_ver02_checked.zip from the file that the
Virtual Calculator wrote back after Check, collected before anything was run (round 77's script, which named one
program; this one takes the program's name from the file's).

It stops unless the file's source is the program in extras/showcase/, character for character, and the file has a compiled
block.  The note inside the zip says how to run the program: move the highlight, tap Run (round 76).

    python3 verify/round82/make_checked_zip.py "/path/to/Calculators/Prime/ChaosLab_beta_ver02.hpprgm"
"""
import io, os, sys, zipfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
sys.path.insert(0, os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'))
from hpkit import program as P
NAME = os.path.basename(sys.argv[1])[:-len('.hpprgm')]
SHORT, LABEL = NAME.split('_beta_')[0], NAME.split('_beta_')[1].replace('ver', 'beta ver')
data = open(sys.argv[1], 'rb').read()
src = io.open(os.path.join('extras', 'showcase', NAME + '.txt'), encoding='utf-8').read()
text, _, start, end = P.read(data)
if P.normalize_source(text).rstrip() != P.normalize_source(src).rstrip(): sys.exit('the file\'s source is not the program')
if not P.has_compiled_block(data, start): sys.exit('the file has no compiled block: it was not Checked')
note = '''%(s)s %(l)s -- a showcase program for the programmers' section of Statisticles
======================================================================

%(n)s.hpprgm is the file that the HP Prime Virtual Calculator 2.4.2 wrote back after Check
("No errors in the program"), collected before anything was run.  It runs with no Check.

On the Virtual Calculator: close the calculator, copy %(n)s.hpprgm into
    Documents\\HP Prime\\Calculators\\Prime
and start the calculator again.  Shift, 1 opens the Program Catalog; move the highlight to %(n)s with the up and
down arrow keys, then tap Run.  Do not tap the program's name, because a tap opens the program's text instead of
running the program; if that happens, press Esc, then tap Run.

On a real HP Prime: send the file with the HP Connectivity Kit (drag it onto the calculator's Programs).

What it does, what was checked and what to look at first:
    docs/changes/%(n)s_CHANGES.md in https://github.com/metcalfdds/hp-prime-statistics

It has run in the PC harness and on the Virtual Calculator.  It has NOT run on a G1 or a G2 yet.
A teaching and demonstration aid: not validated for forensic, clinical or legal use.
Free for educational and personal use.  (C) 2026 Roger D. Metcalf.  Written with AI assistance (Anthropic Claude).
''' % {'n': NAME, 's': SHORT, 'l': LABEL}
out = os.path.join('extras', 'showcase', NAME + '_checked.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('READ_ME_FIRST.txt', note)
    z.writestr(NAME + '.hpprgm', data)
print('%s: %d bytes; the file inside holds the program\'s source and a compiled block (%d bytes)' % (out, os.path.getsize(out), len(data)))
