#!/usr/bin/env python3
"""make_zips.py -- round 101 (21 Dec 2026): math-theory-claude/MathLabs_hpprgm.zip and cipherlab/CipherLab_hpprgm.zip
with the ten programs of pull request #120 (their screens say "probability" and "proportion" where they said
"chance" and "share"), each the file the Virtual Calculator wrote back after Check (verify/round101/vc/vc_record.txt).

  python3 verify/round101/make_zips.py --checked verify/round101/checked

DIR (after --checked) holds the ten checked files, each as <Name>.hpprgm or in <Name>_checked.zip, as
verify/round101/checked/ keeps them: there each zip holds the one file, dated when the calculator wrote it.
Before it writes anything, the script checks each one with
hp-prime-kit (HPKIT, or --kit PATH), as the Prime Loader's build does: its source is the repository's <Name>.txt,
character for character, and it carries the calculator's compiled block.  It also prints each file's SHA-256.
Every other file of the two zips is the old zip's, byte for byte, with its old date.  Each zip keeps its own way of
writing an entry: the Math Labs deflated, sorted by name, dated noon of the day the file was checked, permissions
600; CipherLab deflated, sorted by name, dated the minute the calculator wrote the file, no permissions (Python's
zipfile writes 600 for none, so the script sets that field back to 0 in the zip's directory).
"""
import hashlib, io, os, subprocess, sys, time, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
argv = sys.argv[1:]
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
if '--kit' in argv:
    i = argv.index('--kit'); KIT = argv[i + 1]; del argv[i:i + 2]
if '--checked' not in argv:
    sys.exit(__doc__)
CHECKED = argv[argv.index('--checked') + 1]
sys.path.insert(0, KIT)
from hpkit import program as kitprog            # hp-prime-kit (MIT, JordiRigau/hp-prime-kit)

ZIPS = [
    ('math-theory-claude/MathLabs_hpprgm.zip', 'math-theory-claude', 0o600 << 16, 'noon',
     ['EuclidLab_Claude', 'FirstDigitLab_Claude', 'LogicLab_Claude', 'PerfectNumberLab_Claude',
      'PiDigitsLab_Claude', 'PrimeRaceLab_Claude'], 12),
    ('cipherlab/CipherLab_hpprgm.zip', 'cipherlab', 0, 'written',
     ['CipherLab1_Claude', 'CipherLab2_Claude', 'CipherLab4_Claude', 'CipherLab5_Claude'], 5),
]


def old_zip(path):
    """The zip as main had it before this round (commit 266ae8e, else the file here)."""
    r = subprocess.run(['git', 'show', '266ae8e:' + path], cwd=ROOT, capture_output=True)
    if r.returncode == 0 and r.stdout:
        return r.stdout
    return open(os.path.join(ROOT, path), 'rb').read()


def entry(name, when, attr):
    i = zipfile.ZipInfo(name, when)
    i.compress_type = zipfile.ZIP_DEFLATED
    i.external_attr = attr
    i.create_system = 0
    return i


def checked_file(n):
    """The checked file's bytes and its date (year, month, day, hour, minute, second), from DIR."""
    p = os.path.join(CHECKED, n + '.hpprgm')
    if os.path.exists(p):
        t = time.localtime(os.path.getmtime(p))
        return open(p, 'rb').read(), (t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec & ~1)
    z = zipfile.ZipFile(os.path.join(CHECKED, n + '_checked.zip'))
    i = z.getinfo(n + '.hpprgm')
    return z.read(i), i.date_time


def zero_attrs(path):
    """Set every entry's external attributes to 0 in the zip's central directory."""
    b = bytearray(open(path, 'rb').read())
    e = b.rfind(b'PK\x05\x06')
    count, p = int.from_bytes(b[e + 10:e + 12], 'little'), int.from_bytes(b[e + 16:e + 20], 'little')
    for _ in range(count):
        assert b[p:p + 4] == b'PK\x01\x02'
        b[p + 38:p + 42] = bytes(4)
        p += 46 + sum(int.from_bytes(b[p + k:p + k + 2], 'little') for k in (28, 30, 32))
    open(path, 'wb').write(bytes(b))


bad = 0
new = {}
for zpath, folder, attr, dating, names, total in ZIPS:
    for n in names:
        data, stamp = checked_file(n)
        text, _, start, _ = kitprog.read(data)
        want = kitprog.normalize_source(open(os.path.join(ROOT, folder, n + '.txt'), encoding='utf-8').read()).rstrip()
        same = kitprog.normalize_source(text).rstrip() == want
        block = bool(kitprog.has_compiled_block(data, start))
        when = stamp[:3] + (12, 0, 0) if dating == 'noon' else stamp
        new[n] = (data, when)
        print('%-24s %9s bytes  source = %s.txt: %s  compiled block: %s  sha256 %s'
              % (n, format(len(data), ','), n, same, block, hashlib.sha256(data).hexdigest()))
        bad += not (same and block)
if bad:
    sys.exit('STOP: %d checked file(s) are not their .txt with a compiled block' % bad)

for zpath, folder, attr, dating, names, total in ZIPS:
    old = zipfile.ZipFile(io.BytesIO(old_zip(zpath)))
    files = {i.filename: (old.read(i.filename), i.date_time) for i in old.infolist()}
    if len(files) != total or not all(n + '.hpprgm' in files for n in names):
        sys.exit('STOP: %s should hold %d files, among them the %d new ones' % (zpath, total, len(names)))
    for n in names:
        files[n + '.hpprgm'] = new[n]
    with zipfile.ZipFile(os.path.join(ROOT, zpath), 'w') as z:
        for name in sorted(files):
            z.writestr(entry(name, files[name][1], attr), files[name][0])
    if attr == 0:
        zero_attrs(os.path.join(ROOT, zpath))
    back = zipfile.ZipFile(os.path.join(ROOT, zpath))
    assert sorted(back.namelist()) == sorted(files) and all(back.read(k) == files[k][0] for k in files)
    kept = sorted(k for k in files if k[:-7] not in names)
    assert all(back.read(k) == old.read(k) for k in kept)
    assert all(i.external_attr == attr for i in back.infolist())
    print('wrote %s: %d files, %d new (checked), %d as before, byte for byte: %s'
          % (zpath, len(files), len(names), len(kept), ', '.join(k[:-7] for k in kept)))
