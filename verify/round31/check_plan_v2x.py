#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_plan_v2x.py -- round 31 (29 Nov 2026): the Prime Loader page that the site opens, against the book's table.

Reads the page that prime-loader/index.html sends a browser on to, takes its catalog, and compares it with the record
that read_book_table.py wrote from the book's manuscript (book_table_draft142.json):
  P1  the catalog names the 36 programs of the table, and each program's label is the table's Version cell;
  P2  each chapter's list is the programs whose cell "In this book" names that chapter, the ones with a section of their
      own in the chapter first, in the chapter's order;
  P3  the advanced programs are the 14 that the book's Appendix A describes one by one, in the appendix's order;
  P4  each Sample for chapters holds what its chapters name, less the advanced programs, and TestChooser, and nothing else;
  P5  the advanced Samples hold the 14 and no other program, EpiStats alone in Advanced 1, and no program is in two of them;
  P6  no Sample is over the limit, and the limit is 1,500,000 characters;
  P7  the size that the catalog gives for each Sample is the count of the characters of its programs' sources in programs/
      (as the cable sends them: hp-prime-kit's normalized source), and the app counts as nothing, because it does not
      travel by the cable.

Run from the repository's root:   python3 verify/round31/check_plan_v2x.py [--kit PATH]"""
import glob, io, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
argv = sys.argv[1:]
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
if '--kit' in argv:
    KIT = argv[argv.index('--kit') + 1]
sys.path.insert(0, KIT)
bad = 0


def say(ok, msg):
    global bad
    bad += not ok
    print(('ok    ' if ok else 'FAIL  ') + msg)


BOOK = json.load(io.open('verify/round31/book_table_draft142.json', encoding='utf-8'))
idx = io.open('prime-loader/index.html', encoding='utf-8').read()
page_name = re.search(r'location\.replace\("(PrimeLoader_v\w+\.html)"', idx).group(1)
page = io.open(os.path.join('prime-loader', page_name), encoding='utf-8').read()
cat = json.loads(re.search(r'^const CAT = (.*);$', page, re.M).group(1))
T, ADV = BOOK['table'], BOOK['advanced']

say(sorted(cat['programs']) == sorted(T) and len(T) == 36 and all(cat['programs'][p]['version'] == T[p]['version'] for p in T),
    'P1 %s (loader %s) names the 36 programs of the table of %s, each with the label of its Version cell' % (page_name, cat['loader'], BOOK['draft']))
want = {c['num']: c['programs'] for c in BOOK['chapters']}
got = {c['num']: c['programs'] for c in cat['chapters']}
by_table = {n: sorted(p for p in T if n in T[p]['chapters']) for n in range(1, 16)}
say(got == want and all(sorted(want[n]) == by_table[n] for n in range(1, 16)) and [c['title'] for c in cat['chapters']] == [c['loader_title'] for c in BOOK['chapters']],
    'P2 each of the 15 chapters\' lists is the programs whose cell "In this book" names the chapter (%d names in all), the ones with a section of their own first, and each title is the book\'s'
    % sum(len(v) for v in want.values()))
say(cat.get('advanced') == ADV and len(ADV) == 14, 'P3 the advanced programs are the 14 of Appendix A, in the appendix\'s order: ' + ', '.join(ADV))
G = cat['groups']
wrong = []
for g in G[:5]:
    a, b = [int(x) for x in g['title'].replace('Chapters ', '').split('–')]
    w = {'TestChooser'} | {p for n in range(a, b + 1) for p in want[n] if p not in ADV}
    if set(g['programs']) != w or len(g['programs']) != len(w):
        wrong.append((g['title'], sorted(set(g['programs']) ^ w)))
say([g['title'] for g in G] == ['Chapters 1–3', 'Chapters 4–6', 'Chapters 7–9', 'Chapters 10–12', 'Chapters 13–15', 'Advanced 1', 'Advanced 2', 'Advanced 3'] and not wrong,
    'P4 each of the five Samples for chapters holds what its chapters name, less the advanced programs, and TestChooser, and nothing else (%s)' % (wrong or 'none differs'))
adv_all = [p for g in G[5:] for p in g['programs']]
say(sorted(adv_all) == sorted(ADV) and len(adv_all) == len(set(adv_all)) and G[5]['programs'] == ['EpiStats'] and not (set(adv_all) & {p for g in G[:5] for p in g['programs']}),
    'P5 Samples 6 to 8 hold the 14 advanced programs and no other, each once, with EpiStats alone in Advanced 1 (Advanced 2: %d programs; Advanced 3: %d)' % (len(G[6]['programs']), len(G[7]['programs'])))
say(cat.get('limit') == 1500000 and all(g['chars'] <= cat['limit'] for g in G),
    'P6 no Sample is over the limit of 1,500,000 characters: ' + '; '.join('%s %s' % (g['title'].replace('–', '-'), format(g['chars'], ',')) for g in G))
from hpkit import program as kitprog  # noqa: E402


def chars(p):
    f = glob.glob('programs/%s_beta_ver??.txt' % p)
    assert len(f) == 1, (p, f)
    if cat['programs'][p]['src'] is None:        # the app: it does not travel by the cable
        return 0
    return len(kitprog.normalize_source(io.open(f[0], encoding='utf-8').read()).rstrip())


sizes = [(g['title'], g['chars'], sum(chars(p) for p in g['programs'])) for g in G]
near = [s for s in sizes if abs(s[1] - s[2]) > 2]
say(not near, 'P7 the size of each Sample in the catalog is the count of the characters of its programs\' sources in programs/, within the blank space that ends a file (%s)'
    % ('; '.join('%s %s against %s' % (s[0].replace('–', '-'), format(s[1], ','), format(s[2], ',')) for s in sizes)))
print('\n%d checks, %d failed' % (7, bad))
sys.exit(1 if bad else 0)
