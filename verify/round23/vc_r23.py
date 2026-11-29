# -*- coding: utf-8 -*-
"""vc_r23.py -- round 23 on the cloud Virtual Calculator (tools/vc_cloud_v2): the nine programs whose opening page or main
menu shows a version, each RUN from the Program Catalog under its labeled name (starter pack v30's checked files, which
were collected before this run), its first screen captured, and the program left again.  vc_record.txt has the outcome.

    VC=/tmp/vc python3 verify/round23/vc_r23.py tour [NAME ...]    the nine (or the names given), one after another
    VC=/tmp/vc python3 verify/round23/vc_r23.py catalog            the Program Catalog as it stands, captured at 3 x

What a step does: Shift, 1 (the Program Catalog); the highlight to the program's row; Run; the screen is captured when
it has settled (NAME_1.png); a key, and the screen is captured again (NAME_2.png: the main menu, where the first screen
waits for a key); then Esc, or OK where a box with OK stands, until the Program Catalog's own soft keys are back.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)
NINE = ['AgreeLab', 'AnovaLab', 'BurrLab', 'EpiStats', 'FitCheck', 'RankLab', 'ResampLab', 'RiskLab', 'SurvLab']


def soft_row():
    """the words on the six soft keys, read from the bottom of the screen"""
    return V.ocr(V.cap(V.TMP + 'soft.png'), (320, 20, 0, 220), 7)


def in_catalog():
    t = soft_row()
    return 'Edit' in t and 'Run' in t and 'Catalog' in V.title_text()


def leave(name):
    """Esc, or OK where a box with OK stands, until the Program Catalog's own soft keys are back"""
    for k in range(14):
        if in_catalog():
            return k
        t = soft_row()
        if 'OK' in t and 'Edit' not in t:
            V.soft(6)
        else:
            V.key('Esc')
        time.sleep(1.2); V.settle(10)
    return -1


def one(name):
    full = name + '_beta_ver01'
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program(full), full + ' highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    V.cap(OUT + full + '_1.png')
    words = V.norm(V.ocr(OUT + full + '_1.png', None, 6)) + V.norm(V.ocr(OUT + full + '_1.png', (320, 20, 0, 0), 7))
    V.key('Enter'); time.sleep(2.0); V.settle(20)
    V.cap(OUT + full + '_2.png')
    words2 = V.norm(V.ocr(OUT + full + '_2.png', None, 6))
    n = leave(full)
    print('%-22s first screen reads "beta ver01": %-5s | after a key: %-5s | back in the Program Catalog after %s' % (
        full, 'betaver01' in words, 'betaver01' in words2, ('%d steps' % n) if n >= 0 else 'NOT REACHED'), flush=True)
    V.must(n >= 0, full + ': the Program Catalog again')


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'tour':
        for nm in (sys.argv[2:] or NINE):
            one(nm)
    elif what == 'catalog':
        V.must(V.catalog(), 'the Program Catalog')
        V.cap(OUT + 'catalog_x3.png', x3=True)
        print(V.title_text())
    else:
        sys.exit(__doc__)
