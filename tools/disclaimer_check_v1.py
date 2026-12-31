#!/usr/bin/env python3
"""disclaimer_check_v1.py -- (30 Dec 2026, round 151) IS THE SAME DISCLAIMER ON EVERY PAGE OF THE SITE?

Roger, 30 Dec 2026: "Your wording is great—please use this disclaimer throughout all", and "Yes, everywhere".  The wording is in
tools/disclaimer_v1.txt.  Only its first words change with the place: "This page, our books, and our Statisticles" on a web page,
"This repository, ..." in a README, "This bundle, ..." in the directions of the Beta Bundle.  The books, the website, the slides,
and the handouts have the same paragraph, and they are not in this repository.

    python3 tools/disclaimer_check_v1.py

It reads each page that stays open, the front README, the README of the other calculators, and the directions inside the newest
Beta Bundle, takes the tags and the stars away, and asks that the paragraph stands there once, word for word, with Statisticles in
italics, and that the older sentence ("Not affiliated with or endorsed by ...") is gone.  A new web page gets the paragraph too:
the check fails for a page that it finds and that has none."""
import glob, html, io, os, re, sys, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SAY = re.sub(r'\s+', ' ', io.open('tools/disclaimer_v1.txt', encoding='utf-8').read()).strip()
SENDS = {'starter-pack/index.html', 'prime-loader/index.html', 'data-loader/index.html', 'beta-bundle/index.html'}     # these only send the browser on


def plain(s, md=False):
    if not md: s = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S)))
    return re.sub(r'\s+', ' ', html.unescape(s).replace('*', '') if md else s)


def look(name, s, first, md=False):
    want = SAY.replace('@@FIRST@@', first + ' Statisticles'); p = plain(s, md); why = []
    if p.count(want) != 1: why.append('the paragraph stands %d times' % p.count(want))
    if p.count('do not sponsor or endorse them') != 1: why.append('its words stand %d times' % p.count('do not sponsor or endorse them'))
    if (first + (' *Statisticles* are' if md else ' <i>Statisticles</i> are')) not in re.sub(r'\s+', ' ', s): why.append('Statisticles is not in italics')
    if 'Not affiliated with or endorsed' in p: why.append('the older sentence is still there')
    print(('PASS ' if not why else 'FAIL ') + name + ('' if not why else '  ' + '; '.join(why))); return not why


pages = sorted(f for f in [g.replace(os.sep, '/') for g in ['index.html'] + glob.glob('*/index.html') + glob.glob('*/*_web.html') + glob.glob('prime-loader/PrimeLoader_v*.html') + glob.glob('data-loader/DataLoader_v*.html')] if f not in SENDS)       # os.sep: on Windows glob gives a\b, and SENDS has a/b
ok = [look(f, io.open(f, encoding='utf-8').read(), 'This page, our books, and our') for f in pages]
ok += [look(f, io.open(f, encoding='utf-8').read(), 'This repository, our books, and our', True) for f in ('README.md', 'other-calculators/README.md')]
for z in glob.glob('beta-bundle/*.zip'):
    ok.append(look(z + ', START_HERE.html', zipfile.ZipFile(z).read('START_HERE.html').decode('utf-8'), 'This bundle, our books, and our'))
print('\n%d PASS, %d FAIL' % (sum(ok), len(ok) - sum(ok))); sys.exit(0 if all(ok) else 1)
