#!/usr/bin/env python3
"""labgen.py -- puts a lab program together (round 155, January 2027): the header, the fleet's helper routines under the program's own prefix, the program's own code, and
its pages of text, which are broken into lines by the widths of the calculator's letters as the Virtual Calculator draws them."""
import io, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'verify', 'round154'))
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
def px(t, f=1):
    for c in t:
        if str(ord(c)) not in GW: raise SystemExit('a letter that was not measured: %r in %r' % (c, t))
    return sum(GW[str(ord(c))][f - 1] for c in t)
def wrap(text, width, f=1):
    """lines of at most width pixels; ~ is a space that does not break; two spaces after a sentence stay"""
    w = re.split(r'( +)', text); L = ['']; 
    for i in range(0, len(w), 2):
        sep = w[i - 1] if i else ''; t = w[i]
        new = L[-1] + (sep if L[-1] else '') + t
        if L[-1] and px(new.replace('~', ' '), f) > width: L.append(t)
        else: L[-1] = new
    L = [l.replace('~', ' ') for l in L]
    if len(L) > 1 and len(L[-1].split()) == 1 and len(L[-2].split()) > 2:      # no word stands alone on the last line
        a, b = L[-2].rstrip().rsplit(' ', 1); L[-2], L[-1] = a.rstrip(), b + ('  ' if b[-1] in '.?!' and '  ' in text else ' ') + L[-1]
    for l in L:
        if px(l, f) > width: raise SystemExit('too wide: ' + l)
    return L
def q(s): return '"' + s.replace('"', "'") + '"'

def helpers(tag, want=('F2', 'Sg', 'TW', 'Mid', 'Rt', 'Pt', 'Pct')):
    """the helper routines, word for word those of OutbreakLab and FRatioLab beta ver01, under this program's prefix"""
    import make_fratiolab, make_outbreaklab                                      # the two builds of round 154 write the two programs again
    fr = make_fratiolab.build(); ob = make_outbreaklab.build()[0]
    a = fr.index('// ------------------------------------------------------------\n// SMALL HELPERS: numbers as text'); b = fr.index('// ------------------------------------------------------------\n// THE NUMBERS'); s = fr[a:b]
    sg = ob[ob.index('// A difference with its sign'):ob.index('// The width in pixels of a text in font 1')]; sg = re.sub(r'\bobF\(', 'fqF2(', sg); sg = re.sub(r'\bob(?=[A-Z])', 'fq', sg)
    i = s.index('// The width in pixels of a text in font 1'); s = s[:i] + sg + s[i:]
    s = re.sub(r'\bfq(?=[A-Z])', tag, s)
    for n in ('Sg', 'Mid', 'Rt', 'Pt', 'Pct', 'Busy'):
        if n not in want and n != 'Busy' or (n == 'Busy' and 'Busy' not in want):
            m = re.search(r'(?ms)(?:^//[^\n]*\n)+%s%s\(.*?^END;\n\n' % (tag, n), s); s = s[:m.start()] + s[m.end():]
    return s

def helpcode(tag, name, pages, pitch=13, gap=5, top=30, low=208):
    """tagHlpPg(hgI): the pages of Help; a page is (title, fill, [(color, text), ...])"""
    n = len(pages); o = ['// Help page hgI; returns the key that ended it.', '%sHlpPg(hgI)' % tag, 'BEGIN']
    for i, (t, fill, pars) in enumerate(pages, 1):
        title = '%s help %d/%d: %s' % (name, i, n, t); assert px(title, 2) <= 296, title
        L = [[(c, l) for l in wrap(x, 298)] for c, x in pars]; k = sum(map(len, L)); p, g = pitch, gap
        while top + k * p + (len(L) - 1) * g - p > low - 1:
            if g > 3: g -= 1
            elif p > 11: p -= 1
            else: raise SystemExit('%s: %d lines do not fit' % (title, k))
        o += ['  IF hgI == %d THEN' % i, '    %sPage(%s, %sBLUE, %s);' % (tag, q(title), tag, fill)]; y = top
        for P in L:
            for c, l in P: o.append('    %sLn(%s, %d, %s);' % (tag, q(l), y, c)); y += p
            y += g
        o.append('  END;')
    o += ['  RETURN %sPgEnd("Page " + STRING(hgI, 2, 0) + " of %d.  Arrow keys turn the page.  Press Esc to go back.");' % (tag, n), 'END;', '']
    return '\n'.join(o) + '\n'

def note(tag, title, text, foot):
    """tagFrNote(...) with the text broken into lines of font 2"""
    assert px(title, 3) <= 298 and px(foot, 2) <= 298, (title, foot)
    L = [l for par in text for l in (wrap(par, 298, 2) if par else [''])]; assert len(L) <= 10, L
    return '%sFrNote(%s, {%s}, %s)' % (tag, q(title), (',\n    ').join(q(l) for l in L), q(foot))

