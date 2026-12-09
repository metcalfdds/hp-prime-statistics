#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_zip.py -- round 79 (9 Dec 2026): verify/round79/checked/FinanceLab_beta_ver11_checked.zip from the file that the
Virtual Calculator wrote back after Check, collected before anything was run, as round 72 kept the checked files of the main set.

It stops unless the file's source is programs/FinanceLab_beta_ver11.txt, character for character, and the file has a compiled
block.  The same file is the checked file of starter pack v37.

    python3 verify/round79/make_checked_zip.py "/path/to/Calculators/Prime/FinanceLab_beta_ver11.hpprgm"
"""
import io, os, sys, zipfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
sys.path.insert(0, os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'))
from hpkit import program as P
NAME = 'FinanceLab_beta_ver11'
data = open(sys.argv[1], 'rb').read()
src = io.open(os.path.join('programs', NAME + '.txt'), encoding='utf-8').read()
text, _, start, end = P.read(data)
if P.normalize_source(text).rstrip() != P.normalize_source(src).rstrip(): sys.exit('the file\'s source is not the program')
if not P.has_compiled_block(data, start): sys.exit('the file has no compiled block: it was not Checked')
out = os.path.join('verify', 'round79', 'checked', NAME + '_checked.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr(NAME + '.hpprgm', data)
print('%s: %d bytes; the file inside holds the program\'s source and a compiled block (%d bytes)' % (out, os.path.getsize(out), len(data)))
