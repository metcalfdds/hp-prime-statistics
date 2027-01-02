#!/usr/bin/env python3
"""softkey_fit_v1.py -- does the word of every soft key fit its button? (round 155, 2 January 2027)

    python3 tools/softkey_fit_v1.py FILE [FILE ...]        0 words is the pass; the exit code is 1 when there is one

WHY.  AlarmLab's first file had a soft key "Headline".  The Virtual Calculator drew it as "Headlin", because DRAWMENU cuts a word that is
too wide for its button, without a mark.  The word is 57 pixels wide in the largest of the three measured fonts (font 3,
verify/round11/glyph_widths_vc.json).  diagnostics/SoftProbe_beta1.txt tried words of 48 to 57 pixels on the same calculator: up to 50
pixels they stand whole, and from 52 on they lose a part of their last letter.

WHAT IT READS.  Every text in quotation marks inside a DRAWMENU(...) of the code.  A word that a program puts together while it runs is
not seen here: tools/prime_facts_v1.py (fact 32) writes those into the harness's warnings."""
import io, json, os, re, sys
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json'))); MAX = 50


def px3(t): return sum(GW.get(str(ord(c)), [6, 7, 8])[2] for c in t)


def words(text):
    """{word: the line of its first use} for the soft keys of a program"""
    out = {}
    for m in re.finditer(r'\bDRAWMENU\((.*?)\);', text, re.S):
        for w in re.findall(r'"([^"]*)"', m.group(1)): out.setdefault(w, text.count('\n', 0, m.start()) + 1)
    out.pop('', None); return out


if __name__ == '__main__':
    bad = n = 0
    for p in sys.argv[1:]:
        for w, line in words(io.open(p, encoding='utf-8', errors='replace').read()).items():
            n += 1
            if px3(w) > MAX: bad += 1; print('%s line %d: the soft key "%s" is %d pixels wide; its button shows about %d' % (os.path.basename(p), line, w, px3(w), MAX))
    print('%d files, %d words of soft keys, %d too wide' % (len(sys.argv) - 1, n, bad)); sys.exit(1 if bad else 0)
