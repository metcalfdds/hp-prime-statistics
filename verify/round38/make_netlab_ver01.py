#!/usr/bin/env python3
"""Build candidates/NetLab_beta_ver01.txt from NetLab_template.txt (round 38, 30 Nov 2026).

Three places of the template are filled here:
  @@HELPERS@@  the small routines that write numbers as text and wait for a key, taken word for word from GlassLab
               beta ver01 (verify/round35/GlassLab_template.txt, the routines that the calculator has run in GlassLab's,
               TippettLab's and LineupLab's tours), with their prefix gl changed to nw, the routines NetLab does not use
               left out, and two comments that named GlassLab's own things made NetLab's.  The verify script checks that
               each helper is GlassLab's but for those changes.
  @@NETS@@     nwNet(n), which sets the two networks, written from networks.json, the record of the sources' tables, so
               that no number of a table is typed by hand (Lessons Learned rule 31).
  @@T13@@      nwTab13(), the eight rows of Table 13.8, from the same record.
  @@HELP@@     nwHelp(), the eight help pages, written from the paragraphs below: each paragraph is wrapped at the width
               of a page's line (296 pixels of font 1, at the glyph widths that GlyphProbe measured on the Virtual
               Calculator), a "~" between two words keeps them on one line and is drawn as a space, and the build stops
               if a page's lines would reach the footer or a title would not fit.
"""
import os, re, json
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'candidates', 'NetLab_beta_ver01.txt')
GLASS = os.path.join(REPO, 'verify', 'round35', 'GlassLab_template.txt')
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
REC = json.load(open(os.path.join(HERE, 'networks.json'), encoding='utf-8'))

KEEP = ['glCm', 'glF', 'glK', 'glEV', 'glT', 'glTW', 'glPct', 'glPl', 'glDrain', 'glAfter', 'glWaitAny', 'glMsg']
COMMENTS = [
    ('// A share as a percent with one decimal, "85.6%", for the page of\n// errors.',
     '// A chance as a percent with one decimal, "85.6%", for the boxes\n// and the pages.'),
    ('// A count\'s noun is singular for 1: "1 element", "3 elements".',
     '// A count\'s noun is singular for 1: "1 row", "3 rows".'),
]
TIMES, MINUS = chr(215), chr(8722)


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[font - 1] for c in text)


def units(text):
    """the helper section split into (name, text) units: a routine with the comment lines just above it, or a
    banner of section; name is None for a banner"""
    lines = text.split('\n')
    out, cur, i = [], [], 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r'^(gl[A-Za-z0-9]*)\(', l)
        if m:
            body = [l]; i += 1
            while lines[i] != 'END;':
                body.append(lines[i]); i += 1
            body.append('END;'); i += 1
            out.append((m.group(1), '\n'.join(cur + body))); cur = []
            continue
        if l.strip() == '':
            if cur and all(c.startswith('// ----') or c.startswith('// SMALL') or c.startswith('// WAITING') for c in cur):
                out.append((None, '\n'.join(cur))); cur = []
            elif cur:
                cur.append(l)
            i += 1
            continue
        cur.append(l); i += 1
    return out


def helpers():
    g = open(GLASS, encoding='utf-8').read().split('\n')
    start = g.index('// SMALL HELPERS: numbers as text') - 1
    end = start + g[start:].index('glMsg(msS)')
    end = end + g[end:].index('END;') + 1
    us = units('\n'.join(g[start:end]))
    names = [n for n, _ in us if n]
    missing = [k for k in KEEP if k not in names]
    if missing:
        raise SystemExit('not in GlassLab: %s' % missing)
    parts = []
    for n, u in us:
        if n is None or n in KEEP:
            parts.append(u)
    t = '\n\n'.join(parts)
    t = re.sub(r'\bgl([A-Z])', r'nw\1', t)
    for old, new in COMMENTS:
        if t.count(old) != 1:
            raise SystemExit('comment not found once: %r' % old[:50])
        t = t.replace(old, new)
    if re.search(r'\bgl[A-Z]', t):
        raise SystemExit('a gl name is left')
    return t


