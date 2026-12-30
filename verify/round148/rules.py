#!/usr/bin/env python3
"""rules.py: round 148, the lines that many programs share, and what each now says.

A rule is (pattern, new words). It is tried on every text between quotation marks of a program's code (never on a
comment), and it must match the WHOLE text. Page numbers are carried over: "1/9, tap or key = next page, Esc = back"
becomes "Page 1 of 9.  Tap the screen for page 2.  Press Esc to go back." A line that only one program has is not here;
it is in words.py under the program's name."""
import re
BACK = 'Press any key or tap the screen to go back.'
START = 'Press any key or tap the screen to start.'
NEXT = 'Press any key or tap the screen for the next page.'


def page(m):
    n, k = int(m[1]), int(m[2]); return 'Page %d of %d.  Tap the screen for page %d.  Press Esc to go back.' % (n, k, n + 1)


RULES = [(re.compile(p), n) for p, n in [
    (r'[Aa]ny key or tap = start', START),
    (r'[Aa]ny key or tap = Help pages, Esc = back', 'Tap the screen for more help, or press Esc to go back.'),
    (r'[Aa]ny key or tap = Help pages', 'Press any key or tap the screen for more help.'),
    (r'([Aa]ny key or tap|[Tt]ap or key|[Tt]ap or any key|[Aa]ny key) = back', BACK),
    (r'[Tt]ap or (?:any )?key = back to the (chart|statistics|network|surface|picture)', r'Press any key or tap the screen to go back to the \1.'),
    (r'[Aa]ny key or tap = back to the (plot|lists|lineup)', r'Press any key or tap the screen to go back to the \1.'),
    (r'[Aa]ny key or tap = the (results|chart|pictures?|table|menu|HSD page|five steps)', r'Press any key or tap the screen to see the \1.'),
    (r'any key or tap = (menu|main menu)', r'Press any key or tap the screen for the \1.'),
    (r'Any key or tap = menu', 'Press any key or tap the screen for the menu.'),
    (r'any key or tap = next page', NEXT),
    (r'any key or tap = next', NEXT),
    (r'any key or tap = next(?: page)?, Esc = (?:leave|done|back)', 'Tap the screen for the next page, or press Esc to go back.'),
    (r'any key or tap = next(?: page)?, Esc = menu', 'Tap the screen for the next page, or press Esc for the menu.'),
    (r'any key or tap = (?:done|close)', 'Press any key or tap the screen to close this page.'),
    (r'any key or tap = go on', 'Press any key or tap the screen to go on.'),
    (r'[Aa]ny key or tap to (go back|start|begin|set up)', r'Press any key or tap the screen to \1.'),
    (r'(?:Tap or press (?:a|any) key|Tap or press any key) to (begin|start)', r'Press any key or tap the screen to \1.'),
    (r'[Aa]ny key or tap: next page', NEXT),
    (r'any key or tap = skip', 'Press any key or tap the screen to skip this.'),
    (r'any key or tap = details', 'Press any key or tap the screen to see the details.'),
    (r'any key or tap = what it means', 'Press any key or tap the screen to see what it means.'),
    (r'Any key = page (\d+)', r'Press any key or tap the screen for page \1.'),
    (r'[Aa]ny key = page (\d+), Esc = (?:leave|back)', r'Tap the screen for page \1, or press Esc to go back.'),
    (r'any key = page (\d+), Esc = menu', r'Tap the screen for page \1, or press Esc for the menu.'),
    (r'any key = menu|Any key = menu', 'Press any key or tap the screen for the menu.'),
    (r'(\d+)/(\d+), tap or key = next page, Esc = back', page),
    (r'(\d+)/(\d+), tap or key = back', r'Page \1 of \2.  Press any key or tap the screen to go back.'),
    (r'(\d+)/(\d+), tap or key = back to the (chart|surface|picture)', r'Page \1 of \2.  Tap the screen to go back to the \3.'),
    (r'Page (\d+)/(\d+), any key = next, Esc = leave', page),
    (r'Page (\d+)/(\d+), any key = leave', r'Page \1 of \2.  Press any key or tap the screen to go back.'),
    (r'Esc = stop', 'Press Esc to stop.'),
    (r'Esc = stop \(back to the menu\)', 'Press Esc to stop and go back to the menu.'),
    (r'Esc = stop \(no estimate\)', 'Press Esc to stop.  There is then no estimate.'),
    (r'Esc = stop \(the (normal|t) approximation stays\)', r'Press Esc to stop.  The \1 approximation stays.'),
    (r'Esc = stop; what is done is kept', 'Press Esc to stop.  What is done so far is kept.'),
    # the pages of the older labs that say "Tap or press Right for next. Left goes back. Esc exits."
    (r'(\d+)/(\d+)  Tap or press Right to exit\. Left goes back\.', r'Page \1 of \2.  Tap the screen or press Esc to leave Help.'),
    (r'/(\d+)  Tap or press Right for next\. Left goes back\. Esc exits\.', r' of \1.  Arrow keys turn the page.  Press Esc to leave Help.'),
]]
# code rather than one text: the page number is written by the program
CODE = [(re.compile(p), n) for p, n in [
    (r'PgEnd\((STRING\(hgI, 2, 0\)|\w+F\(hgI, 0\)) \+ "/(\d+), right or tap = next page, left = the one before, Esc = back"\)',
     r'PgEnd("Page " + \1 + " of \2.  Arrow keys turn the page.  Press Esc to go back.")'),
]]


def text(t):
    "the new words of one text between quotation marks, or None when no rule is about it"
    for p, n in RULES:
        m = p.fullmatch(t)
        if m: return n(m) if callable(n) else m.expand(n)
    return None
