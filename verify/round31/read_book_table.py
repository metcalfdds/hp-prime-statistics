#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_book_table.py MANUSCRIPT.md OUT.json -- round 31 (29 Nov 2026): reads, from the manuscript of the book
(*Statisticles*, the text that its Word file is made of; the book's source is not in this repository), what the Prime
Loader's chapter lists must agree with:

  table     the table of the Statisticles in "How to use this book": each program with its Version cell and its cell
            "In this book", and the chapters that the cell names;
  advanced  the Statisticles that Appendix A describes one by one, in the appendix's order;
  chapters  for each of the 15 chapters: its number, its title (as printed, and without type marks for the Loader), the
            programs with a section of their own under "On the HP Prime", in the chapter's order, and "programs": every
            program whose cell names the chapter, the ones with a section first.

It stops if a chapter gives a section to a program whose cell does not name that chapter, or if a cell names a chapter
that never mentions the program.  The book's own verification (verify142_v1.py, check R2) makes the same two checks."""
import io, json, re, sys

src, out = sys.argv[1], sys.argv[2]
T = io.open(src, encoding='utf-8').read()
m = re.search(r'Roger D\. Metcalf\. (Draft \d+, \d+ \w+ \d{4})\.', T)
draft = m.group(1) if m else '?'
BODY = T[:T.find('\n# References')]
L = BODY.split('\n')
i0 = [i for i, l in enumerate(L) if l.startswith('| Program | Version | In this book')][0]
table, order = {}, []
for l in L[i0 + 2:]:
    if not l.startswith('|'):
        break
    c = [x.strip() for x in l.strip('|').split('|')]
    chs = sorted({int(x) for mm in re.finditer(r'Chapters? ([\d, ]+)', c[2]) for x in mm.group(1).split(',') if x.strip()})
    table[c[0]] = {'version': c[1], 'in_this_book': c[2], 'chapters': chs}
    order.append(c[0])
assert len(order) == 36, len(order)
heads = [(mm.start(), mm.group(0)) for mm in re.finditer(r'(?m)^# .*$', BODY)]
part = {}
for k, (p, h) in enumerate(heads):
    part[h] = BODY[p:heads[k + 1][0] if k + 1 < len(heads) else len(BODY)]
appA = [v for h, v in part.items() if h.startswith('# Appendix A.')][0]
advanced = re.findall(r'^### (\w+)$', appA[appA.find('## Our advanced'):appA.find('## Six more tools')], re.M)
assert len(advanced) == 14 and all(a in table for a in advanced), advanced
chapters = []
for h, v in part.items():
    mm = re.match(r'# Chapter (\d+)\. (.*)$', h)
    if not mm:
        continue
    n, title = int(mm.group(1)), mm.group(2).strip()
    on = v[v.find('## On the HP Prime'):v.find('## Prime Time')]
    sections = []
    for x in re.findall(r'^### (.*)$', on, re.M):
        for p in order:
            if re.search(r'(?<![A-Za-z0-9])' + re.escape(p) + r'(?![A-Za-z0-9])', x) and p not in sections:
                sections.append(p)
    named = [p for p in order if n in table[p]['chapters']]
    stray = [p for p in sections if p not in named]
    silent = [p for p in named if not re.search(r'(?<![A-Za-z0-9])' + re.escape(p) + r'(?![A-Za-z0-9])', v)]
    if stray or silent:
        sys.exit('STOP: Chapter %d: a section for %s, whose cell does not name the chapter; the cell of %s names the chapter, which never mentions it' % (n, stray, silent))
    chapters.append({'num': n, 'title': title, 'loader_title': re.sub(r'[*`]', '', title), 'sections': sections,
                     'programs': sections + [p for p in named if p not in sections]})
chapters.sort(key=lambda c: c['num'])
assert [c['num'] for c in chapters] == list(range(1, 16))
json.dump({'draft': draft, 'read_from': 'manuscript.md of the book\'s build (the text that the Word file of this draft is made of)',
           'table': {p: table[p] for p in order}, 'advanced': advanced, 'chapters': chapters},
          io.open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('%s: %d programs in the table, %d advanced, %d chapters' % (draft, len(order), len(advanced), len(chapters)))
for c in chapters:
    extra = [p for p in c['programs'] if p not in c['sections']]
    print('  Chapter %2d: %s%s' % (c['num'], ', '.join(c['sections']), ('   | named with no section of its own: ' + ', '.join(extra)) if extra else ''))