def lit(fr):
    """a fraction whose decimal ends, as a PPL number written out in full (no float on the way)"""
    fr = Fr(fr)
    if fr == 0: return '0'
    if fr.denominator == 1: return str(fr.numerator)
    d = fr.denominator; k = 0
    while d % 10 == 0 or d % 2 == 0 or d % 5 == 0:
        if d % 10 == 0: d //= 10
        elif d % 2 == 0: d //= 2
        else: d //= 5
        k += 1
    if d != 1: raise SystemExit('no end as a decimal: %s' % fr)
    for n in range(1, 40):
        v = fr * 10 ** n
        if v.denominator == 1:
            s = str(v.numerator).rjust(n + 1, '0')
            return s[:-n] + '.' + s[-n:]
    raise SystemExit('too long: %s' % fr)


def q(s):
    if '"' in s: raise SystemExit('a quotation mark in %r' % s)
    return '"' + s + '"'


def plist(v):
    return '{' + ', '.join(v) + '}'


def commas(s):
    """the book's '2 000 000 000' with the fleet's commas"""
    s = s.replace(' ', '')
    if '.' in s: return s
    return '{:,}'.format(int(s))


def nets():
    L = []
    c, d = REC['cab'], REC['dna']
    L.append('// nwNet(n) sets network n, from verify/round38/networks.json (each table names its page there):')
    L.append('// 1, the hit-and-run cab: Dawid and Mortera, Handbook of Forensic Statistics')
    L.append('//   (2020), Chapter 8, Example 8.1, Tables 8.5 (p. 173), 8.6 (p. 174), 8.2')
    L.append('//   (p. 169) and 8.4 (p. 172); the question is whether the cab was blue;')
    L.append('// 2, a reported DNA match: Aitken and Taroni (2004), 13.11 and 14.5; its')
    L.append('//   tables come from a row of Table 13.8 (p. 426), row 2 to begin with, and')
    L.append('//   the question is whether the suspect is the source of the stain.')
    L.append('nwNet(ntN)')
    L.append('BEGIN')
    for n, R in ((1, c), (2, d)):
        B = R['boxes']
        L.append('  IF ntN == %d THEN' % n)
        L.append('    nwNb := %d;' % len(B))
        L.append('    nwNm := %s;' % plist([q(b['name']) for b in B]))
        L.append('    nwCol := %s;' % plist([q(b['col']) for b in B]))
        L.append('    nwSa := %s;' % plist([q(b['states'][0]) for b in B]))
        L.append('    nwSb := %s;' % plist([q(b['states'][1]) for b in B]))
        L.append('    nwUp := %s;' % plist([str(b['up']) for b in B]))
        if n == 1:
            L.append('    nwTa := %s;' % plist([lit(b['a']) for b in B]))
            L.append('    nwTb := %s;' % plist([lit(b['b'] or 0) for b in B]))
        L.append('    nwHa := %s;' % plist([q(b['help'][0]) for b in B]))
        L.append('    nwHb := %s;' % plist([q(b['help'][1] if len(b['help']) > 1 else '') for b in B]))
        L.append('    nwBx := %s; nwBy := %s;' % (plist([str(b['x']) for b in B]), plist([str(b['y']) for b in B])))
        L.append('    nwAr := %s;' % plist([plist([str(v) for v in a]) for a in R['arrows']]))
        L.append('    nwQb := %d; nwQs := %d; nwQq := %s;' % (R['question']['box'], R['question']['state'], q(R['question']['text'])))
        L.append('    nwTtl := %s; nwSrc := %s;' % (q(R['title']), q(R['short'])))
        if n == 1:
            L.append('    nwRow := 0;')
        else:
            L.append('    nwSet13(%d);' % d['start_row'])
        L.append('  END;')
    L.append('  nwNt := ntN;')
    L.append('  nwStart();')
    L.append('END;')
    # the DNA record's tables are those of its starting row
    t = d['table13_8_p426'][d['start_row'] - 1]
    B = d['boxes']
    if not (Fr(B[0]['a']) == Fr(t['odds'][0], sum(t['odds'])) and Fr(B[1]['a']) == 1 and Fr(B[1]['b']) == Fr(t['rmp'])
            and Fr(B[2]['a']) == 1 and Fr(B[2]['b']) == Fr(t['fpp'])):
        raise SystemExit('the DNA boxes do not hold their starting row')
    return '\n'.join(L)


