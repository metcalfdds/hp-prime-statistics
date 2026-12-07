# -*- coding: utf-8 -*-
"""make_verify_ver07.py -- writes verify/verify_FinanceLab_beta_ver07.py from verify/verify_FinanceLab_beta_ver06.py (round 64) by
exact replacements, each of which must match exactly once, and the part X of round 65 (verify/round65/verify_x_part.py), which goes
in whole before part D.

The replacements: the script's name, its account of itself and the file it checks (beta ver07, round 65); S1, which reads the
header's "beta ver07" paragraph; R1, which reads back round 65's build (14 replacements, from beta ver06 as merged, b9a46ff); the
model of the 12 digits, now round 65's fcst12_model_v2.py, whose forecasts below 2E-478 are refused as beta ver07's are; and the
checked file's name.

    python3 verify/round65/make_verify_ver07.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver06.py')
OUT = os.path.join(ROOT, 'verify', 'verify_FinanceLab_beta_ver07.py')
R = []


def rp(old, new):
    R.append((old, new))


rp('"""verify_FinanceLab_beta_ver06.py -- checks FinanceLab beta ver06 (6 Dec 2026, round 64), a candidate: Beyond the 12C, on nine pages.\n',
   '"""verify_FinanceLab_beta_ver07.py -- checks FinanceLab beta ver07 (6 Dec 2026, round 65), a candidate: Beyond the 12C, on nine pages.\n')
rp('Beta ver06 (round 64; Roger, 6 Dec 2026, 13:58:',
   'Beta ver07 (round 65) mends three faults that Codex\'s automatic review of pull request #87 found in beta ver06: a forecast below\n'
   '2E-478 given as 0 (and a B of EXP or PWR beyond the Prime\'s numbers put into FIN_FCST as 0), FIN_BKEV keeping an old value when\n'
   'no value could be worked out, and a break-even chart drawn with FIXED worked out below 0, whose dashed line was about 18 million\n'
   'dashes long.  It is built from beta ver06 (pull request #87, merged as b9a46ff) by verify/round65/make_financelab_ver07.py: 14\n'
   'replacements.  This script is beta ver06\'s, written by verify/round65/make_verify_ver07.py with its names changed, round 65\'s\n'
   'model of the 12 digits, the build of round 65 read back (R1), and a part X, which shows each fault in beta ver06 and its mend in\n'
   'beta ver07.\n\n'
   'Beta ver06 (round 64; Roger, 6 Dec 2026, 13:58:')
rp('     (round64/fcst_eoq_brev_reference_v1.py, 26 checks); random pairs in the harness and in a model of the 12 digits\n'
   '     (round64/fcst12_model_v1.py), each value',
   '     (round64/fcst_eoq_brev_reference_v1.py, 26 checks); random pairs in the harness and in a model of the 12 digits\n'
   '     (round65/fcst12_model_v2.py), each value')
rp("  R  the build: make_financelab_ver06.py's 21 replacements, applied to beta ver05 as merged (60ac3f6), give this file.\n"
   "  Z  the checked file: candidates/FinanceLab_beta_ver06_checked.zip holds this source, Checked.\n\n"
   "    python3 verify/verify_FinanceLab_beta_ver06.py            (twenty minutes or more)\n"
   "    python3 verify/verify_FinanceLab_beta_ver06.py --no-zip   (before the checked file exists)\n",
   "  X  the three faults of Codex's review of pull request #87: each shown in beta ver06 (read from git) and mended in beta ver07,\n"
   "     through the keys where a student meets it; forecasts near both ends of e^w in the model of the 12 digits; the break-even\n"
   "     point inside the chart for random values; the new message boxes at their widest.\n"
   "  R  the build: make_financelab_ver07.py's 14 replacements, applied to beta ver06 as merged (b9a46ff), give this file.\n"
   "  Z  the checked file: candidates/FinanceLab_beta_ver07_checked.zip holds this source, Checked.\n\n"
   "    python3 verify/verify_FinanceLab_beta_ver07.py            (twenty minutes or more)\n"
   "    python3 verify/verify_FinanceLab_beta_ver07.py --no-zip   (before the checked file exists)\n")
rp("PROG = os.path.join('candidates', 'FinanceLab_beta_ver06.txt')\nNAME = 'FinanceLab_beta_ver06'\n",
   "PROG = os.path.join('candidates', 'FinanceLab_beta_ver07.txt')\nNAME = 'FinanceLab_beta_ver07'\n")
rp("check('S1 the first line is the pragma; the header names FinanceLab beta ver06, its date, Roger\\'s words, the disclaimer and this script, '\n"
   "      'and keeps the paragraphs of beta ver01 to ver05; the welcome page says \"beta ver06\"",
   "check('S1 the first line is the pragma; the header names FinanceLab beta ver07, its date, Roger\\'s words, the disclaimer and this script, '\n"
   "      'and keeps the paragraphs of beta ver01 to ver06; the welcome page says \"beta ver07\"")
rp("lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver06' in SRC\n",
   "lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver07' in SRC\n")
rp("      and \"// beta ver06 (6 Dec 2026): round 64, the last three pages of Roger's\" in SRC\n",
   "      and \"// beta ver06 (6 Dec 2026): round 64, the last three pages of Roger's\" in SRC\n"
   "      and \"// beta ver07 (6 Dec 2026): round 65, three faults that Codex's review\" in SRC\n")
