#!/usr/bin/env python3
"""clear_words_v1.py [--list] FILE ...: looks in the texts of a program's screens for an instruction in the short form.

Roger, 29 December 2026, of the line "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic ... "Press Left
or Right" WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".  Round 148 wrote those lines
again in 100 programs.  An instruction is a whole sentence: it begins with what to do, names the thing as a student sees it, and says what
happens.  "Press the left or right arrow key to move the red line."  "Tap the button named Menu."

This tool finds the short forms that round 148 took away, so that a new program does not bring them back:
    label    "tap = back", "Esc = quit", "drag = move", "arrows = n"          a key or a touch, an equals sign, and a word
    Ent      "Ent" for the Enter key
    +/-      "+/-" for the + key and the minus key (between two numbers it is a tolerance, and is left alone)
    sign     the double arrows of the Prime's own letters, standing for two arrow keys
    arrows   "Left", "Right", "Up", "Down" standing for an arrow key: "press Left", "Left/Right", "Up and Down"
    menu     a line of the menu named without a verb: "Menu, Settings: a seed", "(Menu, Reset)", "Menu > Set", "Enter: the menu"
    soft     "soft key", which is HP's word; the screen shows a button with a name
It reads every text inside quotation marks that is code and not a comment.  It cannot tell whether a sentence is a clear one: that takes a
person, who reads the program's screens.  Exit 1 when it finds one.  --list prints every text that names a key, a touch or a button, for such
a reading."""
import os, re, sys
KEYS = r'(?:tap|taps|key|keys|ent|esc|enter|arrows?|drag|touch|press|lift|left/right|up/down|swipe)'
ARROW = r'(?:Left|Right|Up|Down)'
FORMS = [
    ('label', re.compile(r'(?i)\b%s ?= ?[a-z]' % KEYS)),
    ('Ent', re.compile(r'\bEnt\b')),
    ('+/-', re.compile(r'(?<![\d)%] )(?<![\d)%])\+/[-\u2212](?! ?[\d.]| key\b)')),
    ('sign', re.compile(r'[\u21c6\u21c5]')),
    ('arrows', re.compile(r'\b%s ?(?:/|,|and|or) ?%s\b(?! (?:arrow|key))|\b[Pp]ress(?:es|ing)? (?:the )?%s\b(?! arrow)|\bLEFT/RIGHT\b|\bUP/DOWN\b|\bL/R\b' % (ARROW, ARROW, ARROW))),
    ('menu', re.compile(r'^ *Menu(?:,? \(?or (?:the )?Enter(?: key)?\)?)?: |[.;] +Menu: |\b[Mm]enu > |^ *M(?:enu|ENU), (?!or )|[.] +Menu, (?!or )|\(Menu, |\b[Cc]hoose Menu, |, in Menu: |(?:^|  )(?:\w+, or )?(?:Enter|Esc): ')),
    ('soft', re.compile(r'(?i)\bsoft[ -]?keys?\b')),
]
CUE = re.compile(r'(?i)\b(?:drag|press|tap|touch|swipe|type|esc|enter|arrows?|keys?|buttons?|finger)\b')


def texts(path):
    "(number of the line, the text) of every text inside quotation marks that is not in a comment"
    out = []
    for n, l in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        q = False; a = 0; i = 0
        while i < len(l):
            if l[i] == '"':
                if q: out.append((n, l[a:i]))
                q = not q; a = i + 1
            elif not q and l.startswith('//', i): break
            i += 1
    return out


def look(path):
    "(line, name of the short form, text) of every text of the file that holds one"
    return [(n, k, t) for n, t in texts(path) for k in [next((k for k, p in FORMS if p.search(t)), None)] if k]


if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not A: sys.exit(__doc__)
    bad = 0
    for f in A:
        name = os.path.basename(f)
        if '--list' in sys.argv:
            for n, t in texts(f):
                if CUE.search(t): print('%s:%d  %s' % (name, n, t))
            continue
        for n, k, t in look(f): bad += 1; print('%s:%d  %-6s  %s' % (name, n, k, t[:150]))
    if '--list' not in sys.argv: print('%d files; %d texts in the short form' % (len(A), bad))
    sys.exit(1 if bad else 0)
