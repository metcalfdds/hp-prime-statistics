#!/usr/bin/env python3
"""verify/round81/fit.py: the width in pixels of a text on the Prime's screen, from the glyph widths that GlyphProbe
measured on the Virtual Calculator (verify/round11/glyph_widths_vc.json), and the widest text that each drawing
helper of a program is given today. Round 81 uses it to keep every reworded line inside the room that its place has."""
import json, re, io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GW = json.load(open(os.path.join(HERE, '..', 'round11', 'glyph_widths_vc.json')))
def width(text, font=1):
    """pixels of a text in font 1, 2 or 3; a character that was not measured counts as the widest letter, W"""
    w = 0
    for ch in text:
        g = GW.get(str(ord(ch)))
        w += (g[font - 1] if g else GW['87'][font - 1])
    return w
def helper_max(src, helper):
    """the widest literal first argument given to helper( ... ) in the source, with its text"""
    best = (0, '')
    for m in re.finditer(re.escape(helper) + r'\("([^"]*)"\s*[,)]', src):
        w = width(m.group(1))
        if w > best[0]: best = (w, m.group(1))
    return best
if __name__ == '__main__':
    for s in sys.argv[1:]: print(width(s), s)
