#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""msgbox_fit_v1.py -- how many lines a program's MSGBOX takes on the HP Prime, and whether it shows them all.

Round 28 (29 Nov 2026).  A message box shows five lines and drops the rest without a mark (Lessons Learned §6: PyProbe
beta 1, 1 Oct 2026; GfxProbe T13, 17 Oct 2026).  It wraps its words itself, so a sentence with no line break in it can
still need six lines: DescribeLab beta ver01 refused a start with "The classes were not changed, because the first
class must hold the least value, 50.142857, and with width 5 it then starts above 45.142857 and at 50.142857 at most.",
and the Virtual Calculator showed five lines of it and not "most." (verify/round28/vc/fine_start_52.png).  The PC
harness keeps a box's text as one line, and the fleet's checks counted lines by line breaks only (MsgBox.over_five) or
by 38 characters a line, which let that sentence through.

What the Virtual Calculator showed (verify/round28/vc/*_box.png and the refusals' captures): a box whose text is long
has no icon, and its text is set in the 14-pixel font, whose advance widths are the third column of
verify/round11/glyph_widths_vc.json (the ink of each line of D5's refusal is two or three pixels less than that
column's sum: 210, 207, 218, 179 and 54 pixels for 213, 209, 220, 181 and 57); the words are wrapped at a space, a line
taking as many words as fit; lines of 223 pixels by that column were shown whole ("more, which is too large to square,"
and "the table, and 27.00 - 20.00 = 7.00"), and no line took a word that made it 229 or more ("The width must be a
whole" broke before "multiple", which would have made it 229).  So the model wrapped at 223 pixels, which every line
seen fitted, and was cautious where a line of 224 to 228 pixels came: it gave the lines of every one of the 44 box
captures of round 28's tours as the calculator set them (verify/round28/vc_boxes.txt and
vc_third_file/vc_boxes_second_third.txt).

Round 29 (29 Nov 2026): AgreeLab's note on ICC(2,1) set "offset counts as error. F = 11.03 on", 225 pixels, on one
line (verify/round29/vc_before/agreelab_icc21_box.png), where the model of 223 put "on" on the next line and called the
box six lines; the calculator showed it in five.  The model now wraps at 225 pixels, the widest line seen whole, so a
line it calls too long might still fit by up to 3 pixels, and the model stays cautious, never the other way.  (This file
keeps its name, v1: tools/prime_facts_v1.py and the verify scripts import it by name, as they import prime_facts_v1.)

A box shown by the Program Catalog for what a program returns is another box, with an icon: about 26 characters a
line (CICatcher on the Virtual Calculator, 15 Nov 2026).  Round 38 (30 Nov 2026) measured it: NetLab beta ver01's
first file returned "NetLab (A reported DNA match): suspect > 99.9% now, 66.7% before, LR 1,000,000,000; see NW_VALS",
which a count of 26 characters a line called five lines, and the calculator set it in six and showed five, so that
"NW_VALS"" was lost (verify/round38/vc_first_file/vc/quit_returned.png).  The box sets the program's name, with its
label, a space and the returned text in quotation marks, in the same 14-pixel font, and wraps the words at a space
as a message box does; on the twelve returned boxes of the tours of rounds 24 to 38, the widest line shown whole was
179 pixels ("lineups 38.5% and 9.1%, UK", LineupLab) and the narrowest that broke was 182 ("suspect > 99.9% now,
66.7%", NetLab).  returned_lines() wraps at 179 pixels, the widest line seen whole, so that it is cautious, never the
other way.  The label makes the name long (NetLab_beta_ver01 is 17 characters), which the 26-character count of the
verify scripts before round 38 left out.

    from msgbox_fit_v1 import box_lines, fits, px, returned_lines
    box_lines('The classes were not changed, ...')   # the lines as the box sets them
    fits(text)                                       # five lines or fewer
    returned_lines('NetLab_beta_ver01', ret)         # the lines of the Program Catalog's box for a returned text
"""
import json, os

_HERE = os.path.dirname(os.path.abspath(__file__))
_G = json.load(open(os.path.join(_HERE, '..', 'verify', 'round11', 'glyph_widths_vc.json')))
WIDTH = 225      # pixels of the 14-pixel font that a line of a message box holds (shown whole: 225; broken at 229)
LINES = 5        # lines a message box shows


def px(s):
    """The width of s in the box's font (the 14-pixel font's advance widths, measured on the Virtual Calculator).
    A glyph that was not measured raises KeyError, so that nothing unmeasured is taken to fit."""
    return sum(_G[str(ord(c))][2] for c in s)


def box_lines(text, width=WIDTH):
    """The lines a message box sets text in: a line break starts a new line, and each line takes words, at the
    spaces, as long as it stays within width pixels (two spaces after a sentence are kept as two)."""
    out = []
    for para in text.split('\n'):
        cur = None
        for w in para.split(' '):
            if not cur: cur = w                      # a line starts with a word, not with the space before it
            elif px(cur + ' ' + w) <= width: cur = cur + ' ' + w
            else: out.append(cur.rstrip(' ')); cur = w
        out.append((cur or '').rstrip(' '))
    return out


def fits(text, width=WIDTH):
    return len(box_lines(text, width)) <= LINES


RETURNED_WIDTH = 179   # pixels of a line of the Program Catalog's box for a returned text (179 shown whole, 182 broken)


def returned_lines(name, text, width=RETURNED_WIDTH):
    """The lines of the box in which the Program Catalog shows what a program returned: the program's name as the
    catalog lists it (label and all), a space, and the text in quotation marks, wrapped at width pixels (round 38)."""
    return box_lines('%s "%s"' % (name, text), width)


if __name__ == '__main__':
    import sys
    for t in sys.argv[1:]:
        ls = box_lines(t)
        print('%d lines%s' % (len(ls), '' if len(ls) <= LINES else ', MORE THAN %d: the rest is not shown' % LINES))
        for l in ls: print('  %3d  %s' % (px(l), l))
