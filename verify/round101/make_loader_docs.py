#!/usr/bin/env python3
"""make_loader_docs.py -- round 101 (21 Dec 2026): CLAUDE.md, prime-loader/README.md and verify/README.md name the
Prime Loader v3r and this round.  Exact replacements, each old text found exactly as often as the table says.
The counts it writes come from the round's saved outputs: test_loader_v3r_output.txt (its last line, "N PASS, 0 FAIL";
the script stops if any check failed) and pages_a11y_v1_output.txt.
Run from the repository's top folder:  python3 verify/round101/make_loader_docs.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


def tally(path):
    last = io.open(path, encoding='utf-8').read().strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if not m or m.group(2) != '0':
        sys.exit('make_loader_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


PASSES = tally('verify/round101/test_loader_v3r_output.txt')
A11Y = tally('verify/round101/pages_a11y_v1_output.txt')

V3R = ('### What v3r changes (21 December 2026): six Math Labs say "probability" and "proportion"\n\n'
       'v3r is v3q\'s page, built from the same starter pack v47, with six Math Labs in their next versions: '
       'EuclidLab_Claude, PerfectNumberLab_Claude, PiDigitsLab_Claude and PrimeRaceLab_Claude 1.01, and FirstDigitLab_Claude '
       'and LogicLab_Claude 1.02 (round 101, `verify/round101/README.md`). Their screens say "probability" and "proportion" '
       'where they said "chance" and "share"; nothing they work out changed. Each was Checked on the Virtual Calculator and '
       'run there through every screen whose words changed, with no line cut off, before its file went into '
       '`math-theory-claude/MathLabs_hpprgm.zip` (one red line of PrimeRaceLab_Claude\'s cannot come up with any count the '
       'lab takes; the round\'s README says why). '
       '`verify/round101/make_v3r.py` made the build and the template from v3q\'s: their names, the version note and '
       '`LAB_VERSION`. The 64 programs are v47\'s, so every Sample is as in v3q; the twelve Math Labs are 416,900 characters '
       'by the cable (415,556 in v3q). `tests/test_loader_v3r.js` is v3q\'s test with the new version, FirstDigitLab_Claude '
       '1.02, and one new check, of the twelve labs\' versions (`verify/round101/make_test_v3r.py`): %d PASS, 0 FAIL '
       '(`verify/round101/test_loader_v3r_output.txt`).\n\n' % PASSES)

RULE = ('reads `extras/showcase/` as round 81\'s check reads `programs/`.')
RULE_NEW = (RULE + ' Pull request #120 (Roger, 21 Dec 2026: the Volume IV Labs follow the same wording rule) gave the same '
            'words to six Math Labs and four parts of CipherLab, and round 101\'s `verify/round101/words_only.py` reads '
            'their quoted texts for the two words (what is left is the verb, as in "share no factor", and the locked '
            'example message of CipherLab) and checks that nothing but quoted texts and comments changed.')

ROUND100 = '**The usability check of Volumes II, III and IV; EpiStats beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03,'
ROUND101 = ('**"Probability" and "proportion" in the Math Labs and CipherLab, the ten programs Checked, their two zips and the '
            'Prime Loader v3r** (21 December 2026, round 101; `verify/round101/`, whose README is the round\'s account): '
            'pull request #120 gave six Math Labs (EuclidLab_Claude, PerfectNumberLab_Claude, PiDigitsLab_Claude and '
            'PrimeRaceLab_Claude 1.01, FirstDigitLab_Claude and LogicLab_Claude 1.02) and four parts of CipherLab '
            '(CipherLab1_Claude 1.02, CipherLab2_Claude 1.04, CipherLab4_Claude 1.02, CipherLab5_Claude 1.01) the words '
            '"probability" and "proportion" where they said "chance" and "share". `words_only.py`: with their quoted texts '
            'and comments taken out, the ten are main\'s files line for line, and the kit\'s lint finds what it found '
            'before. On the Virtual Calculator each gave "No errors in the program" at Check and was run through every '
            'screen whose words changed, with no line cut off (`vc/vc_record.txt`); one red line of PrimeRaceLab_Claude\'s '
            'cannot come up with any count the lab takes (`prime_race_p.py`). The files the calculator wrote back '
            '(`checked/`) are now in `math-theory-claude/MathLabs_hpprgm.zip` and `cipherlab/CipherLab_hpprgm.zip`. The '
            'Prime Loader v3r is v3q\'s page with the six new Math Labs: `tests/test_loader_v3r.js` %d PASS, 0 FAIL, the '
            'accessibility check %d PASS, 0 FAIL, `tools/current_check_v3.py` 0 failed.\n\n' % (PASSES, A11Y))

EDITS = [
    ('CLAUDE.md', '(`prime-loader/`, v3q since 21 Dec 2026, which is v3p\'s page built from starter pack v47,',
     '(`prime-loader/`, v3r since 21 Dec 2026, which is v3q\'s page with six Math Labs in their next versions, whose '
     'screens say "probability" and "proportion" where they said "chance" and "share" (`LAB_VERSION`; round 101); v3q, '
     'of 21 Dec 2026, was v3p\'s page built from starter pack v47,', 1),
    ('CLAUDE.md', RULE, RULE_NEW, 1),
    ('prime-loader/README.md', 'The page is one file, `PrimeLoader_v3q.html`, and also works offline',
     'The page is one file, `PrimeLoader_v3r.html`, and also works offline', 1),
    ('prime-loader/README.md', '### What v3q changes (21 December 2026): EpiStats beta ver03',
     V3R + '### What v3q changes (21 December 2026): EpiStats beta ver03', 1),
    ('prime-loader/README.md', '| `PrimeLoader_v3q.html` | The page, built: open this one.',
     '| `PrimeLoader_v3r.html` | The page, built: open this one.', 1),
    ('prime-loader/README.md', '| `loader_template_v3q.html` | The page\'s source,', '| `loader_template_v3r.html` | The page\'s source,', 1),
    ('prime-loader/README.md', '| `build_loader_v3q.py` | `python3 build_loader_v3q.py ../starter-pack/',
     '| `build_loader_v3r.py` | `python3 build_loader_v3r.py ../starter-pack/', 1),
    ('prime-loader/README.md', '| `tests/test_loader_v3q.js` | The Chromium test: `node tests/test_loader_v3q.js PrimeLoader_v3q.html ',
     '| `tests/test_loader_v3r.js` | The Chromium test: `node tests/test_loader_v3r.js PrimeLoader_v3r.html ', 1),
    ('verify/README.md', ROUND100, ROUND101 + ROUND100, 1),
]

for path, old, new, n in EDITS:
    raw = io.open(path, encoding='utf-8', newline='').read()
    crlf = '\r\n' in raw
    s = raw.replace('\r\n', '\n')
    c = s.count(old)
    if c != n:
        sys.exit('make_loader_docs: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:80]))
    s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
    print('changed', path, '(%s...)' % old[:50])
