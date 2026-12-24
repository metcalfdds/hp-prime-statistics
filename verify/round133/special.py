# -*- coding: utf-8 -*-
"""special.py -- the programs of round 133 that build.py cannot do by its general rules: four opening pages built with a
program's own paragraph routine or list, Norm3 (a function with three numbers), CentralLimit and FinanceLab (ChatGPT gave
their new lines one place at a time), the two templates, and the three families of math labs (Claude's, ChatGPT's, and
the combined ones), which have their own page helpers."""
import re
import fr

def rep(S, n, old, new, count=1):
    "an exact replacement in the line with the old number n"
    k = S.at(n); assert S.L[k].count(old) == count, (S.name, n, old[:50], S.L[k][:80]); S.L[k] = S.L[k].replace(old, new)

def lit1(S, n, new):
    "the first argument of the statement in old line n becomes this text"
    k = S.at(n); m = re.match(r'^(\s*(?:\w+ := )?\w+\()(.*)$', S.L[k]); assert m, S.L[k]
    a = split_first(m[2]); S.L[k] = m[1] + fr.lit(new) + a

def split_first(a):
    "what follows the first argument (from its comma on)"
    d = 0; q = False
    for i, c in enumerate(a):
        if c == '"': q = not q
        if not q:
            if c in '({[': d += 1
            if c in ')}]':
                if d == 0: return a[i:]
                d -= 1
            if c == ',' and d == 0: return a[i:]
    raise AssertionError(a)

# ---------------------------------------------------------------- four opening pages
def special_open(S, B):
    n = S.name; t = S.e.get('opening') or S.e.get('first')
    if n == 'Sudoku':
        a, b, par, pre = S.rt('suWelcome'); k = S.first(r'suWeL := \{', a, b)
        rows = fr.wrap(t, 2, 292) + ['', 'Your game is kept when you leave, and every', 'puzzle you finish goes into My games.']
        assert S.L[k + 1].strip().endswith('};') and len(rows) <= 11, S.L[k + 1][-40:]
        S.L[k] = '  suWeL := {' + ', '.join(fr.lit(r) for r in rows) + '};'; S.cut(k + 1)
    elif n == 'ResampLab':
        k = S.at(3165); assert 'rs_Para("See a permutation test' in S.L[k]; lit1(S, 3165, t)
        assert 'rs_Para("Presets:' in S.L[S.at(3166)]; S.cut(S.at(3166))
        k = S.first(r'rs_Ln\("\(C\) 2026 Roger D\. Metcalf; beta ver07 22 Dec 2026"', 0, len(S.L)); S.L[k] = S.L[k].replace('22 Dec 2026', '23 Dec 2026')          # the day beside the version
    elif n == 'BurrLab':
        assert 'bu_Para("A teaching lab' in S.L[S.at(4932)]; lit1(S, 4932, t)
    elif n == 'DrugSampLab':
        rows = fr.wrap(t, 1, 308); assert len(rows) <= 3, rows
        for i, ln in enumerate((2830, 2831, 2832)):
            k = S.at(ln); assert 'G1, 6, %d, 1, #000000h, 310);' % (20 + 12 * i) in S.L[k], S.L[k]
            if i < len(rows): S.L[k] = '  TEXTOUT_P(%s, G1, 6, %d, 1, #000000h, 310);' % (fr.lit(rows[i]), 20 + 12 * i)
            else: S.cut(k)
        assert 'First: Set up' in S.L[S.at(2846)] and 'Enter on a page has its menu' in S.L[S.at(2847)]
        S.L[S.at(2846)] = '  TEXTOUT_P("Enter on a page has its menu and its help.", G1, 6, 148, 1, szBLUE, 310);'; S.cut(S.at(2847))
    else: raise AssertionError((n, 'no opening rule'))
    S.did.append('open'); return dict(special=1)

