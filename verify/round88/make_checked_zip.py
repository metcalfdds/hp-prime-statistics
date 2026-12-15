#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_zip.py -- round 88 (15 Dec 2026), from round 86's: verify/round88/checked/<Name>_beta_verNN_checked.zip from the file that the
Virtual Calculator wrote back after Check, collected before anything was run (round 79's script, which named one
program; this one takes the program's name from the file's).  It stops unless the file holds the program's source
character for character and a compiled block.  The starter pack's second pass reads these zips.

    python3 verify/round88/make_checked_zip.py "/path/to/Calculators/Prime/SampleLab_beta_ver02.hpprgm"
Until beta ver04 the app CentralLimit's file was its program file, <Name>.hpappdir/<Name>.hpappprgm, kept under that
path; from beta ver05 (this round) CentralLimit is an ordinary program, <Name>.hpprgm, like every other.
"""
import io, os, sys, zipfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
sys.path.insert(0, os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'))
from hpkit import program as P
APP = sys.argv[1].endswith('.hpappprgm')                    # the app's program file, <Name>.hpappdir/<Name>.hpappprgm
NAME = os.path.basename(sys.argv[1])[:-len('.hpappprgm' if APP else '.hpprgm')]      # round 81: the program is the file's own name
data = open(sys.argv[1], 'rb').read()
src = io.open(os.path.join('programs', NAME + '.txt'), encoding='utf-8').read()
text, _, start, end = P.read(data)
if P.normalize_source(text).rstrip() != P.normalize_source(src).rstrip(): sys.exit('the file\'s source is not the program')
if not P.has_compiled_block(data, start): sys.exit('the file has no compiled block: it was not Checked')
out = os.path.join('verify', 'round88', 'checked', NAME + '_checked.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr((NAME + '.hpappdir/' + NAME + '.hpappprgm') if APP else (NAME + '.hpprgm'), data)
print('%s: %d bytes; the file inside holds the program\'s source and a compiled block (%d bytes)' % (out, os.path.getsize(out), len(data)))
