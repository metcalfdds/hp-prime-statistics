# -*- coding: utf-8 -*-
"""make_financelab_ver05.py -- builds candidates/FinanceLab_beta_ver05.txt from candidates/FinanceLab_beta_ver04.txt (round 62,
pull request #85, merged) by exact replacements, each of which must match exactly once where it is applied.

Roger, 6 Dec 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have
very cool plots".  This round adds the next two pages of that request.  The replacements are in financelab_ver05_replacements.json
beside this file (written by make_replacements_v1.py), in order, and the two new pages are the block financelab_ver05_block.txt,
which goes in whole before the section HELP FROM FINANCELAB'S MENU (the replacement that holds the token @@BLOCK@@ puts it there).
They are:
  - the label: "beta ver05" in the header's title line, the opening page and the verify script's name in the header; the
    header's account of the six pages and of the lists they leave in Home, and a "beta ver05" paragraph;
  - the two lists FIN_ICNV and FIN_DEPR (EXPORT), and the file-level variables of the two pages;
  - the block: Interest rates (the ICNV menu) and Depreciation (the DEPRC menu), with their plots, menus, examples and help;
  - Help from FinanceLab's menu, which now offers the help of six pages;
  - fyInit: each new page's start (the 17BII's first bank, page 76; the 12C's machine, page 84);
  - the opening page, which names the six pages, and FinanceLab's menu, which lists them (Help is now item 7 and Quit item 8;
    they were 5 and 6); the line the program returns calls the six lists the FIN_ lists.

    python3 verify/round63/make_financelab_ver05.py        (writes candidates/FinanceLab_beta_ver05.txt)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver04.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver05.txt')
BLOCK = '@@BLOCK@@'


def build(src_text):
    pairs = json.load(open(os.path.join(HERE, 'financelab_ver05_replacements.json'), encoding='utf-8'))
    block = open(os.path.join(HERE, 'financelab_ver05_block.txt'), encoding='utf-8').read()
    s = src_text
    for k, (old, new) in enumerate(pairs, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new.replace(BLOCK, block))
    return s, len(pairs)


def ver04_text():
    """beta ver04 (pull request #85, merged as 2395f6c): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', '2395f6c:candidates/FinanceLab_beta_ver04.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver04_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
