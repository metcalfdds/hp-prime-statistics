#!/usr/bin/env python3
"""read_pictures.py: round 141.  Reads the photographs of the Virtual Calculator's screen, one of each program's
first screen (<stem>__first.png, 640 x 480: every dot of the calculator's screen is 2 x 2 pixels) and one of Check's
verdict (<stem>__check.png).

  1. Check's verdict: the message box of every picture is, pixel for pixel, the box of the reference picture, which
     says "No errors in the program" (AgreeLab's; a person read it).
  2. The approved line: where the PC runner says the line stands (opening_check.json: x, y, and its width in dots),
     the script takes the band of the photograph, marks every pixel that is not the band's background, and cuts the
     marked shape out.  For the programs that draw the line as one text in the small font, the same rows and columns,
     counted from where the text starts, must hold the reference shape (AgreeLab's, which a person read letter by
     letter), pixel for pixel: the same letters, none cut off, nothing else in the way; and the dot before the first
     letter and the dot after the last must be clear.  For the programs that wrap the line or draw it in another font, each piece must
     begin and end where the runner says, within 2 dots, with clear background after its last letter.
  3. It also puts all first screens on contact sheets (first_screens_N.png), for a person to read.
  4. --checks=FOLDER: the pictures of Check's verdict from the pass that made the downloads' files (Check, and nothing
     run), each held to the same reference box.

    python3 verify/round141/read_pictures.py PICTURES [--checks=FOLDER] [--sheets]
Writes pictures.json; prints one line a program; exit 1 at any picture that fails."""
import json, os, re, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); PICS = sys.argv[1]
O = json.load(open(os.path.join(HERE, 'opening_check.json'), encoding='utf-8')); W = O['line']
REF = 'AgreeLab'


def band(im, x0, y0, x1, y1):
    """How much ink each pixel of the screen's dots x0..x1, y0..y1 (ends not included) holds, from 0 (the band's
    background, its most frequent colour) to 1 (the colour farthest from it, the text's).  The calculator smooths the
    edges of its letters, so an edge pixel holds a part of the ink, the same part whatever the two colours are."""
    c = im.crop((2 * x0, 2 * y0, 2 * x1, 2 * y1)).convert('RGB'); px = list(c.get_flattened_data()); w = c.size[0]
    bg = max(set(px), key=px.count)
    d2 = lambda p: sum((p[k] - bg[k]) ** 2 for k in range(3))
    fg = max(set(px), key=d2); n = d2(fg) or 1
    ink = lambda p: max(0.0, min(1.0, sum((p[k] - bg[k]) * (fg[k] - bg[k]) for k in range(3)) / n))
    return [[round(ink(p), 2) for p in px[r * w:(r + 1) * w]] for r in range(c.size[1])]


TOL = 0.2          # two pixels hold the same ink when they differ by less than this


def alike(A, B):
    return len(A) == len(B) and all(len(r1) == len(r2) and all(abs(u - v) < TOL for u, v in zip(r1, r2)) for r1, r2 in zip(A, B))


def trim(M):
    rows = [i for i, r in enumerate(M) if any(v >= 0.5 for v in r)]
    if not rows: return [], None
    cols = [j for j in range(len(M[0])) if any(r[j] >= 0.5 for r in M)]
    return [r[cols[0]:cols[-1] + 1] for r in M[rows[0]:rows[-1] + 1]], (cols[0], rows[0], cols[-1], rows[-1])


def line_shape(im, l):
    """The shape of one line of text: from 1 dot left of its start to the right edge of its room, 12 dots high."""
    x0 = max(0, l['x'] - 1); x1 = min(320, l['x'] + l['pixels'] + 3)
    M = band(im, x0, l['y'], x1, l['y'] + 12); T, box = trim(M)
    return T, box, x0


res = {}; bad = 0
progs = O['programs'] if isinstance(O['programs'], list) else list(O['programs'].values())
shots = {}
for e in progs:
    stem = e['file'][:-4]; f = os.path.join(PICS, stem + '__first.png')
    shots[e['name']] = Image.open(f) if os.path.exists(f) else None
refshape = None; refbox = None
if shots.get(REF):
    refshape, refbox, _ = line_shape(shots[REF], [p for p in progs if p['name'] == REF][0]['lines'][0])


