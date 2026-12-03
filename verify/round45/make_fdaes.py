#!/usr/bin/env python3
"""make_fdaes.py -- round 45 (1 Dec 2026): FDAES joins the Statisticles as a candidate, FDAES_beta_ver01.

Roger, 1 Dec 2026, 21:41, of the plan for the second volume, whose Chapter 12 names FDAES: "yes please add FDAES".
The program is FDAES v3.9d (extras/fdaes/, 4 Nov 2026), built here by exact replacements, each of which must match
the number of times it says; nothing else changes.  The fleet's rules since v3.9d that FDAES had not yet had:
  - the label (round 23): the title line and the three version strings on screen say beta ver01;
  - the book's four Home settings as the first statement of FDAES() (round 18), the same line as every program's;
  - case_scan_v3 --strict (round 35): three pairs of names that differ only in case (lsT and lst, lpL and lpl,
    poK and pok) -- fdLvSD's parameter lsT is lsTb, and FDAES()'s locals lpl and pok are lpTx and postOk;
  - commas in big numbers (round 5): nine counts on the help pages (2,523 radiographs and so on; page numbers and
    years keep no comma, APA);
  - the AI-assistance credit in the house's form, and a history entry.
    python3 verify/round45/make_fdaes.py            writes candidates/FDAES_beta_ver01.txt
    python3 verify/round45/make_fdaes.py --check    says whether the candidate is exactly what this writes
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'extras', 'fdaes', 'FDAES_v3.9d.txt')
DST = os.path.join(ROOT, 'candidates', 'FDAES_beta_ver01.txt')
LINE = 'HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;   // Round 18: the book\'s four Home settings, left on'

HIST = """// beta ver01 (1 Dec 2026): Round 45: FDAES JOINS THE STATISTICLES.  Roger, 1 Dec 2026, of the plan for the
//   second volume of the Statisticles books, whose Chapter 12 (estimating age and the time since death) names
//   FDAES: "yes please add FDAES".  This is FDAES v3.9d, with the fleet's rules that came after it and nothing
//   else (verify/round45/make_fdaes.py makes it from v3.9d by exact replacements):
//   - THE LABEL (round 23): the title line, the opening page, About's first page and the help topic on what
//     FDAES is not say beta ver01; that topic says where this version has run.
//   - THE BOOK'S FOUR HOME SETTINGS (round 18) as the first statement of FDAES(): Digit Grouping 123,456.789,
//     Number Format Standard, Radians and Textbook entry, left set when FDAES ends.
//   - NAMES THAT DIFFER ONLY IN CASE (round 35, tools/case_scan_v3.py --strict): fdLvSD's parameter lsT is lsTb
//     (fdPageV's parameter is lst), and FDAES()'s locals lpl and pok are lpTx and postOk (the Liversidge page's
//     local is lpL, and the pool's poK).  No routine and no screen changed with them.
//   - COMMAS IN BIG NUMBERS (round 5): nine counts on the help pages of Willems and Liversidge (2,523 radiographs,
//     1,265 boys, 1,258 girls, 2,116, 1,029, 1,087, 9,002 children, 4,480 girls and 4,522 boys).  Page numbers
//     and years keep no comma.
//   The change note, with the device checklist, is docs/changes/FDAES_beta_ver01_CHANGES.md.
"""

R = [
    ('// FDAES - v3.9d\n', '// FDAES - beta ver01\n', 1),
    ("//   Claude Code; concept, direction and all hardware testing by\n//   the author.\n",
     "//   Claude Code; concept, direction and all hardware testing by\n//   the author.\n"
     "// Written with AI assistance. The concept, direction, decisions and all\n"
     "// hardware testing are Roger D. Metcalf's; the code, drafting and\n"
     "// source-checking were done with Claude Opus 5.5 (Anthropic), October to\n"
     "// December 2026.\n", 1),
    ('//   No version from v3.3 on has run on a G1 or G2.\n',
     '//   beta ver01 (round 45, 1 Dec 2026) was Checked and run on the HP\n'
     '//   Prime Virtual Calculator 2.4.2 (build 2026-09-09).\n'
     '//   No version from v3.3 on has run on a G1 or G2.\n', 1),
    ('// Run FDAES() from the Program Catalog.\n//\n// v3.9d (4 Nov 2026)',
     '// Run FDAES() from the Program Catalog.\n//\n' + HIST + '//\n// v3.9d (4 Nov 2026)', 1),
    ('// INITIALISE\n// ============================================================\n\nNL    := CHAR(10);',
     '// INITIALISE\n// ============================================================\n\n' + LINE + '\nNL    := CHAR(10);', 1),
    ('      "FDAES v3.9d has run on a PC test",\n      "harness only; it has not been",\n      "validated on casework.",\n',
     '      "FDAES beta ver01 has run on a test",\n      "harness and the Virtual Calculator",\n      "only; not validated on casework.",\n', 1),
    ('fdPage("FDAES v3.9d", {', 'fdPage("FDAES beta ver01", {', 1),
    ('fdPage("ABOUT FDAES v3.9d", {', 'fdPage("ABOUT FDAES beta ver01", {', 1),
    ('fdLvSD(lsSx, lsT, lsS)\nBEGIN\n  IF lsSx == 1 THEN RETURN fdLbS((lsT - 1)*8 + lsS); END;\n'
     '  IF lsSx == 2 THEN RETURN fdLgS((lsT - 1)*8 + lsS); END;\n  RETURN fdLcS((lsT - 1)*8 + lsS);',
     'fdLvSD(lsSx, lsTb, lsS)\nBEGIN\n  IF lsSx == 1 THEN RETURN fdLbS((lsTb - 1)*8 + lsS); END;\n'
     '  IF lsSx == 2 THEN RETURN fdLgS((lsTb - 1)*8 + lsS); END;\n  RETURN fdLcS((lsTb - 1)*8 + lsS);', 1),
    ('children, Leuven: 2523 radiographs,', 'children, Leuven: 2,523 radiographs,', 1),
    ('1265 boys aged 1.8-18.0 and 1258', '1,265 boys aged 1.8-18.0 and 1,258', 1),
    ('girls aged 2.1-18.0; 2116 of them', 'girls aged 2.1-18.0; 2,116 of them', 1),
    ('(1029 boys, 1087 girls) within', '(1,029 boys, 1,087 girls) within', 1),
    ('SAMPLE (pp 454-455, 465): 9002', 'SAMPLE (pp 454-455, 465): 9,002', 1),
    ('children aged 2-16.99 (4480 girls,', 'children aged 2-16.99 (4,480 girls,', 1),
    ('4522 boys) from Australia, Belgium,', '4,522 boys) from Australia, Belgium,', 1),
]
# the renames inside FDAES() only: from its EXPORT line to its last END
RENAME = [('lpl', 'lpTx'), ('pok', 'postOk')]


def build():
    s = io.open(SRC, encoding='utf-8').read()
    for a, b, n in R:
        c = s.count(a)
        if c != n:
            sys.exit('make_fdaes: %r matched %d times, not %d' % (a[:60], c, n))
        s = s.replace(a, b)
    i = s.index('EXPORT FDAES()')
    j = s.index('END;  // EXPORT FDAES', i)
    body = s[i:j]
    src = io.open(SRC, encoding='utf-8').read()
    for a, b in RENAME:
        if re.search(r'\b%s\b' % b, src, re.I):
            sys.exit('make_fdaes: %s is already a name of the file' % b)
        body, k = re.subn(r'\b%s\b' % a, b, body)
        if k == 0 or re.search(r'\b%s\b' % a, (s[:i] + s[j:]).replace(HIST, '')):
            sys.exit('make_fdaes: %s is outside FDAES() or absent' % a)
    return s[:i] + body + s[j:]


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        print('the candidate is exactly what make_fdaes.py writes:', io.open(DST, encoding='utf-8').read() == out)
    else:
        io.open(DST, 'w', encoding='utf-8', newline='\n').write(out)
        print('wrote', DST, len(out.split('\n')), 'lines')
