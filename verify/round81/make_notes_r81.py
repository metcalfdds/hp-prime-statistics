#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_notes_r81.py -- round 81 (13 Dec 2026): the change note of each of the 48 programs, docs/changes/<file>_CHANGES.md.

Each note is written from the round's own records, so that no line number or count is typed by hand:
  - the lines that changed, old beside new, from a comparison of the file on main with the new file;
  - what the header's entry says (the build's tables);
  - the round's check (verify/verify_round81_v1_output.txt), the gate's record (verify/round81/gates/), the time of
    the Check on the Virtual Calculator (verify/round81/check_log.txt), the zip of the Checked file
    (verify/round81/checked/), and what was looked at on the Virtual Calculator (LOOKS, below, from vc_record.txt);
  - the changed texts that no run of the same keys drew (verify/round81/verify_record.json).

    python3 verify/round81/make_notes_r81.py
"""
import difflib, io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import make_round81 as B
os.chdir(ROOT)
OUT = io.open('verify/verify_round81_v1_output.txt', encoding='utf-8').read()
REC = json.load(open('verify/round81/verify_record.json'))
CHK = io.open('verify/round81/check_log.txt', encoding='utf-8').read()
LOOKS = json.load(open('verify/round81/vc_looks.json')) if os.path.exists('verify/round81/vc_looks.json') else {}
FIRST = ('TankLab', 'MontyLab', 'RiskLab', 'SampleLab', 'AgreeLab')

# what a reader of the book, or of another document, needs to know: a menu item, a soft key, a title or a returned
# line whose words changed (the places stay the same)
BOOK = {
  'GaltonBoard': 'The menu\'s seventh item reads "Right-bounce probability p" (it was "Chance of a right bounce p"), in the same place, and its form is titled "Probability of a right bounce".',
  'RateLab': 'The third soft key of the cities\' page reads "Towns" (it was "Chance"), and the menu\'s second item reads "40 towns, one true rate" (it was "Chance and small towns"), in the same places. Help page 3 is titled "Random variation and small towns".',
  'ProfileLab': 'The third soft key of the trio\'s page reads "Father" (it was "Chance"), in the same place, and the page that it opens is titled "The probability that he is the father".',
  'NetLab': 'The menu\'s fourth item and the page that it opens read "The tables of probabilities" (they were "The tables of chances"), in the same place. Help page 6 is titled "The probability before". The column of the page Every is headed "prob.".',
  'FitCheck': 'The items of two menus read "My counts D1, equally likely" and "My counts D1, proportions D2" (the goodness-of-fit menu) and "D1 counts, equally likely" and "D1 counts, D2 proportions" (the menu of your own data), in the same places; they were "equal shares" and "shares in D2" or "D2 shares".',
  'LineupLab': 'The second item of the menu "How often are suspects guilty?" reads "Type a percent, from 1 to 99%" (it was "Type a share, from 1 to 99%"), in the same place.',
  'RTMLab': 'The first slider is labeled "Proportion that is luck" (it was "Share that is chance").',
  'RRLab': 'The first slider is labeled "The true proportion" (it was "The true share").',
  'HotSpotLab': 'Help page 1 is titled "Hot spots, or random scatter?" (it was "Hot spots, or chance?").',
  'IDLab': 'The line that IDLab returns ends "...; with N = 40,479, it is him with probability 98.7%; see ID_VALS" (it said "the chance that it is him is 98.7%").',
  'OCLab': 'The line that OCLab returns says "the probability of each at the marker is in OC_PA" (it said "the chance").',
  'CentralLimit': 'The form of the geometric population reads "Probability of success per try, between 0 and 1".',
  'AgreeLab': 'Help page 1 is titled "Agreement beyond coincidence", and the page of the null curve "Null curve: kappa if only coincidence".',
  'BayesLab': 'On the page of two proportions the label reads "Probability that" (it was "Chance that").',
  'TippettLab': 'The plot\'s title reads "Tippett plot: the proportion of LRs larger".',
  'LRLab': 'The two forms are titled "If Hp: the probability of the type" and "If Hd: the probability of the type".',
  'DesignChooser': 'The third question reads "Can a random draw decide who gets the treatment: a coin flip, a random number?", its first answer "Yes.  A random draw can put each person into a group.", and that answer\'s words in the line "So far" are "at random".',
  'ScatterLab': 'Help page 2 is titled "r squared, the proportion explained".',
  'DNAMixLR': 'The help line at the foot of the form "Locus N" reads "DIFFERENT alleles in the mixed profile: 2 to 8", and the help line of the form "Coancestry coefficient" reads "0 = product rule; 0.01 usual; 0.03 conservative". Each of the two was 58 characters long and wider than the screen (387 and 359 pixels at the font of a form\'s help line, on a screen of 320), which the round found when it measured the forms\' help lines.',
}


def sec(name):
    """the lines of the round's check that are about one program"""
    return [l.strip() for l in OUT.split('\n') if re.search(r'\b%s\b' % re.escape(name), l)]


