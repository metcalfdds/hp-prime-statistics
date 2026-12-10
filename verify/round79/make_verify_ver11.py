# -*- coding: utf-8 -*-
"""make_verify_ver11.py -- writes verify/verify_FinanceLab_beta_ver11.py from verify/verify_FinanceLab_beta_ver10.py (round 79,
9 Dec 2026) by exact replacements, each of which must match as often as it says, and puts in part W (verify_w_part.py) before
part D.

What changes: the file's names; the header's checks (S1) for beta ver11's title, paragraph and opening page; R3 reads beta ver10
from git, because programs/ now holds beta ver11; the names of two loops' action variables that beta ver11 renamed (Cash flows'
clAct is cwAct, Forecasting's fsAct is fwAct; part P); and the checked file (Z1).  Part W checks what beta ver11 changed: the
build (R4), the refusal of a BASIS below SALV (W1), the two help pages (W2, W3), the new words against the program's own fits
(W4), and the new names of the locals (W5).

    python3 verify/round79/make_verify_ver11.py        (writes verify/verify_FinanceLab_beta_ver11.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver10.py')
OUT = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver11.py')

R = [
    # ---- the docstring
    ('"""verify_FinanceLab_beta_ver10.py -- checks FinanceLab beta ver10 (8 Dec 2026, round 70), a candidate: Beyond the 12C, on ten pages.\n',
     '"""verify_FinanceLab_beta_ver11.py -- checks FinanceLab beta ver11 (9 Dec 2026, round 79): Beyond the 12C, on ten pages.\n', 1),
    ('\nBeta ver10 (round 70; Roger, 8 Dec 2026, 09:52,',
     '\nBeta ver11 (round 79) changes two places of the help that said more than is true, from ChatGPT\'s review of the book\'s business\n'
     'section: a BASIS below SALV is refused "in this depreciation model", and Depreciation help 1/2 says why SALV is from 0 to BASIS;\n'
     'Forecasting help 2/2 says how LOG and EXP go for every sign of M.  The locals of 16 routines have a new prefix, so that none is\n'
     'spelled like a routine or a variable of another program\'s file (IDLab\'s idNm was one of 22).  It is built from beta ver10\n'
     '(919072e) by verify/round79/make_financelab_ver11.py.  This script is beta ver10\'s, written by verify/round79/make_verify_ver11.py,\n'
     'with part W for what beta ver11 changed.\n'
     '\nBeta ver10 (round 70; Roger, 8 Dec 2026, 09:52,', 1),
    ('  Z  the checked file: verify/round72/checked/FinanceLab_beta_ver10_checked.zip holds this source, Checked.\n',
     '  W  beta ver11: the build (R4), the refusal of a BASIS below SALV (W1), Depreciation help 1/2 and Forecasting help 2/2 as they are\n'
     '     drawn (W2, W3), the new words against the program\'s own fits and curves (W4), and the new names of the locals (W5).\n'
     '  Z  the checked file: verify/round79/checked/FinanceLab_beta_ver11_checked.zip holds this source, Checked.\n', 1),
    ('    python3 verify/verify_FinanceLab_beta_ver10.py            (twenty minutes or more)\n'
     '    python3 verify/verify_FinanceLab_beta_ver10.py --no-zip   (before the checked file exists)\n',
     '    python3 verify/verify_FinanceLab_beta_ver11.py            (twenty minutes or more)\n'
     '    python3 verify/verify_FinanceLab_beta_ver11.py --no-zip   (before the checked file exists)\n', 1),
    ("PROG = os.path.join('programs', 'FinanceLab_beta_ver10.txt')\nNAME = 'FinanceLab_beta_ver10'\n",
     "PROG = os.path.join('programs', 'FinanceLab_beta_ver11.txt')\nNAME = 'FinanceLab_beta_ver11'\n", 1),
    # ---- S1
    ("check('S1 the first line is the pragma; the header names FinanceLab beta ver10, its date, Roger\\'s words, the disclaimer and this script, '\n"
     "      'and keeps the paragraphs of beta ver01 to ver09; the welcome page says \"beta ver10\"",
     "check('S1 the first line is the pragma; the header names FinanceLab beta ver11, its date, the disclaimer and this script, '\n"
     "      'and keeps the paragraphs of beta ver01 to ver10; the welcome page says \"beta ver11\"", 1),
    ("      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver10' in SRC\n",
     "      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver11' in SRC\n"
     "      and '// beta ver11 (9 Dec 2026): round 79.  Two places of the help that said\\n//   more than is true' in SRC\n", 1),
    ("      and 'verify_FinanceLab_beta_ver10.py\\n//   checks every' in SRC and 'TEXTOUT_P(\"beta ver10\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n",
     "      and 'verify_FinanceLab_beta_ver11.py\\n//   checks every' in SRC and 'TEXTOUT_P(\"beta ver11\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n", 1),
    ("      and not re.findall(r'beta ver1[1-9]|beta ver[2-9][0-9]', SRC))\n",
     "      and not re.findall(r'beta ver1[2-9]|beta ver[2-9][0-9]', SRC))\n", 1),
    # ---- R3 reads beta ver10 from git
    ("check('R3 make_financelab_ver10.py\\'s %d replacements and moves, each matching once, turn beta ver09 into this file, character for character'\n"
     "      % _nrep10, _built10 == SRC and _nrep10 == 28, (len(_built10), len(SRC)))\n",
     "sys.path.insert(0, os.path.join(HERE, 'round79'))\n"
     "import make_financelab_ver11 as MK11  # noqa: E402\n"
     "check('R3 make_financelab_ver10.py\\'s %d replacements and moves, each matching once, turn beta ver09 into beta ver10 (919072e), '\n"
     "      'character for character' % _nrep10, _built10 == MK11.ver10_text() and _nrep10 == 28, (len(_built10), len(SRC)))\n", 1),
    # ---- part P: two loops' action variables have beta ver11's names
    ("('Cash flows', 'fyCfDraw', 'clAct', 'fyCfCurve', 'fyCfCvDraw')", "('Cash flows', 'fyCfDraw', 'cwAct', 'fyCfCurve', 'fyCfCvDraw')", 1),
    ("('Forecasting', 'fyFcDraw', 'fsAct', 'fyFcPlot', 'fyFcPlDraw')", "('Forecasting', 'fyFcDraw', 'fwAct', 'fyFcPlot', 'fyFcPlDraw')", 1),
    # ---- Z1
    ("    zp = os.path.join('verify', 'round72', 'checked', 'FinanceLab_beta_ver10_checked.zip')\n",
     "    zp = os.path.join('verify', 'round79', 'checked', 'FinanceLab_beta_ver11_checked.zip')\n", 1),
    ("            data = z.read('FinanceLab_beta_ver10.hpprgm')\n", "            data = z.read('FinanceLab_beta_ver11.hpprgm')\n", 1),
    ("    check('Z1 verify/round72/checked/FinanceLab_beta_ver10_checked.zip holds",
     "    check('Z1 verify/round79/checked/FinanceLab_beta_ver11_checked.zip holds", 1),
]
INSERT_BEFORE = "print('=== D. layout over every screen above')\n"


def build():
    s = open(SRC, encoding='utf-8').read()
    for k, (old, new, n) in enumerate(R, 1):
        c = s.count(old)
        if c != n:
            sys.exit('replacement %d matches %d times, not %d: %r' % (k, c, n, old[:90]))
        s = s.replace(old, new)
    part = open(os.path.join(HERE, 'verify_w_part.py'), encoding='utf-8').read()
    if s.count(INSERT_BEFORE) != 1: sys.exit('part D\'s first line is not found once')
    s = s.replace(INSERT_BEFORE, part.lstrip('\n') + '\n' + INSERT_BEFORE)
    return s, len(R)


if __name__ == '__main__':
    text, n = build()
    open(OUT, 'w', encoding='utf-8', newline='').write(text)
    print('%d replacements and part W: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
