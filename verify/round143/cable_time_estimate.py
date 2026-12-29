#!/usr/bin/env python3
"""cable_time_estimate.py -- round 143 (28 Dec 2026): round 142's script on the counts of the Prime Loader v4a.  How long a
Sample takes by the cable, worked out from the page's own waits, to see whether its sentence "a part of the course takes
three to five minutes" still holds now that seven more programs bring 28 more names to take off (589 where there were
561) and three Samples are longer.

From prime-loader/usb/prime_usb_v3d.js: a delete is given 0.3 s (pace.erase); after each program the page rests
2 s and 0.5 s more for each 100,000 characters on a G2, 2 s more on a G1 (lullFor).  Before a Sample the page takes
off every name of the catalog but the Sample's own names of today (loader_counts.json: "room" names in all).
The sending itself is quick: the saved logs of 18 Nov 2026 (prime-loader/usb/logs/) have 579,652 bytes in 1.68 to
1.78 s on a G1 and in 1.56 s on a G2, which is the rate used here.
NOT in the sum: the time a calculator takes before it begins to answer a read-back (seconds for a long program:
8.0 s for DNAMixLR and more than 14.6 s for EpiStats on the G2 of 18 Nov).  So each line is a floor, not a
measurement.  Not tried on a G1 or a G2 in this round.
    python3 verify/round143/cable_time_estimate.py
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = json.load(open(os.path.join(HERE, 'loader_counts.json'), encoding='utf-8'))
ms = lambda s: '%d min %02d s' % (int(round(s)) // 60, int(round(s)) % 60)
print('%d names in all; a delete 0.3 s.  Making room, the rests, the sending; the floor on a G2 and on a G1.' % N['room'])
lo = hi = None
for gid, title, n, chars in N['groups']:
    room = 0.3 * (N['room'] - n)
    g2 = room + 2 * n + 0.5 * chars / 100000 + 2 * chars / 579652 * 1.56
    g1 = room + 2 * n + 2.0 * chars / 100000 + 2 * chars / 579652 * 1.78
    lo = min(g2, lo or g2); hi = max(g1, hi or g1)
    print('Sample %-2s %2d program%s %9s characters: %d names off, %s; G2 %s; G1 %s' % (gid[1:], n, ',  ' if n == 1 else 's,', format(chars, ','), N['room'] - n, ms(room), ms(g2), ms(g1)))
print('The floors run from %s to %s.  Each round that gives all %d programs a new version adds %d names, %.1f s.' % (ms(lo), ms(hi), N['programs'], N['programs'], 0.3 * N['programs']))
