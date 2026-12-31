#!/usr/bin/env python3
"""build.py [--dry]: round 153 (31 December 2026).  CICatcher says "batting average" where it said "promise".

Roger, 31 December 2026, when he was asked whether the batting average wording should go into CICatcher in place of
"Promise" while the programs are held: "Yes change Disparity Lab footer and CICatcher wording".  The wording is the
project's decision of 25 December 2026 (the shared log): "Use "batting average" throughout the series in place of
"promise" when explaining confidence levels."  The line under the chart is the one that the slides of the CICatcher
lesson already show: "Batting average: in the long run, about 95 hits (blue) in 100."

A blue line is a hit and a red line is a miss, so the screens that said "caught" say "hit" or "captured", and Help says
that an interval captures the true value.  No calculation and no key changes.

The line that comes back to Home says "47 of 50 lines were hits".  "47 of 50 captured the true value" would need six
lines in the box in which the Program Catalog shows it, and that box shows five (the last lines of this script count it).

The program is built from the version that main held when the round began (taken from git at BASE), so a second run
gives the same file.  Every replacement names the exact text that it replaces, and that text must stand exactly once.
Every new text that a screen draws is measured in the calculator's letter widths (verify/round11/glyph_widths_vc.json)
with its widest numbers, and the run stops when one does not fit its place.  What the Program Catalog shows of the line
that the program returns is counted with tools/msgbox_fit_v1.py.

--dry writes nothing.  built.json: the file and its version.  lines.json: every screen text as it was and as it is."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'round133')); sys.path.insert(0, os.path.join(REPO, 'tools'))
import fr                                               # tw: the pixel width of a text
import msgbox_fit_v1 as box

BASE = '299cedd'                                        # main after pull request 198: the version this round starts from
OLD = 'programs/CICatcher_beta_ver09.txt'; NEW = 'programs/CICatcher_beta_ver10.txt'
OLDV, NEWV, DAY = 'beta ver09', 'beta ver10', '31 Dec 2026'
DRY = '--dry' in sys.argv
MU, SG, XB, PH = '\u03bc', '\u03c3', 'x\u0305', 'p\u0302'

raw = subprocess.run(['git', '-C', REPO, 'show', BASE + ':' + OLD], capture_output=True, check=True).stdout.decode('utf-8')
crlf = '\r\n' in raw; t = raw.replace('\r\n', '\n'); done = []


def sub(old, new, what):
    "one exact replacement; what: 'screen', 'returned', 'code' or 'comment'"
    global t
    n = t.count(old)
    if n != 1: sys.exit('STOPPED: found %d times, wanted 1:\n%s' % (n, old))
    t = t.replace(old, new); done.append(dict(what=what, old=old, new=new))


# --- 1. the line under the chart ---------------------------------------------------------------------------------
sub('''    // beta ver03: what the level promises, in words
    IF cqL MOD 10 == 0 THEN pnTxt := STRING(cqL / 10, 2, 0) + " of 100"; ELSE pnTxt := STRING(cqL, 2, 0) + " of 1,000"; END;
    IF cqTol == 1 THEN pnD := "hold " + STRING(100 * cqTP, 2, 0) + " %"; ELSE pnD := "catch " + IFTE(cqType <= 2, cqMuS, "p"); END;
    // beta ver04: a proportion's three intervals keep the promise each in its own way
    pnS := "Promise: in the long run about " + pnTxt + " lines " + pnD + " (blue).";
    IF cqTol == 0 AND cqType == 3 THEN pnS := "Promise: about " + pnTxt + " lines " + pnD + "; Wald often catches fewer."; END;
    IF cqTol == 0 AND cqType == 4 THEN pnS := "Promise: about " + pnTxt + " lines " + pnD + ", on average over p."; END;
    IF cqTol == 0 AND cqType == 5 THEN pnS := "Promise: " + pnTxt + " lines " + pnD + ", or more (Exact)."; END;
''', '''    // the level is the method's batting average: a blue line is a hit, and a red line is a miss (beta ver10)
    IF cqL MOD 10 == 0 THEN pnTxt := STRING(cqL / 10, 2, 0); pnD := " in 100"; ELSE pnTxt := STRING(cqL, 2, 0); pnD := " in 1,000"; END;
    pnS := "Batting average: in the long run, about " + pnTxt + " hits (blue)" + pnD + ".";
    // each of a proportion's three intervals bats in its own way, and a tolerance interval's hit is another thing
    IF cqTol == 0 AND cqType == 3 THEN pnS := "Target batting average: " + pnTxt + " hits" + pnD + ", but Wald often falls short."; END;
    IF cqTol == 0 AND cqType == 4 THEN pnS := "Batting average: about " + pnTxt + " hits" + pnD + ", averaged over every p."; END;
    IF cqTol == 0 AND cqType == 5 THEN pnS := "Batting average: at least " + pnTxt + " hits (blue)" + pnD + ", whatever p is."; END;
    IF cqTol == 1 THEN pnS := "Batting average: about " + pnTxt + " hits" + pnD + ". A hit holds " + STRING(100 * cqTP, 2, 0) + " % or more."; END;
''', 'screen')

# --- 2. the first line of the screen, and the line of a sample that was tapped ------------------------------------
sub('dhS := IFTE(cqTol == 1, "", "caught ") + ', 'dhS := IFTE(cqTol == 1, "", "hits: ") + ', 'screen')
sub('pnTxt := pnTxt + ", caught";', 'pnTxt := pnTxt + ", a hit";', 'screen')

# --- 3. what the program returns to Home --------------------------------------------------------------------------
sub('" caught the truth (" + ', '" lines were hits (" + ', 'returned')

# --- 4. Help ------------------------------------------------------------------------------------------------------
sub('''    "The green line is the truth (" + cqMuS + " or p): the method never sees it. A",
    "blue line caught it (the interval contains it); a red line missed it.",
''', '''    "The green line is the true value (" + cqMuS + " or p). The method never",
    "sees it. A blue line captured it. A red line missed it.",
''', 'screen')
sub('''    "The 95 % is the proportion of intervals the METHOD catches in",
    "the long run, not a property of any one interval. Keep adding",
    "samples: the 'all' rate at the top of the screen settles near the",
    "confidence level.",
    "",
    "Any one interval either caught " + cqMuS + " or missed it.",
''', '''    "The 95 % is the METHOD's batting average: the proportion of its",
    "intervals that capture the true value in the long run. It is not a",
    "property of any one interval. Keep adding samples: the 'all' rate",
    "at the top of the screen is the batting average so far. It settles",
    "near the confidence level.",
    "",
    "Any one interval is a hit or a miss: it captured " + cqMuS + ", or it missed it.",
''', 'screen')
sub('''    "So say 'we are 95 % confident' -- meaning the method catches",
    "the truth 95 % of the time -- not 'a 95 % probability that " + cqMuS + " is",
    "in THIS interval'."},
    {hpN, hpY, hpY, hpM, hpM, hpM, hpM, hpM, hpR, hpR, hpR, hpR, hpR}, hpF);
''', '''    "So say 'we are 95 % confident' -- meaning the method captures",
    "the true value 95 % of the time -- not 'a 95 % probability that " + cqMuS,
    "is in THIS interval'."},
    {hpN, hpY, hpY, hpM, hpM, hpM, hpM, hpM, hpM, hpR, hpR, hpR, hpR, hpR}, hpF);
''', 'screen')
sub('''    "value, so EVERY line grows, red lines turn blue, and the",
    "proportion caught rises. 99 % catches more, but its longer lines",
''', '''    "value, so EVERY line grows, red lines turn blue, and the batting",
    "average rises. 99 % captures more, but its longer lines",
''', 'screen')
sub('"z with s at n = 10 would catch only 91.8 %."', '"z with s at n = 10 would capture only 91.8 %."', 'screen')
sub('''    "at p = 0.10, n = 20 Wald catches only 87.6 % (exact binomial; it",
    "claims 95 %).",
''', '''    "at p = 0.10, n = 20 Wald captures only 87.6 % (exact binomial;",
    "it claims 95 %).",
''', 'screen')
sub('''    "A count has only n + 1 possible values, so no interval can catch",
    "exactly 95 % at every p.",
''', '''    "A count has only n + 1 possible values, so no interval can",
    "capture exactly 95 % at every p.",
''', 'screen')
sub('"At p = 0.10, n = 20 it catches 98.9 % (Wilson 95.7 %, and"', '"At p = 0.10, n = 20 it captures 98.9 % (Wilson 95.7 %, and"', 'screen')
sub('"Wald 87.6 %); at 80 % or 90 % it still catches 95.7 %."', '"Wald 87.6 %); at 80 % or 90 % it still captures 95.7 %."', 'screen')
sub('''    "The level is the proportion of samples whose line holds its",
    (hpP + ": the 'all' rate at the top settles near it."),
''', '''    "The level is the batting average: the proportion of samples",
    ("whose line holds its " + hpP + ". The 'all' rate at the top settles near it."),
''', 'screen')
sub('"catches the truth 95 % of the time."', '"captures the true value 95 % of the time."', 'screen')
sub('"this interval caught it or it did not."', '"this interval captured it or it did not."', 'screen')

# --- 5. the comments that explain the program (the history of its versions stays as it was written) --------------
for old, new in (
    ('//   A confidence level is a promise about a METHOD.  This program\n', "//   A confidence level is a METHOD's batting average.  This program\n"),
    ('//   catch the truth.  At 95 % about 95 of every 100 do -- and any\n//   ONE interval either caught it or did not.',
     '//   capture the true value.  At 95 % about 95 of every 100 do -- and any\n//   ONE interval either captured it or did not.'),
    ('//   Green vertical line ...... the truth (mu, or p), which the', '//   Green vertical line ...... the true value (mu, or p), which the'),
    ('//                              caught the truth, RED = missed it.', '//                              captured the true value, RED = missed it.'),
    ('//   Header ................... "caught 47 of 50 (94.0 %), all 237:', '//   Header ................... "hits: 47 of 50 (94.0 %), all 237:'),
    ('//                              its interval, caught or missed', '//                              its interval, a hit or a miss'),
    ('//   Each interval is "caught" exactly when one number, its pivot,', '//   Each interval is a hit exactly when one number, its pivot,'),
    ('at which it catches the\n//   truth -- its "catch level"', 'at which it captures the\n//   true value -- its "catch level"'),
    ('//   CQ_HITS   how many caught the truth at the final level', '//   CQ_HITS   how many captured the true value at the final level'),
    ('//   CQ_COVER  CQ_HITS / CQ_TOTAL, the long-run catch rate\n', "//   CQ_COVER  CQ_HITS / CQ_TOTAL, the run's batting average\n"),
    ('// The truth the method is trying to catch.', '// The true value that the method is trying to capture.'),
    ('// How many of the visible intervals catch the truth now.', '// How many of the visible intervals capture the true value now.'),
    ('  // line 2: the promise (magenta, like the slider knob) and the\n', '  // line 2: the level (magenta, like the slider knob) and the\n'),
    ('  // interval visibly falls short of its promise\n', '  // interval visibly falls short of its level\n'),
    ("  // which a tolerance interval's catch rate does not depend on, and the\n", "  // which a tolerance interval's batting average does not depend on, and the\n"),
        ): sub(old, new, 'comment')

# --- 6. the version: the title line, the label on the first screen, and the note at the head ----------------------
sub('// CICATCHER - %s\n' % OLDV, '// CICATCHER - %s\n' % NEWV, 'code')
sub('TEXTOUT_P("%s", G1, 246, 14, 1, cqGRAY, 64);' % OLDV, 'TEXTOUT_P("%s", G1, 246, 14, 1, cqGRAY, 64);' % NEWV, 'code')
sub('  cqRIM := #A10BA9h;\n', '  cqRIM := #1CDA35h;\n', 'code')
sub('  cqMaxR := 10554281;\n', '  cqMaxR := 1890869;\n', 'code')
SAID = ('THE BATTING AVERAGE. The line under the chart said "Promise: in the long run about 95 of 100 lines catch \u03bc (blue)." It now gives the level '
        'as the method\'s batting average: "Batting average: in the long run, about 95 hits (blue) in 100.", and it says how Wald, Wilson, Exact, and a '
        'tolerance interval bat. A blue line is a hit, and a red line is a miss: the first line of the screen counts hits, a line that was tapped is '
        '"a hit" or is missed by so much, the line that comes back to Home says "lines were hits", and Help says that an interval captures the true value. '
        'The wording is the project\'s decision of 25 Dec 2026, and Roger said yes to it on 31 Dec 2026. No calculation and no key was changed.')
NOTE = []; cur = '// %s (%s): Round 153:' % (NEWV, DAY)
for w in SAID.split():
    if len(cur) + 1 + len(w) > 118: NOTE.append(cur); cur = '//   ' + w
    else: cur += ' ' + w
NOTE = '\n'.join(NOTE + [cur]) + '\n'
first = '// %s (' % OLDV; assert t.count(first) == 1
t = t.replace(first, NOTE + first)

# --- nothing of the old wording may be left outside the history ---------------------------------------------------
body = t[t.index('// THE IDEA'):]
left = [l for l in body.split('\n') if re.search(r'promis|catch rate|(?:catch|caught)\w*,? (?:the )?(?:truth|mean)', l, re.I)]
left += [l for l in body.split('\n') if re.search(r'"[^"]*\b(?:catch|catches|caught|truth)\b', re.sub(r'\s*//.*', '', l))]
if left: sys.exit('STOPPED: still there:\n' + '\n'.join(left))
assert OLDV not in '\n'.join(l.split('//')[0] for l in t.split('\n')), 'the old version stands in the code'

# --- every new text that a screen draws, at its widest, in the calculator's letter widths -------------------------
M = []


def fit(text, x, room, where, font=1):
    px = int(fr.tw(text, font) + 0.999)
    if px > room or x + px > 318: sys.exit('STOPPED: %d pixels in a room of %d at x = %d: %s' % (px, room, x, text))
    M.append(dict(where=where, text=text, x=x, pixels=px, ends_at=x + px, room=room))


LEVELS = [(str(l // 10), ' in 100') if l % 10 == 0 else (str(l), ' in 1,000') for l in range(500, 1000)]   # every level of the slider, 50 % to 99.9 %
for n, d in LEVELS:
    fit('Batting average: in the long run, about ' + n + ' hits (blue)' + d + '.', 2, 316, 'the line under the chart: a mean')
    fit('Target batting average: ' + n + ' hits' + d + ', but Wald often falls short.', 2, 316, 'the line under the chart: Wald')
    fit('Batting average: about ' + n + ' hits' + d + ', averaged over every p.', 2, 316, 'the line under the chart: Wilson')
    fit('Batting average: at least ' + n + ' hits (blue)' + d + ', whatever p is.', 2, 316, 'the line under the chart: Exact')
    for tp in ('90', '95', '99'): fit('Batting average: about ' + n + ' hits' + d + '. A hit holds ' + tp + ' % or more.', 2, 316, 'the line under the chart: a tolerance interval')
fit('hits: 50 of 50 (100.0 %),', 2, 166, 'the first line of the screen')
assert fr.tw(', a hit', 1) <= fr.tw(', caught', 1); assert fr.tw('hits: ', 1) <= fr.tw('caught ', 1)
PAGE = {}                                               # the new lines of Help: font 1 at x = 12, a room of 296 pixels
for d in done:
    if d['what'] != 'screen' or 'cqPage' in d['new'] or 'pnS' in d['new'] or 'dhS' in d['new'] or 'pnTxt' in d['new']: continue
    for l in d['new'].strip('\n').split('\n'):
        l = l.strip().rstrip(',').rstrip('}').strip()
        if l.startswith('{hp'): continue
        if l.startswith('(') and l.endswith(')'): l = l[1:-1]
        for hp in (('90 %', '95 %', '99 %') if 'hpP' in l else ('',)):
            s = ''.join(p[1:-1] if p.startswith('"') else {'cqMuS': MU, 'hpP': hp}[p] for p in re.split(r'\s*\+\s*(?=(?:[^"]*"[^"]*")*[^"]*$)', l))
            fit(s, 12, 296, 'Help'); PAGE[s] = 1
W = {}
for m in M: W[m['where'] + ('' if m['where'] != 'Help' else ': ' + m['text'])] = max([W.get(m['where'] + ('' if m['where'] != 'Help' else ': ' + m['text']), m)] + [m], key=lambda z: z['pixels'])

# --- the line that comes back to Home, as the Program Catalog's box sets it ---------------------------------------
CAT = 'CICatcher_' + NEWV.replace(' ', '_')
DESC = ['t, %s = 100, %s = 15, n = 10' % (MU, SG), 'z, %s = 100, %s = 15, n = 10' % (MU, SG), 'Wald, p = 0.10, n = 20', 'Wilson, p = 0.38, n = 100', 'Exact, p = 0.10, n = 20',
        't, %s = 1,234.5, %s = 123.4, n = 100' % (MU, SG), 't, %s = -9,999.12, %s = 999.123, n = 100' % (MU, SG)]
COUNT = [('47', '50', '94.0'), ('950', '1,000', '95.0'), ('1,000', '1,000', '100.0'), ('11,728', '12,345', '95.0')]
RET = {}
for mid in (' caught the truth (', ' captured the true value (', ' lines were hits ('):
    over = [(a, b, lv, d) for a, b, pc in COUNT for lv in ('95', '99.9') for d in DESC
            if len(box.returned_lines(CAT, 'CICatcher: %s of %s%s%s %%) at %s %%, %s; see CQ_COVER' % (a, b, mid, pc, lv, d))) > box.LINES]
    RET[mid.strip(' (')] = dict(cases=len(COUNT) * 2 * len(DESC), more_than_five_lines=len(over), first=box.returned_lines(CAT, 'CICatcher: 47 of 50%s94.0 %%) at 95 %%, %s; see CQ_COVER' % (mid, DESC[0])))
assert RET['lines were hits']['more_than_five_lines'] <= RET['caught the truth']['more_than_five_lines'] and len(RET['lines were hits']['first']) <= box.LINES and ' ' in RET['lines were hits']['first'][-1]

if not DRY:
    os.remove(os.path.join(REPO, OLD)) if os.path.exists(os.path.join(REPO, OLD)) else None
    open(os.path.join(REPO, NEW), 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)
    json.dump(dict(CICatcher=dict(old=OLD, file=NEW, version=NEWV, base=BASE, replacements=len(done), screen=sum(d['what'] == 'screen' for d in done), comments=sum(d['what'] == 'comment' for d in done))),
              open(os.path.join(HERE, 'built.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    json.dump(dict(about='Round 153, 31 December 2026. Every text of CICatcher that changed, as it was and as it is (old, new); the widest form of each new text in the calculator\'s letter widths (widest); and the line that comes back to Home as the Program Catalog\'s box sets it (returned).',
                   changes=[d for d in done if d['what'] in ('screen', 'returned')], comments=[d for d in done if d['what'] == 'comment'], widest=sorted(W.values(), key=lambda z: -z['ends_at']), returned=RET),
              open(os.path.join(HERE, 'lines.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
w = max(W.values(), key=lambda z: z['ends_at'])
print('CICatcher: %s -> %s, %d replacements (%d of screen texts, %d of comments), %d texts measured, %d distinct' % (os.path.basename(OLD), os.path.basename(NEW), len(done), sum(d['what'] == 'screen' for d in done), sum(d['what'] == 'comment' for d in done), len(M), len(W)))
print('the widest ends at pixel %d of 318: %s' % (w['ends_at'], w['text']))
print('the widest line of Help: %d pixels of 296' % max(m['pixels'] for m in M if m['where'] == 'Help'))
for k, v in RET.items(): print('returned, "%s": %d of %d cases need more than five lines in the Program Catalog\'s box' % (k, v['more_than_five_lines'], v['cases']))
