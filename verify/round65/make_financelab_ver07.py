# -*- coding: utf-8 -*-
"""make_financelab_ver07.py -- builds candidates/FinanceLab_beta_ver07.txt from candidates/FinanceLab_beta_ver06.txt (round 64,
pull request #87, merged as b9a46ff) by exact replacements, each of which must match exactly once.

Codex's automatic review of pull request #87 (6 Dec 2026, 20:48 Central time) found three faults in beta ver06, each read again
here in the code and shown in the harness (verify_FinanceLab_beta_ver07.py, part C) before it was mended.  Roger merged the pull
request a few seconds after the review was posted, so the mends are beta ver07:
  1. A forecast of EXP or PWR (y from x), or of LOG or PWR (x from y), whose logarithm was below -1,100 was given as an exact 0
     with a bound of 0, though the Prime holds numbers down to 1E-499: for the EXP fit through (0, 1) and (1, 0.5), x = 1,600
     gave y = 0 where y is 2.24909E-482, and FIN_FCST held that 0.  Such a forecast is now refused in a sentence, as one above
     5E477 already was: the bound, a 1E-10 part of the value, would itself round to 0 below about 1E-489, so FinanceLab keeps to
     2E-478 and above.  The two sentences above 5E477 say so in numbers now, where they said "too large for the Prime's
     numbers", which was not so between 5E477 and 1E499.  A B of EXP or PWR beyond the same range went into FIN_FCST as 0; it
     now goes in as the text the page shows, e^(b).  The curve on the plot keeps drawing such a y at 0, which is the same pixel.
  2. FIN_BKEV kept the value worked out before when the orange row could not be worked out: with UNITS worked out (3,200) and
     COST then typed as 300, the page said no UNITS could be worked out, but FIN_BKEV was {3200, 300, 300, 150000, 10000},
     whose numbers do not fit together.  FIN_BKEV is now {} then.
  3. With FIXED worked out below 0 (UNITS 100, PRICE 1, COST 0.9999, PROFIT 10,000 give FIXED -9,999.99), Chart still drew the
     chart, and the break-even point, at -99,999,900 units, lay far outside it: its dashed line was about 18 million dashes long
     (part C counts them).  The chart is now refused in a sentence when the value worked out is below 0, as the page already says
     that no business has it, and the point and its dashed line are drawn only inside the chart.
  And the label: "beta ver07" in the header's title line and on the opening page, the verify script's name in the header, and a
  "beta ver07" paragraph.

    python3 verify/round65/make_financelab_ver07.py        (writes candidates/FinanceLab_beta_ver07.txt)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver06.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver07.txt')

R = []


def rp(old, new):
    R.append((old, new))


# ---------------------------------------------------------------- the label and the header
rp("// FINANCELAB - beta ver06\n", "// FINANCELAB - beta ver07\n")
rp("verify_FinanceLab_beta_ver06.py checks every", "verify_FinanceLab_beta_ver07.py checks every")
rp('  TEXTOUT_P("beta ver06", G1, 244, 14, 1, fyGRAY, 64);\n', '  TEXTOUT_P("beta ver07", G1, 244, 14, 1, fyGRAY, 64);\n')
rp("//   PRICE, EOQ} and FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT}.\n",
   "//   PRICE, EOQ} and FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT}, which\n"
   "//   is {} when the value asked for could not be worked out.\n")
rp("//   item 8, has gone: Cancel or Esc on the menu ends the program, as\n//   the menu's title says.\n"
   "// ============================================================\n",
   "//   item 8, has gone: Cancel or Esc on the menu ends the program, as\n//   the menu's title says.\n//\n"
   "// beta ver07 (6 Dec 2026): round 65, three faults that Codex's review\n"
   "//   of pull request #87 found in beta ver06, mended:\n"
   "//   - A forecast below 2E-478 was given as 0 (an EXP fit through\n"
   "//     (0, 1) and (1, 0.5) gave y = 0 at x = 1,600, where y is about\n"
   "//     2.2E-482).  It is now refused in a sentence, as a forecast above\n"
   "//     5E477 was already, and a B of EXP or PWR beyond those two\n"
   "//     numbers goes into FIN_FCST as the text the page shows, e^(b),\n"
   "//     where it went in as 0.\n"
   "//   - FIN_BKEV kept an old value when no value could be worked out,\n"
   "//     and its five numbers then did not fit together.  It is now {}.\n"
   "//   - With FIXED worked out below 0, Chart drew the break-even point\n"
   "//     far to the left of the chart, and its dashed line was about 18\n"
   "//     million dashes long.  The chart is now refused, as the page\n"
   "//     already says that no business has such a value.\n"
   "// ============================================================\n")
# ---------------------------------------------------------------- 1. the forecasts beyond 2E-478 and 5E477
rp("// PWR), or {2} where y is beyond the Prime's numbers.\nfyFcCv(cvM, cvF, cvX)\n",
   "// PWR), or {2} where y is above 5E477.  A y below 2E-478 is drawn at 0,\n"
   "// which is the same pixel: a plot's y range is never less than 0.0001.\n"
   "fyFcCv(cvM, cvF, cvX)\n")
rp("// Returns {value, bound}, or {} with the reason in fyFcWhy.\nfyFcGo(fcM, fcF, fcD, fcV)\n",
   "// Returns {value, bound}, or {} with the reason in fyFcWhy.  A value\n"
   "// e^w is worked out for w from -1,100 to 1,100 (2E-478 to 5E477), and\n"
   "// refused in a sentence beyond, never given as 0 (beta ver07, after\n"
   "// Codex's review of pull request #87): the Prime holds 1E-499, but the\n"
   "// bound, a 1E-10 part of the value, would round to 0 below 1E-489.\n"
   "fyFcGo(fcM, fcF, fcD, fcV)\n")
rp('    IF fcW > 1100 THEN\n      fyFcWhy := "That y is too large for the Prime\'s numbers.";\n      RETURN {};\n    END;\n'
   '    IF fcW < -1100 THEN RETURN {0, 0}; END;\n',
   '    IF fcW > 1100 THEN\n      fyFcWhy := "That y is above 5E477, too large to show.";\n      RETURN {};\n    END;\n'
   '    IF fcW < -1100 THEN\n      fyFcWhy := "That y is below 2E-478, too small to show.";\n      RETURN {};\n    END;\n')
rp('  IF fcU > 1100 THEN\n    fyFcWhy := "That x is too large for the Prime\'s numbers.";\n    RETURN {};\n  END;\n'
   '  IF fcU < -1100 THEN RETURN {0, 0}; END;\n',
   '  IF fcU > 1100 THEN\n    fyFcWhy := "That x is above 5E477, too large to show.";\n    RETURN {};\n  END;\n'
   '  IF fcU < -1100 THEN\n    fyFcWhy := "That x is below 2E-478, too small to show.";\n    RETURN {};\n  END;\n')
rp("// there is no forecast, and {model} alone when the model cannot be\n// fitted.\nfyFcVals()\nBEGIN\n  FIN_FCST := {fyFcMd};\n"
   "  IF fyFcOK >= 1 THEN FIN_FCST := {fyFcMd, fyFcF(1), fyFcF(3), fyFcF(4)}; END;\n",
   "// there is no forecast, and {model} alone when the model cannot be\n"
   "// fitted.  Where B of EXP or PWR is above 5E477 or below 2E-478, its\n"
   "// place holds the text the page shows, \"e^(b)\", and never a 0 (beta\n"
   "// ver07, after Codex's review of pull request #87).\n"
   "fyFcVals()\nBEGIN\n  LOCAL fvB;\n  FIN_FCST := {fyFcMd};\n"
   "  IF fyFcOK >= 1 THEN\n"
   "    fvB := fyFcF(3);\n"
   "    IF fyFcF(16) == 1 THEN fvB := \"e^(\" + fyV4(fyFcF(2), fyFcF(14)) + \")\"; END;\n"
   "    FIN_FCST := {fyFcMd, fyFcF(1), fvB, fyFcF(4)};\n"
   "  END;\n")
# ---------------------------------------------------------------- 2. FIN_BKEV when no value could be worked out
rp("// FIN_BKEV in Home: {UNITS, PRICE, COST, FIXED, PROFIT}.\nfyBeVals()\nBEGIN\n  FIN_BKEV := fyBeV;\nEND;\n",
   "// FIN_BKEV in Home: {UNITS, PRICE, COST, FIXED, PROFIT}, and {} when\n"
   "// the orange row could not be worked out, because that row then still\n"
   "// holds the value worked out before, which does not fit the other four\n"
   "// (beta ver07, after Codex's review of pull request #87).\n"
   "fyBeVals()\nBEGIN\n  FIN_BKEV := {};\n  IF fyBeOK <> 0 THEN FIN_BKEV := fyBeV; END;\nEND;\n")
# ---------------------------------------------------------------- 3. the chart with a value below 0
rp("// larger of revenue and cost there.  Returns 1, or 0 after a sentence\n// when these pass 100,000,000,000.\nfyBeChSet()\n",
   "// larger of revenue and cost there.  Returns 1, or 0 after a sentence\n"
   "// when a value could not be worked out, when the value worked out is\n"
   "// below 0 (beta ver07, after Codex's review of pull request #87: a\n"
   "// FIXED below 0 put the break-even point far to the left of the chart,\n"
   "// and its dashed line was millions of dashes long), or when these\n"
   "// pass 100,000,000,000.\n"
   "fyBeChSet()\n")
rp('    fyMsg("The chart needs every value, and " + fyBeNm(fyBeLit) + " could not be worked out, so no chart was drawn.");\n'
   '    RETURN 0;\n  END;\n',
   '    fyMsg("The chart needs every value, and " + fyBeNm(fyBeLit) + " could not be worked out, so no chart was drawn.");\n'
   '    RETURN 0;\n  END;\n'
   '  IF fyBeOK == 2 THEN\n'
   '    fyMsg("The chart needs values that a business can have, and " + fyBeNm(fyBeLit) + " came out below 0, so no chart was drawn.");\n'
   '    RETURN 0;\n  END;\n')
rp("    chY := ROUND(fyGy(fyBeV(2) * chE), 0);\n    fyDash(chX, chY, chX, 176, fyGRN);\n    fyDot(chX, chY, 4, fyGRN);\n",
   "    chY := ROUND(fyGy(fyBeV(2) * chE), 0);\n"
   "    // inside the chart, as fyBeChSet's ranges make it; never a dashed\n"
   "    // line from far outside it\n"
   "    IF chX >= fyGeo(1) AND chX <= 312 AND chY >= 32 AND chY <= 176 THEN\n"
   "      fyDash(chX, chY, chX, 176, fyGRN);\n"
   "      fyDot(chX, chY, 4, fyGRN);\n"
   "    END;\n")


def build(src_text):
    s = src_text
    for k, (old, new) in enumerate(R, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new)
    return s, len(R)


def ver06_text():
    """beta ver06 (pull request #87, merged as b9a46ff): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    return subprocess.run(['git', '-C', ROOT, 'show', 'b9a46ff:candidates/FinanceLab_beta_ver06.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver06_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: candidates/FinanceLab_beta_ver07.txt written (%d lines)' % (n, text.count('\n')))
