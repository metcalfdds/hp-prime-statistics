"""make_lab_notes.py: the notes of CipherLab 1 to 5 and of five Math Labs, for the versions of round 127 (run once, after round
128 is in main; --dry looks for the places and writes nothing)"""
import io, os, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SAID = '''verify/round127/README.md says what was seen of this version on the Virtual
Calculator. Not tried on a G1 or a G2.
'''
NEW = {
 1: ('1.04', '1.05', '''- Homophonic Code, codes of your own: a dot or a / ends a word wherever it
  stands, and ( and ) count as spaces. The divide key makes a fraction in the
  form, so "15 03 / 24" came in as "15 (03/24)" and lost two letters.
- Weigh the Evidence: the word "decibans" stays whole when letters are taken
  back.
- Enigma: the touch keys Message and Machine were too wide for their keys; they
  are Text and Lamps now.
- Slide says "moved back 1 place".
''', [('4. Enigma machine. Touch keys: Message, Set, Wiring (or Machine), Unlock,', '4. Enigma machine. Touch keys: Text, Set, Wiring (or Lamps), Unlock,')]),
 2: ('1.06', '1.07', '''- A small lock: when the program itself has to choose m, it takes 65, but 64
  when one prime is 13. 65 is 5 x 13, and an m that shares a factor with n never
  comes round to 1.
''', []),
 3: ('1.03', '1.04', '''- A small key, Rho: under a walk with a tail of 0 the words no longer promise a
  tail.
''', []),
 4: ('1.04', '1.05', '''- The Birthday Surprise with 80 people said "fill more" for the interval, but
  only 1 room in 11,700 has no shared day, and the interval needs 10 of them.
  The page says that now.
- Sign It: Up and Down move the message and the signature when they are longer
  than their boxes. A key of 512 bits makes 154 digits, and the box shows 100.
- The small arrow for "more below" stands in the margin, not on the last letter.
''', []),
 5: ('1.03', '1.04', '''- How Much Damage with a code of version 20: from the second run on, Python ran
  out of memory before the patches, and the chart came back with "0 patches" and
  no reason. The lists of 9,409 numbers are made in their full size, once, where
  they grew by doubling. If Python still ends early, the Lab says so.
- Python's random numbers start from RANDOM and the clock. They began at the
  same place each time the calculator was switched on.
- Digits lists all the parts. With a long message and a key of your own the
  eighth, the signature, was missing.
- Seal, Sign, Lock: Up and Down move the boxes that hold more than they show.
- The touch key Numbers, too wide for its key, is called Stats.
''', [('7. How much damage? Touch keys: New, Run, Numbers, Help, Menu. Run is one', '7. How much damage? Touch keys: New, Run, Stats, Help, Menu. Run is one'),
      ('and in blue the proportion of patches not yet broken at each size. Numbers\n', 'and in blue the proportion of patches not yet broken at each size. Stats\n')]),
}
for k, (old, new, text, pairs) in NEW.items():
    p = os.path.join(REPO, 'cipherlab', 'CipherLab%d_Claude_notes.txt' % k); s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    head = '\nVersion %s (December 22, 2026), round 122' % old
    pairs = [('CipherLab%d_Claude notes (version %s, December 22, 2026)' % (k, old), 'CipherLab%d_Claude notes (version %s, December 22, 2026)' % (k, new)),
             (head, '\nVersion %s (December 22, 2026), round 127, small faults\n%s%s%s' % (new, SAID, text, head))] + pairs
    for a, b in pairs:
        if s.count(a) != 1: sys.exit('CipherLab%d: %d of %s' % (k, s.count(a), a[:70]))
        s = s.replace(a, b)
    if '--dry' not in sys.argv: io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
    print('CipherLab%d_Claude_notes.txt:' % k, len(pairs), 'places')

MATH = {
 'FirstDigitLab': ('1.03', '1.04', """- An empty D1 is filled in the Statistics 1Var app, and the box says so. It
  named the List Editor, which holds L0 to L9 only.
"""),
 'LogicLab': ('1.03', '1.04', """- With many rows, the list of rows beside a table stops after some and says how
  many more there are. It ran into the line below it, and "Page 1 of 2" ran
  under the touch keys.
- A typed line that was refused still says why after Help and Back. It said
  "Complete".
- Venn: Syllogisms with two Some premises shows x? for the first and y? for the
  second.
"""),
 'PiDigitsLab': ('1.02', '1.03', """- Random Walk: the verdict is whole with 10,000 digits too. Its end ran off the
  screen.
- Where a walk ends where it began, the green square is seen round the red one.
"""),
 'PvsNPLab': ('1.01', '1.02', """- Watch the Search: after a match, Enter and the Right key go on with the
  search. They started it over from group 0.
"""),
 'TwinPrimeLab': ('1.03', '1.04', """- Number Grid from 10,001 on: the columns are shaded in turn, so that a row of
  five-digit numbers no longer reads like one long number, and the last digits
  are whole.
"""),
}
for n, (old, new, text) in MATH.items():
    p = os.path.join(REPO, 'math-theory-claude', n + '_Claude_notes.txt'); s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    a = '%s_Claude notes (version %s, December 22, 2026)' % (n, old); b = '\nNew in version %s (round ' % old
    if s.count(a) != 1 or s.count(b) != 1: sys.exit('%s: %d, %d' % (n, s.count(a), s.count(b)))
    s = s.replace(a, a.replace(old, new)).replace(b, '\nNew in version %s (round 127)\nSmall faults that the Virtual Calculator check of version %s found.\n%s%s%s' % (new, old if n != 'TwinPrimeLab' else '1.02', SAID, text, b))
    if '--dry' not in sys.argv: io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
    print(n + '_Claude_notes.txt')
