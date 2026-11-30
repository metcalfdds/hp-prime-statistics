# -*- coding: utf-8 -*-
"""vc_look.py -- round 32: the texts with a digit that tesseract did not find on the final tour's screens (vc_numbers_output.txt,
"NOT FOUND"), each cut out of its capture where the harness drew it, three times the size, with the harness's text under it, so
that each one can be read by eye.  Writes vc_look_1.png, vc_look_2.png ... beside it; the reading is recorded in vc_record.txt.

    python3 verify/round32/vc_look.py
"""
import os, re, sys, io
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vc_numbers as N  # noqa: E402  (its main() does not run on import)
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

want = {}
for line in io.open(os.path.join(HERE, 'vc_numbers_output.txt'), encoding='utf-8'):
    if 'NOT FOUND:' in line:
        name = line.split()[0]
        want[name] = line.split('NOT FOUND:')[1].strip()
cells = []
prefix = []
for stage, steps in N.STAGES:
    for i, (kind, name) in enumerate(steps):
        key = '%s_%s' % (stage, name)
        if kind != 'page' or key not in want: continue
        cap = os.path.join(N.VCD, key + '.png')
        h, ret = N.replay(prefix + steps[:i])
        im = Image.open(cap).convert('RGB')
        for t in h.pages[-1].texts:
            raw = want[key]      # the texts joined by ' | ', and a text can hold ' | ' itself ("P(Hd | E) = 0.9113")
            if t.text in raw and (raw.startswith(t.text) or (' | ' + t.text) in raw) and (raw.endswith(t.text) or (t.text + ' | ') in raw):
                w = int(t.width) if t.width else 160
                box = (max(0, int(t.x) - 4), max(0, int(t.y) - 3), min(320, int(t.x) + min(w, 316) + 4), min(240, int(t.y) + 16))
                cells.append((key, t.text, im.crop(box).resize(((box[2] - box[0]) * 3, (box[3] - box[1]) * 3), Image.NEAREST)))
    prefix = prefix + steps
font = ImageFont.load_default()
per = 12
for k in range(0, len(cells), per):
    part = cells[k:k + per]
    W = max(c[2].size[0] for c in part) + 20
    H = sum(c[2].size[1] + 30 for c in part) + 10
    sheet = Image.new('RGB', (max(W, 700), H), 'white')
    d = ImageDraw.Draw(sheet); y = 6
    for key, text, img in part:
        d.text((10, y), '%s   harness: %s' % (key, text), fill=(0, 0, 0), font=font)
        sheet.paste(img, (10, y + 14)); y += img.size[1] + 30
    sheet.save(os.path.join(HERE, 'vc_look_%d.png' % (k // per + 1)))
print('%d texts cut out of %d captures, on %d sheets' % (len(cells), len(want), (len(cells) + per - 1) // per))
