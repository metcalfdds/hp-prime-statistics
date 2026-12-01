# -*- coding: utf-8 -*-
"""vc_look.py -- round 40: the texts that tesseract did not find in vc_numbers.py, cut from their captures where
BenfordLab draws them (a row of a page of every number at y = 42 + 14 k, a help line at its own y, the returned box),
enlarged three times and stacked into vc_look_1.png, to be read by eye.
    python3 verify/round40/vc_look.py"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'vc')
CUTS = [('every_every_first', 0, 42 + 14 * 7 - 2, 320, 15), ('mine_mine_every', 0, 42 + 14 * 7 - 2, 320, 15),
        ('seeded_mine_every1', 0, 42 + 14 * 7 - 2, 320, 15), ('seeded_mine_every2', 0, 42 + 14 * 8 - 2, 320, 15),
        ('seeded_mine_every2', 0, 42 + 14 * 10 - 2, 320, 15), ('seeded_mine_every3_4', 0, 42 + 14 * 2 - 2, 320, 15),
        ('help_help_5', 0, 54, 320, 15), ('help_help_6', 0, 85, 320, 15),
        ('quit_returned', 40, 60, 260, 110), ('seeded_quit_returned', 40, 60, 260, 110)]
parts = []
for i, (cap, x, y, w, h) in enumerate(CUTS):
    out = os.path.join(D, '_look_%02d.png' % i)
    subprocess.run(['convert', os.path.join(D, cap + '.png'), '-crop', '%dx%d+%d+%d' % (w, h, x, y), '+repage', '-filter', 'point',
                    '-resize', '300%', '-bordercolor', 'gray', '-border', '2', out], check=True)
    parts.append(out)
subprocess.run(['convert'] + parts + ['-append', os.path.join(HERE, 'vc_look_1.png')], check=True)
for p in parts: os.remove(p)
print('wrote', os.path.join(HERE, 'vc_look_1.png'))
