#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py -- round 79 (9 Dec 2026): what FinanceLab beta ver11 changed, on the HP Prime Virtual Calculator: the refusal of a
BASIS below SALV, the two pages of Depreciation help and the two pages of Forecasting help, with a capture of each in
verify/round79/vc_financelab_ver11/ and a line of tour_log.txt for each.

The calculator must be running with the Program Catalog in front and FinanceLab_beta_ver11 Checked.

    VC=/tmp/vc python3 verify/round79/vc_tour.py
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V

OUT = os.path.join(HERE, 'vc_financelab_ver11') + os.sep
os.makedirs(OUT, exist_ok=True)
LOG = open(OUT + 'tour_log.txt', 'a')


def shot(name, note=''):
    V.settle(20)
    p = V.cap(OUT + name + '.png')
    top = V.norm(V.ocr(p, (320, 24, 0, 0), 7))
    line = '%s  %s  %s | top: %s' % (time.strftime('%H:%M:%S'), name, note, top)
    print(line, flush=True); LOG.write(line + '\n'); LOG.flush()


def typ(digits):
    for d in digits:
        V.key(d, hold=0.25); time.sleep(0.35)


def hi_name():
    rows, hi = V.catalog_state()
    if hi is None or not rows: return ''
    return min(rows, key=lambda r: abs(r[1] - hi))[0].replace(' ', '')


V.must('Catalog' in V.title_text(), 'the Program Catalog is not in front')
for i in range(80):
    if 'FinanceLab' in hi_name(): break
    V.key('Up'); time.sleep(0.3)
V.must('FinanceLab' in hi_name(), 'FinanceLab is not highlighted')
V.soft(6); time.sleep(4.0)
shot('w01', 'Run: the opening page')
V.act(V.key, 'Enter'); time.sleep(1.0); shot('m01', 'Enter: FinanceLab\'s menu')
V.pick(6); V.settle(20); shot('d01', 'item 6: Depreciation, the 12C\'s machine (BASIS 10,000.00, SALV 500.00)')
V.act(V.soft, 1); time.sleep(1.0); shot('d02', 'soft key 1, BASIS: the form')
typ('100'); shot('d02b', 'typed 100')
V.key('Enter'); time.sleep(2.5); shot('d03', 'Enter: the form closes and the refusal shows (the Program Catalog behind it)')
V.act(V.key, 'Enter'); shot('d04', 'Enter on the box: the page as it was')
V.act(V.key, 'Enter'); time.sleep(1.0); shot('d05', 'Enter: the Depreciation menu')
V.pick(3); shot('dh1', 'Help: Depreciation help 1/2')
V.act(V.key, 'Enter'); shot('dh2', 'Depreciation help 2/2')
V.act(V.key, 'Enter'); shot('d06', 'back on the page')
V.act(V.key, 'Esc'); time.sleep(1.0); shot('m02', 'Esc: FinanceLab\'s menu')
V.pick(7); time.sleep(1.0); shot('m03', 'item 7: Forecast, EOQ, break-even, LP')
V.pick(1); shot('f01', 'item 1: Forecasting')
V.act(V.key, 'Enter'); time.sleep(1.0); shot('f02', 'Enter: the Forecasting menu')
V.pick(5); shot('fh1', 'Help: Forecasting help 1/2')
V.act(V.key, 'Enter'); shot('fh2', 'Forecasting help 2/2')
V.act(V.key, 'Enter'); shot('f03', 'back on the page')