def welcome(tag, name, pars, ver='01'):
    """the opening page: pars are (font, color, text); the warning and the last line are the fleet's"""
    o = ['// The opening page.', '%sWelcome()' % tag, 'BEGIN', '  DIMGROB_P(G1, 320, 240, %sWHT);' % tag, '  RECT_P(G1, 4, 4, 315, 235, %sORNG, %sLORG);' % (tag, tag),
         '  TEXTOUT_P(%s, G1, 14, 10, 3, %sBLUE, 230);' % (q(name), tag), '  TEXTOUT_P("beta ver%s", G1, 244, 14, 1, %sGRAY, 64);' % (ver, tag)]
    L = [(f, c, wrap(x, 298, f)) for f, c, x in pars]; h = {1: 13, 2: 16}; tot = sum(h[f] * len(l) for f, _, l in L); room = 189 - 34; g = min(7, (room - tot) // max(1, len(L) - 1)); assert g >= 2, ('the opening page is too full', tot, room)
    y = 34
    for f, c, ls in L:
        for l in ls: o.append('  TEXTOUT_P(%s, G1, 14, %d, %d, %s, 298);' % (q(l), y, f, c)); y += h[f]
        y += g
    o += ['  TEXTOUT_P("Teaching aid only. Not validated for clinical, forensic, or legal use.", G1, 10, 192, 1, %sRED, 304);' % tag,
          '  TEXTOUT_P("Press any key or tap the screen to start.", G1, 14, 211, 2, %sFOOT, 298);' % tag, '  BLIT_P(G0, 0, 0, G1);', '  %sWaitAny();' % tag, 'END;', '']
    return '\n'.join(o) + '\n'

HEAD = '''#pragma mode( separator(.,;) integer(h32) )

// ============================================================
// %(up)s - beta ver%(ver)s
%(what)s
// ============================================================
// Author: Roger D. Metcalf, 2027.
// Written with AI assistance. The concept, direction, decisions, and all
// hardware testing are Roger D. Metcalf's; the code, drafting, and
// source-checking were done with Claude Opus 5.6 (Anthropic),
// January 2027.
//
// FREE FOR EDUCATIONAL AND PERSONAL USE.  Keep this header with
//   the file and credit the author if you pass it on.  Not for
//   sale or commercial redistribution.  Provided as is, with no
//   warranty: check any result you intend to rely on.
// DISCLAIMER: a teaching and demonstration aid. Not validated for
//   forensic, clinical, or legal use; do not rely on its results
//   for legal purposes.
//
// Firmware: written for the 2026-09-09 firmware (2.4.2).  This
//   version was Checked and run on the Virtual Calculator in
//   January 2027.  It has not run on a real HP Prime yet.
//
%(more)s%(news)s
// ============================================================

'''
def comment(text, w=70):
    """paragraphs as comment lines; a line that begins with | is kept as it is"""
    import textwrap; o = []
    for par in text.strip('\n').split('\n\n'):
        if o: o.append('//')
        for l in par.split('\n'):
            if l.startswith('|'): o.append(('// ' + l[1:]).rstrip())
            else:
                ind = re.match(r' *', l).group(0); o += ['// ' + x for x in textwrap.wrap(l.strip(), w, initial_indent=ind, subsequent_indent=ind + '  ', break_long_words=False, break_on_hyphens=False)]
    return '\n'.join(o)
def header(name, what, more, ver='01', news=''): return HEAD % dict(up=name.upper(), ver=ver, what=comment(what), more=comment(more), news='\n//\n' + comment(news) if news else '')

def common(tag, name, npages, hp, seedline, seedmsg, new):
    """Help, the seed, and the start of the random numbers"""
    return '''// Help opens at page hpP, the one about the page in sight.
@Help(hpP)
BEGIN
  LOCAL hpK;
  IF hpP == 1 THEN IF @FrHelp() == 4 THEN RETURN 0; END; END;
  WHILE hpP >= 1 AND hpP <= %d DO
    hpK := @HlpPg(hpP);
    IF hpK == 4 THEN RETURN 0; END;
    IF hpK == 7 THEN hpP := MAX(1, hpP - 1); ELSE hpP := hpP + 1; END;
  END;
  RETURN 0;
END;

// The help page about the page in sight.
@Hp()
BEGIN
  LOCAL hqL;
  hqL := {%s};
  RETURN hqL(@Pg);
END;

''' .replace('@', tag) % (npages, ', '.join(map(str, hp))) + ('' if not seedline else '''// Sets the random numbers from the seed.
@Start()
BEGIN
  @SdOK := 1;
  IF @Seed > 0 THEN
    IFERR RANDSEED(@Seed); THEN @SdOK := 0; END;
  ELSE
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN @SdOK := 1; END;
  END;
END;

// The seed.  Cancel changes nothing.
@Set()
BEGIN
  LOCAL seGo, seS, seOK;
  seS := @Seed;
  seGo := 0;
  WHILE seGo == 0 DO
    seOK := INPUT({{seS,[0]}}, "Settings", {"Seed:"}, {%s});
    @After();
    IF seOK == 0 THEN RETURN 0; END;
    IF seS < 0 OR seS > 9999 OR FP(seS) <> 0 THEN
      @Msg("The seed must be a whole number from 0 to 9,999, so nothing was changed.");
    ELSE
      seGo := 1;
    END;
  END;
  @Seed := seS;
  @Start();
  IF @SdOK == 0 THEN @Msg(%s); END;
%s  RETURN 1;
END;

'''.replace('@', tag) % (q(seedline), q(seedmsg), new))
COLORS = '''  // ---- house colours ----
  @BLUE := #003CC8h; @MAG := #B400B4h; @RED := #FF0000h;
  @GRN := #008C3Ch; @ORNG := #C83C00h; @GRAY := #5A5A5Ah;
  @FOOT := #1E90FFh; @GRID := #D2D7E1h; @WHT := #FFFFFFh;
  @BLK := #000000h; @LBLU := #DCE6FFh; @LORG := #FFF0DCh;
  // ---- the minus sign that STRING writes ----
  @Mn := CHAR(8722);
  @TX := -1; @TY := -1;
'''
COLDECL = '''// ---- the house colours, and the minus sign that STRING writes ----
LOCAL @BLUE, @MAG, @RED, @GRN, @ORNG, @GRAY;
LOCAL @FOOT, @GRID, @WHT, @BLK, @LBLU, @LORG;
LOCAL @Mn;
'''
