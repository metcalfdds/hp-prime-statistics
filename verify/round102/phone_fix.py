"""phone_fix.py -- round 102: the titles and reference links of the Math Labs web pages on a phone.

    python verify/round102/phone_fix.py          # changes the pages where they stand; a second run changes nothing

What was wrong (pages_phone.js, the pages at e56cb61): on a phone the title of ten pages was cut off at the right
edge.  The title's first word is the Lab's name ("PerfectNumberLab_Claude:"), a word cannot break, the title was
never smaller than 34 px, and the body clips what sticks out instead of scrolling.  The longest name needs 463 px at
34 px, so it was cut in every window narrower than about 515 px.  On three pages a long reference link ran past the
edge too.

What this does, in the style sheet of each page and nowhere else:
  1. The title's font size becomes   min(what it was, room / K)
     room is the width the page gives the title: the window less the band's two side paddings, each max(5vw, 16px).
     K is the width of the title's longest word for each pixel of font size, measured in the page's own font
     (title_width.js), plus 2%.  So the longest word takes 98% of the room wherever the title has to shrink, and in
     a window wide enough for that word at 34 px nothing changes: the smaller of the two is then what it was.
     overflow-wrap: break-word is the net under it: where the estimate of the room is too large (a desktop window
     narrower than a phone's, whose scroll bar takes room of its own) or the font runs wider than the two measured,
     the word breaks onto a second line instead of being cut off.
  2. Reference links (.refs a) may break at any character.
The pages of CipherLab and the page of PvsNPLab are left alone: their titles are sentences of short words.
"""
import os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
K = {  # title_width.js at e56cb61, web font: the width of the title's longest word / the font size
    'CollatzLab': 9.418, 'EuclidLab': 8.983, 'FirstDigitLab': 10.719, 'GoldbachLab': 10.588, 'LogicLab': 8.426,
    'PerfectNumberLab': 13.610, 'PiDigitsLab': 9.941, 'PrimeRaceLab': 11.397, 'PrimeSpiralLab': 11.802,
    'RiemannLab': 10.293, 'TwinPrimeLab': 11.263}
H1 = 'h1{font-size:clamp(34px,5vw,52px);font-weight:800}'
BAND = 'padding-left:max(5vw,16px);padding-right:max(5vw,16px)}'       # the formula below leans on this rule
REFS = '.refs li{margin-bottom:6px}'
REFS_A = '.refs a{overflow-wrap:break-word;overflow-wrap:anywhere}'
changed = 0
for name in sorted(K):
    path = os.path.join(ROOT, 'math-theory-claude', name + '_Claude_web.html')
    t = open(path, 'rb').read().decode('utf-8')
    did = []
    k = '%.2f' % (K[name] * 1.02 + 0.005)
    new_h1 = 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/%s));font-weight:800;overflow-wrap:break-word}' % k
    assert t.count(BAND) == 1, name + ': the band padding is not as expected'
    if new_h1 not in t:
        assert t.count(H1) == 1, name + ': the title rule is not as expected'
        t = t.replace(H1, new_h1)
        did.append('title: at most room / %s' % k)
    if REFS in t and REFS_A not in t:
        assert t.count(REFS) == 1, name
        t = t.replace(REFS, REFS + REFS_A)
        did.append('reference links may break')
    if did:
        open(path, 'wb').write(t.encode('utf-8'))
        changed += 1
    print('%-52s %s' % ('math-theory-claude/' + name + '_Claude_web.html', '; '.join(did) or 'already done'))
print('%d pages changed' % changed)
