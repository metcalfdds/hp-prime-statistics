#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_r41.py -- round 41 (1 Dec 2026): the checked file of FitCheck beta ver03, and the checked files for starter
pack v34's second pass.  Round 39's make_checked_r39.py was the model.
  --collect CALC   (once, after FitCheck_beta_ver03 was Checked on the cloud Virtual Calculator and it was left by
                    Calculator > Exit, before anything ran): zips the checked file FitCheck_beta_ver03.hpprgm from the
                    calculator's folder CALC into verify/round41/checked/FitCheck_beta_ver03_checked.zip, after reading
                    its source back and finding it equal to programs/FitCheck_beta_ver03.txt
  --checked FOLDER  writes FOLDER: starter pack v33's own files (its 35 programs, the app's folder and the bonus, every one
                    a checked file), less FitCheck_beta_ver02, and the checked ver03 from its zip.  FOLDER must be outside
                    the repository.
    python3 verify/round41/make_checked_r41.py --collect "$CALC" --checked /tmp/r41_checked
"""
import io, os, shutil, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NAME = 'FitCheck_beta_ver03'
CHK = os.path.join(ROOT, 'verify', 'round41', 'checked')
PACK33 = os.path.join(ROOT, 'starter-pack', 'HP_Prime_Statistics_Starter_Pack_v33.zip')
if not os.path.exists(PACK33):
    PACK33 = os.environ.get('PACK33', PACK33)
argv = sys.argv[1:]
if '--collect' in argv:
    CALC = argv[argv.index('--collect') + 1]
    os.makedirs(CHK, exist_ok=True)
    f = NAME + '.hpprgm'
    raw = open(os.path.join(CALC, f), 'rb').read()
    src = io.open(os.path.join(ROOT, 'programs', NAME + '.txt'), encoding='utf-8').read()
    txt = raw.decode('utf-16-le', errors='ignore')
    body = src.replace('\r\n', '\n').strip()
    ok = body.replace('\n', '\r\n') in txt or body in txt
    if not ok:
        sys.exit('make_checked_r41: %s does not hold the source of programs/%s.txt' % (f, NAME))
    zp = os.path.join(CHK, NAME + '_checked.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr(f, raw)
    print('%s: holds the source; %d bytes, into %s' % (f, len(raw), os.path.relpath(zp, ROOT)))
if '--checked' in argv:
    FOLDER = argv[argv.index('--checked') + 1]
    if os.path.abspath(FOLDER).startswith(ROOT + os.sep):
        sys.exit('make_checked_r41: the checked files go outside the repository')
    if os.path.exists(FOLDER):
        shutil.rmtree(FOLDER)
    os.makedirs(FOLDER)
    z = zipfile.ZipFile(PACK33)
    n33, left = 0, []
    for info in z.infolist():
        name = info.filename
        if info.is_dir() or not name.endswith(('.hpprgm', '.hpapp', '.hpappprgm', '.hpappnote')):
            continue
        for top in ('Copy these into Prime/', 'Bonus (optional)/'):
            if name.startswith(top):
                if name.endswith('/FitCheck_beta_ver02.hpprgm'):
                    left.append(os.path.basename(name))
                    continue
                out = os.path.join(FOLDER, *name[len(top):].split('/'))
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, 'wb').write(z.read(info))
                n33 += 1
    zz = zipfile.ZipFile(os.path.join(CHK, NAME + '_checked.zip'))
    open(os.path.join(FOLDER, NAME + '.hpprgm'), 'wb').write(zz.read(NAME + '.hpprgm'))
    print('checked files in %s: %d from %s (less %s) and %s from its zip'
          % (FOLDER, n33, os.path.basename(PACK33), ', '.join(sorted(left)), NAME))
