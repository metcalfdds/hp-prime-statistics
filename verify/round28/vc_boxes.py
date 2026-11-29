#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_boxes.py -- round 28: every message box of DescribeLab's final tour (verify/round28/vc/), its text as the PC
harness gives it for the same keys (vc_numbers.harness_at), the lines tools/msgbox_fit_v1.py sets it in, and the lines
the calculator set it in, counted in the capture: the box is the region of its background colour, (232, 241, 246), and
a line is a run of rows with ink in it.  The model must give the calculator's count for every box, and no box may need
more than the five lines a box shows.  Writes vc_boxes.txt beside itself.  (Run before the final file on the second
and third files' tours, it found the box of six lines that showed five: vc_third_file/vc_boxes_second_third.txt.)

    python3 verify/round28/vc_boxes.py
"""
import io, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from msgbox_fit_v1 import box_lines, px, LINES  # noqa: E402
BG = (232, 241, 246)


def seen_lines(png):
    im = Image.open(png).convert('RGB'); W, H = im.size
    pts = [(x, y) for y in range(22, 220) for x in range(0, W, 2) if im.getpixel((x, y)) == BG]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    n, prev = 0, False
    for y in range(y0, y1 + 1):
        ink = any(sum(im.getpixel((x, y))) < 400 for x in range(x0 + 2, x1 - 1))
        if ink and not prev: n += 1
        prev = ink
    return n, (x0, y0, x1, y1)


# the box captures, and where each comes in the tour's steps (vc_numbers.STEPS)
sys.argv = [sys.argv[0]]
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location('vcn_steps', os.path.join(HERE, 'vc_numbers.py'))
src = io.open(os.path.join(HERE, 'vc_numbers.py'), encoding='utf-8').read()
# take the steps and the harness from vc_numbers.py without running its OCR loop
head = src.split('\nbad, n_found, n_all, rows = [], 0, 0, []')[0]
NS = {'__file__': os.path.join(HERE, 'vc_numbers.py'), '__name__': 'vcn'}
exec(compile(head, 'vc_numbers.py (steps and harness)', 'exec'), NS)
STEPS, ORDER, harness_at = NS['STEPS'], NS['ORDER'], NS['harness_at']
out, bad, done = [], [], []
for stage in ORDER:
    for i, st in enumerate(STEPS[stage]):
        if st[0] != 'shot' or not st[2].startswith('box'): continue
        h = harness_at(done + [s for s in STEPS[stage][:i] if s[0] != 'shot'])
        bx = [' '.join(m.lines) for m in h.msgboxes]
        text = bx[-2] if st[2] == 'box1' else bx[-1]
        model = box_lines(text)
        for tour in ('vc',):
            png = os.path.join(HERE, tour, st[1] + '.png')
            if not os.path.exists(png): out.append('%-15s %-22s no capture' % (tour, st[1])); continue
            n, box = seen_lines(png)
            shown = min(len(model), LINES)
            ok = n == shown and len(model) <= LINES
            if not ok: bad.append((tour, st[1]))
            out.append('%-15s %-22s seen %d, model %d%s%s' % (tour, st[1], n, len(model),
                       '' if len(model) <= LINES else ' (shows %d, the rest is lost)' % LINES, '' if ok else '   DIFFER'))
        out.append('      %r' % text)
        out += ['      %3d  %s' % (px(l), l) for l in model]
    done += [s for s in STEPS[stage] if s[0] != 'shot']
txt = '\n'.join(out) + '\n\n%d box captures; the model gives the count of lines seen in %d of them%s\n' % (
    sum(1 for l in out if ' seen ' in l), sum(1 for l in out if ' seen ' in l) - len(bad), '' if not bad else ', not in: %s' % bad)
io.open(os.path.join(HERE, 'vc_boxes.txt'), 'w', encoding='utf-8').write(txt)
print(txt)
