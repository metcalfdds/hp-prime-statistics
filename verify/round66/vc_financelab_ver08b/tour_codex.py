"""tour_codex.py -- FinanceLab beta ver08 after the mend of Codex's review of pull request #88, on the cloud Virtual Calculator:
the break-even page with UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0 (PROFIT worked out), its chart, and Up, Up, Down, Down,
Down, each captured (c01 to c09).  Run with the calculator open on the Program Catalog."""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'


def shot(name):
    p = V.cap(OUT + name + '.png'); t = V.norm(V.ocr(p, None, 6)); print(name, t[:240], flush=True); return t


def digits(text):
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.45)


def tap(x, y):
    V.click(V.SX + x, V.SY + y); time.sleep(0.6); V.settle()


print('run', V.run_program('FinanceLab_beta_ver08')); V.settle()
V.act(V.key, 'Enter'); V.settle(); V.pick(7); V.settle(); V.pick(3); V.settle()
V.act(V.soft, 5); V.settle()
for y, v in [(37, '10000'), (60, '0.001'), (83, '0'), (106, '0')]:
    tap(100, y); digits(v); V.act(V.key, 'Enter'); V.settle()
shot('c01_page')
V.act(V.soft, 6); V.settle(); shot('c02_chart')
for k, name in [('Up', 'c03_up'), ('Up', 'c04_up'), ('Down', 'c05_down'), ('Down', 'c06_down'), ('Down', 'c07_down')]:
    V.act(V.key, k); V.settle(); shot(name)
V.act(V.key, 'Esc'); V.settle(); shot('c08_page')
V.act(V.key, 'Esc'); V.settle(); V.act(V.key, 'Esc'); V.settle(); shot('c09_returned')
