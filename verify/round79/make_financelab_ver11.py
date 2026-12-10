# -*- coding: utf-8 -*-
"""make_financelab_ver11.py -- builds programs/FinanceLab_beta_ver11.txt from beta ver10 (round 70, 919072e) by exact
replacements, each of which must match exactly once, and by new names for the local variables of 16 routines (round 79,
9 Dec 2026).

Why.  ChatGPT's review of the book's business section (editorial/integration/FinanceLab_Help_wording_proposals_2026-12-09.md
in the private manuscript repository) found two places where FinanceLab's words say more than is true:
  - The depreciation page refused a BASIS below SALV "because an asset is not worth more at the end than it cost".  An asset can
    be worth more; it is this model of depreciation, which spreads BASIS - SALV over LIFE, that cannot describe one.  The refusal
    now says "in this depreciation model", and help page 1 of Depreciation says why SALV is from 0 to BASIS.
  - Forecasting help 2/2 said that LOG rises fast and then slowly, and that EXP grows by the same per cent for each step of x.
    The fitted M can be below 0, and then both fall; with M of 0 both are level.  The page now says so, and says that EXP
    multiplies y by e^M for each step of 1 in x.  Its credit line moved to page 1 to make room.
Round 72 found (verify/round72/README.md) that IDLab's check S6 sees `idNm`, a local variable of FinanceLab's fyIcDraw, as a
name of IDLab's file.  Nothing can clash on the calculator, because a routine's local variables belong to that routine.  A sweep
of every local variable of FinanceLab against the routines and the file-level variables of every other program found 22 such
names in 16 routines (bnK, clX, csN, csV, fcW, fsY, idNm, lnA, lnB, lpE, ocF, ocNw, ocP, psD, slY, stHi, stLo, tpA, tpB, trK, trP,
trS), and RENAME gives every local of those 16 routines that carries the clashing prefix a new prefix, so that each routine's
locals still share one prefix.  The comment lines just above a routine are renamed with it.  Nothing that a page works out changed.

    python3 verify/round79/make_financelab_ver11.py        (writes programs/FinanceLab_beta_ver11.txt)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'programs', 'FinanceLab_beta_ver10.txt')
OUT = os.path.join(ROOT, 'programs', 'FinanceLab_beta_ver11.txt')

R = [
    # ---- 1-4: the label, the firmware paragraph's script name, the paragraph of beta ver11, the opening page
    ("// FINANCELAB - beta ver10\n", "// FINANCELAB - beta ver11\n"),
    ("//   has not run on a G1 or a G2.  verify_FinanceLab_beta_ver10.py\n",
     "//   has not run on a G1 or a G2.  verify_FinanceLab_beta_ver11.py\n"),
    ("//   break-even menu say Plot.  Nothing that a page works out changed.\n"
     "// ============================================================\n",
     "//   break-even menu say Plot.  Nothing that a page works out changed.\n"
     "// beta ver11 (9 Dec 2026): round 79.  Two places of the help that said\n"
     "//   more than is true, from ChatGPT's review of the book's business\n"
     "//   section.  A BASIS below SALV is refused because this model of\n"
     "//   depreciation does not describe an asset whose value increases,\n"
     "//   and not because no asset is worth more at the end than it cost;\n"
     "//   Depreciation help 1/2 says so.  Forecasting help 2/2 says that LOG\n"
     "//   and EXP fall when M is below 0 and are level when M is 0, and that\n"
     "//   EXP multiplies y by e^M for each step of 1 in x; its credit line\n"
     "//   moved to page 1.  The local variables of 16 routines have new\n"
     "//   names, so that none is spelled like a routine or a variable of\n"
     "//   another program's file (IDLab's idNm was one of 22).  Nothing that\n"
     "//   a page works out changed.\n"
     "// ============================================================\n"),
    ('  TEXTOUT_P("beta ver10", G1, 244, 14, 1, fyGRAY, 64);\n', '  TEXTOUT_P("beta ver11", G1, 244, 14, 1, fyGRAY, 64);\n'),
    # ---- 5: the refusal of a BASIS below SALV
    ('    fyMsg("BASIS must be at least SALV (" + fyF(fyDpS, 2) + "), because an asset is not worth more at the end than it cost, '
     'so nothing was changed.");\n',
     '    fyMsg("BASIS must be at least SALV (" + fyF(fyDpS, 2) + ") in this depreciation model, so nothing was changed.");\n'),
    # ---- 6: Depreciation help 1/2: why SALV is from 0 to BASIS, and the three methods 26 pixels lower
    ('  fyLn("what it will be worth at the end (SALV, the salvage value).", 56, fyBLK);\n'
     '  fyLn("SL, straight line: the same amount each year.", 74, fyBLUE);\n'
     '  fyLn("SOYD, the sum of the years\' digits: for a life of 5 years,", 92, fyGRN);\n'
     '  fyLn("the years take 5, 4, 3, 2 and 1 fifteenths of BASIS - SALV,", 105, fyGRN);\n'
     '  fyLn("because 5 + 4 + 3 + 2 + 1 = 15.", 118, fyGRN);\n'
     '  fyLn("DB, declining balance: each year takes FACT%/LIFE of what", 136, fyMAG);\n'
     '  fyLn("is left of the cost (200% is double declining balance),", 149, fyMAG);\n'
     '  fyLn("never below SALV, and the last year takes what is left.", 162, fyMAG);\n',
     '  fyLn("what it will be worth at the end (SALV, the salvage value).", 56, fyBLK);\n'
     '  fyLn("In this model SALV must be from 0 to BASIS, because the model", 69, fyBLK);\n'
     '  fyLn("does not describe an asset whose value increases.", 82, fyBLK);\n'
     '  fyLn("SL, straight line: the same amount each year.", 100, fyBLUE);\n'
     '  fyLn("SOYD, the sum of the years\' digits: for a life of 5 years,", 118, fyGRN);\n'
     '  fyLn("the years take 5, 4, 3, 2 and 1 fifteenths of BASIS - SALV,", 131, fyGRN);\n'
     '  fyLn("because 5 + 4 + 3 + 2 + 1 = 15.", 144, fyGRN);\n'
     '  fyLn("DB, declining balance: each year takes FACT%/LIFE of what", 162, fyMAG);\n'
     '  fyLn("is left of the cost (200% is double declining balance),", 175, fyMAG);\n'
     '  fyLn("never below SALV, and the last year takes what is left.", 188, fyMAG);\n'),
    # ---- 7: Forecasting help 1/2 takes the credit line
    ('  fyLn("x and y type the value that the forecast starts from.", 170, fyGRN);\n'
     '  fhK := fyPgEnd("1/2, tap or key = next page, Esc = back");\n',
     '  fyLn("x and y type the value that the forecast starts from.", 170, fyGRN);\n'
     '  fyLn("Checked against the examples of the 17BII and 19BII", 188, fyGRAY);\n'
     '  fyLn("manuals, the 12c guide and the HP 10bII+ guide.", 201, fyGRAY);\n'
     '  fhK := fyPgEnd("1/2, tap or key = next page, Esc = back");\n'),
    # ---- 8: Forecasting help 2/2: LOG and EXP for every sign of M
    ('  fyLn("LIN: y = B + M x, a straight line.", 30, fyBLUE);\n'
     '  fyLn("LOG: y = B + M ln x, rising fast, then slowly (x above 0).", 43, fyBLUE);\n'
     '  fyLn("EXP: y = B e^(M x), growing by the same per cent for each", 56, fyBLUE);\n'
     '  fyLn("step of x (y above 0).  PWR: y = B x^M (x and y above 0).", 69, fyBLUE);\n'
     '  fyLn("Each is fitted as a straight line through x or ln x and y", 87, fyBLK);\n'
     '  fyLn("or ln y, as the 17BII and 19BII fit it (Appendix B).", 100, fyBLK);\n'
     '  fyLn("Model\'s last item, the best fit, takes the model whose", 118, fyMAG);\n'
     '  fyLn("CORR is farthest from 0, as the HP 10bII+ does.  Plot draws", 131, fyMAG);\n'
     '  fyLn("the pairs and the curve, as the 19BII\'s PLOT key does: drag", 144, fyMAG);\n'
     '  fyLn("a finger across it to forecast y for another x.", 157, fyMAG);\n'
     '  fyLn("Checked against the examples of the 17BII and 19BII", 175, fyGRAY);\n'
     '  fyLn("manuals, the 12c guide and the HP 10bII+ guide.", 188, fyGRAY);\n',
     '  fyLn("LIN: y = B + M x, a straight line.", 30, fyBLUE);\n'
     '  fyLn("LOG: y = B + M ln x (x above 0).  As x grows, y rises if M is", 43, fyBLUE);\n'
     '  fyLn("above 0 and falls if M is below 0, more and more slowly.", 56, fyBLUE);\n'
     '  fyLn("EXP: y = B e^(M x) (y above 0).  Each step of 1 in x multiplies y", 69, fyBLUE);\n'
     '  fyLn("by e^M, so y grows if M is above 0 and shrinks if M is below 0.", 82, fyBLUE);\n'
     '  fyLn("If M is 0, LOG and EXP give a level line, where y stays the same.", 95, fyBLUE);\n'
     '  fyLn("PWR: y = B x^M (x and y above 0).", 108, fyBLUE);\n'
     '  fyLn("Each is fitted as a straight line through x or ln x and y", 126, fyBLK);\n'
     '  fyLn("or ln y, as the 17BII and 19BII fit it (Appendix B).", 139, fyBLK);\n'
     '  fyLn("Model\'s last item, the best fit, takes the model whose", 157, fyMAG);\n'
     '  fyLn("CORR is farthest from 0, as the HP 10bII+ does.  Plot draws", 170, fyMAG);\n'
     '  fyLn("the pairs and the curve, as the 19BII\'s PLOT key does: drag", 183, fyMAG);\n'
     '  fyLn("a finger across it to forecast y for another x.", 196, fyMAG);\n'),
]

# ---- the routines whose locals get a new prefix: (the routine's first line, the old prefix, the new prefix)
RENAME = [
    ('fyTrim(trS, trK)', 'tr', 'tj'),
    ('fyLastPay(', 'lp', 'ly'),
    ('fyBdSlope(', 'sl', 'bz'),
    ('fyBdCvSet(', 'cs', 'bv'),
    ('fyCflo(', 'cl', 'cw'),
    ('fyIcDraw(', 'id', 'iw'),
    ('fyIcCvSet(', 'cs', 'iv'),
    ('fyDpTP(', 'tp', 'dq'),
    ('fyFcGo(', 'fc', 'fz'),
    ('fyFcPlSet(', 'ps', 'fp'),
    ('fyFcst(', 'fs', 'fw'),
    ('fyBeNm(', 'bn', 'bm'),
    ('fyBeLn(', 'ln', 'bl'),
    ('fyOpCalc(', 'oc', 'oq'),
    ('fyOpChSet(', 'cs', 'ov'),
    ('fyOpSt(', 'st', 'ox'),
]


def rename(s):
    """each routine of RENAME: its locals and parameters that begin with the old prefix and a capital letter take the new
    prefix, in its code and comments and in the comment lines just above it, never inside a string; returns the text and the
    list of (routine, old name, new name)"""
    lines = s.split('\n')
    done = []
    for head, old, new in RENAME:
        at = [k for k, l in enumerate(lines) if l.startswith(head)]
        if len(at) != 1: sys.exit('rename: %r begins %d lines, not one' % (head, len(at)))
        a = at[0]
        b = a + lines[a:].index('END;')
        c = a
        while c > 0 and lines[c - 1].startswith('//'): c -= 1
        params = [p.strip() for p in re.match(r'^[A-Za-z0-9]+\(([^)]*)\)', lines[a]).group(1).split(',') if p.strip()]
        locs = [v.strip() for l in lines[a:b + 1] if re.match(r'^\s+LOCAL ', l)
                for v in l.strip()[6:].split('//')[0].rstrip().rstrip(';').split(',')]
        mine = [v for v in params + locs if v.startswith(old) and v[len(old):len(old) + 1].isupper()]
        if not mine: sys.exit('rename: %s has no local that begins %s' % (head, old))
        allwords = set(w.lower() for w in re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', s))
        mp = {v: new + v[len(old):] for v in mine}
        for v, w in mp.items():
            if w.lower() in allwords: sys.exit('rename: %s, the new name %s is already a word of the file' % (head, w))
        pat = re.compile(r'\b(' + '|'.join(sorted(mp, key=len, reverse=True)) + r')\b')
        for k in range(c, b + 1):
            parts = re.split(r'("[^"\n]*")', lines[k])
            for j in range(0, len(parts), 2):
                parts[j] = pat.sub(lambda m: mp[m.group(1)], parts[j])
            for j in range(1, len(parts), 2):
                if pat.search(parts[j]): sys.exit('rename: %s names %s inside a string' % (head, pat.search(parts[j]).group(1)))
            lines[k] = ''.join(parts)
        done += [(head.split('(')[0], v, mp[v]) for v in mine]
    return '\n'.join(lines), done


def build(src_text):
    s = src_text
    for k, (old, new) in enumerate(R, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new)
    s, done = rename(s)
    return s, len(R), done


def ver10_text():
    """beta ver10 (round 70, 919072e): the file in programs/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', '919072e:programs/FinanceLab_beta_ver10.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n, done = build(ver10_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once, and %d locals of %d routines with a new prefix: %s written (%d lines)'
          % (n, len(done), len(RENAME), os.path.relpath(OUT, ROOT), text.count('\n')))
