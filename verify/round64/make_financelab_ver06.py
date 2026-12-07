# -*- coding: utf-8 -*-
"""make_financelab_ver06.py -- builds candidates/FinanceLab_beta_ver06.txt from candidates/FinanceLab_beta_ver05.txt (round 63,
pull request #86, merged) by exact replacements, each of which must match exactly once where it is applied.

Roger, 6 Dec 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have
very cool plots".  This round adds the last three pages of that request.  The replacements are in
financelab_ver06_replacements.json beside this file (written by make_replacements_v1.py), in order, and the three new pages are
the block financelab_ver06_block.txt, which goes in whole before the section HELP FROM FINANCELAB'S MENU (the replacement that
holds the token @@BLOCK@@ puts it there).  They are:
  - the label: "beta ver06" in the header's title line, the opening page and the verify script's name in the header; the
    header's account of the nine pages and of the lists they leave in Home, and a "beta ver06" paragraph;
  - the three lists FIN_FCST, FIN_EOQ and FIN_BKEV (EXPORT), and the file-level variables of the three pages;
  - the block: Forecasting (the curve fit of the 17BII and 19BII, with the best fit of the HP 10bII+), Order size (the economic
    order quantity, a Solver example of the 19BII) and Break-even (the break-even keys of the 10bII+), with their plots, menus,
    examples and help, and fyMore, the menu of the three;
  - Help from FinanceLab's menu, whose item 7 asks which of the three new pages' help;
  - fyInit: each new page's start (the 17BII's radio ads, page 126; the 19BII's EOQ, page 261; the 10bII+'s item at 300,
    page 110);
  - fyGridP, the plots' grid: fewer ticks across while their labels are too wide for the room between them;
  - the opening page, which names the nine pages, and FinanceLab's menu: item 7 opens the three new pages, Help is item 8 (it was
    7), and Quit (item 8) has gone, because Cancel or Esc ends the program, as the menu's title says; the line the program returns
    calls the nine lists the FIN_ lists.

    python3 verify/round64/make_financelab_ver06.py        (writes candidates/FinanceLab_beta_ver06.txt)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver05.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver06.txt')
BLOCK = '@@BLOCK@@'


def build(src_text):
    pairs = json.load(open(os.path.join(HERE, 'financelab_ver06_replacements.json'), encoding='utf-8'))
    block = open(os.path.join(HERE, 'financelab_ver06_block.txt'), encoding='utf-8').read()
    s = src_text
    for k, (old, new) in enumerate(pairs, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new.replace(BLOCK, block))
    return s, len(pairs)


def ver05_text():
    """beta ver05 (pull request #86, merged as 60ac3f6): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', '60ac3f6:candidates/FinanceLab_beta_ver05.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver05_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
