"""contrast_fix.py -- round 102: the colours that the 17 lab web pages share and that were too faint to read.

    python verify/round102/contrast_fix.py       # changes the pages where they stand; a second run changes nothing

axe-core (pages_axe.js, the pages at e56cb61) found text on every page with less contrast than WCAG 2.1 level AA
asks for, 4.5 to 1 for text of ordinary size.  The same few rules were behind most of it, and this changes those
rules on every page that has them.  What is special to one page was changed by hand; README.md lists it.

  what                                   was                          contrast   now                        contrast
  Math Labs: a button                    white on #e8532b (light)       3.68     white on #d53f17             4.6
                                         white on #ff7a50 (dark)        2.58     white on #d53f17             4.6
  Math Labs: orange words on the page    #e8532b on white (light)       3.68     #ca3c16                      5.0
  Math Labs: grey words on the page      #8a8f98 on white (light)       3.25     #6a6f79                      5.0
  Math Labs: red words in the top band   #ffb4a8 on the band's pill     4.26     #ffbfb4                      4.6
  CipherLab: a button, dark colours      white on #b860b4               3.91     white on #b04fac             4.6
  CipherLab: the grey bytes              #b9bec5 on #f5f2f7 (light)     1.68     #656e7a                      4.6
                                         #565060 on #1d1826 (dark)      2.24     #888096                      4.6
  every page: the keyboard's focus ring  #ffd166 round a control,       1.4      the same ring with a dark     18
                                         on white (light)                        one (#121417) inside it

The charts read their colours from the page's old names (--accent, --cmp, --gray), which keep their values, so no
chart changes: the new colours have names of their own (--btn, --acctx, --cmptx, --graytx) that only the page's
own text and buttons use.
"""
import os, re
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MATH = ('--accent:light-dark(#e8532b,#ff7a50);', '--btn:#d53f17;--acctx:light-dark(#ca3c16,#ff7a50);')
CMP = ('--cmp:light-dark(#8a8f98,#9aa3ad);', '--cmptx:light-dark(#6a6f79,#9aa3ad);')
CIPHER = ('--accent:light-dark(#8a2d86,#b860b4);', '--btn:light-dark(#8a2d86,#b04fac);')
GRAY = ('--gray:light-dark(#b9bec5,#565060);', '--graytx:light-dark(#656e7a,#888096);')
RING = ('{outline:3px solid #ffd166;outline-offset:2px}', '{outline:3px solid #ffd166;outline-offset:2px;box-shadow:0 0 0 2px #121417}')
BUTTON = ('border:1px solid transparent;background:var(--accent);color:#fff;cursor:pointer}', 'border:1px solid transparent;background:var(--btn);color:#fff;cursor:pointer}')
# (the rule as it was, the rule as it is now): each is changed wherever it stands
SWAPS = [
    ('button[aria-pressed=true]{background:var(--accent);color:#fff;border-color:transparent}', 'button[aria-pressed=true]{background:var(--btn);color:#fff;border-color:transparent}'),
    ('.ctx mark{background:var(--accent);color:#fff;', '.ctx mark{background:var(--btn);color:#fff;'),
    ('.sec .err{color:var(--accent)}', '.sec .err{color:var(--acctx)}'),
    ('.fig.hot .v{color:var(--accent)}', '.fig.hot .v{color:var(--acctx)}'),
    ('.steps b{color:var(--accent)}', '.steps b{color:var(--acctx)}'),
    ('.trail span.f{border-color:var(--accent);color:var(--accent);', '.trail span.f{border-color:var(--accent);color:var(--acctx);'),
    ('.q b{color:var(--accent)}', '.q b{color:var(--acctx)}'),
    ('.rule b{color:#ffb4a8}', '.rule b{color:#ffbfb4}'),
    ('.rule b.u{color:#ffb4a8}', '.rule b.u{color:#ffbfb4}'),
    ('.now.no{color:var(--cmp)}', '.now.no{color:var(--cmptx)}'),
    ('border:1px solid var(--line);color:var(--cmp);font-variant-numeric:tabular-nums;overflow:hidden;white-space:nowrap}', 'border:1px solid var(--line);color:var(--cmptx);font-variant-numeric:tabular-nums;overflow:hidden;white-space:nowrap}'),
    ('background:var(--card);color:var(--cmp);border:1px solid var(--line);font-variant-numeric:tabular-nums;overflow:hidden}', 'background:var(--card);color:var(--cmptx);border:1px solid var(--line);font-variant-numeric:tabular-nums;overflow:hidden}'),
    ('.bytes .z{color:var(--gray)}', '.bytes .z{color:var(--graytx)}'),
    ('.hexgrid .c3{color:var(--gray)}', '.hexgrid .c3{color:var(--graytx)}'),
]
changed = 0
for d in ('cipherlab', 'math-theory-claude'):
    for f in sorted(os.listdir(os.path.join(ROOT, d))):
        if not f.endswith('.html'):
            continue
        path = os.path.join(ROOT, d, f)
        t0 = t = open(path, 'rb').read().decode('utf-8')
        did = []
        for old, add in (MATH, CIPHER):                       # the page's own palette says which family it is
            if old in t and add not in t:
                assert t.count(old) == 1, f
                t = t.replace(old, old + add); did.append('new colour names')
        assert ('--btn:' in t), f + ': neither palette found'
        for old, add in (CMP, GRAY):                          # only where a rule below needs the name
            needs = any(('var(' + add.split(':')[0] + ')') in new and old_rule in t for old_rule, new in SWAPS)
            if needs and old in t and add not in t:
                assert t.count(old) == 1, f
                t = t.replace(old, old + add)
        if BUTTON[1] not in t:
            assert t.count(BUTTON[0]) == 1, f + ': the button rule is not as expected'
            t = t.replace(BUTTON[0], BUTTON[1]); did.append('buttons')
        if RING[1] not in t:
            assert t.count(RING[0]) == 1, f + ': the focus ring rule is not as expected'
            t = t.replace(RING[0], RING[1]); did.append('focus ring')
        for old, new in SWAPS:
            if old in t:
                assert t.count(old) == 1, f + ': ' + old
                t = t.replace(old, new); did.append(re.match(r'[^{]+', old).group(0))
        left = sorted(set(m.group(0) for m in re.finditer(r'[^{};]*\{[^}]*(?:color|background)[^;}]*var\(--(?:accent|cmp|gray)\)[^}]*\}', re.sub(r'<script.*?</script>', '', t, flags=re.S))))
        if t != t0:
            open(path, 'wb').write(t.encode('utf-8')); changed += 1
        print('%-52s %s' % (d + '/' + f, ', '.join(did) or 'already done'))
        for rule in left:
            print('      still by an old name: ' + rule.strip()[:150])
print('%d pages changed' % changed)
