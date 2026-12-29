#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_zip.py CHECKED.hpprgm -- puts the file that the Virtual Calculator wrote back after Check, collected before anything was run,
into candidates/BetaDistLab_beta_ver02_checked.zip with a note.  It stops unless the file holds the candidate's source character for character
and a compiled block.  (The repository keeps calculator files inside zips only.)"""
import io, os, sys, time, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'))
from hpkit import program as kitprog  # noqa: E402
src_path = sys.argv[1]; name = 'BetaDistLab_beta_ver02'
assert os.path.basename(src_path) == name + '.hpprgm'
data = open(src_path, 'rb').read(); text, _, start, end = kitprog.read(data)
source = io.open(os.path.join(ROOT, 'candidates', name + '.txt'), encoding='utf-8').read()
if kitprog.normalize_source(text).rstrip() != kitprog.normalize_source(source).rstrip(): sys.exit('STOP: %s does not hold candidates/%s.txt' % (src_path, name))
if not kitprog.has_compiled_block(data, start): sys.exit('STOP: %s was not Checked (no compiled block)' % src_path)
note = '''BetaDistLab beta ver02 -- a candidate for the Statisticles, Volume IV
======================================================================

BetaDistLab_beta_ver02.hpprgm is the file that the HP Prime Virtual Calculator 2.4.2 wrote back after Check
("No errors in the program"), collected before anything was run.  It runs with no Check.

If BetaDistLab_beta_ver01 is on the calculator, take it off first: Shift, 1 opens the Program Catalog; move the
highlight to it with the arrow keys, then tap More, then Delete.  The two versions share the names of their routines.

On the Virtual Calculator: close the calculator, copy BetaDistLab_beta_ver02.hpprgm into
    Documents\\HP Prime\\Calculators\\Prime
and start the calculator again.  In the Program Catalog, move the highlight to BetaDistLab_beta_ver02 with the
arrow keys, then tap Run.

On a real HP Prime: send the file with the HP Connectivity Kit (drag it onto the calculator's Programs).

What it does, what was checked and what to look at first:
    docs/changes/BetaDistLab_beta_ver02_CHANGES.md in https://github.com/metcalfdds/hp-prime-statistics

It has run on a PC and on the Virtual Calculator.  It has NOT run on a G1 or a G2 yet.
Teaching aid only.  Not validated for clinical, forensic or legal use.  Every number it shows is an estimate from a model, not a published norm.
Free for educational and personal use.  (C) 2026 Roger D. Metcalf.  Written with AI assistance (OpenAI ChatGPT, Anthropic Claude).
'''.replace('\n', '\r\n')
out = os.path.join(ROOT, 'candidates', name + '_checked.zip')
z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED)
for fn, d in (('READ_ME_FIRST.txt', note.encode('utf-8')), (name + '.hpprgm', data)):
    zi = zipfile.ZipInfo(fn, date_time=time.localtime(os.path.getmtime(src_path))[:6]); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
    z.writestr(zi, d)
z.close(); print('wrote candidates/%s_checked.zip (%s bytes): %s.hpprgm, %s bytes, Checked, with the source inside' % (name, format(os.path.getsize(out), ','), name, format(len(data), ',')))
