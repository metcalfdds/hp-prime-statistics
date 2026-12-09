#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round44.py -- round 44 (1 Dec 2026): two faults that writing the second volume's text found in seven candidates.

1. THE HANDBOOK'S YEAR.  Six candidates cite the Handbook of Forensic Statistics (Banks, Kafadar, Kaye and Tackett,
   editors; CRC Press) as 2020.  The book's own copyright page says "First edition published 2021" and "(c) 2021" (read in
   the author's copy, E:\\My Book Scans\\Criminology Books, by tesseract, 1 Dec 2026), Routledge's page for the book says
   "Copyright 2021", and the catalogue of the Texas A&M libraries says "Chapman & Hall/CRC, 2021".  So every citation of
   the Handbook and of its chapters (Aitken and Taroni; Dawid and Mortera; Weir; Sjerps; Liu, Kafadar, Garrett and Yaffe)
   says 2021 now.  ProfileLab also said that the FBI's database held about 18 million profiles "in 2020"; Weir's chapter
   (p. 255) says "There are currently 18 million profiles in NDIS", so ProfileLab says "when Weir wrote" now.
2. ONE COLOR FOR EACH SIDE.  LRLab, GlassLab and TippettLab draw the prosecution's side (Hp; the same source) in blue
   and the defense's side (Hd; a different source) in magenta.  IDLab's stature page drew "if him" in magenta and "if
   someone else" in blue, the other way round, so that a student who reads the second volume's Chapter 2 (LRLab) and then
   its Chapter 5 (IDLab) would meet the colors swapped.  IDLab's two curves, their dots and their labels change colors.

Each program is built from its file on main (BASE) by exact replacements (each old text must stand exactly as many times
as the table says, or the build stops), written as candidates/<Name>_beta_verNN.txt with the next number, and its old
file is removed (git keeps it), with its old checked zip (the new file gets its own after its Check).

verify/verify_round44_v1.py imports make() and the tables below without building anything.

    python3 verify/round44/make_round44.py            (build)
    python3 verify/round44/make_round44.py --check    (build in memory and compare with candidates/)
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R44_BASE', 'd40fb24')       # main once round 43 (#63) was merged


