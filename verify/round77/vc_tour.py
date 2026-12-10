#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py -- round 77 (9 Dec 2026): ChaosLab beta ver01 on the HP Prime Virtual Calculator, page by page, with a capture
of each page in verify/round77/vc_chaoslab/ and a line of tour_log.txt for each (the time, the capture's name, what was
done, and the band of the page as tesseract reads it).

The calculator must be running with the Program Catalog in front and ChaosLab_beta_ver01 Checked (tools/vc_cloud_v2/README.md).
The parts run one after another:

    VC=/tmp/vc python3 verify/round77/vc_tour.py a     (the opening page, the triangle, Step, +1,000, the shares, a dragged corner)
    VC=/tmp/vc python3 verify/round77/vc_tour.py b     (the other rules)
    VC=/tmp/vc python3 verify/round77/vc_tour.py c     (the rule "Your own", a loaded corner, all points blue)
    VC=/tmp/vc python3 verify/round77/vc_tour.py d     (the five help pages, the cap of 20,000 points, the returned line)
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V

OUT = os.path.join(HERE, 'vc_chaoslab') + os.sep
os.makedirs(OUT, exist_ok=True)
LOG = open(OUT + 'tour_log.txt', 'a')


def shot(name, note=''):
    V.settle(20)
    p = V.cap(OUT + name + '.png')
    band = V.norm(V.ocr(p, (320, 16, 0, 0), 7))
    line = '%s  %s  %s | band: %s' % (time.strftime('%H:%M:%S'), name, note, band)
    print(line, flush=True); LOG.write(line + '\n'); LOG.flush()


def down(x, y): V.sh('xdotool', 'mousemove', str(V.SX + x), str(V.SY + y)); time.sleep(0.15); V.sh('xdotool', 'mousedown', '1'); time.sleep(0.5)
def move(x, y): V.sh('xdotool', 'mousemove', str(V.SX + x), str(V.SY + y)); time.sleep(0.7)
def up(): V.sh('xdotool', 'mouseup', '1'); time.sleep(1.0)


def more(n):
    for _ in range(n): V.act(V.soft, 2, wait=30)


def rule(n):
    V.act(V.soft, 3); V.pick(n); V.settle(20)


def menu(n):
    V.act(V.soft, 6); V.pick(n); V.settle(20)


def hi_name():
    rows, hi = V.catalog_state()
    if hi is None or not rows: return ''
    return min(rows, key=lambda r: abs(r[1] - hi))[0].replace(' ', '')


part = sys.argv[1]
if part == 'a':
    V.must('Catalog' in V.title_text(), 'the Program Catalog is not in front')
    for i in range(80):
        if 'ChaosLab' in hi_name(): break
        V.key('Up'); time.sleep(0.3)
    V.must('ChaosLab' in hi_name(), 'ChaosLab is not highlighted')
    V.soft(6); time.sleep(3.0)
    shot('w01', 'Run: the opening page')
    V.act(V.key, 'Enter'); shot('p01', 'Enter: the triangle, no point yet')
    for k in (1, 2, 3):
        V.act(V.soft, 1); shot('s%d' % k, 'Step')
    more(3); shot('t3003', '+1,000 three times')
    V.act(V.soft, 4); shot('sh1', 'Shares')
    V.act(V.soft, 1); shot('s4', 'Step on the page of the shares: back to the game with the move shown')
    V.act(V.soft, 4); V.act(V.key, 'Plus'); shot('sh2', 'Shares, then the + key: 100 more points')
    V.act(V.soft, 4); shot('p02', 'Game')
    down(160, 26); move(190, 50); move(220, 70)
    shot('d1', 'a finger down on corner A at (160, 26), moved to (190, 50) and (220, 70), still down')
    up(); shot('d2', 'the finger lifted: 1,000 points')
    more(2); shot('d3', '+1,000 twice with the corner where the finger left it')
    V.act(V.tap, 160, 120); shot('n1', 'a tap away from every corner')
    menu(4); shot('p03', 'Menu, Corners: put them back')
if part == 'b':
    for r, n, nm in ((2, 3, 'Square, halfway'), (3, 3, 'Square, no corner twice'), (4, 3, 'Pentagon'), (5, 3, 'Hexagon'), (6, 6, 'Carpet'), (7, 6, 'Fern')):
        rule(r); shot('r%d_0' % r, 'Rule, %s: no point yet' % nm)
        V.act(V.soft, 1); shot('r%d_s' % r, 'Step')
        more(n); shot('r%d' % r, '+1,000 %d times' % n)
        V.act(V.soft, 4); shot('r%d_sh' % r, 'Shares'); V.act(V.soft, 4)
    V.act(V.tap, 100, 100); shot('n2', 'a finger on the fern')
    menu(2); shot('n3', 'Menu, Chances: load corner A, on the fern')
if part == 'c':
    V.act(V.soft, 3); V.pick(8); V.settle(20); shot('i1', 'Rule, Your own corners and fraction: the form')
    V.act(V.soft, 6); shot('r8_0', 'OK: 7 corners and 0.7, as the form stood')
    more(3); shot('r8', '+1,000 three times')
    rule(1); menu(2); shot('l0', 'Rule, Triangle; Menu, Chances: load corner A')
    V.act(V.soft, 1); shot('l_s', 'Step')
    more(3); shot('l1', '+1,000 three times with corner A loaded')
    V.act(V.soft, 4); shot('l_sh', 'Shares'); V.act(V.soft, 4)
    menu(3); more(1); shot('b1', 'Menu, Colors: all points blue; +1,000')
    menu(3); menu(2); shot('p04', 'Menu, Colors: one for each corner; Menu, Chances: make them equal')
    V.act(V.key, 'Minus', must_change=False); V.act(V.key, 'Enter'); shot('m1', 'the Enter key: the menu')
    V.act(V.key, 'Esc'); shot('p05', 'Esc on the menu: nothing changed')
if part == 'd':
    V.act(V.soft, 5); shot('h1', 'Help')
    for k in (2, 3, 4, 5): V.act(V.key, 'Enter'); shot('h%d' % k, 'help %d' % k)
    V.act(V.key, 'Enter'); shot('p06', 'back on the game')
    more(20); shot('c20000', '+1,000 twenty times')
    V.act(V.soft, 2); shot('c_no', '+1,000 once more: refused')
    V.act(V.soft, 4); shot('c_sh', 'Shares at 20,000 points')
    V.act(V.key, 'Esc'); time.sleep(1.5); shot('ret', 'Esc: the returned line')