# ---- the help pages: (title, [(colour, paragraph), ...]) ----
X = '\u00d7'
HELP = [
    ('Boxes and arrows', [
        ('nwBLK', 'A Bayesian network is a picture of a problem in which some things are not known for sure. Each box '
                  'stands for one of them, with its two possible states, such as the color of a cab, white or blue. An '
                  'arrow from one box to another means that the first one influences the second: the cab\'s color '
                  'influences what an eyewitness says.'),
        ('nwBLUE', 'Each box holds a table of chances. A box with no arrow into it has a chance for each of its states. A box '
                   'with an arrow into it has a chance for each of its states for each state of the box that the arrow '
                   'comes from, which is what "given" means on the Tables page (Handbook of Forensic Statistics, 2020, '
                   'Chapter 8, by Dawid and Mortera, pp. 168 and 169).'),
        ('nwMAG', 'When something is known, NetLab works out every box again.')]),
    ('The hit-and-run cab', [
        ('nwBLK', 'At night, a cab was in a hit-and-run accident. In the city, 62% of the cabs are white and 38% are blue. An '
                  'elderly eyewitness says that the cab was blue. Tested in the same conditions, the witness named a white '
                  'cab correctly 80% of the time and a blue cab correctly 70% of the time (Handbook, p. 168).'),
        ('nwBLUE', 'A flake of blue paint from the cab was found at the scene. White cabs have some blue paint and blue cabs '
                   'some white paint, so the flake is blue for 10% of the white cabs and for 90% of the blue ones (p. 172).'),
        ('nwMAG', 'Two fleets own the cabs: the fleet called WHITE has 80% of them and the fleet called BLUE has 20%, and 70% '
                  'of each fleet\'s cabs are the fleet\'s own color (pp. 173 and 174). So 0.8~' + X + '~0.7~+~0.2~' + X +
                  '~0.3~=~0.62 of the cabs are white.')]),
    ('How to use NetLab', [
        ('nwBLK', 'Tap a state in a box, such as blue, to say that it is known. The band at the top of the box turns green, '
                  'and every other box shows its new chances. Tap the same state again to forget it. Forget, the first soft '
                  'key, forgets everything.'),
        ('nwBLUE', 'With the keys: Left and Right choose a box, which then has a red frame. Up makes its upper state known and '
                   'Down its lower state, and the same key again forgets it.'),
        ('nwMAG', 'Each bar shows a chance now. Its short dark line shows the chance before anything was known, so that you '
                  'can see how far the chance has moved.'),
        ('nwGRN', 'Under the network, the question (was the cab blue?) gets its chance before and now, its odds now, and the '
                  'likelihood ratio (LR) of all that is known. Page 4 explains odds and the LR.')]),
    ('Odds and the LR', [
        ('nwBLK', 'Odds compare the chances of two states: 75% and 25% are odds of 3 to 1. The likelihood ratio '
                  '(LR) of a piece of evidence is its chance if the cab was blue divided by its chance if the cab was '
                  'white; for the witness who says blue, the LR is 0.7~/~0.2~=~3.5 (Handbook, p. 171).'),
        ('nwBLUE', 'Bayes\' theorem says that the odds after the evidence are the odds before the evidence times the evidence\'s LR. Before the '
                   'witness spoke, the odds that the cab was blue were 0.38~/~0.62~=~0.6129 to 1, which NetLab writes '
                   'as 1 to 1.6316; times 3.5 they are 2.1452 to 1, a chance of 2.1452~/~3.1452~=~68.2% '
                   '(Figure 8.3, p. 170).'),
        ('nwMAG', 'An LR below 1 makes a state less likely: if the witness says white, the LR for blue is '
                  '0.3~/~0.8~=~0.375.')]),
    ('Two pieces, and a chain', [
        ('nwBLK', 'Given the cab\'s color, what the witness says and the color of the flake do not depend on each other, and '
                  'so no arrow joins their boxes (p. 172). So their LRs multiply: 3.5~' + X + '~9~=~31.5, and the chance that '
                  'the cab was blue rises to 95.08%, as in the Handbook\'s Figures 8.6 and 8.8 (pp. 173 and 175).'),
        ('nwBLUE', 'The fleet comes before the cab\'s color in a chain, and the witness and the flake depend on the fleet '
                   'only through the color. With both pieces of evidence known, the fleet WHITE has a chance of 64.50% '
                   '(Figure 8.8, p. 175; the text on p. 174 rounds that chance to 65%).'),
        ('nwMAG', 'Steps shows the question\'s chance after each piece, in the order in which you made them known, with '
                  'each piece\'s LR; in this network a piece has the same LR in any order.')]),
    ('The chance before', [
        ('nwBLK', 'The LR of the witness, 3.5, is made only of the witness\'s own chances, which stay the same from one city '
                  'to another, while the chance after the evidence depends on the chance before the evidence as well (Handbook, p. '
                  '171). Set the fleet WHITE to 0.5 with Tables: each color then has a chance of 0.5, as in the Handbook\'s '
                  'Table 8.3, and the witness\'s blue gives 77.8% (the Handbook\'s 0.78) instead of 68.2%.'),
        ('nwBLUE', 'A network of two boxes, such as the cab and the witness, is Bayes\' theorem itself (Lucy, 2005, section '
                   '17.1). A network is most useful when there are more boxes, because it keeps track of how each piece of '
                   'evidence bears on each of them.')]),
    ('A reported DNA match', [
        ('nwBLK', 'A laboratory reports that the DNA profile of a stain from a crime scene matches the suspect\'s profile. '
                  'If the suspect is not the stain\'s source, two things can still give that report: someone else with the '
                  'same profile, which happens with the random match probability (RMP), or a mistake in the laboratory, '
                  'which happens with the false positive probability (FPP); Aitken and Taroni (2004, pp. 424 to 426) '
                  'explain both.'),
        ('nwBLUE', 'The network is a chain: the stain\'s source, then whether the profiles match, then the report (their '
                   'Figure 14.6, p. 443). The LR of a reported match is 1~/~[RMP~+~FPP~' + X + '~(1~\u2212~RMP)] (p. 426).'),
        ('nwMAG', 'Once the profiles are known, the report adds nothing more, because the profiles stand between the report '
                  'and the source: tap Profiles match, then Match reported, and look at Steps.')]),
    ('Table 13.8', [
        ('nwBLK', 'Aitken and Taroni\'s Table 13.8 (p. 426), taken from Thompson, Taroni and Aitken (2003), gives the odds '
                  'after a reported match for two odds before, two RMPs and two FPPs. With odds before of 2 to 1 and an RMP '
                  'of 1 in 1,000,000,000, the odds after are 2,000,000,000 to 1 if the laboratory makes no mistakes, but only '
                  'about 20,000 to 1 with an FPP of 1 in 10,000.'),
        ('nwBLUE', 'So a tiny RMP does not help when mistakes in the laboratory are more common, because the LR can never be '
                   'larger than 1~/~FPP.'),
        ('nwMAG', 'Menu has the table\'s eight rows: each row sets the DNA network\'s tables and says that a match was '
                  'reported, and the page shows the odds that the book prints beside NetLab\'s own.')]),
    ('Every number, and pages', [
        ('nwBLK', 'NetLab works the chances out by adding up rows. Each row is one combination of states, one state for '
                  'each box, and its chance is the product of one number from each box\'s table (the~chain~rule; Aitken '
                  'and Taroni, p. 434). The rows that disagree with what is known drop out, and each state\'s chance is the '
                  'sum of its rows divided by the sum of all the rows that are left.'),
        ('nwBLUE', 'Steps: the question\'s chance after each piece of evidence. Tables: the table of chances of each box; tap '
                   'a table to type its numbers. Every: each row and each sum. Menu: the other network, a row of Table '
                   '13.8, help, and Quit.'),
        ('nwGRAY', 'NW_VALS keeps the numbers on the screen in Home when NetLab ends.')]),
    ('Sources', [
        ('nwBLK', 'Dawid, A. P., and Mortera, J. Bayesian networks in forensic science. Handbook of Forensic Statistics '
                  '(2020), Chapter 8, pp. 165 to 197.'),
        ('nwBLK', 'Aitken, C. G. G., and Taroni, F. Statistics and the Evaluation of Evidence for Forensic Scientists, 2nd '
                  'edition, 2004: section 13.11 and Chapter 14.'),
        ('nwBLK', 'Thompson, W. C., Taroni, F., and Aitken, C. G. G. How the probability of a false positive affects the '
                  'value of DNA evidence. Journal of Forensic Sciences 48, 2003, pp. 47 to 54.'),
        ('nwBLK', 'Lucy, D. Introduction to Statistics for Forensic Scientists, 2005, section 17.1.'),
        ('nwRED', 'A teaching aid, not validated for forensic or legal use.')]),
]
LINE_W, Y0, STEP, GAP, YMAX = 296, 30, 13, 5, 203


