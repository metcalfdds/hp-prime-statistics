# -*- coding: utf-8 -*-
"""make_financelab_ver02.py -- builds candidates/FinanceLab_beta_ver02.txt from candidates/FinanceLab_beta_ver01.txt (round 56,
merged in pull request #80) by exact replacements, each of which must match exactly once where it is applied.

The replacements are in financelab_ver02_replacements.json beside this file, in order: each is an old text of ver01, with a
line of context or more so that it is unique, and the text that takes its place.  They are:
  - the label: "beta ver02" in the header's title line and on the opening page, and the verify script's name in the header;
  - the header: a "beta ver02" paragraph (round 57) after ver01's;
  - Roger's "LX" (6 Dec 2026, 10:40): the top line at x = 1 (318 pixels), help page 6 and the header's credits;
  - the four findings of Codex's review of pull request #80: fySgnF's factor from EXP; fySolveN's ratio by its own LN below
    0.5; fySolveI's refusal of one period whose payment cancels PV or FV; and its dips at the two ends of the grid;
  - a rate found by Solve shown with the decimals its bound decides: fyRtE, fyTrm, fyRtErr and fyRateE, and their callers.

    python3 verify/round57/make_financelab_ver02.py        (writes candidates/FinanceLab_beta_ver02.txt)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver01.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver02.txt')


def build(src_text):
    pairs = json.load(open(os.path.join(HERE, 'financelab_ver02_replacements.json'), encoding='utf-8'))
    s = src_text
    for k, (old, new) in enumerate(pairs, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new)
    return s, len(pairs)


def ver01_text():
    """beta ver01 as it was merged (pull request #80, merge bf3f2eb): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', 'bf3f2eb:candidates/FinanceLab_beta_ver01.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver01_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
