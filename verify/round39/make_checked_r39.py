#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_checked_r39.py -- round 39 (30 Nov 2026): the checked files for starter pack v33's second pass.

  --collect CALC   (once, after the four were Checked on the cloud Virtual Calculator and it was left by Calculator > Exit,
                    before anything ran): zips each of the four checked files, <Name>_beta_ver02.hpprgm, from the
                    calculator's folder CALC into verify/round39/checked/<Name>_beta_ver02_checked.zip, after reading its
                    source back and finding it equal to programs/<Name>_beta_ver02.txt
  --checked FOLDER  writes FOLDER: starter pack v32's own files (its 35 programs, the app's folder and the bonus, every one
                    a checked file), less the four ver01 files that round 39 replaces, and the four checked ver02 files from
                    their zips.  FOLDER must be outside the repository.

    python3 verify/round39/make_checked_r39.py --collect "$CALC" --checked /tmp/r39_checked
"""
import io, os, shutil, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
FOUR = ['BayesTree', 'BurrLab', 'FitCheck', 'TrendTest']
CHK = os.path.join(ROOT, 'verify', 'round39', 'checked')
PACK32 = os.path.join(ROOT, 'starter-pack', 'HP_Prime_Statistics_Starter_Pack_v32.zip')
argv = sys.argv[1:]


if '--collect' in argv:
    CALC = argv[argv.index('--collect') + 1]
    os.makedirs(CHK, exist_ok=True)
    for n in FOUR:
        f = '%s_beta_ver02.hpprgm' % n
        raw = open(os.path.join(CALC, f), 'rb').read()
        src = io.open(os.path.join(ROOT, 'programs', '%s_beta_ver02.txt' % n), encoding='utf-8').read()
        txt = raw.decode('utf-16-le', errors='ignore')
        body = src.replace('\r\n', '\n').strip()
        ok = body.replace('\n', '\r\n') in txt or body in txt
        if not ok:
            sys.exit('make_checked_r39: %s does not hold the source of programs/%s_beta_ver02.txt' % (f, n))
        with zipfile.ZipFile(os.path.join(CHK, '%s_beta_ver02_checked.zip' % n), 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr(f, raw)
        print('%-10s %s, %d bytes, holds its source: zipped' % (n, f, len(raw)))

if '--checked' in argv:
    FOLDER = argv[argv.index('--checked') + 1]
    if os.path.abspath(FOLDER).startswith(ROOT + os.sep):
        sys.exit('make_checked_r39: the checked files go outside the repository')
    if os.path.exists(FOLDER):
        shutil.rmtree(FOLDER)
    os.makedirs(FOLDER)
    z = zipfile.ZipFile(PACK32)
    n32, left = 0, []
    for info in z.infolist():
        name = info.filename
        if info.is_dir() or not name.endswith(('.hpprgm', '.hpapp', '.hpappprgm', '.hpappnote')):
            continue
        for top in ('Copy these into Prime/', 'Bonus (optional)/'):
            if name.startswith(top):
                if any(name.endswith('/%s_beta_ver01.hpprgm' % n) for n in FOUR):
                    left.append(os.path.basename(name))
                    continue
                out = os.path.join(FOLDER, *name[len(top):].split('/'))
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, 'wb').write(z.read(info))
                n32 += 1
    for n in FOUR:
        zz = zipfile.ZipFile(os.path.join(CHK, '%s_beta_ver02_checked.zip' % n))
        open(os.path.join(FOLDER, '%s_beta_ver02.hpprgm' % n), 'wb').write(zz.read('%s_beta_ver02.hpprgm' % n))
    print('checked files in %s: %d from %s (less %s) and the four ver02 files from their zips'
          % (FOLDER, n32, os.path.basename(PACK32), ', '.join(sorted(left))))
