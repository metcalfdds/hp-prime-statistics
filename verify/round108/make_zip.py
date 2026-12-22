#!/usr/bin/env python3
"""make_zip.py -- round 108 (21 Dec 2026): cipherlab/CipherLab_hpprgm.zip with the five programs whose page
"A Fair Warning" begins with the disclaimer, each the file the Virtual Calculator wrote back after Check.

  python3 verify/round108/make_zip.py          (needs hp-prime-kit: HPKIT, or --kit PATH)

checked/ holds the five files, each in <Name>_checked.zip, dated when the calculator wrote it.  Before anything is
written, each is checked with hp-prime-kit: its source is the repository's <Name>.txt, character for character, and it
carries the calculator's compiled block.  The entries are written as in round 101: deflated, sorted by name, dated
the minute the calculator wrote the file, no permissions."""
import hashlib, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
KIT = sys.argv[sys.argv.index('--kit') + 1] if '--kit' in sys.argv else os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, KIT)
from hpkit import program as kitprog
OUT = os.path.join(ROOT, 'cipherlab', 'CipherLab_hpprgm.zip'); new = {}; bad = 0
for n in ('CipherLab%d_Claude' % k for k in range(1, 6)):
    z = zipfile.ZipFile(os.path.join(HERE, 'checked', n + '_checked.zip')); i = z.getinfo(n + '.hpprgm'); data = z.read(i)
    text, _, start, _ = kitprog.read(data)
    want = kitprog.normalize_source(open(os.path.join(ROOT, 'cipherlab', n + '.txt'), encoding='utf-8').read()).rstrip()
    same, block = kitprog.normalize_source(text).rstrip() == want, bool(kitprog.has_compiled_block(data, start)); bad += not (same and block)
    print('%s %9s bytes  source = %s.txt: %s  compiled block: %s  sha256 %s' % (n, format(len(data), ','), n, same, block, hashlib.sha256(data).hexdigest())); new[n + '.hpprgm'] = (data, i.date_time)
if bad:
    sys.exit('STOP: %d checked file(s) are not their .txt with a compiled block' % bad)
old = sorted(zipfile.ZipFile(OUT).namelist()); assert old == sorted(new), old
with zipfile.ZipFile(OUT, 'w') as z:
    for name in sorted(new):
        e = zipfile.ZipInfo(name, new[name][1]); e.compress_type = zipfile.ZIP_DEFLATED; e.create_system = 0; z.writestr(e, new[name][0])
b = bytearray(open(OUT, 'rb').read()); e = b.rfind(b'PK\x05\x06'); count, p = int.from_bytes(b[e + 10:e + 12], 'little'), int.from_bytes(b[e + 16:e + 20], 'little')
for _ in range(count):                              # zipfile writes permissions 600 when it is given none
    b[p + 38:p + 42] = bytes(4); p += 46 + sum(int.from_bytes(b[p + k:p + k + 2], 'little') for k in (28, 30, 32))
open(OUT, 'wb').write(bytes(b)); z = zipfile.ZipFile(OUT); assert z.testzip() is None and all(z.read(n) == new[n][0] for n in new)
print('wrote cipherlab/CipherLab_hpprgm.zip: %d files, %s bytes' % (len(new), format(os.path.getsize(OUT), ',')))