#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_zip.py CHECKED.hpprgm -- round 25 (round 24's, with the date of each file in the zip taken from the checked file's own time
of modification, where round 24's wrote OCLab's 21:41 for every candidate): puts a candidate's checked file (the file that the Virtual Calculator
wrote back after Check, collected before anything was run) into candidates/<Name>_beta_verNN_checked.zip with a note.
It stops unless the file holds the candidate's source character for character and a compiled block.  The repository
keeps calculator files inside zips only (.gitignore).

    python3 verify/round25/make_checked_zip.py /path/to/BayesLab_beta_ver01.hpprgm
"""
import io, os, sys, time, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'))
from hpkit import program as kitprog  # noqa: E402
src_path = sys.argv[1]
name = os.path.basename(src_path)[:-len('.hpprgm')]
data = open(src_path, 'rb').read()
text, _, start, end = kitprog.read(data)
source = io.open(os.path.join(ROOT, 'candidates', name + '.txt'), encoding='utf-8').read()
if kitprog.normalize_source(text).rstrip() != kitprog.normalize_source(source).rstrip():
    sys.exit('STOP: %s does not hold candidates/%s.txt' % (src_path, name))
if not kitprog.has_compiled_block(data, start):
    sys.exit('STOP: %s was not Checked (no compiled block)' % src_path)
plain = name.split('_beta_')[0]
ver = name.split('_beta_')[1].replace('ver', 'ver')
readme = (
    "%s beta %s -- a candidate for the Statisticles\r\n"
    "======================================================================\r\n\r\n"
    "%s.hpprgm is the file that the HP Prime Virtual Calculator 2.4.2 wrote back after Check\r\n"
    "(\"No errors in the program\"), collected before anything was run.  It runs with no Check.\r\n\r\n"
    "On the Virtual Calculator: close the calculator, copy %s.hpprgm into\r\n"
    "    Documents\\HP Prime\\Calculators\\Prime\r\n"
    "and start the calculator again.  Shift, 1 opens the Program Catalog; tap %s, then Run.\r\n\r\n"
    "On a real HP Prime: send the file with the HP Connectivity Kit (drag it onto the calculator's Programs).\r\n\r\n"
    "What it does, what was checked and what to look at first:\r\n"
    "    docs/changes/%s_CHANGES.md in https://github.com/metcalfdds/hp-prime-statistics\r\n\r\n"
    "It has run in the PC harness and on the Virtual Calculator.  It has NOT run on a G1 or a G2 yet.\r\n"
    "Free for educational and personal use.  (C) 2026 Roger D. Metcalf.  Written with AI assistance (Anthropic Claude).\r\n"
    % (plain, ver, name, name, name, name))
out = os.path.join(ROOT, 'candidates', name + '_checked.zip')
z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED)
for fn, d in (('READ_ME_FIRST.txt', readme.encode('utf-8')), (name + '.hpprgm', data)):
    zi = zipfile.ZipInfo(fn, date_time=time.localtime(os.path.getmtime(src_path))[:6]); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
    z.writestr(zi, d)
z.close()
print('wrote %s (%s bytes): %s.hpprgm, %s bytes, Checked, with the source inside' % (os.path.relpath(out, ROOT), format(os.path.getsize(out), ','), name, format(len(data), ',')))