def note(name):
    old, new, where, reps, what, fit, box = B.PROGRAMS[name]
    a = B.old_source(old).split('\n'); b = io.open('programs/%s.txt' % new, encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    items = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        if tag == 'insert':
            items.append('**The header\'s history** (lines %s to %s): a new entry, round 81\'s, which says what changed and why.' % ('{:,}'.format(j1 + 1), '{:,}'.format(j2)))
            continue
        ol, nl = a[i1:i2], b[j1:j2]
        for k in range(max(len(ol), len(nl))):
            o = ol[k].strip() if k < len(ol) else ''; n = nl[k].strip() if k < len(nl) else ''
            if o == n:
                continue
            kind = 'the title line' if n.startswith('// ') and ' - beta ver' in n else 'line'
            items.append('**%s %s**: `%s` became `%s`.' % (kind if kind != 'line' else 'Line', '{:,}'.format(j1 + k + 1), o.replace('`', "'"), n.replace('`', "'")))
    lines = sec(name)
    t4 = next((l for l in lines if 'seeds in' in l), '')
    m = re.search(r'(\d+) seeds in (\d+) s; (\d+) the same in both(?: \((\d+) of them word for word[^)]*\))?, (\d+) not; (\d+) stopped \(the same in both\); (\d+) ended by the 60-second clock \(not compared\); (\d+) of the (\d+) changed texts were drawn', t4)
    t3 = next((l for l in lines if 'new lines measured at their widest' in l), '')
    m3 = re.search(r'(\d+) new lines measured at their widest, each inside its room; the least room left is (-?\d+) pixels', t3)
    boxes = next((l for l in lines if 'changed message boxes' in l), '')
    fails = [l for l in lines if l.startswith('FAIL')]
    assert m and m3 and not fails, (name, t4[:80], t3[:80], fails[:1])
    cks = re.findall(r'^%s \| editor title [^\n]*\| box \'[^\']*No errors in the program\' \| (\d\d:\d\d)' % re.escape(new), CHK, re.M)
    assert cks, name
    ck_time = cks[-1]                    # the last Check is the one of the file as it is (DNAMixLR was built again and Checked again)
    unseen = REC['unseen'].get(name, [])
    gate = io.open('verify/round81/gates/gate_%s.txt' % new, encoding='utf-8').read()
    assert 'RESULT: PASS' in gate
    nl_new, nl_old = len(b) - 1, len(a) - 1
    L = []
    L.append('# %s: changes (13 December 2026)\n' % new)
    L.append('Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don\'t like the use of the word "share" instead of "proportion"" and '
             '"I don\'t like the reference to "chances" instead of probability"; and of the programs, whose screens the book\'s figures show (13 December 2026, 07:40): '
             '"Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book\'s now: "probability" '
             'for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. '
             'Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to '
             'the next line, so that every line stays inside the room of its place.\n')
    L.append('%s\n' % what)
    L.append('## What changed\n')
    for i, it in enumerate(items, 1):
        L.append('%d. %s' % (i, it))
    L.append('\nNo other line changed. The file has %s lines (%s had %s).\n' % ('{:,}'.format(nl_new), old, '{:,}'.format(nl_old)))
    L.append('## For the book\n')
    L.append((BOOK.get(name) + ' ' if name in BOOK else '') + 'No menu item, soft key or page moved, and no number on any page changed. '
             'A figure of the book that shows one of the changed lines needs a new capture.\n')
    L.append('## Checks\n')
    L.append('- `verify/verify_round81_v1.py` (one script for the round\'s 48 programs; its output is beside it). For %s: the file is `verify/round81/make_round81.py`\'s build of '
             '%s as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of '
             'the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or '
             '"share"%s (T2); %s new lines were measured at their widest, each inside the room of its place, with %s pixels left at the least%s (T3); and %s runs of the same '
             'random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the '
             'same Home variables, once the new words are read back as the old ones%s (T4).'
             % (name, old, ' but for the texts that stay (the verb "to share", or the name of the magazine *Chance*)' if name in B.KEEP else '',
                m3.group(1), m3.group(2), ('; its changed message boxes take five lines or fewer' if boxes else ''), m.group(3),
                (' (%s of them word for word, on lines that the program breaks itself)' % m.group(4)) if m.group(4) else ''))
    if int(m.group(7)):
        L.append('- %s of the %s runs were ended by the 60-second clock of the computer and were not compared.' % (m.group(7), m.group(1)))
    if name in B.REFLOW or name == 'ResampLab':
        L.append('- `verify/round81/reflow_check.py` (output beside it): the paragraphs that %s breaks into lines itself take as many lines and pages in the new file as in the old one.' % name)
    L.append('- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_%s.txt`): PASS, the kit\'s lint 0 errors.' % new)
    L.append('- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at %s under the name %s: '
             '"No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/%s_checked.zip`).%s'
             % (ck_time, new, new, (' ' + LOOKS[name]) if name in LOOKS else ' No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.'))
    L.append('\n## On a G1 or a G2\n')
    L.append('Not yet on a G1 or a G2. The check, which takes a minute or two:\n')
    L.append('1. Put `%s.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/%s_checked.zip` with the Connectivity Kit), and take any older copy of %s off first, because two copies share one pool of routine names.' % (new, new, name) if name != 'CentralLimit' else
             '1. Put the app `%s` on the calculator (the Prime Loader, or the Connectivity Kit), and take any older copy of CentralLimit off first.' % new)
    L.append('2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.' if name != 'CentralLimit' else '2. Start it from the Application Library.')
    shown = [t for t, f, r in fit][:3]
    L.append('3. Look at the changed pages (the list above has their lines). For one: %s.' % '; '.join('"%s"' % t for t in shown) if shown else '3. Look at the changed pages (the list above has their lines).')
    L.append('\n## Unresolved\n')
    L.append('- Not yet on a G1 or a G2.')
    if unseen:
        L.append('- The runs of the same keys did not draw %d of the changed texts, so they were compared as source only (T1) and measured (T3): %s.' % (len(unseen), '; '.join('"%s"' % u.strip()[:70] for u in unseen)))
    io.open('docs/changes/%s_CHANGES.md' % new, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return len(items)


if __name__ == '__main__':
    tot = 0
    for n in B.PROGRAMS:
        tot += note(n)
    print('%d change notes written, %d changed places listed' % (len(B.PROGRAMS), tot))
