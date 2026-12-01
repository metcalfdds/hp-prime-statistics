#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_notes_r44.py -- round 44 (1 Dec 2026): the seven change notes, docs/changes/<Name>_beta_verNN_CHANGES.md, from the
build's tables (make_round44.py), the files' line numbers (difflib against the files on main), and the round's records
(the verify scripts' outputs, the gate's records, the monkey tests and the Virtual Calculator's record).
Run from the repository's root, after the checks and the tour:   python3 verify/round44/make_notes_r44.py
"""
import difflib, io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'verify', 'round44'))
import make_round44 as B  # noqa: E402


def rd(p):
    return io.open(p, encoding='utf-8').read()


def n(x):
    return '{:,}'.format(x)


V = rd('verify/verify_round44_v1_output.txt')
m = re.search(r'^(\d+) checks, 0 failed', V, re.M)
if not m:
    sys.exit('STOP: verify_round44_v1.py has not ended with 0 failed')
NV = int(m.group(1))
SEEDS = int(re.search(r'\((\d+) seeds a program', V).group(1))
VI = rd('verify/verify_IDLab_beta_ver02_output.txt')
mi = re.search(r'^(\d+) checks, 0 failed', VI, re.M)
if not mi:
    sys.exit('STOP: verify_IDLab_beta_ver02.py has not ended with 0 failed')
NI = int(mi.group(1))
REC = rd('verify/round44/vc_record.txt')
LOG = rd('verify/round44/check_log.txt')

WHY_YEAR = ('Round 44 of 1 December 2026, found while the text of the second volume\'s chapters was written. The *Handbook of '
            'Forensic Statistics* (Banks, Kafadar, Kaye and Tackett, editors; CRC Press) was cited as 2020. The book\'s own '
            'copyright page says "First edition published 2021" and "© 2021" (the author\'s copy, read by tesseract on 1 December '
            '2026; that copy is the paperback of 2022, a reprint), Routledge\'s page for the book says "Copyright 2021", and the '
            'catalogue of the Texas A&M University Libraries gives "Chapman & Hall/CRC, 2021". So every citation of the Handbook, '
            'and of the chapters that it holds, says 2021 now. A citation must be "dead on accurate" (the book\'s style rules, rule '
            '4.2), and a student who looks the book up by its year should find it.')
WHY_COLOR = ('Round 44 of 1 December 2026, found while the text of the second volume\'s chapters was written. LRLab, GlassLab '
             'and TippettLab draw the prosecution\'s side (Hp; the same source) in blue and the defense\'s side (Hd; a different '
             'source) in magenta. IDLab\'s stature page drew "if him" (the identification, which is Hp) in magenta and "if '
             'someone else" (Hd) in blue, the other way round, so that a student who read the second volume\'s Chapter 2 (LRLab) '
             'and then its Chapter 5 (IDLab) would meet the two colors swapped.')
BOOK = {
    'LRLab': 'Help pages 5 and 6 say "(2021)". No menu item moved and no page changed in any other way. The second volume\'s '
             'Draft 4 already cites the Handbook as 2021 (Aitken and Taroni, 2021).',
    'GlassLab': 'Two help pages say 2021. No menu item moved and no page changed in any other way.',
    'NetLab': 'Two help pages say 2021. No menu item moved and no page changed in any other way.',
    'ProfileLab': 'Four help pages and the help line of the form for θ say 2021, and help page 7 says that the FBI\'s database '
                  'held about 18 million profiles "when Weir wrote" (his chapter, p. 255: "There are currently 18 million '
                  'profiles in NDIS"), where it said "in 2020". No menu item moved.',
    'TippettLab': 'One help page says 2021. No menu item moved and no page changed in any other way.',
    'LineupLab': 'Two help pages say 2021. No menu item moved and no page changed in any other way.',
    'IDLab': 'The stature page (Figure 5.2 of the second volume\'s draft) shows the curve for "if him" in blue and the curve for '
             '"if someone else" in magenta, and the draft\'s text and caption say so. No menu item moved and no text changed.',
}
G1 = {
    'LRLab': 'Menu, Help: on page 5, "as Aitken and Taroni give it (2021):"; on page 6, "Aitken and Taroni (2021) begin weak".',
    'GlassLab': 'Menu, Help: "The Handbook of Forensic Statistics (2021) adds that the" on its page, and "and Tackett, 2021, '
                'Chapter 18)" on page 9.',
    'NetLab': 'Menu, Help: "Handbook of Forensic Statistics, 2021, Chapter 8," on its page, and "(2021), Chapter 8," on the page '
              'of sources.',
    'ProfileLab': 'The soft key θ: the form\'s help line reads "Weir (2021): 0.01 to 0.05". Menu, Help: page 7 ends "when Weir '
                  'wrote (Weir, 2021).", and page 8 names "the Handbook of Forensic Statistics (2021)."',
    'TippettLab': 'Menu, Help: "Handbook of Forensic Statistics, 2021, p. 23)."',
    'LineupLab': 'Menu, Help: "2021, Chapter 21, pp. 499 and 500)." and "Forensic Statistics, 2021, Chapter 21."',
    'IDLab': 'Down twice to Stature, the soft key Detail: the taller, narrower curve and its label "if him (1,829 mm tall)" are '
             'blue, and the lower, wider curve and "if someone else" are magenta.',
}

for name, (old, new, reps, ent) in B.PROGRAMS.items():
    s_old = B.old_source(old)
    s_new = rd(os.path.join('candidates', new + '.txt'))
    l1, l2 = s_old.split('\n'), s_new.split('\n')
    sm = difflib.SequenceMatcher(None, l1, l2, autojunk=False)
    items = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        if tag == 'insert':
            items.append('**The header\'s history** (lines %d to %d): a new entry, round 44\'s, which says what changed and why.' % (j1 + 1, j2))
            continue
        what = []
        for a, b, k, w in reps:
            if any(x.strip() and x.strip() in '\n'.join(l2[j1:j2]) for x in b.split('\n')):   # an empty piece is in every hunk
                what.append(w)
        rng = ('line %d' % (j1 + 1)) if j2 - j1 == 1 else ('lines %d to %d' % (j1 + 1, j2))
        olds = ' / '.join(l.strip() for l in l1[i1:i2])[:200]
        news = ' / '.join(l.strip() for l in l2[j1:j2])[:200]
        items.append('**%s** (%s): `%s` became `%s`.' % (', '.join(sorted(set(what))) or 'a line', rng, olds, news))
    vline = [l for l in V.split('\n') if l.strip().startswith('%s:' % name) and 'seeds in' in l]
    hl = [l for l in V.split('\n') if l.strip().startswith('%s:' % name) and 'help pages drawn' in l]
    mo = rd('verify/monkey_%s_output.txt' % new)
    mm = re.search(r'(\d+) runs, 120 events each, (\d+) s', mo)
    ok = re.search(r'^\s+OK\s+(\d+)', mo, re.M)
    if not (mm and ok and ok.group(1) == mm.group(1) == '1000'):
        sys.exit('STOP: the monkey test of %s has not ended with 1,000 OK' % new)
    ck = re.search(r'^%s \| editor title .*? \| box \'@ No errors in the program\' \| (\d\d:\d\d)' % new, LOG, re.M)
    if not ck:
        sys.exit('STOP: no Check of %s in the log' % new)
    tour = re.search(r'^%s: (.*)$' % name, REC, re.M)
    if not tour:
        sys.exit('STOP: no tour of %s in the record' % name)
    out = ['# %s: changes (1 December 2026)' % new, '',
           WHY_COLOR if name == 'IDLab' else WHY_YEAR, '',
           '## What changed', '']
    out += ['%d. %s' % (i + 1, t) for i, t in enumerate(items)]
    out += ['', 'No other line changed. The file has %s lines (%s had %s).' % (n(s_new.count('\n')), old, n(s_old.count('\n'))), '',
            '## For the book', '', BOOK[name], '', '## Checks', '']
    out.append('- `verify/verify_round44_v1.py` (one script for the round\'s seven programs; its output is beside it): %d checks, '
               '0 failed. For %s: T1 (`verify/round44/make_round44.py` writes the file from %s as main had it, and every line '
               'that differs is one of its replacements, which read back gives the old line, or a line of the header\'s new entry)%s, '
               'T2 (the gate\'s record, `case_scan_v3.py --strict`, the fleet\'s names, the screen text, and no citation of the '
               'Handbook as 2020)%s and T4 (%d seeds of the same random keys on the old file and the new one: %s).' % (
                   NV, name, old,
                   '' if name == 'IDLab' else ', T3 (Help drawn in the harness in both files: %s, and each changed line fits '
                   'the screen at the Virtual Calculator\'s glyph widths)' % (hl[0].split(';', 1)[0].split(': ', 1)[1] if hl else ''),
                   '', SEEDS, vline[0].split(': ', 1)[1] if vline else ''))
    if name == 'IDLab':
        out.append('- `verify/verify_IDLab_beta_ver02.py` (beta ver01\'s script on the new file, with S1b, the colors of the '
                   'stature page in the source, and B7b, the labels\' colors on every stature page that the harness drew; its '
                   'output is beside it): %d checks, 0 failed, the checked file (Z1) among them.' % NI)
    out.append('- `tools/ppl_gate_v1e.py` (`verify/round44/gate_%s.txt`): PASS, the kit\'s lint 0 errors.' % new)
    out.append('- The monkey test (`tools/monkey_v1b.py candidates/%s.txt "%s()" --runs 1000 --lists`): 1,000 runs, 1,000 OK, %s s '
               '(`verify/monkey_%s_output.txt`).' % (new, name, n(int(mm.group(2))), new))
    out.append('- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 1 Dec 2026: Program Catalog, Edit, '
               'Check at %s under the name %s: "No errors in the program". That Checked file was collected before anything ran '
               '(`candidates/%s_checked.zip`). Then: %s' % (ck.group(1), new, new, tour.group(1)))
    out += ['', '## On a G1 or a G2', '', 'Not yet on a G1 or a G2. The check, which takes a minute:', '',
            '1. Put `%s.hpprgm` on the calculator (from `candidates/%s_checked.zip`, with the Connectivity Kit), and take any older '
            'copy of %s off first, because two copies share one pool of routine names.' % (new, new, name),
            '2. Run it from the Program Catalog. The opening page says "beta %s".' % new.split('_')[-1],
            '3. %s' % G1[name], '',
            '## Unresolved', '', '- Not yet on a G1 or a G2.', '']
    io.open('docs/changes/%s_CHANGES.md' % new, 'w', encoding='utf-8').write('\n'.join(out))
    print('docs/changes/%s_CHANGES.md: %d items' % (new, len(items)))