# ---------------------------------------------------------------- Norm3
def norm3_start(S, F):
    a, b, par, pre = S.rt('Norm3')
    k = S.one(r'RETURN "Norm3 takes three numbers', a, b)
    S.ins(k, [B_ind(S.L[k]) + F + '();   ' + fr.MARK])
    k = S.one(r'IF mu == 0 AND sd == 0 AND n3X0 == 0 THEN sd := 1; n3X0 := 1; END;', a, b)
    S.L[k] = S.L[k].replace('THEN sd := 1;', 'THEN %s(); sd := 1;' % F) + '   ' + fr.MARK
    S.did.append('first'); return 'Norm3'

def B_ind(line): return line[:len(line) - len(line.lstrip())]

# ---------------------------------------------------------------- the rest
def special_more(S, B):
    n = S.name
    if n == 'Norm3': return norm3_start(S, 'n3_FrOpen')
    if n == 'CentralLimit': return central(S, B)
    if n == 'FinanceLab':
        import finance; return finance.build(S, B)
    if n == 'HelloDice_v1': return hello(S, B)
    if n.startswith('TouchKit'): return touchkit(S, B)
    if n.endswith('_Claude'): return claude(S, B)
    if n.endswith('_Combined'): return combined(S, B)
    if n.endswith('_ChatGPT'): return chatgpt(S, B)
    raise AssertionError((n, 'no rule'))

def central(S, B):
    "ChatGPT gave the new lines one for one: the same places, fonts and colors"
    got = []
    for blk in S.e['blocks']:
        m = re.search(r'lines (\d+)–(\d+)', blk['meta']); a, b = int(m[1]), int(m[2]); new = blk['text']
        assert b - a + 1 == len(new), (blk['kind'], a, b, len(new))
        for i, t in enumerate(new):
            k = S.at(a + i); i0, fn, args = B.stmt(S.L[k]); args = [x.strip() for x in args]
            f = int(args[4]); x = int(args[2]); assert fn == 'TEXTOUT_P' and fr.tw(t, f) <= 320 - x - 4, (t, fr.tw(t, f))
            args[0] = fr.lit(t); S.L[k] = '%s%s(%s);' % (i0, fn, ', '.join(args)); got.append((a + i, f, x, t))
    S.did += ['open', 'helptext']
    S.e['more'] = ['on the opening page and on the three Help pages 16 lines have ChatGPT\'s new wording, each in the place, font and color of the line it replaces']
    S.did = ['central']
    return dict(lines=got)

def hello(S, B):
    "the book's first program: a message before the rolls and two after the picture (a box shows five lines at most)"
    t = S.text(); o = S.e['opening']; r = B.sentences(S.e['result']); assert len(r) == 2, r
    a = '  // a list of 12 zeros, one for each sum\n'; b = '  // the 12 counts go back to the calculator\n'; assert t.count(a) == 1 and t.count(b) == 1
    t = t.replace(a, '  // say what is about to happen\n  MSGBOX(%s);\n' % fr.lit(o) + a)
    t = t.replace(b, '  // say how to read the bars\n  MSGBOX(%s);\n  MSGBOX(%s);\n' % (fr.lit(r[0]), fr.lit(r[1])) + b)
    S.L = t.split('\n'); S.N = [0] * len(S.L); S.e['newpath'] = 'templates/HelloDice_v2.txt'; S.did += ['hello']
    return dict(boxes=[o] + r)

