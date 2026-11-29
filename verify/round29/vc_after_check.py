#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_after_check.py -- round 29: every box of the Virtual Calculator's tours of the new versions (vc_after.py) beside the PC
harness's text for the same keys and the lines tools/msgbox_fit_v1.py sets that text in: the tour of the four final files
(vc_after/), and the tours of the earlier files that the round Checked and toured before it corrected a comment
(vc_after_earlier_files/: all four first files, and BiNorm3D's second).  The earlier files' code is the final files'
line for line (make_round29.py changed only comments between them), so the harness's text is the same.  For each box:

  seen    the lines the calculator set it in, counted in the capture (the box is the region of its background colour,
          (232, 241, 246), and a line is a run of rows with ink in it: round 28's vc_boxes.py);
  model   the lines the model gives for the harness's text (BiNorm3D's times are the calculator's own, read off the
          capture, since a frame takes 4 ms there and what the harness's clock gives);
  end     the last word of the harness's text is on the box's last line as tesseract reads it (nothing was cut);
  like    how alike the box's text as tesseract reads it and the harness's are (difflib, letters and digits only;
          tesseract reads theta as 6 or 8, alpha as a, beta as B and the subscript 0 as a comma, so 1 is not to be had).

A box passes when seen = model, model <= 5, its end is there, and like >= 0.85.  Writes vc_after_check.txt beside itself.

    python3 verify/round29/vc_after_check.py
"""
import difflib, io, os, re, subprocess, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
import prime_facts_v1  # noqa: E402
R = prime_facts_v1.apply()
import msgbox_fit_v1 as MF  # noqa: E402
from PIL import Image  # noqa: E402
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


def box_ocr(png, region):
    x0, y0, x1, y1 = region
    tmp = png + '.ocr.png'
    subprocess.run(['convert', png, '-crop', '%dx%d+%d+%d' % (x1 - x0 + 1, y1 - y0 + 1, x0, y0), '+repage', '-filter', 'Lanczos',
                    '-resize', '400%', '-colorspace', 'Gray', tmp], capture_output=True)
    r = subprocess.run(['tesseract', tmp, '-', '--psm', '6'], capture_output=True, text=True)
    os.remove(tmp)
    return [l.strip() for l in r.stdout.splitlines() if l.strip()]


def norm(s): return re.sub(r'[^A-Za-z0-9]', '', s)


CALL = {'AgreeLab': 'AgreeLab()', 'BiNorm3D': 'BiNorm3D()', 'DNAMixLR': 'DNAMixLR()', 'PowerViz': 'POWERVIZ()'}


def run(n, steps):
    """the keys are queued first, then the program runs from its entry point, as the verify script does"""
    h = R.Harness(os.path.join(ROOT, 'programs', n + '_beta_ver02.txt'), idle_key=4, home_minus=True, seed=1)
    h.max_screens = 20000
    steps(h)
    h.execute(CALL[n])
    return [m.text for m in h.msgboxes]


CASES = []      # (capture, the harness's text, what it is)
E = 'vc_after_earlier_files/'
for t in range(1, 6):
    bx = run('PowerViz', lambda h: (h.choose(t), h.press('Esc')))
    for d, tag in (('vc_after/', ''), (E, ' (first file)')):
        CASES += [(d + 'powerviz_t%d_box1.png' % t, bx[0], 'PowerViz test %d, the result%s' % (t, tag)),
                  (d + 'powerviz_t%d_box2.png' % t, bx[1], 'PowerViz test %d, what was stored%s' % (t, tag))]
for row in range(1, 7):
    bx = run('AgreeLab', lambda h: (h.press('Enter'), h.choose(5, 7), h.tap(100, 36 + 19 * (row - 1) + 9), h.press('Esc'), h.choose(9)))
    for d, tag in (('vc_after/', ''), (E, ' (first file)')):
        CASES += [(d + 'agreelab_row%d_box1.png' % row, bx[0], 'AgreeLab ICC row %d, what it measures%s' % (row, tag)),
                  (d + 'agreelab_row%d_box2.png' % row, bx[1], 'AgreeLab ICC row %d, its F-test%s' % (row, tag))]
for f, th in (('vc_after/dnamixlr_th1_box.png', 0.000000025), ('vc_after/dnamixlr_th2_box.png', 0.0000000099),
              (E + 'dnamixlr_th1_box.png', 0.000000025), (E + 'dnamixlr_th2_box.png', 0.00000000003)):
    bx = run('DNAMixLR', lambda h: (h.choose(3), h.answer({'stT': th}), h.choose(9), h.choose(12)))
    CASES.append((f, bx[-1], 'DNAMixLR the worked example, theta %r%s' % (th, ' (first file)' if f.startswith(E) else '')))
bx = run('BiNorm3D', lambda h: (h.press('Enter', 'Enter'), h.choose(6)))
for f, tag in (('vc_after/binorm3d_box.png', ''), (E + 'binorm3d_box.png', ' (first file)'), (E + 'binorm3d_second_box.png', ' (second file)')):
    CASES.append((f, bx[0], 'BiNorm3D Frame timing' + tag))

out, bad = [], []
for f, text, what in CASES:
    p = os.path.join(HERE, f)
    seen, region = seen_lines(p)
    got = box_ocr(p, region)
    if what.startswith('BiNorm3D'):          # the calculator's own times, in the harness's words
        nums = re.findall(r'(\d[\d,]*) ms', ' '.join(got))[:3]
        it = iter(nums)
        text = re.sub(r'\d[\d,]* ms', lambda m: next(it, m.group(0).split()[0]) + ' ms', text, count=3)
    model = len(MF.box_lines(text))
    last = norm(text.split()[-1])
    end_ok = bool(got) and last in norm(got[-1])
    like = difflib.SequenceMatcher(None, norm(' '.join(got)), norm(text)).ratio()
    ok = seen == model and model <= MF.LINES and end_ok and like >= 0.85
    if not ok: bad.append(f)
    out.append('%-4s %-44s seen %d, model %d, end %s, like %.2f   %s' % ('ok' if ok else 'BAD', f, seen, model, 'yes' if end_ok else 'NO', like, what))
    out.append('      harness: %r' % text)
    out.append('      read:    %s' % ' / '.join(got))
summary = ('%d boxes of the tours of the new versions; the model gives the calculator\'s count of lines for %d; every one is five'
           ' lines at most and ends with its last word: %s' % (len(CASES), sum(1 for l in out if l.startswith('ok')), 'PASS' if not bad else 'FAIL ' + ', '.join(bad)))
io.open(os.path.join(HERE, 'vc_after_check.txt'), 'w', encoding='utf-8').write(
    'verify/round29/vc_after_check.py (round 29, 29 Nov 2026)\n\n' + '\n'.join(out) + '\n\n' + summary + '\n')
print('\n'.join(l for l in out if not l.startswith('      ')))
print(summary)
