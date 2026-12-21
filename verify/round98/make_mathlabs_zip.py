#!/usr/bin/env python3
"""make_mathlabs_zip.py -- round 98 (20 Dec 2026): math-theory-claude/MathLabs_hpprgm.zip with FirstDigitLab_Claude.hpprgm
in BenfordLab_Claude.hpprgm's place.

The new file is the one the Virtual Calculator wrote back after Check (verify/round98/vc/vc_record.txt), kept in
verify/round98/checked/FirstDigitLab_Claude_checked.zip.  The other eleven files are the old zip's, unchanged.  Each
entry is written as the old zip's were: deflated, sorted by name, dated noon of the day its file was checked, with the
same permissions.

  python3 verify/round98/make_mathlabs_zip.py [--checked PATH]
--checked PATH first keeps PATH (the .hpprgm the calculator wrote back) as the checked zip.
"""
import io, os, subprocess, sys, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
LABZIP = 'math-theory-claude/MathLabs_hpprgm.zip'
CHECKED = os.path.join(ROOT, 'verify', 'round98', 'checked', 'FirstDigitLab_Claude_checked.zip')
OLD, NEW = 'BenfordLab_Claude.hpprgm', 'FirstDigitLab_Claude.hpprgm'
NOON = (2026, 12, 20, 12, 0, 0)
ATTR = 0o600 << 16


def old_zip():
    """The zip as it was before this round: the one here if it still holds BenfordLab_Claude, else git's."""
    p = os.path.join(ROOT, LABZIP)
    if os.path.exists(p) and OLD in zipfile.ZipFile(p).namelist():
        return open(p, 'rb').read()
    for c in subprocess.run(['git', 'log', '--format=%H', '--', LABZIP], cwd=ROOT, capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, LABZIP)], cwd=ROOT, capture_output=True)
        if r.returncode == 0 and r.stdout and OLD in zipfile.ZipFile(io.BytesIO(r.stdout)).namelist():
            return r.stdout
    sys.exit('STOP: no %s holding %s, here or in git' % (LABZIP, OLD))


def entry(name, when):
    i = zipfile.ZipInfo(name, when)
    i.compress_type = zipfile.ZIP_DEFLATED
    i.external_attr = ATTR
    i.create_system = 0
    return i


if __name__ == '__main__':
    if '--checked' in sys.argv:
        src = sys.argv[sys.argv.index('--checked') + 1]
        os.makedirs(os.path.dirname(CHECKED), exist_ok=True)
        with zipfile.ZipFile(CHECKED, 'w') as z:
            z.writestr(entry(NEW, NOON), open(src, 'rb').read())
        print('kept the checked file as %s' % os.path.relpath(CHECKED, ROOT).replace(os.sep, '/'))
    new = zipfile.ZipFile(CHECKED).read(NEW)
    old = zipfile.ZipFile(io.BytesIO(old_zip()))
    files = {i.filename: (old.read(i.filename), i.date_time) for i in old.infolist() if i.filename != OLD}
    if len(files) != 11 or NEW in files:
        sys.exit('STOP: the old zip should hold %s and eleven other labs' % OLD)
    files[NEW] = (new, NOON)
    with zipfile.ZipFile(os.path.join(ROOT, LABZIP), 'w') as z:
        for name in sorted(files):
            z.writestr(entry(name, files[name][1]), files[name][0])
    back = zipfile.ZipFile(os.path.join(ROOT, LABZIP))
    assert sorted(back.namelist()) == sorted(files) and all(back.read(n) == files[n][0] for n in files)
    print('wrote %s: %d labs; %s is %s bytes; the other eleven are the old zip\'s, byte for byte'
          % (LABZIP, len(files), NEW, format(len(new), ',')))
