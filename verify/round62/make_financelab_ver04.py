# -*- coding: utf-8 -*-
"""make_financelab_ver04.py -- builds candidates/FinanceLab_beta_ver04.txt from candidates/FinanceLab_beta_ver03.txt (round 61,
pull request #84, merged) by exact replacements, each of which must match exactly once where it is applied.

Roger, 6 Dec 2026, 16:19: "use the 12c date format".  The replacements are in financelab_ver04_replacements.json beside this
file, in order.  They are:
  - the label: "beta ver04" in the header's title line, the opening page and the verify script's name in the header, and a
    "beta ver04" paragraph in the header;
  - the file-level variable fyBdDMY (0: dates as M.DDYYYY, the 12C's M.DY; 1: D.MMYYYY, its D.MY), set to 0 in fyInit;
  - the bond page's settings line, which ends ", D.MY" in orange while D.MY is on;
  - fyDtTw, a new routine, which writes a date {year, month, day} as the 12C does, and fyBdDate, which asks for a date in one
    field as the 12C takes it, one number, and refuses a number that is not such a date (more than six decimals, below 1) or a
    date that does not exist (beta ver03 asked for the day, the month and the year in three fields);
  - the third bond help page, which tells how a date is typed, and the Bonds menu's new item 7, which switches between
    M.DDYYYY and D.MMYYYY (the items before it keep their numbers).

    python3 verify/round62/make_financelab_ver04.py        (writes candidates/FinanceLab_beta_ver04.txt)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver03.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver04.txt')


def build(src_text):
    pairs = json.load(open(os.path.join(HERE, 'financelab_ver04_replacements.json'), encoding='utf-8'))
    s = src_text
    for k, (old, new) in enumerate(pairs, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new)
    return s, len(pairs)


def ver03_text():
    """beta ver03 (pull request #84, merged as 6be5aad): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', '6be5aad:candidates/FinanceLab_beta_ver03.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver03_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
