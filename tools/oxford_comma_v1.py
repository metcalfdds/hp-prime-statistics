#!/usr/bin/env python3
"""oxford_comma_v1.py -- finds a list of three or more things with no comma before its last "and" or "or" (30 Dec 2026, round 150; Roger:
"House style is to use the Oxford comma--sweep everything for that").

    python3 tools/oxford_comma_v1.py                  every program's screen texts, and the pages and READMEs that a reader opens
    python3 tools/oxford_comma_v1.py FILE ...         these files only (.txt programs, .html pages, .md documents)
    python3 tools/oxford_comma_v1.py --looked-at ...  adds what is found to the list of places that a person has read and left

A script cannot tell a list ("red, white and blue") from a pair after a comma ("in 1977, Landis and Koch"), so it asks: it names each place where
"and" or "or" has no comma before it, and a comma stands earlier in the same sentence with at most four words between.  A person reads the place,
and puts the comma in, or takes it into tools/oxford_comma_looked_at_v1.json with --looked-at.  It must end with 0 new places.  Not looked at:
a program's comments, and the records of what was done on a day (docs/changes, docs/dev, verify, and the Lessons Learned).  A quotation, the title
of somebody else's work, and the name of a firm keep the commas that they have."""
import glob, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SEEN = os.path.join(ROOT, 'tools', 'oxford_comma_looked_at_v1.json')
PROGRAMS = ('programs/*.txt', 'candidates/*_beta_ver??.txt', 'extras/showcase/*_beta_ver??.txt', 'extras/games/*_beta_ver??.txt', 'extras/sudoku/*_beta_ver??.txt', 'extras/retro/*_beta_ver??.txt',
            'math-theory-claude/*_Claude.txt', 'cipherlab/*_Claude.txt')
PAGES = ('README.md', 'START_HERE.md', 'index.html', '*/index.html', 'math-theory-claude/*_web.html', 'cipherlab/*_web.html', 'data-loader/page_template_v*.html', 'prime-loader/loader_template_v*.html',
         'tools/beta_bundle_start_here_v*.html', 'beta-bundle/README.md', 'starter-pack/README.md', 'docs/*-guide.md', 'docs/README.md')


def texts(path):
    "the texts of a file: each quoted text of a program's code, or each paragraph of a page"
    raw = open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    if path.endswith('.txt') and re.search(r'(?m)^(EXPORT|#pragma)\b', raw):
        for l in raw.split('\n'):
            i = 0; code = ''                               # the line without its comment
            while i < len(l):
                if l[i] == '"': j = l.find('"', i + 1); j = len(l) if j < 0 else j; code += l[i:j + 1]; i = j + 1; continue
                if l.startswith('//', i): break
                code += l[i]; i += 1
            yield from re.findall(r'"([^"]*)"', code)
        return
    if path.endswith('.html'):
        raw = re.sub(r'(?is)<!--.*?-->|<(script|style|svg|pre)\b.*?</\1>', ' ', raw)
        raw = re.sub(r'(?i)</?(p|h[1-6]|li|ul|ol|td|th|tr|div|section|figcaption|figure|summary|details|br|img|header|footer|nav|button|title|dt|dd|label|option)\b[^>]*>', '\n\n', raw); raw = html.unescape(re.sub(r'<[^>]*>', '', raw))
    for p in re.split(r'\n\s*\n|\n(?=\s*(?:[-*|]|\d+\.) ?)|\|', raw): yield ' '.join(p.split())


def places(t):
    for m in re.finditer(r'\s(?:and/or|and|or|&)(?=\s)', t, re.I):
        g = m.start(); before = t[:g]
        if not before or before[-1] in ',;:.?!(\u2014': continue
        b = max([x.end() for x in re.finditer(r'[.?!:;]\s', before)] or [0]); s = before[b:]; k = [x.start() for x in re.finditer(r',(?!\d{3})', s)]
        if not k or len(s[k[-1] + 1:].split()) > 4: continue
        yield before[-48:], t[g:g + 22]


if __name__ == '__main__':
    add = '--looked-at' in sys.argv; F = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted({p for g in PROGRAMS + PAGES for p in glob.glob(os.path.join(ROOT, g))})
    seen = json.load(open(SEEN, encoding='utf-8')) if os.path.exists(SEEN) else []; known = set(seen); new = 0; total = 0
    for p in F:
        for t in texts(p):
            for a, z in places(t):
                total += 1; key = a + '\u25b2' + z
                if key in known: continue
                known.add(key); new += 1; seen.append(key)
                if not add: print('%s: %s' % (os.path.relpath(p, ROOT), key))
    if add: json.dump(sorted(seen), open(SEEN, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    print('%d files, %d places with no comma before "and" or "or": %d %s' % (len(F), total, new, 'added to the list of places looked at' if add else 'new')); sys.exit(1 if new and not add else 0)
