# -*- coding: utf-8 -*-
"""make_verify_ver09.py -- writes verify/verify_FinanceLab_beta_ver09.py from verify/verify_FinanceLab_beta_ver08.py (round 66) by
exact replacements, each matching as often as it says, and puts in part L (verify_l_part.py, the new page) before part D, so that
part D's layout checks read every screen of part L too (round 67, 7 Dec 2026).

    python3 verify/round67/make_verify_ver09.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver08.py')
OUT = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver09.py')

R = [
    # ---- the docstring
    ('"""verify_FinanceLab_beta_ver08.py -- checks FinanceLab beta ver08 (7 Dec 2026, round 66), a candidate: Beyond the 12C, on nine pages.\n',
     '"""verify_FinanceLab_beta_ver09.py -- checks FinanceLab beta ver09 (7 Dec 2026, round 67), a candidate: Beyond the 12C, on ten pages.\n', 1),
    ('Beta ver08 (round 66; Roger, 7 Dec 2026, 06:12: "Yes add drag the price")',
     'Beta ver09 (round 67; Roger, 7 Dec 2026, 14:14: "go for it all~") adds a tenth page, Linear programming, item 4 of FinanceLab\'s\n'
     'item 7: the best mix of x and y under up to three limits, by the corner-point method, with a plot whose red line of equal P a\n'
     'finger drags, five examples of our own and three help pages.  It is built from beta ver08 (pull request #88, merged as 29617c9)\n'
     'by verify/round67/make_financelab_ver09.py: 20 replacements, one of which puts in the block of the new page.  This script is\n'
     'beta ver08\'s, written by verify/round67/make_verify_ver09.py: the names changed, FinanceLab\'s menus with the new item, the\n'
     'returned line that names "the ten FIN_ lists", the static checks with the new routines, forms, boxes and FIN_LP, the build of\n'
     'round 67 read back (R2), and part L for the new page.\n\n'
     'Beta ver08 (round 66; Roger, 7 Dec 2026, 06:12: "Yes add drag the price")', 1),
    ("  R  the build: make_financelab_ver08.py's 15 replacements, applied to beta ver07 (bdc9092), give this file.\n"
     "  Z  the checked file: candidates/FinanceLab_beta_ver08_checked.zip holds this source, Checked.\n",
     "  L  the new page of beta ver09, Linear programming: round67/lp_reference_v1.py's exact corner-point method beside SciPy's\n"
     "     linprog, and its model of the 12 digits beside the exact method, with every text's digits; the harness beside the exact\n"
     "     method on 2,400 random problems (corners, status, best, tie, FIN_LP, the order around the region); the five examples; the\n"
     "     soft keys, the rows, each refusal and Cancel; the menu, Examples and the three help pages; the plot's red line, by keys,\n"
     "     Best and a finger, and every sentence it can give; the plot's region, column by column, and its lines against exact\n"
     "     arithmetic; the widest pages, for part D; the plot's refusal; and L15 to L17, Codex's review of pull request #89: a\n"
     "     corner that keeps a limit only within the rounding (x <= 999,998.9999 with x >= 999,999), and a problem that 12 digits\n"
     "     cannot decide.\n"
     "  R  the build: make_financelab_ver08.py's 15 replacements turn beta ver07 (bdc9092) into beta ver08 (29617c9) (R1), and\n"
     "     make_financelab_ver09.py's 20 turn beta ver08 into this file (R2).\n"
     "  Z  the checked file: candidates/FinanceLab_beta_ver09_checked.zip holds this source, Checked.\n", 1),
    ('    python3 verify/verify_FinanceLab_beta_ver08.py ', '    python3 verify/verify_FinanceLab_beta_ver09.py ', 2),
    ("PROG = os.path.join('candidates', 'FinanceLab_beta_ver08.txt')\nNAME = 'FinanceLab_beta_ver08'\n",
     "PROG = os.path.join('candidates', 'FinanceLab_beta_ver09.txt')\nNAME = 'FinanceLab_beta_ver09'\n", 1),
    # ---- S1
    ("check('S1 the first line is the pragma; the header names FinanceLab beta ver08, its date, Roger\\'s words, the disclaimer and this script, '\n"
     "      'and keeps the paragraphs of beta ver01 to ver07; the welcome page says \"beta ver08\"",
     "check('S1 the first line is the pragma; the header names FinanceLab beta ver09, its date, Roger\\'s words, the disclaimer and this script, '\n"
     "      'and keeps the paragraphs of beta ver01 to ver08; the welcome page says \"beta ver09\"", 1),
    ("lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver08' in SRC",
     "lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver09' in SRC", 1),
    ("      and '// beta ver08 (7 Dec 2026): round 66.  Roger, 7 Dec 2026, 06:12: \"Yes\\n//   add drag the price\".' in SRC\n",
     "      and '// beta ver08 (7 Dec 2026): round 66.  Roger, 7 Dec 2026, 06:12: \"Yes\\n//   add drag the price\".' in SRC\n"
     "      and '// beta ver09 (7 Dec 2026): round 67.  Roger, 7 Dec 2026, 14:14: \"go\\n//   for it all~\"' in SRC\n", 1),
    ("      and 'verify_FinanceLab_beta_ver08.py checks every' in SRC and 'TEXTOUT_P(\"beta ver08\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n",
     "      and 'verify_FinanceLab_beta_ver09.py checks every' in SRC and 'TEXTOUT_P(\"beta ver09\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n", 1),
    ("      and not re.findall(r'beta ver09|beta ver[1-9][0-9]', SRC))\n", "      and not re.findall(r'beta ver1[0-9]|beta ver[2-9][0-9]', SRC))\n", 1),
    # ---- S5: two more forms, in one routine
    ("      len(forms) == 20 and SRC.count('INPUT(') == 20 and fnames == ['tyV', 'yrV', 'ysV', 'peV', 'dtV', 'btV', 'rdV', 'edA', 'edA', 'edT', 'inA', 'inN',\n"
     "      'raV', 'cpV', 'spV', 'itV', 'dtV', 'feX', 'feY', 'fiX', 'fiY', 'tvV', 'qtV', 'btV'] and all(f_.count('{') == f_.count('[0]') for f_ in forms)\n"
     "      and all(_own) and len(_own) == 19, (forms, fnames, _own))\n",
     "      len(forms) == 22 and SRC.count('INPUT(') == 22 and fnames == ['tyV', 'yrV', 'ysV', 'peV', 'dtV', 'btV', 'rdV', 'edA', 'edA', 'edT', 'inA', 'inN',\n"
     "      'raV', 'cpV', 'spV', 'itV', 'dtV', 'feX', 'feY', 'fiX', 'fiY', 'tvV', 'qtV', 'btV', 'otA', 'otB', 'otA', 'otB', 'otD']\n"
     "      and all(f_.count('{') == f_.count('[0]') for f_ in forms) and all(_own) and len(_own) == 20, (forms, fnames, _own))\n", 1),
    # ---- S6, S7: FIN_LP
    ("check('S6 only FinanceLab() and the nine lists FIN_VALS to FIN_BKEV are EXPORTed;",
     "check('S6 only FinanceLab() and the ten lists FIN_VALS to FIN_LP are EXPORTed;", 1),
    ("      exports == ['FIN_VALS', 'FIN_BOND', 'FIN_CFLO', 'FIN_AMRT', 'FIN_ICNV', 'FIN_DEPR', 'FIN_FCST', 'FIN_EOQ', 'FIN_BKEV', 'FinanceLab']",
     "      exports == ['FIN_VALS', 'FIN_BOND', 'FIN_CFLO', 'FIN_AMRT', 'FIN_ICNV', 'FIN_DEPR', 'FIN_FCST', 'FIN_EOQ', 'FIN_BKEV', 'FIN_LP', 'FinanceLab']", 1),
    ("                                                'fin_bkev', 'financelab'):\n",
     "                                                'fin_bkev', 'fin_lp', 'financelab'):\n", 1),
    ("the nine FIN_ lists and FinanceLab is spelled", "the ten FIN_ lists and FinanceLab is spelled", 1),
    # ---- S8: three more boxes, one of them a plot's refusal
    ("      'and the four that say why no plot or chart was drawn (beta ver07 added the chart\\'s refusal of a value below 0) (%d of %d); MSGBOX is '",
     "      'and the five that say why no plot or chart was drawn (beta ver07 added the chart\\'s refusal of a value below 0, beta ver09 the '\n"
     "      'linear-programming plot\\'s) (%d of %d); MSGBOX is '", 1),
    ("      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 6 and sum('was drawn.' in mm for mm in msgs) == 4 and SRC.count('MSGBOX(') == 1, msgs)",
     "      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 7 and sum('was drawn.' in mm for mm in msgs) == 5 and SRC.count('MSGBOX(') == 1, msgs)", 1),
    # ---- S11: the two new pages
    ("                                     'fyEqStDraw', 'fyBeDraw', 'fyBeChDraw']}\n",
     "                                     'fyEqStDraw', 'fyBeDraw', 'fyBeChDraw', 'fyOpDraw', 'fyOpChDraw']}\n", 1),
    ("check('S11 every page (fyDraw and the eighteen of the later pages and plots)", "check('S11 every page (fyDraw and the twenty of the later pages and plots)", 1),
    # ---- R1, R2
    ("check('R1 make_financelab_ver08.py\\'s %d replacements, each matching once, turn beta ver07 (round 65, bdc9092) into this file, character '\n"
     "      'for character' % _nrep, _built == SRC and _nrep == 15,\n"
     "      (len(_built), len(SRC)))\n",
     "sys.path.insert(0, os.path.join(HERE, 'round67'))\n"
     "import make_financelab_ver09 as MK9  # noqa: E402\n"
     "_v8 = MK9.ver08_text()\n"
     "check('R1 make_financelab_ver08.py\\'s %d replacements, each matching once, turn beta ver07 (round 65, bdc9092) into beta ver08 '\n"
     "      '(29617c9), character for character' % _nrep, _built == _v8 and _nrep == 15,\n"
     "      (len(_built), len(_v8)))\n"
     "_built9, _nrep9 = MK9.build(_v8)\n"
     "check('R2 make_financelab_ver09.py\\'s %d replacements, each matching once, turn beta ver08 into this file, character for character'\n"
     "      % _nrep9, _built9 == SRC and _nrep9 == 20, (len(_built9), len(SRC)))\n", 1),
    # ---- FinanceLab's menus, and the returned line
    ("      and h.chooses[0].items[6:] == ['Forecast, EOQ, break-even', 'Help']\n", "      and h.chooses[0].items[6:] == ['Forecast, EOQ, break-even, LP', 'Help']\n", 1),
    ("see the nine FIN_ lists in Home", "see the ten FIN_ lists in Home", 10),
    ("                                 'Interest rates: NOM% and EFF%', 'Depreciation: DB, SOYD, SL', 'Forecast, EOQ, break-even', 'Help']\n",
     "                                 'Interest rates: NOM% and EFF%', 'Depreciation: DB, SOYD, SL', 'Forecast, EOQ, break-even, LP', 'Help']\n", 1),
    ("                                                                  'Depreciation', 'Forecast, EOQ, break-even']\n",
     "                                                                  'Depreciation', 'Forecast, EOQ, break-even, LP']\n", 1),
    ("      and [c.items for c in h.chooses if c.title == 'Forecast, EOQ, break-even'][0] == ['Forecasting: curve fits', 'Order size: EOQ',\n"
     "                                                                                        'Break-even: units and profit']\n"
     "      and [c.items for c in h.chooses if c.title == 'Help' and len(c.items) == 3][0] == ['Forecasting', 'Order size (EOQ)', 'Break-even']\n",
     "      and [c.items for c in h.chooses if c.title == 'Forecast, EOQ, break-even, LP'][0] == ['Forecasting: curve fits', 'Order size: EOQ',\n"
     "                                                                                            'Break-even: units and profit',\n"
     "                                                                                            'Linear programming: best mix']\n"
     "      and [c.items for c in h.chooses if c.title == 'Help' and len(c.items) == 4][0] == ['Forecasting', 'Order size (EOQ)', 'Break-even',\n"
     "                                                                                         'Linear programming']\n", 1),
    # ---- D8: what the new page can return
    ("          'UNITS ' + MINUS + '1.23457E17', 'EOQ 1.41421E12', 'LIN y ?']] + [\n",
     "          'UNITS ' + MINUS + '1.23457E17', 'EOQ 1.41421E12', 'LIN y ?', 'largest P ' + MINUS + '9.99999E21', 'smallest P ' + MINUS\n"
     "          + '999,999.9999', 'smallest P ' + MINUS + '1.23457E' + MINUS + '13', 'largest P 1,999,998,000,000.00']] + [\n", 1),
    # ---- D9: the new soft keys
    ("      'Units', 'Price']))\n", "      'Units', 'Price', 'To Min', 'To Max', 'C1 ' + chr(8804) + chr(8805), 'C2 ' + chr(8804) + chr(8805),\n"
     "      'C3 ' + chr(8804) + chr(8805), 'Best']))\n", 1),
    # ---- Z1
    ("    zp = os.path.join('candidates', 'FinanceLab_beta_ver08_checked.zip')\n", "    zp = os.path.join('candidates', 'FinanceLab_beta_ver09_checked.zip')\n", 1),
    ("            data = z.read('FinanceLab_beta_ver08.hpprgm')\n", "            data = z.read('FinanceLab_beta_ver09.hpprgm')\n", 1),
    ("    check('Z1 candidates/FinanceLab_beta_ver08_checked.zip holds", "    check('Z1 candidates/FinanceLab_beta_ver09_checked.zip holds", 1),
]
INSERT_BEFORE = "print('=== D. layout over every screen above')\n"


def build():
    s = open(SRC, encoding='utf-8').read()
    for k, (old, new, n) in enumerate(R, 1):
        c = s.count(old)
        if c != n:
            sys.exit('replacement %d matches %d times, not %d: %r' % (k, c, n, old[:90]))
        s = s.replace(old, new)
    part = open(os.path.join(HERE, 'verify_l_part.py'), encoding='utf-8').read()
    if s.count(INSERT_BEFORE) != 1: sys.exit('part D\'s first line is not found once')
    s = s.replace(INSERT_BEFORE, part.lstrip('\n') + '\n' + INSERT_BEFORE)
    return s, len(R)


if __name__ == '__main__':
    text, n = build()
    open(OUT, 'w', encoding='utf-8', newline='').write(text)
    print('%d replacements and part L: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