def wrap(par):
    """the paragraph's lines at LINE_W pixels: words split at spaces, two spaces after a sentence kept, a '~' kept
    between two words and drawn as a space"""
    # a page, a figure, a table, a chapter or a section stays on one line with its number
    par = re.sub(r'\b(pp?\.|Chapter|Figures?|Table|section|row) (\d)', r'\1~\2', par)
    words = par.split(' ')
    lines, cur = [], ''
    for w in words:
        if w == '':
            continue
        sep = '' if not cur else ('  ' if cur.endswith(('.', '?')) and not re.search(r'(\bp|\bpp|Ch|\b[A-Z])\.$', cur)
                                  and not w[:1].isdigit() else ' ')
        cand = cur + sep + w
        if px(cand.replace('~', ' ')) <= LINE_W:
            cur = cand
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return [l.replace('~', ' ') for l in lines]


def ppl_str(s):
    """a PPL string, with the times sign, the minus sign and the quotation mark built (CHAR(215), nwMn, nwQt), so that
    the code stays ASCII and no string holds a quotation mark"""
    parts = re.split('([%s%s"])' % (TIMES, MINUS), s)
    out = []
    for p in parts:
        if p == TIMES: out.append('CHAR(215)')
        elif p == MINUS: out.append('nwMn')
        elif p == '"': out.append('nwQt')
        elif p: out.append(q(p))
    return ' + '.join(out)