def touchkit(S, B):
    px = 'tk'; e = S.e
    pages = [('tkFrOpen', 'TouchKit: try this first', e['first'], 'Any key or tap = start', 'the page at the start: a first activity'),
             ('tkFrRead', 'TouchKit: reading the result', e['result'], 'Any key or tap = finish', 'the page at the end: how to read what came back')]
    a, b, par, pre = S.rt('TouchKit'); k = S.one(r'^\s*tkInit\(\);', a, b); S.ins(k + 1, ['  tkFrOpen();   ' + fr.MARK])
    a, b, par, pre = S.rt('TouchKit'); k = S.one(r'^\s*RETURN "TouchKit: bars "', a, b); S.ins(k, ['  tkFrRead();   ' + fr.MARK])
    B.place_block(S, B.house_block(S, px, 'tkWaitAny', True, '', pages), ['TouchKit'], ['tkWaitAny'])
    t = S.text(); assert t.count('TouchKit template v3') >= 1
    t = t.replace('TouchKit template v3 --', 'TouchKit template v4 --', 1)
    S.L = t.split('\n'); S.N = [0] * len(S.L)
    k = S.first(r'^//  HOW TO USE', 0, 40, True)
    S.ins(k, ['//  v4 (23 Dec 2026, round 133): a page at the start gives a first activity, and a page at the end says how to read',
              '//  what the program returns; the wording of both is ChatGPT\'s (verify/round133/wording.json).  tkFrNote draws such a',
              '//  page on the screen itself.  Take the two pages out, or write your own sentences into them.', '//'])
    S.e['newpath'] = 'templates/TouchKit_template_v4.txt'; S.did += ['first', 'result']
    return dict(pages=[(p[0], p[1], fr.wrap(p[2], 2, 292), p[3]) for p in pages])

# ---------------------------------------------------------------- Claude's math labs
def lab_block(S, px, title, bar, wait, pages, g='', x=10, intro=''):
    "a page made with a lab's own title band, soft keys and wait; g is 'G1,' where the lab composes on G1"
    o = [fr.BEG, '// %sFrNote: a page of plain sentences under the title band, with one touch key.%s' % (px, intro),
         '%sFrNote(titleTxt,lineL,keyTxt)' % px, 'BEGIN', '  LOCAL kk, act;', '  %s(titleTxt);' % title,
         '  FOR kk FROM 1 TO SIZE(lineL) DO', '    TEXTOUT_P(lineL(kk),%s%d,16+18*kk,2,RGB(0,0,0));' % (g, x), '  END;',
         '  %s({"","","","","",keyTxt});' % bar, '  act:=%s;' % (wait if '(' in wait else wait + '()'), '  RETURN act;', 'END;']
    for name, ttl, text, key, what in pages:
        rows = fr.wrap(text, 2, 320 - 2 * x); assert len(rows) <= 9 and fr.tw(ttl, 2) <= 308, (S.name, ttl, len(rows))
        o += ['', '// %s: %s (the wording is ChatGPT\'s).' % (name, what), '%s()' % name, 'BEGIN',
              '  RETURN %sFrNote(%s,%s,%s);' % (px, fr.lit(ttl), B_lines(rows), fr.lit(key)), 'END;']
    return o + [fr.END, '']

def B_lines(rows): return '{' + ',\n    '.join(fr.lit(l) for l in rows) + '}'

def claude(S, B):
    R = S.R(); h = [r for r in R if r.endswith('Hello')]; assert len(h) == 1, h; px = h[0][:-5]; e = S.e
    info = dict(open=B.opening(S))
    pages = [(px + 'FrHelp', 'Help: reading the result', e['help'], 'Next', 'the first page of Help: how to read the result')]
    a, b, par, pre = S.rt(px + 'Guide'); k = S.top(px + 'Guide'); assert par == 'pgNo', par
    S.ins(k, ['  IF pgNo==1 THEN %sFrHelp(); END;   %s' % (px, fr.MARK)]); S.did.append('help')
    a, b, par, pre = S.rt(px + 'Hello'); m = re.search(r'act:=(%sWait\([^;]*\));' % px, '\n'.join(S.L[a:b + 1])); assert m, S.name      # the wait as the opening page calls it
    B.place_block(S, lab_block(S, px, px + 'Title', px + 'Bar', m[1], pages), [px + 'Hello', px + 'Guide'], [px + 'Title', px + 'Bar', px + 'Wait'])
    # the version: in the header and on the opening page
    t = S.text(); m = re.findall(r'version (\d\.\d\d), December 2026', t); assert len(m) == 1, m
    old = m[0]; new = '%.2f' % (float(old) + 0.01)
    k = S.first(r'^// Version %s, ' % re.escape(old), 0, 30, True)
    note = B.note_text(S).replace("THE FIRST SCREEN AND HELP IN CHATGPT'S WORDS.  ", '')
    S.ins(k, ['// Version %s, %s, Roger D. Metcalf and Claude:' % (new, B.DAY)] + B.wrap_note(note, '//  ')[0:] )
    for i, l in enumerate(S.L):
        if 'version %s, December 2026' % old in l: S.L[i] = l.replace('version %s, December 2026' % old, 'version %s, December 2026' % new)
    info.update(version=new, pages=[(p[0], p[1], fr.wrap(p[2], 2, 300), p[3]) for p in pages], help=px + 'Guide'); return info

