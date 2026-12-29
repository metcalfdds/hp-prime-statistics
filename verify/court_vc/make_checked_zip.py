#!/usr/bin/env python3
"""make_checked_zip.py CHECKED.hpprgm [OLDER ...] -- puts a file that the Virtual Calculator wrote back after Check, collected before
anything was run, into candidates/<name>_checked.zip with a note.  It stops unless the file holds candidates/<name>.txt character for character and a
compiled block.  (The repository keeps calculator files inside zips only.)

    HPKIT=... python3 verify/court_vc/make_checked_zip.py FOLDER/JuryLab_beta_ver03.hpprgm [JuryLab_beta_ver02 JuryLab_beta_ver01]      the older copy to take off first"""
import io, os, sys, time, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'))
from hpkit import program as kitprog  # noqa: E402
path = sys.argv[1]; name = os.path.basename(path)[:-7]; older = sys.argv[2:]; prog, ver = name.split('_beta_'); title = '%s beta %s' % (prog, ver)
data = open(path, 'rb').read(); text, _, start, end = kitprog.read(data)
source = io.open(os.path.join(ROOT, 'candidates', name + '.txt'), encoding='utf-8').read()
if kitprog.normalize_source(text).rstrip() != kitprog.normalize_source(source).rstrip(): sys.exit('STOP: %s does not hold candidates/%s.txt' % (path, name))
if not kitprog.has_compiled_block(data, start): sys.exit('STOP: %s was not Checked (no compiled block)' % path)
first = '%s -- a candidate for the Statisticles, Volume III' % title
off = '' if not older else '''
If %s is on the calculator, take it off first: Shift, 1 opens the Program Catalog; move the highlight to it
with the arrow keys, then tap More, then Delete.  The two versions share the names of their routines.
''' % ' or '.join(older)
note = '''%s
%s

%s.hpprgm is the file that the HP Prime Virtual Calculator 2.4.2 wrote back after Check
("No errors in the program"), collected before anything was run.  It runs with no Check.
%s
On the Virtual Calculator: close the calculator, copy %s.hpprgm into
    Documents\\HP Prime\\Calculators\\Prime
and start the calculator again.  In the Program Catalog (Shift, 1), move the highlight to %s
with the arrow keys, then tap Run.

On a real HP Prime: send the file with the HP Connectivity Kit (drag it onto the calculator's Programs).

What it does, what was checked and what to look at first:
    docs/changes/%s_CHANGES.md in https://github.com/metcalfdds/hp-prime-statistics

It has run on a PC and on the Virtual Calculator.  It has NOT run on a G1 or a G2 yet.
Teaching aid only.  Not validated for clinical, forensic or legal use.%s
Free for educational and personal use.  (C) 2026 Roger D. Metcalf.  Written with AI assistance (Google Gemini, Anthropic Claude).
''' % (first, '=' * len(first), name, off, name, name, name, '  Not financial or legal advice.' if prog == 'DamagesLab' else '')
out = os.path.join(ROOT, 'candidates', name + '_checked.zip'); when = time.localtime(os.path.getmtime(path))[:6]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, b in ((name + '.hpprgm', data), ('READ_ME_FIRST.txt', note.replace('\n', '\r\n').encode('utf-8'))):
        i = zipfile.ZipInfo(n, when); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16; z.writestr(i, b)
print(os.path.relpath(out, ROOT), os.path.getsize(out), 'bytes')
