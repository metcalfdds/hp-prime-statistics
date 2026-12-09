# -*- coding: utf-8 -*-
"""make_verify_ver10.py -- writes verify/verify_FinanceLab_beta_ver10.py from verify/verify_FinanceLab_beta_ver09.py (round 67) by
exact replacements, each matching as often as it says, and puts in part P (verify_p_part.py, the soft keys of beta ver10) before
part D, so that part D's layout checks read every screen of part P too (round 70, 8 Dec 2026).

    python3 verify/round70/make_verify_ver10.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver09.py')
OUT = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver10.py')

R = [
    # ---- the docstring
    ('"""verify_FinanceLab_beta_ver09.py -- checks FinanceLab beta ver09 (7 Dec 2026, round 67), a candidate: Beyond the 12C, on ten pages.\n',
     '"""verify_FinanceLab_beta_ver10.py -- checks FinanceLab beta ver10 (8 Dec 2026, round 70), a candidate: Beyond the 12C, on ten pages.\n', 1),
    ('Beta ver09 (round 67; Roger, 7 Dec 2026, 14:14: "go for it all~")',
     'Beta ver10 (round 70; Roger, 8 Dec 2026, 09:52, after running beta ver09 on his G1: "for all the plots use soft key \'Plot\' for\n'
     'consistency...some use \'Curve\'") opens every plot from soft key 6, Plot: Bonds\' Curve, Cash flows\' NPV and Flows, Interest\n'
     'rates\' Curve and Grow, and Break-even\'s Chart became Plot, and the second plot of Cash flows and of Interest rates, Flows and\n'
     'Grow, is soft key 5 of the first, as Stock is on the order-size plot.  It is built from beta ver09 (round 67, e340ccf) by\n'
     'verify/round70/make_financelab_ver10.py: 26 replacements and two moves of a block of code.  This script is beta ver09\'s,\n'
     'written by '
     'verify/round70/make_verify_ver10.py: the names changed, the keys of the cash-flow and interest-rate tours (NC12, NC13, NI6,\n'
     'NI7), the break-even menu\'s item and the soft keys\' labels (D9) as beta ver10 has them, the build of round 70 read back (R3),\n'
     'and part P for the soft keys.\n\n'
     'Beta ver09 (round 67; Roger, 7 Dec 2026, 14:14: "go for it all~")', 1),
    ("  R  the build: make_financelab_ver08.py's 15 replacements turn beta ver07 (bdc9092) into beta ver08 (29617c9) (R1), and\n"
     "     make_financelab_ver09.py's 20 turn beta ver08 into this file (R2).\n"
     "  Z  the checked file: candidates/FinanceLab_beta_ver09_checked.zip holds this source, Checked.\n",
     "  P  the soft keys of beta ver10: in the source, Plot is soft key 6 of each of the eight pages with a plot and opens it, the\n"
     "     plot's soft key 6 is Back, and no key reads Curve, Chart or NPV (P1); through the keys, each page's Plot and the plot's\n"
     "     Back (P2); Cash flows' Plot, Flows, Back and Esc (P3) and Interest rates' Plot, Grow, Esc and Back, with P stepped on\n"
     "     either plot kept on the other (P4); the break-even menu and the help pages' words (P5).\n"
     "  R  the build: make_financelab_ver08.py's 15 replacements turn beta ver07 (bdc9092) into beta ver08 (29617c9) (R1),\n"
     "     make_financelab_ver09.py's 20 turn beta ver08 into beta ver09 (e340ccf) (R2), and make_financelab_ver10.py's 26\n"
     "     replacements and 2 moves turn beta ver09 into this file (R3).\n"
     "  Z  the checked file: verify/round72/checked/FinanceLab_beta_ver10_checked.zip holds this source, Checked.\n", 1),
    ('    python3 verify/verify_FinanceLab_beta_ver09.py ', '    python3 verify/verify_FinanceLab_beta_ver10.py ', 2),
    ("PROG = os.path.join('candidates', 'FinanceLab_beta_ver09.txt')\nNAME = 'FinanceLab_beta_ver09'\n",
     "PROG = os.path.join('programs', 'FinanceLab_beta_ver10.txt')\nNAME = 'FinanceLab_beta_ver10'\n", 1),
    # ---- S1
    ("check('S1 the first line is the pragma; the header names FinanceLab beta ver09, its date, Roger\\'s words, the disclaimer and this script, '\n"
     "      'and keeps the paragraphs of beta ver01 to ver08; the welcome page says \"beta ver09\"",
     "check('S1 the first line is the pragma; the header names FinanceLab beta ver10, its date, Roger\\'s words, the disclaimer and this script, '\n"
     "      'and keeps the paragraphs of beta ver01 to ver09; the welcome page says \"beta ver10\"", 1),
    ("lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver09' in SRC",
     "lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver10' in SRC", 1),
    ("      and '// beta ver09 (7 Dec 2026): round 67.  Roger, 7 Dec 2026, 14:14: \"go\\n//   for it all~\"' in SRC\n",
     "      and '// beta ver09 (7 Dec 2026): round 67.  Roger, 7 Dec 2026, 14:14: \"go\\n//   for it all~\"' in SRC\n"
     "      and '// beta ver10 (8 Dec 2026): round 70.  Roger, 8 Dec 2026, 09:52, after\\n//   running beta ver09 on his G1: \"for all the plots use soft key\\n'\n"
     "          '//   \\'Plot\\' for consistency...some use \\'Curve\\'\".' in SRC\n"
     "      and '//   ver09 ran on Roger\\'s G1 on 8 Dec 2026, fast enough; this version\\n//   has not run on a G1 or a G2.' in SRC\n", 1),
    ("      and 'verify_FinanceLab_beta_ver09.py checks every' in SRC and 'TEXTOUT_P(\"beta ver09\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n",
     "      and 'verify_FinanceLab_beta_ver10.py\\n//   checks every' in SRC and 'TEXTOUT_P(\"beta ver10\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n", 1),
    ("      and not re.findall(r'beta ver1[0-9]|beta ver[2-9][0-9]', SRC))\n", "      and not re.findall(r'beta ver1[1-9]|beta ver[2-9][0-9]', SRC))\n", 1),
    # ---- R2, R3
    ("_built9, _nrep9 = MK9.build(_v8)\n"
     "check('R2 make_financelab_ver09.py\\'s %d replacements, each matching once, turn beta ver08 into this file, character for character'\n"
     "      % _nrep9, _built9 == SRC and _nrep9 == 20, (len(_built9), len(SRC)))\n",
     "_built9, _nrep9 = MK9.build(_v8)\n"
     "sys.path.insert(0, os.path.join(HERE, 'round70'))\n"
     "import make_financelab_ver10 as MK10  # noqa: E402\n"
     "_v9 = MK10.ver09_text()\n"
     "check('R2 make_financelab_ver09.py\\'s %d replacements, each matching once, turn beta ver08 into beta ver09 (e340ccf), character for '\n"
     "      'character' % _nrep9, _built9 == _v9 and _nrep9 == 20, (len(_built9), len(_v9)))\n"
     "_built10, _nrep10 = MK10.build(_v9)\n"
     "check('R3 make_financelab_ver10.py\\'s %d replacements and moves, each matching once, turn beta ver09 into this file, character for character'\n"
     "      % _nrep10, _built10 == SRC and _nrep10 == 28, (len(_built10), len(SRC)))\n", 1),
    # ---- NC12, NC13: Plot (soft key 6) opens the NPV plot, and Flows is its soft key 5
    ("h, res_, err = run_page(3, lambda h: (h.tap(*K5), h.drag([(250, 120), (200, 120), (150, 120)]), h.press('Right'), h.press('Left'),\n"
     "                                      h.tap(*K1), h.tap(*K1), h.press('Esc'), h.press('Enter'), h.choose(4), h.choose(5), h.tap(*K5),\n"
     "                                      h.tap(*K6)))\n",
     "h, res_, err = run_page(3, lambda h: (h.tap(*K6), h.drag([(250, 120), (200, 120), (150, 120)]), h.press('Right'), h.press('Left'),\n"
     "                                      h.tap(*K1), h.tap(*K1), h.press('Esc'), h.press('Enter'), h.choose(4), h.choose(5), h.tap(*K6),\n"
     "                                      h.tap(*K6)))\n", 1),
    ("check('NC12 NPV draws the NPV curve", "check('NC12 Plot draws the NPV curve", 1),
    ("h, res_, err = run_page(3, lambda h: (h.tap(*K6), h.tap(200, 100), h.press('Right'), h.press('Left'), h.press('Left'), h.tap(*K1),\n"
     "                                      h.tap(*K6), h.press('Enter'), h.choose(4), h.choose(3), h.tap(*K6), h.tap(300, 150), h.press('Esc')))\n",
     "h, res_, err = run_page(3, lambda h: (h.tap(*K6), h.tap(*K5), h.tap(200, 100), h.press('Right'), h.press('Left'), h.press('Left'),\n"
     "                                      h.tap(*K1), h.tap(*K6), h.tap(*K6), h.press('Enter'), h.choose(4), h.choose(3), h.tap(*K6), h.tap(*K5),\n"
     "                                      h.tap(300, 150), h.press('Esc')))\n", 1),
    ("check('NC13 Flows draws the flows as arrows;", "check('NC13 Flows, on the NPV plot, draws the flows as arrows;", 1),
    # ---- NI6, NI7: Plot (soft key 6) opens the EFF% plot, and Grow is its soft key 5
    ("h, res_, err = run_page(5, lambda h: (h.tap(*K3), h.answer([6.87]), h.tap(*K5), h.drag([(80, 100), (150, 100), (230, 100), (300, 100)]),\n",
     "h, res_, err = run_page(5, lambda h: (h.tap(*K3), h.answer([6.87]), h.tap(*K6), h.drag([(80, 100), (150, 100), (230, 100), (300, 100)]),\n", 1),
    ("check('NI6 Curve draws EFF%% against P", "check('NI6 Plot draws EFF%% against P", 1),
    ("h, res_, err = run_page(5, lambda h: (h.tap(*K6), h.press('Right'), h.press('Right'), h.press('Left'), h.press('Esc'), h.tap(*K4),\n"
     "                                      h.tap(*K6), h.tap(*K6)))\n",
     "h, res_, err = run_page(5, lambda h: (h.tap(*K6), h.tap(*K5), h.press('Right'), h.press('Right'), h.press('Left'), h.press('Esc'),\n"
     "                                      h.press('Esc'), h.tap(*K4), h.tap(*K6), h.tap(*K5), h.tap(*K6), h.tap(*K6)))\n", 1),
    ("check('NI7 Grow draws 100 over a year:", "check('NI7 Grow, on the EFF%% plot, draws 100 over a year:", 1),
    # ---- NB12, NE3 and the break-even menu
    ("check('NB12 Curve draws the price and yield curve,", "check('NB12 Plot draws the price and yield curve,", 1),
    ("check('NE3 Chart draws revenue and cost against the units,", "check('NE3 Plot draws revenue and cost against the units,", 1),
    ("      mi[0] == ['Examples', 'Chart: revenue and cost', 'Help']", "      mi[0] == ['Examples', 'Plot: revenue and cost', 'Help']", 1),
    # ---- D9: the soft keys' labels
    ("      labels_ == sorted(set(['n', 'i', 'PV', 'PMT', 'FV', 'Solve', 'SETT', 'MAT', 'CPN%', 'YLD%', 'PRICE', 'Curve', 'Back', 'Insert',\n"
     "      'Delete', 'I%', 'IRR%', 'NPV', 'Flows',",
     "      labels_ == sorted(set(['n', 'i', 'PV', 'PMT', 'FV', 'Solve', 'SETT', 'MAT', 'CPN%', 'YLD%', 'PRICE', 'Back', 'Insert',\n"
     "      'Delete', 'I%', 'IRR%', 'Flows',", 1),
    ("'FIXCO', 'SALES', 'CARY%', 'EOQ', 'Stock', 'UNITS', 'COST', 'FIXED', 'PROFIT', 'Chart',\n",
     "'FIXCO', 'SALES', 'CARY%', 'EOQ', 'Stock', 'UNITS', 'COST', 'FIXED', 'PROFIT',\n", 1),
    # ---- Z1
    ("    zp = os.path.join('candidates', 'FinanceLab_beta_ver09_checked.zip')\n", "    zp = os.path.join('verify', 'round72', 'checked', 'FinanceLab_beta_ver10_checked.zip')\n", 1),
    ("            data = z.read('FinanceLab_beta_ver09.hpprgm')\n", "            data = z.read('FinanceLab_beta_ver10.hpprgm')\n", 1),
    ("    check('Z1 candidates/FinanceLab_beta_ver09_checked.zip holds", "    check('Z1 verify/round72/checked/FinanceLab_beta_ver10_checked.zip holds", 1),
]
INSERT_BEFORE = "print('=== D. layout over every screen above')\n"


def build():
    s = open(SRC, encoding='utf-8').read()
    for k, (old, new, n) in enumerate(R, 1):
        c = s.count(old)
        if c != n:
            sys.exit('replacement %d matches %d times, not %d: %r' % (k, c, n, old[:90]))
        s = s.replace(old, new)
    part = open(os.path.join(HERE, 'verify_p_part.py'), encoding='utf-8').read()
    if s.count(INSERT_BEFORE) != 1: sys.exit('part D\'s first line is not found once')
    s = s.replace(INSERT_BEFORE, part.lstrip('\n') + '\n' + INSERT_BEFORE)
    return s, len(R)


if __name__ == '__main__':
    text, n = build()
    open(OUT, 'w', encoding='utf-8', newline='').write(text)
    print('%d replacements and part P: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
