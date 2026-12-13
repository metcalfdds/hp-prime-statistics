#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r81lib.py -- round 81: the short forms that the tables batch_a.py and so on are written in.  Each gives one exact
replacement (old text, new text, how many times the old text must stand in the file)."""

def title(NAME, a, b, d1='', d2=''):
    """the header's title line: // NAME - beta ver01  ->  // NAME - beta ver02 (with the date, where the line has one)"""
    return ('// %s - beta %s%s\n' % (NAME, a, '  (%s)' % d1 if d1 else ''), '// %s - beta %s%s\n' % (NAME, b, '  (%s)' % d2 if d2 else ''), 1)

def stamp(tag, a, b):
    """the version on the opening page, as the programs built from FishLab's helpers draw it"""
    return ('TEXTOUT_P("beta %s", G1, 244, 14, 1, %sGRAY, 64);' % (a, tag), 'TEXTOUT_P("beta %s", G1, 244, 14, 1, %sGRAY, 64);' % (b, tag), 1)

def q(old, new, n=1):
    """a whole text between quotation marks"""
    return ('"%s"' % old, '"%s"' % new, n)

def para(t, n=45):
    """the lines into which ResampLab's rs_Para breaks a paragraph: at most n characters, at the last space"""
    out = []
    while len(t) > n:
        k = n + 1
        while k > 1 and t[k - 1] != ' ':
            k -= 1
        if k <= 1:
            out.append(t[:n]); t = t[n:]
        else:
            out.append(t[:k - 1]); t = t[k:]
        while t.startswith(' '):
            t = t[1:]
    if t:
        out.append(t)
    return out
