#!/usr/bin/env python3
"""clt_sweep88.py -- round 88 (15 Dec 2026), from round 86's clt_sweep.py: CentralLimit beta ver05, an ordinary program,
at the ends of its ranges, in the PC harness, beside beta ver04 (the app).  Each run now also opens the two plots of the
dashboard's menu, which beta ver05 draws on the whole screen itself (cltBig), and the findings add
  Y  a label of a full-screen plot's y-axis that reaches the y-axis.
Beta ver04 is run as round 86 ran it (cltVDash); beta ver05 from CentralLimit(), as a student runs it.

Round 86's notes follow.

For each population (typed into its form at the ends of the new ranges, or put into D1 as the student's own data),
the run builds the population, draws samples at n = 100, opens the square-root law page, draws samples at n = 1 and
at n = 16, and then shows the box that a held bar opens on the tallest bar of each panel.  Every screen is then read
with the glyph widths that GlyphProbe measured on the Virtual Calculator (verify/round11/glyph_widths_vc.json):

  O  two texts whose ink overlaps;
  R  a text that runs off the screen;
  B  a line of the box that a held bar opens that runs past the box's right edge;
  L  a label of the square-root law page's y-axis that reaches the y-axis;
  E  a run that stops with an error.

    python3 verify/round88/clt_sweep88.py PROGRAM.txt [OLD.txt] [--json OUT.json]
Prints the findings of each file, and, with OLD, the findings that the new file has and the old one has not.
"""
import io
import json
import os
import sys
import warnings

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(REPO, 'verify', 'round81'))
import text_overlap_v1 as T  # noqa: E402
T.install()
from ppl_run_v3e import Harness  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from fit import width  # noqa: E402

INK = {1: 10, 2: 13, 3: 16}
XB = chr(57344)


def typed_cases():
    out = []
    for mu in (-10000, 0, 50, 10000):
        for sg in (0.01, 0.1, 1, 1000):
            for n in ((20, 3000) if (mu, sg) in ((-10000, 0.01), (10000, 1000)) else (500,)):
                out.append(('Normal mu=%g sd=%g N=%d' % (mu, sg, n), 2, {'cpA': mu, 'cpB': sg, 'cpN': n}, None))
    for a, b in ((-10000, 10000), (0, 0.01), (-10000, -9999.99), (9999.99, 10000), (0, 10), (-10000, -9999)):
        out.append(('Uniform %g to %g' % (a, b), 1, {'cpA': a, 'cpB': b, 'cpN': 500}, None))
    for m in (0.01, 0.1, 5, 1000):
        for n in ((20, 3000) if m in (0.01, 1000) else (500,)):
            out.append(('Exponential mean=%g N=%d' % (m, n), 3, {'cpA': m, 'cpN': n}, None))
    for p in (0.001, 0.01, 0.3, 0.9, 0.999):
        for n in ((20, 3000) if p in (0.001, 0.999) else (500,)):
            out.append(('Geometric p=%g N=%d' % (p, n), 4, {'cpA': p, 'cpN': n}, None))
    for a, b in ((-10000, 10000), (0, 0), (-10000, -10000), (10000, 10000), (2, 8), (-10000, -9990)):
        out.append(('Bimodal %g and %g' % (a, b), 5, {'cpA': a, 'cpB': b, 'cpN': 500}, None))
    return out


def data_cases():
    """the student's own data in D1, chosen as "My own data, already in D1" (item 6 of the shape menu)"""
    out = []
    ages = [34.0, 36.0, 41.0, 29.0, 62.0, 58.0, 8.0, 11.0, 15.0, 37.0, 39.0, 66.0]
    out.append(('D1 twelve ages', ages))
    out.append(('D1 all equal (5)', [5.0] * 20))
    out.append(('D1 near 100,000, SD 0.001', [100000 - 0.0042 + 0.00012 * (k % 35) for k in range(210)]))
    out.append(('D1 near -100,000, SD 0.001', [-100000 + 0.0042 - 0.00012 * (k % 35) for k in range(210)]))
    out.append(('D1 from -100,000 to 100,000', [-100000.0 + 200000.0 * k / 299 for k in range(300)]))
    out.append(('D1 ends -100,000 and 100,000', [-100000.0, 100000.0] * 50))
    out.append(('D1 near 0, SD 0.001', [0.0011 * ((k % 7) - 3) / 2.0 for k in range(100)]))
    out.append(('D1 0 to 1 by 0.001', [k / 1000.0 for k in range(1001)]))
    return [(label, 6, None, d) for label, d in out]


