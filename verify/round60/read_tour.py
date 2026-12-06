#!/usr/bin/env python3
"""read_tour.py -- reads the pictures of MandelLab's Virtual Calculator tour (vc_mandellab/) with read_picture.py, each
beside the model for the middle, width, steps and palette that its band shows (round 60, 6 Dec 2026).

    python3 verify/round60/read_tour.py > verify/round60/read_tour_output.txt
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from read_picture import compare
TOUR = [('p01', -0.75, 0.0, 3.84, 64, 1), ('p02', -0.744, 0.114, 0.96, 64, 1), ('p03', -0.7425, 0.1155, 0.24, 64, 1),
        ('p04', -0.7425, 0.1155, 0.24, 64, 2), ('p05', -0.7425, 0.1155, 0.24, 64, 3), ('p06', -0.7453, 0.1127, 0.01, 256, 3),
        ('p07', -0.7615, -0.0848, 0.004, 512, 3), ('p08', -0.1011, 0.9563, 0.02, 256, 3), ('s10', -0.7453, 0.1127, 0.01, 512, 1),
        ('s16', -0.7428, 0.1127, 0.01, 1024, 2), ('q01', -0.75, 0.0, 3.84, 64, 2), ('q02', -0.75, 0.0, 3.84, 64, 2),
        ('q03', -0.75, 0.0, 3.84, 64, 2), ('q05', -0.264, 0.258, 0.96, 64, 2), ('o0', -0.75, 0.0, 15.36, 64, 1)]
exact = 0
for name, cx, cy, w, it, p in TOUR:
    same, near, far, d = compare(os.path.join(HERE, 'vc_mandellab', name + '.png'), cx, cy, w, it, p)
    exact += same == 61440
    print('%-4s middle %s %s, %s wide, %d steps, palette %d: %d of 61,440 pixels the same, %d within 8, %d farther'
          % (name, cx, cy, w, it, p, same, near, far))
print('%d of %d pictures have every pixel the model\'s colour' % (exact, len(TOUR)))
