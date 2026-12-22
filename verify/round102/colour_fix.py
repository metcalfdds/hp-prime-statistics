"""colour_fix.py -- round 102: charts that were drawn in plain black in many browsers.

    python verify/round102/colour_fix.py       # changes the pages where they stand; a second run changes nothing

The pages name their colours in the form light-dark(#ffffff,#121b25): the first for a light screen, the second for a
dark one.  Style sheets have understood that form for years, but a canvas has not: Chrome 156 refuses it as a canvas
colour and draws in black, while Chromium 161 takes it.  Six pages handed a canvas the name's text as it stands:
LogicLab (its Venn diagrams were solid black boxes), PiDigitsLab, PrimeRaceLab, GoldbachLab, the last CipherLab page
and, for one colour, PrimeSpiralLab.  The other eleven ask the browser for the finished colour first, which every
browser understands.  This makes the six do the same.  pages_colours.js looks for the fault on all 17 pages.
"""
import os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NOTE = '// a colour by its name, as plain rgb(...): many browsers cannot read light-dark(...) on a canvas\n'
PROBE = "const probe=document.createElement('i');probe.style.display='none';document.body.appendChild(probe);\n"
READ = "{probe.style.color='var('+n+')';return getComputedStyle(probe).color;}"
PAGES = {
 'cipherlab/index.html': ("const col=v=>getComputedStyle(document.body).getPropertyValue(v).trim()||'#888';", 'const col=n=>' + READ + ';'),
 'math-theory-claude/GoldbachLab_Claude_web.html': ("const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim()||'#888';", 'const css=n=>' + READ + ';'),
 'math-theory-claude/LogicLab_Claude_web.html': ("const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();", 'const css=n=>' + READ + ';'),
 'math-theory-claude/PiDigitsLab_Claude_web.html': ("const cssv=n=>getComputedStyle(document.body).getPropertyValue(n).trim();", 'const cssv=n=>' + READ + ';'),
 'math-theory-claude/PrimeRaceLab_Claude_web.html': ("const css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();", 'const css=n=>' + READ + ';'),
 'math-theory-claude/PrimeSpiralLab_Claude_web.html': ("function css(name){return getComputedStyle(document.documentElement).getPropertyValue(name).trim()||'#888';}", 'function css(n)' + READ),
}
changed = 0
for rel, (old, new) in sorted(PAGES.items()):
    path = os.path.join(ROOT, *rel.split('/')); raw = open(path, 'rb').read(); crlf = b'\r\n' in raw
    t = raw.decode('utf-8').replace('\r\n', '\n'); full = NOTE + PROBE + new
    if full in t: continue
    assert t.count(old) == 1, rel + ': the colour look-up is not as expected'
    assert 'probe' not in t, rel + ': the name probe is taken'
    t = t.replace(old, full); changed += 1
    open(path, 'wb').write((t.replace('\n', '\r\n') if crlf else t).encode('utf-8')); print(rel)
print('%d pages changed' % changed)
