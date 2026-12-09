#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rerun_verify_r72.py -- round 72: runs again, after the move, the newest verify script of each of the 28 programs that
round 72 took from candidates/ into programs/, and writes their last lines to verify/round72/rerun_verify_r72.txt.

A program's newest own script checks its arithmetic, its dialogs and its checked file, and each reads the program
from its new place now (make_round72.py, step 3).  Ten programs' newest versions were made by rounds that changed
several programs at once, and their checks are those rounds' scripts: round 44's (LRLab beta ver03, and beta ver02 of
GlassLab, NetLab, ProfileLab and LineupLab) and round 68's (CorrLab, DiceLab and CoinLab beta ver02, FishLab and
TippettLab beta ver03).  Each script's whole output goes to a scratch folder given as the argument; the saved outputs
in verify/ are not changed.

    python3 verify/round72/rerun_verify_r72.py SCRATCH_FOLDER [--summary-only]

With --summary-only it runs nothing and writes the record again from the outputs already in SCRATCH_FOLDER.
"""
import os, subprocess, sys, time

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SCRIPTS = ['verify_round44_v1.py', 'verify_round68_caps_v1.py'] + ['verify_%s.py' % n for n in [
    'BenfordLab_beta_ver01', 'MetaLab_beta_ver01', 'IDLab_beta_ver02', 'FDAES_beta_ver01', 'TankLab_beta_ver01',
    'MontyLab_beta_ver01', 'ConfoundLab_beta_ver01', 'RTMLab_beta_ver01', 'MeasureLab_beta_ver01',
    'SeriesLab_beta_ver01', 'DesignChooser_beta_ver01', 'RateLab_beta_ver01', 'HotSpotLab_beta_ver01',
    'NetworkLab_beta_ver01', 'RRLab_beta_ver01', 'GraphLab_beta_ver01', 'CheckLab_beta_ver01',
    'FinanceLab_beta_ver10']]
import re
ONLY_SUMMARY = '--summary-only' in sys.argv


def summary(sc, code, secs):
    text = open(os.path.join(OUT, sc[:-3] + '_r72.txt'), errors='replace').read()
    n_pass, n_fail = len(re.findall(r'^ *PASS\b', text, re.M)), len(re.findall(r'^ *FAIL\b', text, re.M))
    last = [l.strip() for l in text.splitlines() if re.search(r'\d+ (checks|passed)\b.*\d+ fail', l)]
    return '%-34s exit %s, %5s: %3d PASS lines, %d FAIL lines; %s' % (sc, code, secs, n_pass, n_fail, last[-1] if last else '(no line of totals)')


lines = []
for sc in SCRIPTS:
    if ONLY_SUMMARY:
        lines.append(summary(sc, '-', '-'))
        continue
    t = time.time()
    with open(os.path.join(OUT, sc[:-3] + '_r72.txt'), 'w') as fo:
        try:
            r = subprocess.run([sys.executable, os.path.join('verify', sc)], stdout=fo, stderr=subprocess.STDOUT, timeout=3600)
            code = r.returncode
        except subprocess.TimeoutExpired:
            code = 'timeout'
    line = summary(sc, code, '%.0f s' % (time.time() - t))
    print(line, flush=True)
    lines.append(line)
if ONLY_SUMMARY and os.path.exists(os.path.join('verify', 'round72', 'rerun_verify_r72.txt')):
    # keep each script's exit and time from the record of the run itself
    run = {l.split()[0]: l for l in open(os.path.join('verify', 'round72', 'rerun_verify_r72.txt')) if l.startswith('verify_')}
    for k, l in enumerate(lines):
        m = re.match(r'(\S+)\s+exit (\S+), +([\d.]+ s)', run.get(l.split()[0], ''))
        if m:
            lines[k] = l.replace('exit -,     -:', 'exit %s, %5s:' % (m.group(2), m.group(3)), 1)
open(os.path.join('verify', 'round72', 'rerun_verify_r72.txt'), 'w').write(
    'round 72: the newest verify script of each of the 28, run again after the move (rerun_verify_r72.py)\n\n' + '\n'.join(lines) + '\n')
