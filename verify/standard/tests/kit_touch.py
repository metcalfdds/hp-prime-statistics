"""kit_touch.py -- texts that lie on each other: touching(items) gives the pairs of texts of one screen whose rows are less than `gap`
pixels apart and whose widths (by the estimates of ppl.tw) meet.  The rows of the calculator's small font are 12 pixels high."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'round105', 'test'))
from ppl2 import visible, tw
def outline(a, b):
    "the same words within two pixels, one of them in white: a thin white outline (NormExplorer), not two texts"
    return a[1] == b[1] and abs(a[2] - b[2]) <= 2 and abs(a[3] - b[3]) <= 2 and 0xFFFFFF in (a[5], b[5])
def touching(items, gap=9):
    v = [i for i in visible(items) if str(i[1]).strip()]; w = lambda i: tw(str(i[1]), i[4]) - 3
    return [(str(a[1])[:44], a[3], str(b[1])[:44], b[3]) for k, a in enumerate(v) for b in v[k + 1:] if abs(a[3] - b[3]) < gap and not outline(a, b) and a[2] < b[2] + w(b) and b[2] < a[2] + w(a)]
