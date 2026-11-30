# -*- coding: utf-8 -*-
"""vc_look.py -- round 37 (round 36's script, for LineupLab beta ver01): the texts with a digit that tesseract did not find on the final tour's screens (vc_numbers_output.txt,
"NOT FOUND"), each cut out of its capture where the harness drew it, three times the size, with the harness's text under it, so
that each one can be read by eye.  Round 32's script, with one change: a cut-out whose pixels are the same as another's for the same
text (an axis's "1E5" on every page of the search, "TH01" on every page of Lucy's case) is shown once, with the number of captures
it stands for, so that every different picture is read once; and an empty text, which is in every joined string, is left out (the
first run of this script cut out one, a gap on the page of a database search).  The returned line, which the catalog's box shows, is
read in its capture (quit_returned.png), and so is a message box (own_d12_refused.png, for one).  Writes vc_look_1.png, vc_look_2.png ...
beside it; the reading is recorded in vc_record.txt.

    python3 verify/round37/vc_look.py
"""
import os, re, sys, io, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vc_numbers as N  # noqa: E402  (its main() does not run on import)
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

want = {}
for line in io.open(os.path.join(HERE, 'vc_numbers_output.txt'), encoding='utf-8'):
    if 'NOT FOUND:' in line:
        name = line.split()[0]
        want[name] = line.split('NOT FOUND:')[1].strip()
cells, seen, total = [], {}, 0
prefix = []
for stage, steps in N.STAGES:
    for i, (kind, name) in enumerate(steps):
        key = '%s_%s' % (stage, name)
        if kind != 'page' or key not in want: continue
        cap = os.path.join(N.VCD, key + '.png')
        h, ret = N.replay(prefix + steps[:i])
        im = Image.open(cap).convert('RGB')
        for t in h.pages[-1].texts:
            if not t.text.strip(): continue      # an empty text is in every string, and has no digit to read
            raw = want[key]      # the texts joined by ' | '
            if t.text in raw and (raw.startswith(t.text) or (' | ' + t.text) in raw) and (raw.endswith(t.text) or (t.text + ' | ') in raw):
                w = int(t.width) if t.width else 160
                box = (max(0, int(t.x) - 4), max(0, int(t.y) - 3), min(320, int(t.x) + min(w, 316) + 4), min(240, int(t.y) + 16))
                crop = im.crop(box)
                sig = (t.text, hashlib.md5(crop.tobytes()).hexdigest())
                total += 1
                if sig in seen:
                    cells[seen[sig]][3] += 1
                    continue
                seen[sig] = len(cells)
                cells.append([key, t.text, crop.resize(((box[2] - box[0]) * 3, (box[3] - box[1]) * 3), Image.NEAREST), 1])
    prefix = prefix + steps
font = ImageFont.load_default()
per = 12
for k in range(0, len(cells), per):
    part = cells[k:k + per]
    W = max(c[2].size[0] for c in part) + 20
    H = sum(c[2].size[1] + 30 for c in part) + 10
    sheet = Image.new('RGB', (max(W, 700), H), 'white')
    d = ImageDraw.Draw(sheet); y = 6
    for key, text, img, n in part:
        d.text((10, y), '%s   harness: %s%s' % (key, text.encode('ascii', 'replace').decode(), ('   (the same picture in %d captures)' % n) if n > 1 else ''),
               fill=(0, 0, 0), font=font)
        sheet.paste(img, (10, y + 14)); y += img.size[1] + 30
    sheet.save(os.path.join(HERE, 'vc_look_%d.png' % (k // per + 1)))
print('%d texts cut out of %d captures; %d different pictures, on %d sheets' % (total, len(want), len(cells), (len(cells) + per - 1) // per))