def helppages():
    L = ['// ---- the help, %d pages, laid out by make_netlab_ver01.py ----' % len(HELP), 'nwHelp()', 'BEGIN', '  LOCAL hpK;']
    n = len(HELP)
    for i, (title, pars) in enumerate(HELP, 1):
        t = 'NetLab help %d/%d: %s' % (i, n, title)
        if px(t, 2) > LINE_W:
            raise SystemExit('title too wide (%d px): %s' % (px(t, 2), t))
        L.append('  // ---- %d ----' % i)
        L.append('  nwPage(%s, nwBLUE, %s);' % (q(t), 'nwLBLU' if i == 1 else 'nwWHT'))
        y = Y0
        for j, (col, par) in enumerate(pars):
            if j > 0: y += GAP
            for line in wrap(par):
                if y > YMAX:
                    raise SystemExit('help %d runs to y = %d: %s' % (i, y, line))
                L.append('  nwLn(%s, %d, %s);' % (ppl_str(line), y, col))
                y += STEP
        if i < n:
            L.append('  hpK := nwPgEnd("%d/%d, tap or key = next page, Esc = back");' % (i, n))
            L.append('  IF hpK == 4 THEN RETURN 0; END;')
        else:
            L.append('  nwPgEnd("%d/%d, tap or key = back to the network");' % (i, n))
    L.append('  RETURN 0;')
    L.append('END;')
    return '\n'.join(L)


def t13():
    """nwTab13(), which sets the eight rows of Table 13.8 (p. 426) from networks.json"""
    d = REC['dna']
    rows = [plist([str(t['odds'][0]), str(t['odds'][1]), lit(t['rmp']), lit(t['fpp']), q(commas(t['printed']))])
            for t in d['table13_8_p426']]
    L = ['// The eight rows of Aitken and Taroni\'s Table 13.8 (p. 426), from',
         '// verify/round38/networks.json: {the odds before, as two numbers; the',
         '// RMP; the FPP; the odds after a reported match that the book prints}.',
         'nwTab13()', 'BEGIN', '  nwT13 := {%s,' % rows[0]]
    for r_ in rows[1:-1]:
        L.append('    %s,' % r_)
    L.append('    %s};' % rows[-1])
    L.append('END;')
    return '\n'.join(L)


def build():
    t = open(os.path.join(HERE, 'NetLab_template.txt'), encoding='utf-8').read()
    for key, val in (('// ------------------------------------------------------------\n@@HELPERS@@', helpers()),
                     ('@@NETS@@', nets()), ('@@T13@@', t13()), ('@@HELP@@', helppages())):
        if t.count(key) != 1:
            raise SystemExit('%s appears %d times' % (key.split('\n')[-1], t.count(key)))
        t = t.replace(key, val)
    if '@@' in t:
        raise SystemExit('a placeholder is left: ' + t[t.index('@@') - 40:t.index('@@') + 40])
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    return OUT


if __name__ == '__main__':
    p = build()
    print('wrote', os.path.relpath(p, REPO), sum(1 for _ in open(p, encoding='utf-8')), 'lines')