def old_source(old):
    s = subprocess.run(['git', 'show', BASE + ':candidates/%s.txt' % old], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, old
    return s


def entry(lines):
    """a "What changed" entry of the header: each line a comment of the header's width"""
    return ''.join('// ' + l + '\n' if i == 0 else '//   ' + l + '\n' for i, l in enumerate(lines))


YEAR = ['The Handbook of Forensic Statistics (Banks, Kafadar, Kaye and Tackett, editors; CRC Press) was cited as',
        '2020.  Its own copyright page says "First edition published 2021", Routledge\'s page for it says "Copyright',
        '2021", and a library catalogue gives 2021, so every citation of the Handbook and of its chapters says 2021',
        'now (round 44, found while the second volume\'s text was written).']
SAME = 'No other line changed but the version on the opening page.'

# name: (old file, new file, [(old, new, count, what)], entry lines)
PROGRAMS = {
  'LRLab': ('LRLab_beta_ver02', 'LRLab_beta_ver03', [
    ('// LRLAB - beta ver02\n', '// LRLAB - beta ver03\n', 1, 'the title line'),
    ('//   (2020, p. 21).  Help page 6', '//   (2021, p. 21).  Help page 6', 1, 'the header'),
    ('Taroni give it in the Handbook of Forensic Statistics (2020, p. 21):', 'Taroni give it in the Handbook of Forensic Statistics (2021, p. 21):', 1, 'a comment'),
    ('as Aitken and Taroni give it (2020):', 'as Aitken and Taroni give it (2021):', 1, 'help page 5'),
    ('Aitken and Taroni (2020, p. 21) give weak support', 'Aitken and Taroni (2021, p. 21) give weak support', 1, 'a comment'),
    ('Aitken and Taroni (2020) begin weak', 'Aitken and Taroni (2021) begin weak', 1, 'help page 6'),
    ('TEXTOUT_P("beta ver02", G1, 244, 14, 1, lrGRAY, 64);', 'TEXTOUT_P("beta ver03", G1, 244, 14, 1, lrGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver03 (1 Dec 2026): Round 44: THE HANDBOOK\'S YEAR.  ' + YEAR[0]] + YEAR[1:] + [
      'Help pages 5 and 6 say "(2021)".  ' + SAME]),
  'GlassLab': ('GlassLab_beta_ver01', 'GlassLab_beta_ver02', [
    ('// GLASSLAB - beta ver01\n', '// GLASSLAB - beta ver02\n', 1, 'the title line'),
    ('// Handbook of Forensic Statistics, 2020, p. 424):', '// Handbook of Forensic Statistics, 2021, p. 424):', 1, 'a comment'),
    ('Taroni give it in the Handbook of Forensic Statistics (2020, p. 21),', 'Taroni give it in the Handbook of Forensic Statistics (2021, p. 21),', 1, 'a comment'),
    ('glLn("The Handbook of Forensic Statistics (2020) adds that the"', 'glLn("The Handbook of Forensic Statistics (2021) adds that the"', 1, 'a help page'),
    ('glLn("and Tackett, 2020, Chapter 18) gives them, and its Table 18.1."', 'glLn("and Tackett, 2021, Chapter 18) gives them, and its Table 18.1."', 1, 'help page 9'),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, glGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, glGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver02 (1 Dec 2026): Round 44: THE HANDBOOK\'S YEAR.  ' + YEAR[0]] + YEAR[1:] + [
      'Two help pages say 2021.  ' + SAME]),
  'NetLab': ('NetLab_beta_ver01', 'NetLab_beta_ver02', [
    ('// NETLAB - beta ver01\n', '// NETLAB - beta ver02\n', 1, 'the title line'),
    ('//   - THE CAB (Handbook of Forensic Statistics, 2020, Chapter 8, by', '//   - THE CAB (Handbook of Forensic Statistics, 2021, Chapter 8, by', 1, 'the header'),
    ('//   (2020), Chapter 8, Example 8.1, Tables 8.5', '//   (2021), Chapter 8, Example 8.1, Tables 8.5', 1, 'a comment'),
    ('nwLn("Tables page (Handbook of Forensic Statistics, 2020, Chapter 8,"', 'nwLn("Tables page (Handbook of Forensic Statistics, 2021, Chapter 8,"', 1, 'a help page'),
    ('nwLn("science.  Handbook of Forensic Statistics (2020), Chapter 8,"', 'nwLn("science.  Handbook of Forensic Statistics (2021), Chapter 8,"', 1, 'the help page of sources'),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, nwGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, nwGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver02 (1 Dec 2026): Round 44: THE HANDBOOK\'S YEAR.  ' + YEAR[0]] + YEAR[1:] + [
      'Two help pages say 2021.  ' + SAME]),
  'ProfileLab': ('ProfileLab_beta_ver01', 'ProfileLab_beta_ver02', [
    ('// PROFILELAB - beta ver01\n', '// PROFILELAB - beta ver02\n', 1, 'the title line'),
    ("//   13.8), and the Handbook of Forensic Statistics' (2020, Chapter", "//   13.8), and the Handbook of Forensic Statistics' (2021, Chapter", 1, 'the header'),
    ('//     Aitken and Taroni 2004, Equations 13.6 to 13.8; Weir 2020,', '//     Aitken and Taroni 2004, Equations 13.6 to 13.8; Weir 2021,', 1, 'the header'),
    ('{"From 0 to 0.1; Weir (2020): 0.01 to 0.05"}', '{"From 0 to 0.1; Weir (2021): 0.01 to 0.05"}', 1, "the form for theta's help line"),
    ('// the Handbook of Forensic Statistics (2020, p. 331): 1 in a', '// the Handbook of Forensic Statistics (2021, p. 331): 1 in a', 1, 'a comment'),
    ('// about 18 million profiles in 2020 (Weir 2020, p. 255)', '// about 18 million profiles when Weir wrote (Weir 2021, p. 255)', 1, 'a comment'),
    ('pfLn("System; Weir, 2020).  ProfileLab lists all 20 of them."', 'pfLn("System; Weir, 2021).  ProfileLab lists all 20 of them."', 1, 'help page 1'),
    ('pfLn("use θ.  Weir (2020) suggests θ from 0.01 to 0.05, and with"', 'pfLn("use θ.  Weir (2021) suggests θ from 0.01 to 0.05, and with"', 1, 'a help page'),
    ('(Lucy, Section 15.2; Sjerps, 2020).  So a"', '(Lucy, Section 15.2; Sjerps, 2021).  So a"', 1, 'help page 7'),
    ('pfLn("in 2020 (Weir, 2020).", 196, pfBLUE);', 'pfLn("when Weir wrote (Weir, 2021).", 196, pfBLUE);', 1, 'help page 7'),
    ('pfLn("the Handbook of Forensic Statistics (2020).", 108, pfBLK);', 'pfLn("the Handbook of Forensic Statistics (2021).", 108, pfBLK);', 1, 'help page 8'),
    ("//      against a database the size of the FBI's in 2020 ----", "//      against a database the size of the FBI's when Weir wrote ----", 1, 'a comment'),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, pfGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, pfGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver02 (1 Dec 2026): Round 44: THE HANDBOOK\'S YEAR.  ' + YEAR[0]] + YEAR[1:] + [
      'Four help pages and the help line of the form for theta say 2021.  Help page 7 said that the FBI\'s database',
      'held about 18 million profiles "in 2020"; Weir\'s chapter (p. 255) says "There are currently 18 million',
      'profiles in NDIS", so help page 7 says "when Weir wrote" now.  ' + SAME]),
  'TippettLab': ('TippettLab_beta_ver01', 'TippettLab_beta_ver02', [
    ('// TIPPETTLAB - beta ver01\n', '// TIPPETTLAB - beta ver02\n', 1, 'the title line'),
    ('//   - THE TIPPETT PLOT (the Handbook of Forensic Statistics, 2020,', '//   - THE TIPPETT PLOT (the Handbook of Forensic Statistics, 2021,', 1, 'the header'),
    ('tpLn("and Taroni, Handbook of Forensic Statistics, 2020, p. 23)."', 'tpLn("and Taroni, Handbook of Forensic Statistics, 2021, p. 23)."', 1, 'a help page'),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, tpGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, tpGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver02 (1 Dec 2026): Round 44: THE HANDBOOK\'S YEAR.  ' + YEAR[0]] + YEAR[1:] + [
      'One help page says 2021.  ' + SAME]),
  'LineupLab': ('LineupLab_beta_ver01', 'LineupLab_beta_ver02', [
    ('// LINEUPLAB - beta ver01\n', '// LINEUPLAB - beta ver02\n', 1, 'the title line'),
    ('//   - THE STORY (Handbook of Forensic Statistics, 2020, Chapter 21, by', '//   - THE STORY (Handbook of Forensic Statistics, 2021, Chapter 21, by', 1, 'the header'),
    ('luLn("2020, Chapter 21, pp. 499 and 500).", 108, luBLK);', 'luLn("2021, Chapter 21, pp. 499 and 500).", 108, luBLK);', 1, 'a help page'),
    ('luLn("Forensic Statistics, 2020, Chapter 21.", 152, luBLUE);', 'luLn("Forensic Statistics, 2021, Chapter 21.", 152, luBLUE);', 1, 'the help page of sources'),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, luGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, luGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver02 (1 Dec 2026): Round 44: THE HANDBOOK\'S YEAR.  ' + YEAR[0]] + YEAR[1:] + [
      'Two help pages say 2021.  ' + SAME]),
  'IDLab': ('IDLab_beta_ver01', 'IDLab_beta_ver02', [
    ('// IDLAB - beta ver01\n', '// IDLAB - beta ver02\n', 1, 'the title line'),
    ('    // ---- the two curves: him (magenta), someone else (blue) ----\n',
     '    // ---- the two curves: him (blue), someone else (magenta), the colors\n'
     '    //      of Hp and Hd in LRLab, GlassLab and TippettLab ----\n', 1, 'the stature page'),
    ('      IF spI > 0 THEN LINE_P(G1, spPx, spPy, spX, spY, idMAG); END;', '      IF spI > 0 THEN LINE_P(G1, spPx, spPy, spX, spY, idBLUE); END;', 1, 'the curve if him'),
    ('      IF spI > 0 THEN LINE_P(G1, spQx, spQy, spX, spY, idBLUE); END;', '      IF spI > 0 THEN LINE_P(G1, spQx, spQy, spX, spY, idMAG); END;', 1, 'the curve if someone else'),
    ('    idDisc(spX, 150 - ROUND(120 * spD(1) / spTop, 0), 3, idMAG);\n    idDisc(spX, 150 - ROUND(120 * spD(2) / spTop, 0), 3, idBLUE);',
     '    idDisc(spX, 150 - ROUND(120 * spD(1) / spTop, 0), 3, idBLUE);\n    idDisc(spX, 150 - ROUND(120 * spD(2) / spTop, 0), 3, idMAG);', 1, 'the two dots'),
    ('    TEXTOUT_P("if him (1,829 mm tall)", G1, 44, 26, 1, idMAG, 120);\n    TEXTOUT_P("if someone else", G1, 44, 39, 1, idBLUE, 120);',
     '    TEXTOUT_P("if him (1,829 mm tall)", G1, 44, 26, 1, idBLUE, 120);\n    TEXTOUT_P("if someone else", G1, 44, 39, 1, idMAG, 120);', 1, 'the two labels'),
    ('TEXTOUT_P("beta ver01", G1, 244, 14, 1, idGRAY, 64);', 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, idGRAY, 64);', 1, 'the opening page'),
  ], ['beta ver02 (1 Dec 2026): Round 44: ONE COLOR FOR EACH SIDE.  LRLab, GlassLab and TippettLab draw the',
      'prosecution\'s side (Hp, the same source) in blue and the defense\'s side (Hd, a different source) in magenta,',
      'and the stature page drew "if him" in magenta and "if someone else" in blue, the other way round, so that a',
      'student who read the second volume\'s Chapter 2 (LRLab) and then its Chapter 5 (IDLab) met the colors swapped',
      '(round 44, found while that text was written).  The curve, the dot and the label for "if him" are blue now,',
      'and those for "if someone else" magenta.  ' + SAME]),
}


def make(name, s):
    old, new, reps, ent = PROGRAMS[name]
    for a, b, n, what in reps:
        c = s.count(a)
        if c != n:
            raise SystemExit('BUILD STOPPED: %s, %s: %d matches (wanted %d): %r' % (name, what, c, n, a[:70]))
        s = s.replace(a, b)
    # the header's entry goes before the line of = that closes the header (the first after "// beta ver")
    i = s.rindex('\n// beta ver', 0, s.index('\nEXPORT '))
    j = s.index('// ====', i)
    return s[:j] + entry(ent) + s[j:]


if __name__ == '__main__':
    check = '--check' in sys.argv
    bad = 0
    for name, (old, new, reps, ent) in PROGRAMS.items():
        s = make(name, old_source(old))
        p = os.path.join(ROOT, 'candidates', new + '.txt')
        if check:
            # round 72: the files are in programs/; one that a later version replaced is read from git (commit 6e43596)
            q = os.path.join(ROOT, 'programs', new + '.txt')
            now = io.open(q, encoding='utf-8', newline='').read() if os.path.exists(q) else subprocess.run(
                ['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/%s.txt' % new], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
            same = now == s
            bad += not same
            print('%-11s %s %s' % (name, new, 'SAME' if same else 'DIFFERS'))
        else:
            io.open(p, 'w', encoding='utf-8', newline='').write(s)
            for q in (os.path.join(ROOT, 'candidates', old + '.txt'), os.path.join(ROOT, 'candidates', old + '_checked.zip')):
                if os.path.exists(q):
                    os.remove(q)
            print('%-11s %s written, %d lines; %s removed' % (name, new, s.count('\n'), old))
    sys.exit(1 if bad else 0)