# ---------------------------------------------------------------- the combined labs
def combined(S, B):
    R = S.R(); t = [r for r in R if re.fullmatch(r'j\w+_\w+Title', r)]; assert len(t) == 1, t
    stem = t[0][:-5]; px = re.match(r'(j\w+?_)', stem)[1]; e = S.e
    menu = px + 'MainMenu'; about = [r for r in R if r.startswith(stem) and r.endswith('About')]; assert len(about) == 1 and menu in R, (about, menu)
    lab = re.sub(r'_Combined$', '', S.name)
    pages = [(px + 'FrOpen', lab + ': try this first', e['first'], 'Start', 'the page at the start: a first activity'),
             (px + 'FrHelp', 'About: reading the result', e['help'], 'Next', 'the first page of About and examples: how to read the result')]
    # the page at the start: in the program itself, in front of its menu, so that the menu routine alone (which the lab's own tests
    # and random runs call) starts as it did
    k = S.first(r'^\s*\w+:=%s\(\);\s*$' % menu, 0, len(S.L) - 1); S.ins(k, ['%s%sFrOpen();   %s' % (B_ind(S.L[k]), px, fr.MARK)]); S.did.append('first')
    a, b, par, pre = S.rt(about[0]); k = S.one(r'^\s*WHILE act<>6 DO', a, b)
    S.ins(k, ['  act:=%sFrHelp(); IF act==104 THEN act:=6; ELSE act:=0; END;   %s' % (px, fr.MARK)]); S.did.append('help')
    B.place_block(S, lab_block(S, px, stem + 'Title', stem + 'Bar', stem + 'Wait', pages, g='G1,'), [about[0]], [stem + 'Title', stem + 'Bar', stem + 'Wait'])
    k = S.first(r'^// \w+_Combined \| Statisticles', 0, 5, True)
    S.ins(k + 1, B.wrap_note('a page at the start gives a first activity, and About and examples opens with a page on how to read the result; '
                             "the wording of both is ChatGPT's (verify/round133/wording.json). No calculation was changed.", '// Round 133 (%s):' % B.DAY))
    return dict(pages=[(p[0], p[1], fr.wrap(p[2], 2, 300), p[3]) for p in pages], help=about[0])

# ---------------------------------------------------------------- ChatGPT's number-theory labs
RESULT = {   # where the first result is left, the title of the page that follows it, and whether the lab has a menu
    'CollatzLab_ChatGPT': ('ntclCL2Single', 'Reading the result', True), 'EuclidLab_ChatGPT': ('nteuEUGCD', 'For 24 and 18', True),
    'GoldbachLab_ChatGPT': ('ntgbGBSingle', 'For the even number 10', True), 'PerfectLab_ChatGPT': ('ntpfPFSingle', 'For the integer 6', True),
    'RiemannLab_ChatGPT': ('ntrzRLSinglePlot', 'Reading the result', True), 'PrimeLab_ChatGPT': ('ntprSession', 'Reading the result', False),
    'TwinPrimeLab_ChatGPT': ('nttwSession', 'For the upper bound 20', False)}

