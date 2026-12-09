#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r73.py -- round 73 (9 Dec 2026): the documents that name the Prime Loader's version or Sample 5's
programs, for v3b, by exact replacements; every file is written at the end, so a failed replacement writes nothing.
It reads the Loader test's last line, so it runs after that test.

    python3 verify/round73/make_docs_r73.py
"""
import io, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
WRITES = {}


def rd(p):
    return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    WRITES[p] = s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        sys.exit('make_docs_r73: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:100]))
    return s.replace(a, b)


lines = [l for l in rd('prime-loader/tests/test_loader_v3b_output.txt').splitlines() if re.match(r'^\d+ PASS, \d+ FAIL$', l)]
assert lines and lines[-1].endswith(' 0 FAIL'), lines
TEST = lines[-1]
WHY = ('the book\'s Chapter I.15 has the student run Welch\'s *t*-test in TTestLabG, which came only with Sample 4 '
       '(Chapters 10–12) until then')

p = 'README.md'
s = rd(p)
s = rep(s, '; v3a since 8 December, with starter pack v35, which holds all 64 programs, with Samples 9 to 12 for the book\'s Sections II, III and IV)',
        '; v3a since 8 December, with starter pack v35, which holds all 64 programs, with Samples 9 to 12 for the book\'s Sections II, III and IV; v3b since 9 December, whose Sample 5 (Chapters 13–15) carries TTestLabG too, because ' + WHY + ')', p)
wr(p, s)

p = 'CLAUDE.md'
s = rd(p)
s = rep(s, '- **The Prime Loader** (`prime-loader/`, v3a since 8 Dec 2026, built from starter pack v35,',
        '- **The Prime Loader** (`prime-loader/`, v3b since 9 Dec 2026, which is v3a with TTestLabG in Chapter 15, so that Sample 5 carries it, because the book\'s Chapter I.15 has the student run Welch\'s t-test in TTestLabG (Roger: "I agree, please add it, good job"); v3a, of 8 Dec 2026, was built from starter pack v35,', p + ' Loader')
s = rep(s, '`BONUS` in `prime-loader/build_loader_v3a.py`', '`BONUS` in `prime-loader/build_loader_v3b.py`', p + ' bonus')
s = rep(s, '(`build_loader_v3a.py`: `CHAPTERS`,', '(`build_loader_v3b.py`: `CHAPTERS`,', p + ' build')
s = rep(s, 'Its test (`tests/test_loader_v3a.js`, about twenty minutes)', 'Its test (`tests/test_loader_v3b.js`, about twenty minutes)', p + ' test')
s = rep(s, '`PrimeLoader_v3a.html`, which needs nothing beside it', '`PrimeLoader_v3b.html`, which needs nothing beside it', p + ' page')
s = rep(s, 'its records and a README; round 72\'s (8 Dec 2026, night:',
        'its records and a README; round 73\'s (9 Dec 2026, morning: the Prime Loader v3b, with TTestLabG in Chapter 15, made by `verify/round73/make_v3b.py` after the check of the book\'s reading pin v20 against the main set found that Chapter I.15 uses it) is the newest, round 72\'s (8 Dec 2026, night:', p + ' round list')
s = rep(s, 'the documents by `make_docs_r72.py`) is the newest, round 71\'s', 'the documents by `make_docs_r72.py`) the one before it, round 71\'s', p + ' round 72 no longer newest')
wr(p, s)

p = 'prime-loader/README.md'
s = rd(p)
s = rep(s, '### What v3a changes (8 December 2026): starter pack v35, and 64 programs\n',
        '### What v3b changes (9 December 2026): TTestLabG in Sample 5\n\n'
        'The book\'s Chapter I.15 has the student run Welch\'s *t*-test in TTestLabG ("Welch\'s *t*-test (TTestLabG, Chapter 11) on the same two lists ..."), and TTestLabG came only with Sample 4 (Chapters 10–12), so a student who had loaded Sample 5 for Chapters 13–15 did not have it. The check of the book against the main set found it, and Roger chose to add it to Sample 5 (9 December 2026: "I agree, please add it, good job"). The build names TTestLabG for Chapter 15 too, so Sample 5 holds nine programs, 1,090,166 characters by cable where it held 978,835, under the hard limit of 1,500,000, and the tag beside TTestLabG in the list to tick reads "Ch. 9, 11, 15". Nothing else changed; the starter pack is still v35. `verify/round73/make_v3b.py` made the build, the page\'s source and the test from v3a\'s; `tests/test_loader_v3b.js`: **' + TEST + '** (`tests/test_loader_v3b_output.txt`).\n\n'
        '### What v3a changes (8 December 2026): starter pack v35, and 64 programs\n', p + ' v3b section')
s = rep(s, '| `PrimeLoader_v3a.html` |', '| `PrimeLoader_v3b.html` |', p + ' files page')
s = rep(s, '| `loader_template_v3a.html` |', '| `loader_template_v3b.html` |', p + ' files template')
s = rep(s, '| `build_loader_v3a.py` | `python3 build_loader_v3a.py ', '| `build_loader_v3b.py` | `python3 build_loader_v3b.py ', p + ' files build')
s = rep(s, '| `tests/test_loader_v3a.js` | The Chromium test: `node tests/test_loader_v3a.js PrimeLoader_v3a.html ',
        '| `tests/test_loader_v3b.js` | The Chromium test: `node tests/test_loader_v3b.js PrimeLoader_v3b.html ', p + ' files test')
wr(p, s)

p = 'docs/test-status.md'
s = rd(p)
s = rep(s, '- **8 December 2026, night: round 72.',
        '- **9 December 2026, morning: round 73. The Prime Loader v3b, whose Sample 5 carries TTestLabG (`verify/round73/README.md`).** '
        'The check of the book\'s reading pin v20 against the main set found that Chapter I.15 has the student run Welch\'s t-test in TTestLabG, which came only with Sample 4; Roger chose to add it to Sample 5 ("I agree, please add it, good job"). '
        'Sample 5 is nine programs, 1,090,166 characters. The Loader\'s test: ' + TEST + '. No program and no starter pack changed.\n'
        '- **8 December 2026, night: round 72.', p)
wr(p, s)

p = 'verify/README.md'
s = rd(p)
s = rep(s, '**Round 72: all 28 candidates into `programs/`**',
        '**Round 73: TTestLabG in Sample 5** (9 December 2026, morning; `verify/round73/README.md`). `round73/make_v3b.py` made the Prime Loader v3b from v3a, with TTestLabG named for Chapter 15 too, because the book\'s Chapter I.15 has the student run Welch\'s t-test in it; `round73/make_docs_r73.py` these documents.\n\n'
        '**Round 72: all 28 candidates into `programs/`**', p)
wr(p, s)

for _p, _s in WRITES.items():
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r73: wrote %d documents; Loader test %s' % (len(WRITES), TEST))