def program_run(prog):
    """beta ver05 is an ordinary program, run by CentralLimit(); beta ver04 and before were an app (cltVDash)"""
    return 'CentralLimit' if 'EXPORT CentralLimit()\nBEGIN\n  HSeparator' in io.open(prog, encoding='utf-8').read() \
        else 'cltVDash'


def run_case(prog, label, shape, form, data):
    h = Harness(prog, idle_key=4, home_minus=True, app_data=({'D1': data} if data is not None else None))
    h._overlap_tag = label
    call = program_run(prog)
    if call == 'CentralLimit':
        h.press('Enter')                          # the opening page
        if data is not None:
            h.choose(6)                           # the shape menu (no population yet): My own data, already in D1
        else:
            h.choose(shape).answer(form)
    elif data is not None:
        # beta ver04: with data in D1, the dashboard adopts them at once: Menu, New population, My own data
        h.press('Enter')
        h.choose(4, 6)
    else:
        h.choose(shape).answer(form)
    h.press('Enter').choose(2, 10)                # n = 100: samples drawn
    h.press('Enter').choose(8)                    # the square-root law page
    h.press('Esc')                                # back from it
    h.press('Enter').choose(2, 1)                 # n = 1
    h.press('Enter').choose(2, 4)                 # n = 16
    if call == 'CentralLimit':
        h.press('Enter').choose(6)                # the population on the whole screen
        h.tap(80, 229, lift=True)                 # Means
        h.tap(293, 229, lift=True)                # Back
        h.press('Enter').choose(7)                # the sample means on the whole screen
        h.press('Esc')                            # back to the dashboard
    try:
        h.call(call)
    except Exception:  # noqa: BLE001
        pass
    err = h.error
    if err is None:
        g = h.globals_
        try:
            for tip, cnt in ((1.0, 'cltPCnt'), (2.0, 'cltMCnt')):
                c = list(g[cnt])
                for x in (40.0, 280.0):           # a box on each side of the screen
                    g['cltTip'] = tip
                    g['cltTipB'] = float(c.index(max(c)) + 1)
                    g['cltTipX'] = x
                    h.call('cltDash', 0)
            g['cltTip'] = 0.0
        except Exception as e:  # noqa: BLE001
            err = e
    return h, err


def law_label_findings(h):
    """L: on each drawing of the law page, the labels left of its y-axis must end before it"""
    out = []
    page = []
    for c, a in h.log:
        if c == 'DIMGROB_P':
            page = []
        if c == 'TEXTOUT_P' and len(a) > 4:
            page.append(a)
        if c == 'LINE_P' and len(a) >= 5:
            try:
                x1, y1, x2, y2 = [float(v) for v in a[1:5]]
            except (TypeError, ValueError):
                continue
            if x1 == x2 and y1 == 30 and y2 == 176:       # the law page's y-axis, drawn after its labels
                for t in page:
                    try:
                        tx, ty, f = float(t[2]), float(t[3]), int(t[4])
                    except (TypeError, ValueError):
                        continue
                    if 20 <= ty <= 176 and tx < x1:
                        w = width(str(t[0]), f)
                        if tx + w > x1 - 1:
                            out.append(('L', str(t[0]), tx, ty, 'ends at %g, the axis at %g' % (tx + w, x1)))
    return out


