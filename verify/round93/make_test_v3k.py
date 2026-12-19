#!/usr/bin/env python3
"""make_test_v3k.py -- round 93 (19 Dec 2026): prime-loader/tests/test_loader_v3k.js from test_loader_v3i.js, by exact
replacements, each old text found exactly as often as the table says.

Why: pull request #107 (19 Dec 2026, "Site in plain words: home page, Loader labels") gave the Prime Loader new words, and
the page has been v3j since pull request #106, but the Loader's test was not brought along: run on v3k (and, as the
baseline in verify/round93/test_loader_v3j_baseline_output.txt shows, on main's v3j), it failed on the old words.  Every
new expected text below is what the page shows, read in Chromium (the failing checks print it), and no check is dropped
or loosened:
  - the page's version: v3k (CAT.loader, the details' first line, index.html's redirect and its noscript line);
  - the summary for all the programs: "All 64 of the book's programs (the Population)." (and ", and the data M1.",
    ", and Sudoku, the bonus game."); the choice's own words: "All 64 Statisticles in one go";
  - "More choices: pick programs one by one, add data, add the Math Labs or a bonus game";
  - a group not yet chosen: "Choose a part of the course in the list above."; TestChooser's tag "Volume I, every part";
  - the help: "... not in the part of the course you chose off the calculator before it sends that part.";
  - after the cable: "To load another part of the course, choose it in step 2 and click Send again.";
  - the bonus's box: "Add the bonus game Sudoku, just for fun: ... Sudoku is an extra, not one of the book's programs, ...";
    the bonus alone: "Sudoku, the bonus game.";
  - the cable's counts, which round 93 changed (ErrorRate beta ver03 is 1,070 characters longer and has one older name
    more): 6,658,074 characters, 211,457 reports of a G1 and 13,052 of a G2, under 209 names.
Run from the repository's top folder:  python3 verify/round93/make_test_v3k.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3i.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3k.js')
s = io.open(SRC, encoding='utf-8', newline='').read()

ALL = "All 64 of the book\\'s programs (the Population)"
TABLE = [
    ('// test_loader_v3i.js -- drives PrimeLoader_v3i.html', '// test_loader_v3k.js -- drives PrimeLoader_v3k.html', 1),
    ('node tests/test_loader_v3i.js PrimeLoader_v3i.html PACK.zip', 'node tests/test_loader_v3k.js PrimeLoader_v3k.html PACK.zip\n'
     '// v3k (19 Dec 2026, round 93): the words of pull request #107 and the counts of round 93 (verify/round93/make_test_v3k.py)', 1),
    ("CAT0.loader === 'v3i'", "CAT0.loader === 'v3k'", 1),
    ("/PrimeLoader_v3i\\.html\\?data=1$/", "/PrimeLoader_v3k\\.html\\?data=1$/", 1),
    ('url=PrimeLoader_v3i\\.html"><\\/noscript>', 'url=PrimeLoader_v3k\\.html"><\\/noscript>', 1),
    ("/^HP Prime Loader, v3i, straight down the cable\\. /", "/^HP Prime Loader, v3k, straight down the cable\\. /", 1),
    ("'The Population: all 64 Statisticles.'", "'" + ALL + ".'", None),
    ("/The Population: all 64 Statisticles/.test(await page.textContent('.choice:has(#w_all)'))",
     "/All 64 Statisticles in one go/.test(await page.textContent('.choice:has(#w_all)'))", 1),
    ("/More choices: single programs, data, and the bonus/", "/More choices: pick programs one by one, add data, add the Math Labs or a bonus game/", 2),
    ("'The Population: all 64 Statisticles, and the data M1.'", "'" + ALL + ", and the data M1.'", 2),
    ("'Volume I, every Sample'", "'Volume I, every part'", None),
    ("'Choose a Sample in the list above.'", "'Choose a part of the course in the list above.'", 3),
    ("not in the Sample you chose off the calculator/", "not in the part of the course you chose off the calculator before it sends that part/", 1),
    ("To load another Sample, choose that Sample in step 2 and click Send again\\.$/", "To load another part of the course, choose it in step 2 and click Send again\\.$/", 1),
    ("/^Add Sudoku, just for fun: a Sudoku puzzle game that keeps a record of the games you finish\\.\\s?Sudoku is a bonus, and not one of the Statisticles, so",
     "/^Add the bonus game Sudoku, just for fun: a Sudoku puzzle game that keeps a record of the games you finish\\.\\s?Sudoku is an extra, not one of the book\\'s programs, so", 1),
    ("'The Population: all 64 Statisticles, and Sudoku, the bonus.'", "'" + ALL + ", and Sudoku, the bonus game.'", 1),
    ("=== 'Sudoku, the bonus.'", "=== 'Sudoku, the bonus game.'", 1),
    ("', and Sudoku, the bonus.'", "', and Sudoku, the bonus game.'", 1),
    ("are 6,657,004 characters, which would be 211,423 reports of a G1 and 13,050 of a G2, and they can stand on a calculator under 208 names",
     "are 6,658,074 characters, which would be 211,457 reports of a G1 and 13,052 of a G2, and they can stand on a calculator under 209 names", 1),
    ("charsCable === 6657004 && reportsOf(namesCable, 55, 63) === 211423 && reportsOf(namesCable, 1015, 1023) === 13050 && ROOM === 208",
     "charsCable === 6658074 && reportsOf(namesCable, 55, 63) === 211457 && reportsOf(namesCable, 1015, 1023) === 13052 && ROOM === 209", 1),
]
for old, new, n in TABLE:
    k = s.count(old)
    if (n is not None and k != n) or k == 0:
        sys.exit('make_test_v3k: the old text stands %d times, not %s: %r' % (k, n, old[:100]))
    print('%3d x  %s' % (k, old[:90]))
    s = s.replace(old, new)
io.open(DST, 'w', encoding='utf-8', newline='').write(s)
print('wrote', os.path.relpath(DST, ROOT))
