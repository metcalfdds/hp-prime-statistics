#!/usr/bin/env python3
"""make_screens.py -- nine pages of BetaDistLab beta ver01 as one picture, drawn by the PC harness.

    python3 verify/round140/make_screens.py            (writes verify/round140/screens_simulation.png)

The pages are painted by tools/page_render_v1.py from what the harness (ppl_run_v3e) recorded.  They are NOT
pictures of a calculator: the letters are DejaVu Sans, not the Prime's own, so widths are approximate, and nothing
here shows what the Virtual Calculator, a G1 or a G2 draws.  The picture is for a reader of the pull request.
"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import page_render_v1 as PR
import prime_facts_v1
from PIL import Image, ImageDraw

prime_facts_v1.apply()
PROG = os.path.join(ROOT, 'candidates', 'BetaDistLab_beta_ver01.txt')
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
random.seed(140)
D1 = [float(min(800, max(200, round(random.betavariate(2.2, 1.6) * 600 + 200, -1)))) for _ in range(60)]


def run(script, want, which=-1, app=None):
    """one run of BetaDistLab(); returns the screen whose title line holds `want` (the last one, or which)"""
    h = PR.Renderer(seed=0)
    h.idle_key = 4
    h.load_path(PROG)
    for k, v in (app or {}).items():
        h.globals_[k] = list(v)
    h.max_screens = 4000
    h.press('Enter')
    script(h)
    h.execute('BetaDistLab()')
    # a 'wait' screen is the page as it stands when the program waits for the student, with its soft keys
    hits = [s for s in h.screens if s.reason == 'wait' and any(want in str(t) for t in texts_of(s))]
    if not hits:      # the opening page waits by reading the keyboard, so it has no 'wait' screen: take it as drawn
        hits = [s for s in h.screens if any(want in str(t) for t in texts_of(s))]
    if not hits:
        raise SystemExit('no screen shows %r' % want)
    return hits[which]


def texts_of(s):
    out = []
    for t in s.texts:
        out.append(getattr(t, 'text', t[0] if isinstance(t, (tuple, list)) and t else t))
    return out


PAGES = [
    ('The opening page', lambda h: None, 'Can a normal curve fit', 0, None),
    ('GRE verbal: the two curves', lambda h: None, 'BetaDistLab: GRE verbal', 0, None),
    ('GRE verbal: the running totals', lambda h: h.tap(*K3), 'proportion of scores at or below a score', -1, None),
    ('An easy quiz: the red part is above 100', lambda h: (h.tap(*K1), h.choose(5)), 'easy quiz', -1, None),
    ('An IQ scale, an example test', lambda h: (h.tap(*K1), h.choose(4)), 'IQ scale', -1, None),
    ('Your own scores, from list D1', lambda h: (h.tap(*K6), h.choose(6), h.tap(*K3)), 'Black steps: your scores', -1, {'D1': D1}),
    ('Number-correct scores', lambda h: h.tap(*K4), 'BetaDistLab: number-correct scores', -1, None),
    ('A ceiling of 130: censored', lambda h: (h.tap(*K6), h.choose(5), h.tap(*K2), h.answer([40, 130])),
     'BetaDistLab: floor and ceiling', -1, None),
    ('A ceiling of 130: truncated', lambda h: (h.tap(*K6), h.choose(5), h.tap(*K2), h.answer([40, 130]), h.tap(*K1)),
     'BetaDistLab: floor and ceiling', -1, None),
]


def main():
    tmp = os.path.join('/tmp', 'bd_screens')
    os.makedirs(tmp, exist_ok=True)
    cell_w, cell_h, pad, cap = 320, 240, 14, 20
    sheet = Image.new('RGB', (3 * cell_w + 4 * pad, 3 * (cell_h + cap) + 4 * pad), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (label, script, want, which, app) in enumerate(PAGES):
        s = run(script, want, which, app)
        p = os.path.join(tmp, 'p%d.png' % i)
        PR.paint(s, p)
        im = Image.open(p).convert('RGB')
        if im.size != (cell_w, cell_h):
            im = im.resize((cell_w, cell_h))
        x = pad + (i % 3) * (cell_w + pad)
        y = pad + (i // 3) * (cell_h + cap + pad)
        d.text((x, y), '%d. %s' % (i + 1, label), fill=(0, 0, 0), font=PR.font(2))
        sheet.paste(im, (x, y + cap))
        d.rectangle([x - 1, y + cap - 1, x + cell_w, y + cap + cell_h], outline=(120, 120, 120))
        print('%d. %-42s %s  soft keys %s' % (i + 1, label, [t for t in texts_of(s)][:1], getattr(s, 'menu', None)))
    out = os.path.join(HERE, 'screens_simulation.png')
    sheet.save(out)
    print('wrote', os.path.relpath(out, ROOT), sheet.size)


if __name__ == '__main__':
    main()