rp("      and 'verify_FinanceLab_beta_ver06.py checks every' in SRC and 'TEXTOUT_P(\"beta ver06\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n",
   "      and 'verify_FinanceLab_beta_ver07.py checks every' in SRC and 'TEXTOUT_P(\"beta ver07\", G1, 244, 14, 1, fyGRAY, 64);' in SRC\n")
rp("      and not re.findall(r'beta ver0[7-9]', SRC))\n", "      and not re.findall(r'beta ver0[89]|beta ver[1-9][0-9]', SRC))\n")
rp("# ---- the build: beta ver05 as merged, through make_financelab_ver06.py's replacements, is this file ----\n"
   "sys.path.insert(0, os.path.join(HERE, 'round64'))\n"
   "import make_financelab_ver06 as MK  # noqa: E402\n"
   "_v5 = MK.ver05_text()\n"
   "_built, _nrep = MK.build(_v5)\n"
   "check('R1 make_financelab_ver06.py\\'s %d replacements, each matching once (one of them the block of the three new pages), turn beta ver05 '\n"
   "      'as merged (pull request #86) into this file, character for character' % _nrep, _built == SRC and _nrep == 21,\n",
   "# ---- the build: beta ver06 as merged, through make_financelab_ver07.py's replacements, is this file ----\n"
   "sys.path.insert(0, os.path.join(HERE, 'round65'))\n"
   "import make_financelab_ver07 as MK  # noqa: E402\n"
   "_v6 = MK.ver06_text()\n"
   "_built, _nrep = MK.build(_v6)\n"
   "check('R1 make_financelab_ver07.py\\'s %d replacements, each matching once (the label, the header, and the mends of the three faults '\n"
   "      'that Codex\\'s review of pull request #87 found), turn beta ver06 as merged (b9a46ff) into this file, character for character'\n"
   "      % _nrep, _built == SRC and _nrep == 14,\n")
rp("sys.path.insert(0, os.path.join(HERE, 'round64'))\nimport fcst_eoq_brev_reference_v1 as RF6  # noqa: E402\nimport fcst12_model_v1 as F12  # noqa: E402\n",
   "sys.path.insert(0, os.path.join(HERE, 'round64'))\nimport fcst_eoq_brev_reference_v1 as RF6  # noqa: E402\n"
   "sys.path.insert(0, os.path.join(HERE, 'round65'))\nimport fcst12_model_v2 as F12  # noqa: E402\n")
rp("      'number, and in a model of the 12 digits (round64/fcst12_model_v1.py) shows the same digits'",
   "      'number, and in a model of the 12 digits (round65/fcst12_model_v2.py) shows the same digits'")
rp("check('NF4 in a model of the 12 digits (round64/fcst12_model_v1.py,", "check('NF4 in a model of the 12 digits (round65/fcst12_model_v2.py,")
rp("    zp = os.path.join('candidates', 'FinanceLab_beta_ver06_checked.zip')\n", "    zp = os.path.join('candidates', 'FinanceLab_beta_ver07_checked.zip')\n")
rp("            data = z.read('FinanceLab_beta_ver06.hpprgm')\n", "            data = z.read('FinanceLab_beta_ver07.hpprgm')\n")
rp("    check('Z1 candidates/FinanceLab_beta_ver06_checked.zip holds", "    check('Z1 candidates/FinanceLab_beta_ver07_checked.zip holds")
rp("check('S8 every message box is a refusal that says nothing was changed, but the two of the last payment, which say why there is none, '\n"
   "      'and the three that say why no plot or chart was drawn (%d of %d); MSGBOX is called only in fyMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),\n"
   "      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 5 and sum('was drawn.' in mm for mm in msgs) == 3 and SRC.count('MSGBOX(') == 1, msgs)\n",
   "check('S8 every message box is a refusal that says nothing was changed, but the two of the last payment, which say why there is none, '\n"
   "      'and the four that say why no plot or chart was drawn (beta ver07 added the chart\\'s refusal of a value below 0) (%d of %d); MSGBOX is '\n"
   "      'called only in fyMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),\n"
   "      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 6 and sum('was drawn.' in mm for mm in msgs) == 4 and SRC.count('MSGBOX(') == 1, msgs)\n")
XMARK = '# ================================================================ D. layout\n'


def build(src):
    s = src
    for k, (old, new) in enumerate(R, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:90]))
        s = s.replace(old, new)
    if s.count(XMARK) != 1:
        sys.exit('part D\'s mark is not there once')
    part = open(os.path.join(HERE, 'verify_x_part.py'), encoding='utf-8').read()
    return s.replace(XMARK, part + '\n' + XMARK), len(R)


if __name__ == '__main__':
    if os.path.exists(SRC):
        src = open(SRC, encoding='utf-8').read()
    else:
        src = subprocess.run(['git', '-C', ROOT, 'show', 'b9a46ff:verify/verify_FinanceLab_beta_ver06.py'], capture_output=True,
                             check=True).stdout.decode('utf-8')
    out, n = build(src)
    open(OUT, 'w', encoding='utf-8', newline='').write(out)
    print('%d replacements and part X: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), out.count('\n')))