def same_place(im, l):
    """The reference's rows and columns, counted from this text's start; and whether the dots beside them are clear."""
    x0 = max(0, l['x'] - 1); M = band(im, x0, l['y'], min(320, l['x'] + l['pixels'] + 3), l['y'] + 12)
    a, b, c, d = refbox; cut = [r[a:c + 1] for r in M[b:d + 1]]
    clear = not any(v >= TOL for r in M[b:d + 1] for v in r[:a] + r[c + 1:c + 3])
    return cut, clear
chk_ref = None; f = os.path.join(PICS, [p for p in progs if p['name'] == REF][0]['file'][:-4] + '__check.png')
if os.path.exists(f): chk_ref = list(Image.open(f).convert('RGB').crop((104, 190, 532, 284)).get_flattened_data())
PASS1 = ([a[9:] for a in sys.argv if a.startswith('--checks=')] or [None])[0]
for e in progs:
    n = e['name']; stem = e['file'][:-4]; out = dict(file=e['file'], faults=[]); im = shots[n]
    if PASS1:
        c = os.path.join(PASS1, stem + '__check.png')
        same = os.path.exists(c) and chk_ref is not None and list(Image.open(c).convert('RGB').crop((104, 190, 532, 284)).get_flattened_data()) == chk_ref
        out['check_pass1'] = 'No errors in the program' if same else 'NOT the box "No errors in the program"'
        if not same: out['faults'].append('Check of the downloads\' file: no picture, or the box is not the reference box')
    c = os.path.join(PICS, stem + '__check.png')
    if not os.path.exists(c) or chk_ref is None: out['faults'].append('no picture of Check')
    else:
        same = list(Image.open(c).convert('RGB').crop((104, 190, 532, 284)).get_flattened_data()) == chk_ref
        out['check'] = 'No errors in the program' if same else 'NOT the box "No errors in the program"'
        if not same: out['faults'].append('Check: the box is not the reference box')
    if im is None: out['faults'].append('no picture of the first screen')
    else:
        L = e['lines']
        if len(L) == 1 and L[0]['text'] == W and L[0]['font'] == 1:
            T, clear = same_place(im, L[0])
            out['line'] = 'one text in the small font at (%d, %d)' % (L[0]['x'], L[0]['y'])
            if alike(T, refshape) and clear: out['seen'] = 'the reference shape, pixel for pixel (%d x %d pixels), clear before and after' % (len(T[0]), len(T))
            else:
                diff = sum(1 for r1, r2 in zip(T, refshape) for u, v in zip(r1, r2) if abs(u - v) >= TOL)
                out['seen'] = 'NOT the reference shape'; out['faults'].append('the line is not the reference shape (%d pixels differ; clear beside it: %s)' % (diff, clear))
        else:
            parts = []
            for l in L:
                T, box, x0 = line_shape(im, l)
                if not T: out['faults'].append('nothing drawn where "%s" should stand' % l['text']); continue
                first = x0 + box[0] / 2; last = x0 + (box[2] + 1) / 2
                ok = abs(first - l['x']) <= 2 and 0 <= l['x'] + l['pixels'] - last <= 3
                parts.append('"%s" from dot %.1f to %.1f (the runner: %d to %d)' % (l['text'], first, last, l['x'], l['x'] + l['pixels']))
                if not ok: out['faults'].append('"%s" does not begin and end where the runner says' % l['text'])
            out['line'] = '%d pieces, font %d' % (len(L), L[0]['font']); out['seen'] = '; '.join(parts)
    res[n] = out; bad += bool(out['faults'])
    print('%-4s %-14s %s%s | %s%s' % ('FAIL' if out['faults'] else 'PASS', n, out.get('check', '-'), (' (the downloads\' file: %s)' % out['check_pass1']) if PASS1 else '', out.get('seen', '-'), (' | ' + '; '.join(out['faults'])) if out['faults'] else ''))
json.dump(dict(reference=REF, line=W, programs=res), open(os.path.join(HERE, 'pictures.json'), 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)
if '--sheets' in sys.argv:
    names = [e['name'] for e in progs if shots[e['name']]]; per = 15
    for k in range(0, len(names), per):
        part = names[k:k + per]; S = Image.new('RGB', (3 * 324 + 4, ((len(part) + 2) // 3) * 244 + 4), (90, 90, 90))
        for i, n in enumerate(part): S.paste(shots[n].resize((320, 240), Image.NEAREST), (4 + (i % 3) * 324, 4 + (i // 3) * 244))
        S.save(os.path.join(HERE, 'first_screens_%d.png' % (k // per + 1)))
print('%d programs; %d with a fault' % (len(progs), bad)); sys.exit(1 if bad else 0)
