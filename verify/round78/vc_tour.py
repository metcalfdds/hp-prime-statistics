#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py -- round 78 (9 Dec 2026): LorenzLab beta ver01 on the HP Prime Virtual Calculator, page by page, with a capture
of each page in verify/round78/vc_lorenzlab/ and a line of tour_log.txt for each (the time, the capture's name, what was
done, and the band of the page as tesseract reads it).

The calculator must be running with the Program Catalog in front and LorenzLab_beta_ver01 Checked (tools/vc_cloud_v2/README.md).
The parts run one after another:

    VC=/tmp/vc python3 verify/round78/vc_tour.py a     (the opening page, twins, +10, the gap, Go and a key, the end at t = 60)
    VC=/tmp/vc python3 verify/round78/vc_tour.py b     (one path, the cloud of 20, rho = 14)
    VC=/tmp/vc python3 verify/round78/vc_tour.py c     (New, taps on the picture, the five help pages, the returned line)
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V

OUT = os.path.join(HERE, 'vc_lorenzlab') + os.sep
os.makedirs(OUT, exist_ok=True)
LOG = open(OUT + 'tour_log.txt', 'a')


def shot(name, note=''):
    V.settle(20)
    p = V.cap(OUT + name + '.png')
    band = V.norm(V.ocr(p, (320, 16, 0, 0), 7))
    line = '%s  %s  %s | band: %s' % (time.strftime('%H:%M:%S'), name, note, band)
    print(line, flush=True); LOG.write(line + '\n'); LOG.flush()
    return band


def jump(n=1):
    for _ in range(n): V.act(V.soft, 2, wait=60); V.settle(30, quiet=1.5)


def menu(n):
    V.act(V.soft, 6); V.pick(n); V.settle(20)


def stop():
    """the + key while the paths run, sent again until the picture stands still (the + key does nothing when the paths stand)"""
    for _ in range(6):
        V.key('Plus'); time.sleep(1.2)
        a = V.grab(); time.sleep(1.2)
        if V.grab() == a: return
    V.must(False, 'the paths did not stop')


def hi_name():
    rows, hi = V.catalog_state()
    if hi is None or not rows: return ''
    return min(rows, key=lambda r: abs(r[1] - hi))[0].replace(' ', '')


part = sys.argv[1]
if part == 'a':
    V.must('Catalog' in V.title_text(), 'the Program Catalog is not in front')
    for i in range(80):
        if 'LorenzLab' in hi_name(): break
        V.key('Up'); time.sleep(0.3)
    V.must('LorenzLab' in hi_name(), 'LorenzLab is not highlighted')
    V.soft(6); time.sleep(3.0)
    shot('w01', 'Run: the opening page')
    V.act(V.key, 'Enter'); shot('p01', 'Enter: twins at (5, 5, 20), t = 0')
    jump(); shot('t10', '+10')
    V.act(V.soft, 4); shot('g10', 'Gap')
    V.act(V.soft, 4); shot('p02', 'Wings')
    V.soft(1); time.sleep(0.25); stop(); shot('go1', 'Go, and at once the + key: the paths stand')
    jump(); shot('j2', '+10')
    V.act(V.soft, 1, must_change=False)
    for i in range(240):
        time.sleep(1.0)
        a = V.grab(); time.sleep(1.5)
        if V.grab() == a: break
    shot('end60', 'Go, and no key: the run ends by itself')
    V.act(V.soft, 1); shot('no_go', 'Go again: refused')
    V.act(V.soft, 2); shot('no_j', '+10: refused')
    V.act(V.soft, 4); shot('g60', 'Gap at t = 60')
    V.act(V.soft, 4); shot('p03', 'Wings')
if part == 'b':
    menu(1); shot('o0', 'Menu, One path')
    jump(2); shot('o20', '+10 twice')
    V.act(V.soft, 4); shot('o_g', 'Gap with one path'); V.act(V.soft, 4)
    menu(3); shot('c0', 'Menu, A cloud of 20 paths')
    jump(); shot('c10', '+10')
    jump(); shot('c20', '+10')
    jump(); shot('c30', '+10')
    V.act(V.soft, 4); shot('c_g', 'Gap for the cloud'); V.act(V.soft, 4)
    menu(4); shot('r14_0', 'Menu, rho = 14: the paths settle (the cloud)')
    jump(3); shot('r14_30', '+10 three times')
    V.act(V.soft, 4); shot('r14_g', 'Gap with rho = 14'); V.act(V.soft, 4)
    menu(2); shot('r14_t0', 'Menu, Twins')
    jump(3); shot('r14_t30', '+10 three times: the twins with rho = 14')
    V.act(V.soft, 6); time.sleep(1.5); shot('m1', 'soft key Menu with rho = 14'); V.pick(4); V.settle(20)
    shot('p04', 'rho = 28: chaos')
if part == 'c':
    V.act(V.soft, 3); shot('n1', 'New')
    jump(); shot('n1_10', '+10')
    V.act(V.tap, 230, 92); shot('tp1', 'a tap on the picture at (230, 92): x = 10, z = 30')
    jump(); shot('tp1_10', '+10')
    V.act(V.tap, 5, 20); shot('tp2', 'a tap at (5, 20): x = -20, z = 50')
    jump(); shot('tp2_10', '+10: the path passes the edge of the screen')
    V.act(V.tap, 316, 214); shot('tp3', 'a tap at (316, 214): x = 20, z = 1')
    jump(); shot('tp3_10', '+10')
    V.tap(160, 8); time.sleep(1.5); shot('tp4', 'a tap on the band: nothing')
    V.act(V.soft, 4); V.tap(100, 100); time.sleep(1.5); shot('tp5', 'Gap, and a tap on the page of the gap: nothing'); V.act(V.soft, 4)
    V.act(V.soft, 5); shot('h1', 'Help')
    for k in (2, 3, 4, 5): V.act(V.key, 'Enter'); shot('h%d' % k, 'help %d' % k)
    V.act(V.key, 'Enter'); shot('p05', 'back on the wings')
    V.act(V.key, 'Enter'); time.sleep(1.5); shot('m2', 'the Enter key: the menu')
    V.act(V.key, 'Esc'); shot('p06', 'Esc on the menu: nothing changed')
    V.act(V.key, 'Esc'); time.sleep(1.5); shot('ret', 'Esc: the returned line')
