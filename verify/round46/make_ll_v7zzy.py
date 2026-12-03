#!/usr/bin/env python3
"""make_ll_v7zzy.py -- round 46 (3 Dec 2026, morning): Lessons Learned v7zzy from v7zzx, by exact replacements.

    python3 verify/round46/make_ll_v7zzy.py        (after git mv docs/lessons-learned_v7zzx.md docs/lessons-learned_v7zzy.md)
"""
import io, os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'docs', 'lessons-learned_v7zzy.md')
s = io.open(P, encoding='utf-8').read()

R = [
    ('*Roger Metcalf & Claude · v7zzx · 1 December 2026, round 45: FDAES joins the Statisticles as a candidate,',
     '*Roger Metcalf & Claude · v7zzy · 3 December 2026, round 46: TankLab, the first of six games that show principles '
     'of statistics, a candidate, and its history read from the paper\'s own pages (v7zzx 1 December 2026, round 45: FDAES '
     'joins the Statisticles as a candidate,', 1),
    ('\n**What changed in v7zzx** (1 Dec 2026, night;',
     '\n**What changed in v7zzy** (3 Dec 2026, morning; round 46, `verify/round46/README.md`: TankLab beta ver01, a game: '
     'guess how many tanks a factory made from the serial numbers of a few captured tanks, beside the rule that '
     'statisticians used in World War II, with a page of many rounds that compares three rules; Roger, of six games: '
     '"Shoot--lets do them all-a bit of history of the serial number game would help"; `verify/verify_TankLab_beta_ver01.py`, '
     '44 checks, 0 failed; the monkey, 1,000 runs, 1,000 OK; Checked and toured on the Virtual Calculator):\n\n'
     '- **A history is read from the paper\'s own page** (§14 rule 100). The table of Ruggles and Brodie (1947, p. 89) was '
     'first read through a scan\'s text layer, which gave 1560 for June 1941 and could not read August 1942, where other '
     'accounts gave 1,550 for both; the help page left those two cells out until Roger sent the paper, whose page, read as '
     'an image, prints 1550 for both. The first draft of help page 2 also said "captured and destroyed" tanks and that '
     'German factories "numbered their parts in order"; the paper speaks of captured equipment, and of a series of numbers '
     'for each type of tank in bands allotted to the makers, and the page now says what the paper says.\n'
     '- **A formula on the screen keeps "letter minus number" inside parentheses of its own** (§14 rule 99). '
     '`tools/screen_text_v1.py` reads "m + m/k − 1" as "k − 1" without parentheses, inside "(m + m/k − 1)" too, because '
     'the slash comes before the k. The same number is m + (m − k)/k, which is also how the help page explains it: the '
     'largest number seen plus the average gap below it.\n'
     '\n**What changed in v7zzx** (1 Dec 2026, night;', 1),
    ('\n\n## 15 · Current fleet',
     '\n99. **A formula on the screen keeps "letter minus number" inside parentheses of its own** (v7zzy). '
     '`tools/screen_text_v1.py` reads "m/k − 1" as an expression "k − 1" with no parentheses of its own, whatever stands '
     'around it; write the formula another way (TankLab\'s m + (m − k)/k for m + m/k − 1) rather than leave it.\n'
     '100. **A history is read from the paper\'s own page** (v7zzy; rule 16). A number that a program quotes from a '
     'scanned paper is read from the page as an image, not from the scan\'s text layer, a web reader\'s summary or another '
     'account; a cell that cannot be settled is left out until it can be. Every sentence of a history page says only what '
     'the paper says, and the round keeps a record of what was read and where (`verify/round46/source_facts.json`).\n'
     '\n## 15 · Current fleet', 1),
    ('\n**A tenth candidate, not one of the 36** (round 45,',
     '\n**An eleventh candidate, not one of the 36** (round 46, v7zzy, 3 Dec 2026): **TankLab** beta ver01 '
     '(`candidates/TankLab_beta_ver01.txt`), the first of six games that show principles of statistics (Roger, 3 Dec 2026): '
     'the German tank problem. Each round captures k tanks numbered 1 to a secret N; the student guesses N and is scored '
     'beside the largest number seen, m, and the rule m + (m − k)/k; a page of rounds shows every round\'s errors; Many '
     'plays up to 2,000 rounds and draws the estimates of the largest, twice the average and the rule as bar charts; two '
     'help pages tell the history from Ruggles and Brodie (1947). Its verify script: 44 checks, 0 failed. Checked and '
     'toured on the Virtual Calculator; not yet run on a G1 or a G2.\n'
     '\n**A tenth candidate, not one of the 36** (round 45,', 1),
]
for a, b, n in R:
    c = s.count(a)
    if c != n:
        raise SystemExit('STOP: %r found %d times, not %d' % (a[:70], c, n))
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8').write(s)
print('wrote', P)
