#!/usr/bin/env python3
"""make_table.py -- writes verify/standard/RESULTS.md from results.json.  python3 verify/standard/make_table.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/results.json', encoding='utf-8'))
G = [('programs', 'The 65 main programs'), ('math-theory-claude', 'The 12 Math Labs'), ('cipherlab', 'The 5 parts of CipherLab'), ('showcase', 'The 6 showcase programs'), ('games', 'The 3 games'), ('sudoku', 'Sudoku'), ('number-theory-chatgpt', "ChatGPT's 8 Labs (tested and listed; the code faults of seven were mended in round 138, their words are ChatGPT's)"), ('templates', 'The 2 templates (tested and listed; a comment of HelloDice was mended in round 138)')]
ours = [d for d in D if d['group'] not in ('number-theory-chatgpt', 'templates')]
def passed(d): return all(v == 'pass' for v in d['points'].values())
o = ['# What each program has passed', '', 'Written by `make_table.py` from `results.json`; do not edit. The four points are explained in `README.md`. "Not checked" means that nothing was run for this standard on this version.', '',
     '**%d of %d programs have passed all four points.**' % (sum(map(passed, ours)), len(ours)), '', 'The four points were checked in a PPL runner on a PC, which is a simulation. The Virtual Calculator and a real HP Prime have their own columns.', '']
for g, t in G:
    L = sorted([d for d in D if d['group'] == g], key=lambda d: d['name'].lower())
    o += ['## ' + t, '', '| Program | Version | 1 Unusual entries | 2 Screen matches math | 3 Choices explained | 4 Saved tests | Date checked | Virtual Calculator | Real Prime |', '|---|---|---|---|---|---|---|---|---|']
    for d in L: o.append('| ' + ' | '.join([d['name'], d['version'] or 'none given'] + [d['points'][k] for k in '1234'] + [d['date'] or 'not checked', d['virtual'], d['prime']]) + ' |')
    o.append('')
    for d in L:
        for x in d['open']: o.append('- **%s, open:** %s' % (d['name'], x))
        if d['limits']: o.append('- **%s, not covered:** %s' % (d['name'], d['limits']))
    o.append('')
o += ['## Choices that wait for Roger', '']
for d in D: o += ['- **%s:** %s. Reason on record: %s.%s' % (d['name'], c['what'], c['reason'], ' Suggested: %s.' % c['suggested'] if c.get('suggested') else '') for c in d['choices'] if c['state'].startswith('waiting')]
o += ['', '## Faults found and mended', '', '| Program | What was wrong | Why it happened | Mended |', '|---|---|---|---|']
for d in D: o += ['| %s | %s | %s | %s |' % (d['name'], x['what'], x['cause'], x['date']) for x in d['fixed']]
open(H + '/RESULTS.md', 'w', encoding='utf-8').write('\n'.join(o).rstrip() + '\n'); print(len(D), 'programs;', sum(map(passed, ours)), 'of', len(ours), 'passed')
