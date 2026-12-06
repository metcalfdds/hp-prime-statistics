# -*- coding: utf-8 -*-
"""make_financelab_ver03.py -- builds candidates/FinanceLab_beta_ver03.txt from candidates/FinanceLab_beta_ver02.txt (round 57,
pull request #81) by exact replacements, each of which must match exactly once where it is applied.

The replacements are in financelab_ver03_replacements.json beside this file, in order, and the three new pages are the block
financelab_ver03_block.txt, which goes in whole before the section THE START (replacement 6 puts it there).  They are:
  - the label: "beta ver03" in the header's title line, the opening page and the verify script's name in the header;
  - the header: what the file now holds (four pages), the three lists it leaves in Home, and a "beta ver03" paragraph;
  - the three lists FIN_BOND, FIN_CFLO and FIN_AMRT (EXPORT), and the file-level variables of the new pages;
  - the block: Bonds, Cash flows and Amortization, with their plots, menus, examples and help pages, and the helpers they share;
  - fyInit: each new page's start (the first example of its book);
  - the opening page, which names the four pages, and FinanceLab's menu, which lists them (Help is now item 5 and Quit item 6;
    they were 2 and 3) and leads to each page's help; the line the program returns names the four lists.

    python3 verify/round61/make_financelab_ver03.py        (writes candidates/FinanceLab_beta_ver03.txt)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver02.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver03.txt')
BLOCK = '@@BLOCK@@'


def build(src_text):
    pairs = json.load(open(os.path.join(HERE, 'financelab_ver03_replacements.json'), encoding='utf-8'))
    block = open(os.path.join(HERE, 'financelab_ver03_block.txt'), encoding='utf-8').read()
    s = src_text
    for k, (old, new) in enumerate(pairs, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new.replace(BLOCK, block))
    return s, len(pairs)


def ver02_text():
    """beta ver02 (pull request #81, commit fd8c6b4): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', 'fd8c6b4:candidates/FinanceLab_beta_ver02.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver02_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
