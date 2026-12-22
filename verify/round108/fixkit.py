"""fixkit.py -- what the seven fix scripts of round 108 share: exact, counted replacements on the files at e6c783d, the wait routine, the opening page and the help pages.
Each fix_NAME.py writes math-theory-claude/NAME_Claude.txt; its META is what the notes and the results table say."""
import os, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
class Src:
    def __init__(s, name, base, repo=REPO):
        s.name = name; s.t = subprocess.run(['git', '-C', repo, 'show', base + ':math-theory-claude/' + name + '.txt'], capture_output=True, text=True, check=True).stdout
    def r(s, a, b, n=1):
        c = s.t.count(a)
        if c != n: sys.exit('%s: %d found, %d wanted: %s' % (s.name, c, n, a[:90]))
        s.t = s.t.replace(a, b)
    def cut(s, a, z, b):
        "replace from the start of a up to the start of z"
        if s.t.count(a) != 1: sys.exit('%s: %d of %s' % (s.name, s.t.count(a), a[:80]))
        i = s.t.index(a); j = s.t.index(z, i + len(a)); s.t = s.t[:i] + b + s.t[j:]
WAIT = '''// %(P)sBar: the six soft keys.  keyNames is a list of six names; an empty
// name leaves a key blank.
%(P)sBar(keyNames)
BEGIN
  %(k)sKeys:=keyNames;
  DRAWMENU(keyNames);
END;

// %(P)sWait: waits for a tap on a named soft key, or for a key that means
// something: Esc, Enter, the arrows, minus, or plus.  Any other key or tap is
// ignored, so a stray one changes nothing.  Returns 1 to 6 for the soft keys,
// or 100 + key number (Esc 104, Enter 130, Up 102, Left 107, Right 108,
// Down 112, minus 145, plus 150).
%(P)sWait()
BEGIN
  LOCAL kc, mseL, tapPt, slotN, got, held, stopAt;
  // empty any key left over from a menu, a form or a long job (one second at most)
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
  // a finger already on the screen does not count until it has been lifted
  held:=1;
  got:=0;
  WHILE got==0 DO
    kc:=GETKEY;
    IF kc>=0 THEN
      IF POS({2,4,7,8,12,30,45,50},kc)>0 THEN got:=100+kc; END;
    END;
    mseL:=MOUSE;
    tapPt:=mseL(1);
    IF SIZE(tapPt)==0 THEN
      held:=0;
    ELSE
      IF held==0 AND SIZE(tapPt)>1 THEN
        held:=1;
        IF tapPt(2)>=218 THEN
          slotN:=MAX(1,MIN(6,IP(tapPt(1)/53.3)+1));
          IF %(k)sKeys(slotN)<>"" THEN got:=slotN; END;
        END;
      END;
    END;
  END;
  RETURN got;
END;

'''
GUIDE = '''  };
  oneP:=pagesL(pgNo);
  %(P)sTitle("Help: "+oneP(1));
  FOR kk FROM 2 TO SIZE(oneP) DO
    TEXTOUT_P(oneP(kk),6,24+(kk-2)*16,1,RGB(0,0,0));
  END;
  %(P)sBar({"","","","","","Back"});
  act:=%(P)sWait();
END;

'''
SET = '  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n'
def hello(P, title, lines, ver):
    "lines: (y, colour letter, text)"
    C = {'k': 'RGB(0,0,0)', 'b': 'RGB(26,61,110)', 'r': 'RGB(190,0,0)', 'g': 'RGB(120,120,120)'}
    o = '// %sHello: the opening page. It says what the Lab is for and what to do first.\n%sHello()\nBEGIN\n  LOCAL act;\n  %sTitle("%s");\n' % (P, P, P, title)
    for y, c, t in lines: o += '  TEXTOUT_P("%s",10,%d,1,%s);\n' % (t, y, C[c])
    return o + '  TEXTOUT_P("%s, December 2026",10,205,1,RGB(120,120,120));\n  %sBar({"","","","","","Start"});\n  act:=%sWait();\nEND;\n\n' % (ver, P, P)
def guide(P, pages):
    o = '// %sGuide: the help page of one screen, one tap away from it (the Help key).\n%sGuide(pgNo)\nBEGIN\n  LOCAL pagesL, oneP, kk, act;\n  pagesL:={\n' % (P, P)
    for p in pages: assert len(p) <= 13, (p[0], len(p))
    return o + ',\n'.join('   {' + ',\n    '.join('"%s"' % l for l in p) + '}' for p in pages) + '\n' + GUIDE % {'P': P}
import re
def finish(S, out=REPO + '/math-theory-claude/'):
    "house rule: at most 6 names in one LOCAL line; drops locals that are never used"
    def fn(m):
        body = m[0]
        def loc(q):
            parts, d, cur = [], 0, ''
            for ch in q[2]:
                if ch in '{(': d += 1
                if ch in '})': d -= 1
                if ch == ',' and d == 0: parts.append(cur.strip()); cur = ''
                else: cur += ch
            parts.append(cur.strip()); parts = [x for x in parts if len(re.findall(r'\b%s\b' % re.escape(x.split(':=')[0]), body)) > 1]
            return ''.join('%sLOCAL %s;\n' % (q[1], ', '.join(parts[i:i + 6])) for i in range(0, len(parts), 6))
        return re.sub(r'(?m)^([ ]+)LOCAL ([^;\n]*);\n', loc, body)
    S.t = re.sub(r'(?ms)^\w+\([^)\n]*\)\nBEGIN\n.*?^END;\n', fn, S.t)
    open(out + S.name + '.txt', 'w').write(S.t); print(S.name, len(S.t.split('\n')), 'lines')
