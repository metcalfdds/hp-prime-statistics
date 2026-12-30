#!/usr/bin/env python3
"""count_words.py -- (29 Dec 2026, round 149) looks for an exact number of our programs on the pages that a reader opens.

    python3 verify/round149/count_words.py

It reads the text of each page in PAGES (the tags of a web page are taken out first, and so are its scripts, because
the Prime Loader's page counts its own catalog when it opens) and prints every "71 programs", "seventy-one
Statisticles", "all 71" and the like.  Any number from 30 to 199 counts, in figures or in words, so an old number is
found as well as today's.  ALLOWED holds the few places that say another thing.  It ends with 1 when it finds one.
"""
import glob, html, io, os, re, sys, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PAGES = ['README.md', 'START_HERE.md', 'index.html', 'docs/README.md', 'starter-pack/README.md', 'starter-pack/index.html',
         'beta-bundle/README.md', 'beta-bundle/index.html', 'program-index/index.html', 'math-labs/index.html',
         'data-loader/index.html', 'prime-loader/index.html', 'extras/README.md', 'extras/games/README.md',
         'extras/showcase/README.md', 'extras/sudoku/README.md', 'extras/retro/README.md', 'math-theory-claude/README.md',
         'cipherlab/README.md', 'tools/beta_bundle_start_here_v2.html', 'docs/ppl-rules-for-any-assistant.md']
PAGES += glob.glob('data-loader/DataLoader_v*.html')
TENS = '(?:thirty|forty|fifty|sixty|seventy|eighty|ninety)'
NUM = r'(?:[3-9]\d|1\d\d|%s(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?)' % TENS
R = re.compile(r'(?<![\w.,/-])(?:all (?:of (?:the|our) )?%s\b(?! ?(?:%%|px|percent|degrees))|%s(?: (?:of|the|our|free|teaching|statistics|HP|Prime|PPL|other|new)){0,4}'
               r' [*_]?(?:Statisticles?|programs?)\b)' % (NUM, NUM), re.I)
# a page and a few words of the place, each a dated record or another count
ALLOWED = [('START_HERE.md', 'commas in big numbers, all 30 programs'),
           ('START_HERE.md', 'all 30 were Checked on the Virtual Calculator')]

def text(f, s):
    if f.endswith('.html'):
        s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S)
        s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s)

found = read = 0
bundle = glob.glob('beta-bundle/*.zip')[0]
z = zipfile.ZipFile(bundle)
directions = [n for n in z.namelist() if n.endswith('START_HERE.html')][0]
todo = [(f, io.open(f, encoding='utf-8').read()) for f in PAGES if os.path.exists(f)] + [(bundle + ': START_HERE.html', z.read(directions).decode('utf-8'))]
for f, s in todo:
    t = text(f.split(': ')[-1], s)
    read += 1
    for m in R.finditer(t):
        place = t[max(0, m.start() - 60):m.end() + 40]
        if any(f == a and b in place for a, b in ALLOWED):
            continue
        found += 1
        print('FOUND', f, '|', place)
print('%d pages read, %d exact numbers of our programs found' % (read, found))
sys.exit(1 if found else 0)
