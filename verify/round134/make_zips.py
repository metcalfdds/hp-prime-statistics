#!/usr/bin/env python3
"""make_zips.py -- round 134 (23 Dec 2026): the zips of checked files beside the pack.

  python3 verify/round134/make_zips.py --labs FOLDER --extras FOLDER [--kit PATH]

1. math-theory-claude/MathLabs_hpprgm.zip with the eleven Math Labs that round 133 changed (all but PvsNPLab_Claude,
   which stays as it was, byte for byte).
2. A new <Name>_beta_verNN_checked.zip for each of the three games (extras/games/) and the six showcase programs
   (extras/showcase/), at the version of round 133, with a note on how to load it (READ_ME_FIRST.txt).  The zip of an
   older version beside it is removed: it held a program that the repository no longer has as text.

Each file is the one the Virtual Calculator wrote back after Check, before anything was run
(verify/round134/vc/vc_record.txt).  FOLDER holds the checked files, each as <Name>.hpprgm.  Before it writes anything,
the script checks each one with hp-prime-kit (HPKIT, or --kit PATH), as the Prime Loader's build does: its source is the
repository's <Name>.txt, character for character, and it carries the calculator's compiled block.  It also prints each
file's SHA-256.  The Math Labs' zip is written as round 130 wrote it: deflated, sorted by name, dated noon of the day
the file was checked, permissions 600.  An extras zip: the note first, then the program, deflated, dated the minute
the calculator wrote the file, permissions 600.
"""
import glob, hashlib, io, os, re, subprocess, sys, time, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
argv = sys.argv[1:]
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
if '--kit' in argv:
    i = argv.index('--kit'); KIT = argv[i + 1]; del argv[i:i + 2]
if '--labs' not in argv or '--extras' not in argv:
    sys.exit(__doc__)
LABS_DIR = argv[argv.index('--labs') + 1]
EXTRAS_DIR = argv[argv.index('--extras') + 1]
sys.path.insert(0, KIT)
from hpkit import program as kitprog            # hp-prime-kit (MIT, JordiRigau/hp-prime-kit)

ZPATH = 'math-theory-claude/MathLabs_hpprgm.zip'
LABS = sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, 'math-theory-claude', '*_Claude.txt')))
NEW_LABS = [n for n in LABS if n != 'PvsNPLab_Claude']
EXTRAS = sorted(p.replace('\\', '/') for p in glob.glob(os.path.join(ROOT, 'extras', 'games', '*.txt')) + glob.glob(os.path.join(ROOT, 'extras', 'showcase', '*.txt'))
                if re.fullmatch(r'[A-Za-z]+_beta_ver\d+\.txt', os.path.basename(p)))
ATTR = 0o600 << 16

NOTE = '''%(title)s
======================================================================

%(name)s.hpprgm is the file that the HP Prime Virtual Calculator 2.4.2 wrote back after Check
("No errors in the program"), collected before anything was run.  It runs with no Check.

On the Virtual Calculator: close the calculator, copy %(name)s.hpprgm into
    Documents\\HP Prime\\Calculators\\Prime
and start the calculator again.  Shift, 1 opens the Program Catalog; move the highlight to %(name)s with the up and
down arrow keys, then tap Run.  Do not tap the program's name, because a tap opens the program's text instead of
running the program; if that happens, press Esc, then tap Run.

On a real HP Prime: send the file with the HP Connectivity Kit (drag it onto the calculator's Programs).

What this version changed:
    %(notes)s in https://github.com/metcalfdds/hp-prime-statistics

Its arithmetic is tested in the PC harness.  On the Virtual Calculator this version was Checked and its opening page
was looked at (23 December 2026); the whole tour was done with earlier versions.  It has NOT run on a G1 or a G2 yet.
A teaching and demonstration aid: not validated for forensic, clinical or legal use.
Free for educational and personal use.  (C) 2026 Roger D. Metcalf.  Written with AI assistance (Anthropic Claude).
'''


def old_zip(path):
    """The zip as main had it before this round (commit 36fc231, else the file here)."""
    r = subprocess.run(['git', 'show', '36fc231:' + path], cwd=ROOT, capture_output=True)
    if r.returncode == 0 and r.stdout:
        return r.stdout
    return open(os.path.join(ROOT, path), 'rb').read()