def big_label_findings(h):
    """Y: on each full-screen plot (cltBig), the labels left of its y-axis must end before it"""
    out = []
    page = []
    for c, a in h.log:
        if c == 'DIMGROB_P':
            page = []
        if c == 'TEXTOUT_P' and len(a) > 4:
            page.append(a)
        if c == 'LINE_P' and len(a) >= 5:
            try:
                x1, y1, x2, y2 = [float(v) for v in a[1:5]]
            except (TypeError, ValueError):
                continue
            if x1 == x2 and y1 == 30 and y2 == 172:       # the plot's y-axis, drawn after its labels
                for t in page:
                    try:
                        tx, ty, f = float(t[2]), float(t[3]), int(t[4])
                    except (TypeError, ValueError):
                        continue
                    if 25 <= ty <= 172 and tx < x1:
                        w = width(str(t[0]), f)
                        if tx + w > x1 - 1:
                            out.append(('Y', str(t[0]), tx, ty, 'ends at %g, the axis at %g' % (tx + w, x1)))
    return out


def screen_findings(tag):
    out = set()
    rec = T.RECORDS.get(tag)
    if not rec:
        return out
    for key, (count, first, d) in rec['screens'].items():
        texts, frames = T.paint(d)
        last = {}
        for t in texts:
            last[(round(t['x']), round(t['y']), t['font'])] = t
        items = []
        for t in last.values():
            f = t['font'] if t['font'] in INK else 2
            w = width(t['text'], f)
            if t['width'] is not None:
                w = min(w, t['width'])
            items.append((t['x'], t['x'] + w, t['y'], t['y'] + INK[f], t))
        for i, (x0, x1, y0, y1, t) in enumerate(items):
            if x1 > 320.5 or x0 < 0 or y1 > 240:
                out.add(('R', t['text'][:40], t['x'], t['y'], round(x1)))
            for (u0, u1, v0, v1, s) in items[i + 1:]:
                if x0 < u1 and u0 < x1 and y0 < v1 and v0 < y1:
                    out.add(('O', t['text'][:40], s['text'][:40], d['func']))
        # B: the box that a held bar opens (a RECT_P 40 px high whose top is 13 px below a panel's top, y 29 or 109;
        # a bar of the histogram can be 40 px high too, but it stands on the panel's floor): its texts end inside it
        for it in d['items']:
            if 'rect' in it:
                rx0, ry0, rx1, ry1 = it['rect']
                if ry1 - ry0 == 40 and ry0 in (29.0, 109.0):
                    for (x0, x1, y0, y1, t) in items:
                        if t['x'] == rx0 + 4 and ry0 <= t['y'] <= ry1 and x1 > rx1 - 1:
                            out.add(('B', t['text'][:40], t['x'], round(x1), rx1))
    return out


def sweep(prog):
    res = {}
    T.RECORDS.clear()
    for label, shape, form, data in typed_cases() + data_cases():
        h, err = run_case(prog, label, shape, form, data)
        f = set()
        if err is not None:
            f.add(('E', str(err)[:160]))
        f |= screen_findings(label)
        f |= set(law_label_findings(h))
        f |= set(big_label_findings(h))
        boxes = [m.text for m in h.msgboxes]
        res[label] = {'findings': sorted(f, key=str), 'boxes': boxes}
        print('%-38s %-6s %s' % (label, 'ERROR' if err is not None else 'ok', '; '.join(
            '%s %s' % (x[0], x[1:]) for x in sorted(f, key=str))[:600] or ''), flush=True)
        if boxes:
            print('%38s boxes: %s' % ('', [b[:70] for b in boxes]))
    return res


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
    if out in args:
        args.remove(out)
    print('=== %s' % args[0])
    new = sweep(args[0])
    result = {'new': new}
    if len(args) > 1:
        print('\n=== %s' % args[1])
        old = sweep(args[1])
        result['old'] = old
        print('\n=== found in %s and not in %s' % (os.path.basename(args[0]), os.path.basename(args[1])))
        n = 0
        for k in new:
            extra = [x for x in new[k]['findings'] if tuple(x) not in set(tuple(y) for y in old.get(k, {}).get('findings', []))]
            for x in extra:
                print('  %-36s %s' % (k, x))
                n += 1
        print('  %d in all' % n)
    if out:
        json.dump(result, io.open(out, 'w', encoding='utf-8'), indent=1, default=str)
