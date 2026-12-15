#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r89.py : the documents of round 89 (15 December 2026): a fixed address for the newest starter pack,
starter-pack/index.html by tools/make_pack_index_v1.py, for the download page of Statisticles.com, and
tools/current_check_v2.py, whose C6 checks it.  Every replacement is exact and counted, and every file is written only
after all of them have matched.  Run once, from the repository's root, after make_docs_r88.py, the pack's address, the
check v2, its test and the address's test in Chromium: it reads their totals from their saved outputs and stops unless
each has 0 FAIL.
"""
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
TEXT = {}


def get(path):
    if path not in TEXT:
        TEXT[path] = open(path, encoding='utf-8').read()
    return TEXT[path]


def sub(path, a, b, n=1):
    s = get(path)
    assert s.count(a) == n, (path, a[:80], s.count(a))
    TEXT[path] = s.replace(a, b)


def total(path, pat=r'(\d+) PASS, (\d+) FAIL'):
    m = re.search(pat, open(path, encoding='utf-8').read())
    assert m and m.group(2) == '0', (path, m and m.group(0))
    return int(m.group(1))


PT = total('verify/round89/pack_index_test_output.txt')
_ct = open('verify/round89/current_check_test_v2_output.txt', encoding='utf-8').read()
assert "\n0 of the test's cases failed" in _ct, _ct[-300:]
CT = len(re.findall(r'^PASS ', _ct, re.M))
cc = open('verify/round89/current_check_output.txt', encoding='utf-8').read()
assert cc.rstrip().endswith('0 failed') and 'C6  OK' in cc, cc[-300:]

# ---------------------------------------------------------------- CLAUDE.md
C = 'CLAUDE.md'
sub(C, 'whose cable carries it like the other 63. Say "the main set"',
    'whose cable carries it like the other 63. Round 89 (15 Dec 2026) gave the newest starter pack a fixed address, '
    '`.../starter-pack/`, for the download page of Statisticles.com, which the book now names (Roger, 09:55: "I think we '
    'need to concentrate on letting them download the programs from Statisticles.com and list GitHub as a backup and the '
    'site that programmers will probably like better"). Say "the main set"')
sub(C, "and Lessons Learned v7zzzv with rules 167 to 170) is the newest, round 87's",
    "and Lessons Learned v7zzzv with rules 167 to 170) the one before it, round 87's")
sub(C, "README; round 88's (15 Dec 2026: CentralLimit beta ver05",
    "README; round 89's (15 Dec 2026: a fixed address for the newest starter pack, `starter-pack/index.html`, written by "
    "`tools/make_pack_index_v1.py` and checked by `tools/current_check_v2.py` (C6), with `verify/round89/current_check_test_v2.py` "
    "and `verify/round89/pack_index_test.js`, which opens the address in Chromium) is the newest, round 88's (15 Dec 2026: "
    "CentralLimit beta ver05")
sub(C, '(since 28 Nov 2026, round 23): `python3 tools/current_check_v1.py`.',
    '(since 28 Nov 2026, round 23): `python3 tools/current_check_v2.py` (v1 until round 89).')
sub(C, '(`verify/round23/current_check_test.py` breaks a copy of the repository in ten ways and looks for each FAIL)',
    '(`verify/round23/current_check_test.py` broke a copy of the repository in ten ways and looked for each FAIL; since round '
    '89, v2 also asks that `starter-pack/index.html`, the fixed address of the newest pack that the download page of '
    'Statisticles.com links to, sends the browser to the pack (C6), and `verify/round89/current_check_test_v2.py` breaks a '
    'copy in twelve ways)')
sub(C, "`tools/current_check_v1.py` and the book's note on the names", "`tools/current_check_v2.py` and the book's note on the names")
sub(C, "and `tools/current_check_v1.py` fails when they disagree", "and `tools/current_check_v2.py` fails when they disagree")
sub(C, 'Move the older zip out of `starter-pack/`, and rebuild the Prime Loader from the new pack',
    'Move the older zip out of `starter-pack/`, write the pack\'s fixed address again (`python3 tools/make_pack_index_v1.py`, '
    'since round 89), and rebuild the Prime Loader from the new pack')
sub(C, "each folder's `index.html` is written by its page's build and sends the browser on to the current page, so neither "
    "the front page nor the address the book prints changes with a version.",
    "each folder's `index.html` is written by its page's build and sends the browser on to the current page, so neither "
    "the front page nor the address the book prints changes with a version. Since round 89 (15 Dec 2026) "
    "`starter-pack/index.html`, written by `tools/make_pack_index_v1.py`, sends the browser on to the newest pack, so that "
    "https://metcalfdds.github.io/hp-prime-statistics/starter-pack/ always downloads it. The download page of "
    "Statisticles.com, which the book names, links to those three addresses; it is written for the website's builder in the "
    "book's repository (`editorial/restart_d150/website/`), because the website is not in this repository.")

# ---------------------------------------------------------------- README.md
RD = 'README.md'
sub(RD, '(one 2.7 MB zip, for the Virtual Calculator on Windows; since v26 it also holds the bonus, Sudoku, in a folder of its own).',
    '(one 2.7 MB zip, for the Virtual Calculator on Windows; since v26 it also holds the bonus, Sudoku, in a folder of its own). '
    'Its fixed address, https://metcalfdds.github.io/hp-prime-statistics/starter-pack/, always downloads the newest pack, and '
    'the download page of Statisticles.com links to it.')

# ---------------------------------------------------------------- verify/README.md
VR = 'verify/README.md'
sub(VR, "**CentralLimit beta ver05** (15 December 2026, round 88;",
    "**A fixed address for the newest starter pack** (15 December 2026, round 89; `verify/round89/`, whose README is the "
    "round's account): `starter-pack/index.html`, written by `tools/make_pack_index_v1.py`, sends the browser to the newest "
    "pack, for the download page of Statisticles.com. `round89/pack_index_test.js` opens the address in Chromium: %d PASS, "
    "0 FAIL (the pack downloads by itself, byte for byte). `tools/current_check_v2.py` checks the address (C6), and "
    "`round89/current_check_test_v2.py`, round 23's test made for v2, breaks a copy of the repository in twelve ways: %d "
    "PASS, 0 failed.\n\n"
    "**CentralLimit beta ver05** (15 December 2026, round 88;" % (PT, CT))

# ---------------------------------------------------------------- docs/test-status.md
TS = 'docs/test-status.md'
sub(TS, "- **15 December 2026: round 88. CentralLimit beta ver05,",
    "- **15 December 2026: round 89. A fixed address for the newest starter pack (`verify/round89/README.md`).** For the "
    "download page of Statisticles.com, which the book now names: `.../starter-pack/` downloads the newest pack, in Chromium "
    "against a server that serves the folder as GitHub Pages does (%d PASS, 0 FAIL); on the real site once the pull "
    "request of 15 December 2026 is merged.\n"
    "- **15 December 2026: round 88. CentralLimit beta ver05," % PT)

for path, text in TEXT.items():
    open(path, 'w', encoding='utf-8').write(text)
print('done: the address in Chromium %d PASS, the check\'s test %d PASS, the check v2 0 failed' % (PT, CT))