def chatgpt(S, B):
    R = S.R(); ses = [r for r in R if r.endswith('Session')]; assert len(ses) == 1, ses; px = ses[0][:-7]; e = S.e
    head = [r for r in R if re.fullmatch(px + r'\w*Head', r)]; hold = [r for r in R if re.fullmatch(px + r'\w*Hold', r)]
    assert len(head) == 1 and len(hold) == 1 and R[head[0]][2] and not R[hold[0]][2], (head, hold)
    where, rtitle, menu = RESULT[S.name]; lab = S.name.replace('_ChatGPT', ''); v = px + 'v90'
    o = [fr.BEG, '// %sFrNote: a page of plain sentences under the title band; it waits for a key (round 133).' % px,
         '%sFrNote(%sttl,%srows,%sfoot)' % (px, v, v, v), 'BEGIN', '  LOCAL %si,%skey;' % (v, v), '  %s(%sttl);' % (head[0], v),
         '  FOR %si FROM 1 TO SIZE(%srows) DO' % (v, v), '    TEXTOUT_P(%srows(%si),G1,7,18+18*%si,2,RGB(0,0,0));' % (v, v, v), '  END;',
         '  TEXTOUT_P(%sfoot,G1,7,222,1,RGB(23,59,85));' % v, '  BLIT_P(G0,0,0,G1);',
         '  REPEAT %skey:=GETKEY; UNTIL %skey==-1;' % (v, v), '  %skey:=WAIT(-1);' % v, '  REPEAT %skey:=GETKEY; UNTIL %skey==-1;' % (v, v), 'END;']
    pages = [(px + 'FrOpen', lab + ': try this first', e['first'], 'Press a key to start', 'the page at the start: a first activity'),
             (px + 'FrRead', rtitle, e['result'], 'Press a key to go on', 'the page after the first result: how to read it')]
    for name, ttl, text, foot, what in pages:
        rows = fr.wrap(text, 2, 306); assert len(rows) <= 9 and fr.tw(ttl, 2) <= 300, (S.name, ttl)
        o += ['', '// %s: %s (the wording is ChatGPT\'s).' % (name, what), '%s()' % name, 'BEGIN',
              '  %sFrNote(%s,%s,%s);' % (px, fr.lit(ttl), B_lines(rows), fr.lit(foot)), 'END;']
    o += [fr.END, '']
    seen = px + 'FrAsk'          # 1 from the start of a session until the page on reading the first result was shown; a routine called alone finds 0
    # the page after the first result: behind the last Hold of the routine, in front of its RETURN
    a, b, par, pre = S.rt(where); ks = [i for i in range(a, b + 1) if re.match(r'^\s*(%s\(\); )?RETURN [^;]+;\s*$' % hold[0], S.L[i])]
    k = ks[-1]; i0 = B_ind(S.L[k]); assert i0 == '  ' and (S.L[k].lstrip().startswith(hold[0]) or hold[0] + '();' in S.L[k - 1] or S.name == 'EuclidLab_ChatGPT'), (S.name, S.L[k - 1], S.L[k])
    call = (i0 + 'IF %s==1 THEN %s:=0; %sFrRead(); END;   ' % (seen, seen, px) if menu else i0 + '%sFrRead();   ' % px) + fr.MARK
    if S.L[k].lstrip().startswith(hold[0]):
        S.L[k:k + 1] = [i0 + hold[0] + '();', call, i0 + S.L[k].split('(); ', 1)[1]]; S.N[k:k + 1] = [0, 0, 0]
    else: S.ins(k, [call])
    S.did.append('result')
    k = S.top(ses[0]); S.ins(k, ['  %s%sFrOpen();   %s' % ((seen + ':=1; ') if menu else '', px, fr.MARK)]); S.did.append('first')
    B.place_block(S, o, [where, ses[0]], [head[0]])
    if menu:
        k = min(v[0] for v in S.R().values())
        while k > 0 and S.L[k - 1].lstrip().startswith('//'): k -= 1
        S.ins(k, ['// %s: 1 from the start of a session until the page on reading the first result was shown (round 133)' % seen, 'LOCAL %s;' % seen, ''])
    k = S.first(r'^// Revision \d+ for review', 0, 5, True)
    S.ins(k + 1, B.wrap_note('a page at the start gives a first activity, and a page after the first result says how to read it; '
                             "the wording of both is ChatGPT's (verify/round133/wording.json). No calculation was changed.", '// Round 133 (%s):' % B.DAY))
    return dict(pages=[(p[0], p[1], fr.wrap(p[2], 2, 306), p[3]) for p in pages], where=where)
