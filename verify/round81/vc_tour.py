#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py STAGE -- round 81 (13 Dec 2026): the new versions on the cloud Virtual Calculator, and the screens that
the book's figures show.

Each stage starts at the Program Catalog, runs one program by its labeled name, goes to the page that a figure of the
book shows, and captures the calculator's 320 x 240 screen into verify/round81/vc/.  The text of each capture is read
with OCR and printed, and the stage stops at the first thing that it does not expect.

  samplelab   SampleLab beta ver02: Seed 7, lab 1, Back, lab 1 again, Draw (the keys of verify/round27/vc_SampleLab.py,
              whose capture lab1_draw.png was the book's Figure 1.1), so the sample is the same and only the words differ
  tanklab     TankLab beta ver02: the page Many (1,000 rounds, N = 300, k = 5), the book's Figure 1.7
  montylab    MontyLab beta ver02: the page Many (1,000 games), the book's Figure 4.4
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''


def shot(name, say=None):
    p = V.cap(OUT + '%s.png' % name)
    t = V.norm(V.ocr(p, None, 6))
    print('%-10s %-16s %s' % (STAGE, name, (say + ': ' if say else '') + t[:260]), flush=True)
    return t


def start(name, word):
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program(name), '%s highlighted, and Run' % name)
    time.sleep(2.0); V.settle(25)
    t = shot(STAGE[:1] + '01_welcome')
    V.must(word in t, 'the opening page of %s' % name)
    V.must(V.act(V.key, 'Enter'), 'a key on the opening page'); V.settle(20)


def leave():
    """Esc until the program has ended and its returned line shows, then Enter"""
    for k in range(6):
        V.key('Esc'); time.sleep(1.2); V.settle(15)
        t = V.norm(V.ocr(V.cap(V.TMP + 'leave.png'), None, 6))
        if 'ProgramCatalog' in t or 'beta_ver' in t:
            shot(STAGE[:1] + '99_returned'); V.key('Enter'); time.sleep(1.0); V.settle(10)
            return
    raise SystemExit('the program did not end')


if STAGE == 'samplelab':
    start('SampleLab_beta_ver02', 'SampleLab')
    t = shot('s02_menu')
    V.must(V.pick(5), 'Seed for the random numbers')
    for ch in '7':
        V.key(ch); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after 7'); t = shot('s03_seed_box')
    V.must('Seed7' in t, 'the sentence for seed 7')
    V.must(V.act(V.key, 'Enter'), 'OK on the box'); V.settle(20)
    V.must(V.pick(1), 'A simple random sample'); t = shot('s04_lab1_first')
    V.must('seed7' in t, 'lab 1, seed 7 in the title bar')
    V.must(V.act(V.soft, 6), 'Back'); V.settle(20)
    V.must(V.pick(1), 'A simple random sample, again'); shot('s05_lab1_again')
    V.must(V.act(V.soft, 1), 'Draw'); t = shot('s06_lab1_draw')
    V.must('probabilityofbeinginit' in t.replace(' ', ''), 'the new sentence under the sample')
    V.must(V.act(V.soft, 6), 'Back'); V.settle(20)
    leave()
elif STAGE in ('tanklab', 'montylab'):
    name, word = {'tanklab': ('TankLab_beta_ver02', 'TankLab'), 'montylab': ('MontyLab_beta_ver02', 'MontyLab')}[STAGE]
    start(name, word)
    shot(STAGE[:1] + '02_first_page')
    t0 = time.time()
    V.must(V.act(V.soft, 4, wait=180), 'Many'); V.settle(60, quiet=2.0)
    t = shot(STAGE[:1] + '03_many', 'after %.0f s' % (time.time() - t0))
    V.must('proportion' in t, 'the new word on the page Many')
    V.must(V.act(V.soft, 6), 'Back'); V.settle(20)
    leave()
print('stage %s done' % STAGE)