def entry(name, when):
    i = zipfile.ZipInfo(name, when)
    i.compress_type = zipfile.ZIP_DEFLATED
    i.external_attr = ATTR
    i.create_system = 3
    return i


def checked_file(folder, n, src):
    """The checked file's bytes and its date; stops unless its source is src and it has a compiled block."""
    p = os.path.join(folder, n + '.hpprgm')
    t = time.localtime(os.path.getmtime(p))
    data = open(p, 'rb').read()
    text, _, start, _ = kitprog.read(data)
    want = kitprog.normalize_source(open(src, encoding='utf-8').read()).rstrip()
    same = kitprog.normalize_source(text).rstrip() == want
    block = bool(kitprog.has_compiled_block(data, start))
    print('%-26s %9s bytes  source = %s.txt: %s  compiled block: %s  sha256 %s'
          % (n, format(len(data), ','), n, same, block, hashlib.sha256(data).hexdigest()))
    if not (same and block):
        sys.exit('STOP: %s is not its .txt with a compiled block' % n)
    return data, (t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec & ~1)


if len(LABS) != 12 or len(NEW_LABS) != 11 or len(EXTRAS) != 9:
    sys.exit('STOP: expected 12 Math Labs and 9 extras, found %d and %d' % (len(LABS), len(EXTRAS)))
labs = {n: checked_file(LABS_DIR, n, os.path.join(ROOT, 'math-theory-claude', n + '.txt')) for n in NEW_LABS}
extras = {p: checked_file(EXTRAS_DIR, os.path.basename(p)[:-4], p) for p in EXTRAS}

old = zipfile.ZipFile(io.BytesIO(old_zip(ZPATH)))
files = {i.filename: (old.read(i.filename), i.date_time) for i in old.infolist()}
if sorted(files) != sorted(n + '.hpprgm' for n in LABS):
    sys.exit('STOP: %s should hold the twelve Math Labs' % ZPATH)
for n in NEW_LABS:
    files[n + '.hpprgm'] = (labs[n][0], labs[n][1][:3] + (12, 0, 0))
with zipfile.ZipFile(os.path.join(ROOT, ZPATH), 'w') as z:
    for name in sorted(files):
        z.writestr(entry(name, files[name][1]), files[name][0])
back = zipfile.ZipFile(os.path.join(ROOT, ZPATH))
assert sorted(back.namelist()) == sorted(files) and all(back.read(k) == files[k][0] for k in files)
assert back.read('PvsNPLab_Claude.hpprgm') == old.read('PvsNPLab_Claude.hpprgm')
print('wrote %s: 12 files, 11 new (checked), 1 as before, PvsNPLab_Claude' % ZPATH)

for p in EXTRAS:
    name = os.path.basename(p)[:-4]; plain, ver = re.fullmatch(r'([A-Za-z]+)_beta_ver(\d+)', name).groups()
    folder = os.path.dirname(p); game = folder.endswith('games')
    notes = ('extras/games/%s_CHANGES.md' if game else 'docs/changes/%s_CHANGES.md') % name
    if not os.path.exists(os.path.join(ROOT, notes)):
        sys.exit('STOP: no change note %s' % notes)
    title = '%s beta ver%s -- %s' % (plain, ver, 'a bonus game ("Just for fun") beside Statisticles' if game
                                     else 'a showcase program for the programmers\' section of Statisticles')
    note = (NOTE % {'title': title, 'name': name, 'notes': notes}).encode('utf-8')
    data, when = extras[p]
    out = os.path.join(folder, name + '_checked.zip')
    with zipfile.ZipFile(out, 'w') as z:
        z.writestr(entry('READ_ME_FIRST.txt', when), note)
        z.writestr(entry(name + '.hpprgm', when), data)
    back = zipfile.ZipFile(out)
    assert back.namelist() == ['READ_ME_FIRST.txt', name + '.hpprgm'] and back.read(name + '.hpprgm') == data
    gone = [q for q in glob.glob(os.path.join(folder, plain + '_beta_ver*_checked.zip')) if os.path.normpath(q) != os.path.normpath(out)]
    for q in gone:
        os.remove(q)
    print('wrote %s/%s_checked.zip%s' % (os.path.relpath(folder, ROOT).replace('\\', '/'), name,
                                         ''.join('; removed %s' % os.path.basename(q) for q in gone)))
