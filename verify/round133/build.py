#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build.py -- round 133 (23 Dec 2026): ChatGPT's wording for the first screen and for Help, put into the programs.

    python3 verify/round133/build.py            builds every program named in wording.json
    python3 verify/round133/build.py CoinLab    builds the ones named

The old version of each program comes from git (fr.BASE), so a second run gives the same files.  What the script does to
a program, in this order:
  1. the opening page: the lines that explained the program are taken out, and the first activity is written where they
     stood (openings.json says which lines; four programs are done by hand, special_open in special.py);
  2. a small block of new routines, between the two marker comments of fr.py: a page of sentences, and the pages made
     with it (the first page of Help; where a program had no opening page, a page at its start);
  3. one line in the Help routine, which shows the new first page of Help (HELP below), and where needed one line at
     the start of the program; every such line carries the marker comment fr.MARK;
  4. the next version number, and a note at the head of the file.
No calculation is touched.  verify/standard/tests/test_FirstRun.py looks at the result in the PC runner."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fr
from special import special_open, special_more

W = fr.words()
OPEN = json.load(open(os.path.join(fr.HERE, 'openings.json'), encoding='utf-8'))
DAY = '23 Dec 2026'
BLACK = 'RGB(0,0,0)'
KEEP = ('templates/HelloDice_v1.txt',)               # the book's Appendix F names this file and prints its lines: it stays beside v2
HT = {1: 12, 2: 14}; STEP = {1: 13, 2: 16}          # the height of a line of text, and the step to the next one

# ---------------------------------------------------------------- a program's lines, with their old numbers
class Src:
    def __init__(s, name):
        s.name = name; s.e = W[name]; s.path = s.e['src']; t, s.nl = fr.old(s.path)
        s.L = t.split('\n'); s.N = list(range(1, len(s.L) + 1)); s.did = []; s.pre = None; s.block = []; s.callers = []
    def at(s, n): return s.N.index(n)
    def ins(s, k, lines): s.L[k:k] = lines; s.N[k:k] = [0] * len(lines)
    def cut(s, k): del s.L[k]; del s.N[k]
    def R(s): return fr.routines(s.L)
    def rt(s, name):
        R = s.R(); assert name in R, (s.name, 'no routine', name); return R[name]
    def one(s, rx, a, b):
        "the one line of L[a..b] that matches"
        k = [i for i in range(a, b + 1) if re.search(rx, s.L[i]) and not s.L[i].lstrip().startswith('//')]
        assert len(k) == 1, (s.name, rx, [s.L[i].strip()[:60] for i in k]); return k[0]
    def first(s, rx, a, b, com=False):
        for i in range(a, min(b, len(s.L) - 1) + 1):
            if re.search(rx, s.L[i]) and (com or not s.L[i].lstrip().startswith('//')): return i
        raise AssertionError((s.name, 'not found', rx))
    def top(s, name):
        "the first statement of a routine that is no declaration"
        a, b, par, pre = s.rt(name); k = a + 2; open_ = False
        while True:
            t = s.L[k].split('//')[0].strip()
            if open_: open_ = not t.endswith(';'); k += 1; continue
            if t == '': k += 1; continue
            if t.startswith('LOCAL '): open_ = not t.endswith(';'); k += 1; continue
            return k
    def text(s): return '\n'.join(s.L)

def ind(line): return line[:len(line) - len(line.lstrip())]

def split_args(a):
    out = []; cur = ''; d = 0; q = False
    for c in a:
        if c == '"': q = not q
        if not q:
            if c in '({[': d += 1
            if c in ')}]': d -= 1
            if c == ',' and d == 0: out.append(cur); cur = ''; continue
        cur += c
    out.append(cur); return out

def stmt(line):
    m = re.match(r'^(\s*)([A-Za-z_]\w*)\((.*)\);\s*(//.*)?$', line); assert m, line
    return m[1], m[2], split_args(m[3])

def sentences(t): return re.split(r'(?<=[.?!]) +(?=[A-Z"(])', t)

def lay(text, y0, ylim, width, fonts):
    """the lines of a text between y0 and ylim: (font, [(y, line)]).  Each sentence starts a line where that fits, with a
    little air between the sentences; else the text runs on; first in the larger font, then in the smaller one."""
    for f in fonts:
        for air in (5, 0):
            rows = []; y = y0
            parts = sentences(text) if air else [text]
            for p in parts:
                for l in fr.wrap(p, f, width): rows.append((y, l)); y += STEP[f]
                y += air
            if rows[-1][0] + HT[f] <= ylim: return f, rows
    raise AssertionError(('no room', text[:40], y0, ylim, width))

HELPERS = {'av_Tx': (2, 3), 'ag_Tx': (2, 3), 'gbLn': (1, 2)}       # a program's own text routine: where y and the color stand

def like(model, text, y, font):
    "a statement like the model line, with this text, height and font, in black"
    i, fn, a = stmt(model); sep = ', ' if len(a) > 1 and a[1].startswith(' ') else ','
    a = [x.strip() for x in a]
    if fn == 'TEXTOUT_P':
        g = 1 if len(a) >= 6 and not re.fullmatch(r'-?\d+', a[1]) else 0
        a[0] = fr.lit(text); a[g + 2] = str(y); a[g + 3] = str(font); a[g + 4] = BLACK if 'RGB(' in model else '#000000h'
    else:
        yi, ci = HELPERS[fn]; a[0] = fr.lit(text); a[yi] = str(y); a[ci] = '#000000h'
    return '%s%s(%s);' % (i, fn, sep.join(a))

def model_font(model, default):
    i, fn, a = stmt(model)
    if fn != 'TEXTOUT_P': return None
    a = [x.strip() for x in a]; g = 1 if len(a) >= 6 and not re.fullmatch(r'-?\d+', a[1]) else 0
    return int(a[g + 3])

# ---------------------------------------------------------------- 1. the opening page
def opening(S):
    n = S.name; e = S.e; text = e.get('opening') or e.get('first')
    if n not in OPEN: return special_open(S, sys.modules[__name__])
    o = OPEN[n]; model = S.L[S.at(o['model'])]; f0 = model_font(model, 1)
    width = min(o['wmax'], 320 - 2 * o['x']) if o['wmax'] < 999 else 320 - 2 * o['x']
    font, rows = lay(text, o['y'], o['ymax'] + 2, width, (2, 1) if f0 else (o.get('f', 1),))
    for k, new in o['rewrite']:
        i, fn, a = stmt(S.L[S.at(k)]); a = [x.strip() for x in a]; a[0] = fr.lit(new)
        assert fr.tw(new, 1) <= width, (n, new); S.L[S.at(k)] = '%s%s(%s);' % (i, fn, ', '.join(a))
    for k, y in o.get('move', []):                      # a kept line that goes lower, to leave air under the activity
        i, fn, a = stmt(S.L[S.at(k)]); a = [x.strip() for x in a]; g = 1 if len(a) >= 6 and not re.fullmatch(r'-?\d+', a[1]) else 0
        a[g + 2] = str(y); S.L[S.at(k)] = '%s%s(%s);' % (i, fn, ', '.join(a))
    for k, y, new in o['extra']:
        S.ins(S.at(k) + 1, [like_keep(S.L[S.at(k)], new, y)])
    keep = {k for k, v in o['rewrite']}
    k0 = S.at(o['model'])
    new = [ind(model) + '// round 133: the first activity, in ChatGPT\'s words'] + [like(model, l, y, font) for y, l in rows]
    S.L[k0:k0 + 1] = new; S.N[k0:k0 + 1] = [0] * len(new)
    for k, t in o['drop']:
        if k != o['model'] and k not in keep: S.cut(S.at(k))
    S.did.append('open')
    return dict(font=font, rows=rows, x=o['x'])

def like_keep(model, text, y):
    "a statement like the model line, with another text and height (font and color as they are)"
    i, fn, a = stmt(model); a = [x.strip() for x in a]; g = 1 if len(a) >= 6 and not re.fullmatch(r'-?\d+', a[1]) else 0
    a[0] = fr.lit(text); a[g + 2] = str(y); return '%s%s(%s);' % (i, fn, ', '.join(a))

# ---------------------------------------------------------------- 2. the new routines
def lines_lit(rows, pad='    '):
    return '{' + (',\n' + pad).join(fr.lit(l) for l in rows) + '}'

def house_block(S, px, wait, ret, pre, pages):
    """the house programs: a page drawn on the screen itself (no picture kept elsewhere is touched), and the program's
    own wait.  pages: (routine, title, text, footer)."""
    o = [fr.BEG,
         '// %sFrNote: a page of plain sentences: a title, the lines of ntL and a footer, drawn on the screen itself.' % px,
         '// It waits for a key or a tap' + (' and returns the key (Esc is 4, a tap is -1).' if ret else '.'),
         '%s%sFrNote(ntT, ntL, ntF)' % (pre, px), 'BEGIN', '  LOCAL ntI, ntK;',
         '  RECT_P(G0, 0, 0, 319, 239, RGB(255,255,255));',
         '  RECT_P(G0, 4, 4, 315, 235, RGB(0,60,200), RGB(235,242,255));',
         '  TEXTOUT_P(ntT, G0, 14, 10, 3, RGB(0,60,200), 292);',
         '  FOR ntI FROM 1 TO SIZE(ntL) DO',
         '    TEXTOUT_P(ntL(ntI), G0, 14, 22 + 18 * ntI, 2, RGB(0,0,0), 292);',
         '  END;',
         '  TEXTOUT_P(ntF, G0, 14, 214, 2, RGB(100,100,100), 292);']
    o += (wait if isinstance(wait, list) else ['  ntK := %s();' % wait]) + ['  RETURN ntK;', 'END;']
    for name, title, text, foot, what in pages:
        rows = fr.wrap(text, 2, 292); assert len(rows) <= 9 and fr.tw(title, 3) <= 292 and fr.tw(foot, 2) <= 292, (S.name, title, len(rows))
        o += ['', '// %s: %s (the wording is ChatGPT\'s).' % (name, what), '%s%s()' % (pre, name), 'BEGIN',
              '  RETURN %sFrNote(%s, %s, %s);' % (px, fr.lit(title), lines_lit(rows), fr.lit(foot)), 'END;']
    o += [fr.END, '']
    return o

def place_block(S, block, callers, needs):
    "the block goes above the first routine that calls it, and above that routine's own comment"
    R = S.R()
    for w in needs: assert w in R, (S.name, 'no routine', w)
    below = max(R[w][1] for w in needs); late = [R[c][0] for c in callers if R[c][0] > below]
    # EpiStats calls its routines from its main routine, which stands above them all, and declares none of them first
    if S.name == 'EpiStats' and late: k = min(late)
    else: k = min(R[c][0] for c in callers)
    while k > 0 and S.L[k - 1].lstrip().startswith('//'): k -= 1
    for w in needs:
        fwd = any(re.match(r'^(LOCAL )?%s\(\w*(,\s*\w+)*\);' % re.escape(w), S.L[i]) for i in range(k))
        assert R[w][1] < k or fwd, (S.name, w, 'stands below the new block', R[w][0] + 1, k + 1)
    S.ins(k, block)

# ---------------------------------------------------------------- 3. Help
T1 = 'IF hpP == 1 THEN IF {F}() == 4 THEN RETURN 0; END; END;'
TPL = dict(CoinLab='xq', CorrLab='gq', FishLab='fj', MontyLab='mh', CheckLab='kz', ConfoundLab='zf', DesignChooser='vq', GraphLab='vz',
           HotSpotLab='jz', MeasureLab='zq', NetworkLab='zj', RateLab='qj', RRLab='qy', RTMLab='qk', SeriesLab='jq', IDLab='id', NetLab='nw',
           OCLab='oc', ChaosLab='kg', FieldLab='vx', LorenzLab='zx', MandelLab='zk', SpatterLab='sx', TrussLab='jw', TippettLab='tp', MetaLab='mq')
HELP = {n: (p + 'Help', r'WHILE hpP >= 1 AND hpP <= \d+ DO', T1) for n, p in TPL.items()}
HELP['MetaLab'] = ('mqHelp', r'WHILE hpP >= 1 AND hpP <= \d+ DO', T1.replace('hpP == 1', 'hpP <= 2'))     # its menu opens Help at page 2
HELP.update({
    'AnovaLab': ('av_Help', r'WHILE hsP >= 1', 'IF hsP == 1 THEN IF {F}() == 4 THEN hsP := 0; END; END;'),
    'AgreeLab': ('ag_Help', r'WHILE hsP >= 1', 'IF hsP == 1 THEN IF {F}() == 4 THEN hsP := 0; END; END;'),
    'ScatterLab': ('slHelp', r'WHILE hpP >= 1 AND hpP <= hpN DO', 'IF {F}() == 4 THEN hpP := 0; END;'),
    'BayesTree': ('bt_HelpView', r'WHILE hpPg >= 1 AND hpPg <= 5 DO', 'IF {F}() == 4 THEN hpPg := 0; END;'),
    'RankLab': ('rk_Help', r'WHILE hlP >= 1 AND hlP <= \d+ DO', 'IF {F}() == 4 THEN hlP := 0; END;'),
    'NormExplorer': ('ne_HelpPages', r'WHILE hpN <= 7 DO', 'IF hpN == 1 THEN IF {F}() == 4 THEN hpN := 8; END; END;'),
    'DrugSampLab': ('sz_Help', r'WHILE hpI <= \d+ AND hpK <> 4 DO', 'IF hpI == 1 THEN hpK := {F}(); END;'),
    'BayesLab': ('byHelp', r'WHILE hpI <= \d+ AND hpK <> 4 DO', 'IF hpI == 1 THEN hpK := {F}(); END;'),
    'TestChooser': ('tcHelp', r'WHILE hpRet == -1 DO', 'IF {F}() == 4 THEN hpRet := 0; END;'),
    'DNAMixLR': ('dmHelp', r'WHILE hpGo == 1 DO', 'IF {F}() == 4 THEN hpGo := 0; END;'),
    'BurrLab': ('bu_Help', r'WHILE hpRun == 1 DO', 'IF {F}() == 4 THEN hpRun := 0; END;'),
    'Sudoku': ('suHelpFrom', r'WHILE suHpP >= 1 AND suHpP <= suHpN DO', 'IF suHpP == 1 THEN IF {F}() == 4 THEN suHpP := 0; END; END;'),
    'DescribeLab': ('dscHelp', r'FOR hpP FROM hpA TO hpB DO', 'IF hpA == 1 THEN IF {F}() == 4 THEN {RET} END; END;'),
    'SampleLab': ('smpHelp', r'FOR hpP FROM hpA TO hpB DO', 'IF hpA == 1 THEN IF {F}() == 4 THEN {RET} END; END;'),
    'FDAES': ('fdHelp', r'IF htp == 1 THEN', 'IF htp == 1 THEN {F}(); END;'),
    'FitCheck': ('fc_Help', r'^\s*fc_TL0\(\);', 'IF {F}() == 4 THEN RETURN 0; END;'),
})
for n, h in dict(GaltonBoard='gbHelp', ErrorRate='erlHelp', GlassLab='glHelp', LineupLab='luHelp', LRLab='lrHelp', ProfileLab='pfHelp', RiskLab='rl_Help',
                 SurvLab='sv_Help', BiNorm3D='bnHelp', TrendTest='trHelp').items():
    HELP[n] = (h, r'IF {PAR} <= 1 THEN', 'IF {PAR} <= 1 THEN IF {F}() == 4 THEN {RET} END; END;')
for n, h in dict(ChiTable='csHelpA', CICatcher='cqHelp', DiceLab='dzHelp', TankLab='kqHelp', BenfordLab='bjHelp', RegressLab='rgHelp', StudRange='sr_HelpMode',
                 Blackjack='bqHelp', Keno='keHelp', Roulette='rwHelp', PowerViz='pv_ShowHelp', SampDist='sd_showHelp', TDist3D='tdHelp').items():
    HELP[n] = (h, None, 'IF {F}() == 4 THEN {RET} END;')
for n, h in dict(DataLoad='dd_Help', Norm3='n3_Help', TTestLab='tt_Help', TTestLabG='tz_Help', ResampLab='rs_Help', StatDist='st_show_help',
                 EpiStats='es_Help_Table').items():
    HELP[n] = (h, None, '{F}();')

def help_line(S, F):
    h, rx, code = HELP[S.name]; a, b, par, pre = S.rt(h)
    if '{RET}' in code:
        m = re.search(r'==\s*4 THEN\s+(RETURN[^;]*;)', '\n'.join(S.L[a:b + 1])); assert m, (S.name, h, 'no Esc')
        code = code.replace('{RET}', m[1])
    code = code.replace('{F}', F).replace('{PAR}', par)
    k = S.top(h) if rx is None else S.first(rx.replace('{PAR}', par), a, b)
    S.ins(k, [ind(S.L[k]) + code + '   ' + fr.MARK]); S.did.append('help'); return h

# ---------------------------------------------------------------- where a program without an opening page starts
# BayesTree: before its main loop, after its set-up (its wait keeps a list of taps, which the set-up empties)
START = dict(BayesTree=r'^\s*kk := 30;\s+// seed Enter', StudRange=r'HSeparator := 0;', DataLoad=r'^\s*dd_Init\(\);', ScatterLab=r'^\s*slInit\(\);',
             StatDist=r'^\s*st_Init\(\);', TestChooser=r'^\s*tcInit\(\);', TTestLab=r'^\s*tt_Init\(\);', TTestLabG=r'^\s*tz_Init\(\);',
             DNAMixLR=r'^\s*dmInit\(\);', EpiStats=r'^\s*es_Init\(\);',
             FDAES=r'^\s*"main menu\."\}\);')        # FDAES: its opening page is full, so the first activity follows it on a page of its own

def start_line(S, F):
    R = S.R(); hit = [(r, i) for r, (a, b, par, pre) in R.items() if pre == 'EXPORT ' for i in range(a, b + 1)
                      if re.search(START[S.name], S.L[i]) and not S.L[i].lstrip().startswith('//')]
    if S.name == 'EpiStats': hit = [h for h in hit if h[0] == 'EpiStats']
    assert len(hit) == 1, (S.name, hit); r, k = hit[0]
    S.ins(k if S.name == 'BayesTree' else k + 1, [ind(S.L[k]) + F + '();   ' + fr.MARK]); S.did.append('first'); return r

# ---------------------------------------------------------------- 4. the version and the note at the head
def wrap_note(t, head):
    out = []; cur = head
    for w in t.split():
        if len(cur) + 1 + len(w) > 118 and cur.strip('/ '): out.append(cur); cur = '//   ' + w
        else: cur = (cur + ' ' + w) if cur.strip() else cur + w
    out.append(cur); return out

def note_text(S):
    d = S.did; p = []
    if 'open' in d: p.append('the opening page now gives a first activity where its explanation stood')
    if 'first' in d: p.append('a new page at the start gives a first activity')
    if 'help' in d: p.append('Help opens with a new page that says how to read the result')
    if 'result' in d: p.append('a new page after the first result says how to read it')
    p += S.e.get('more', [])
    t = '; '.join(p); t = t[0].upper() + t[1:] + '.'
    return ("THE FIRST SCREEN AND HELP IN CHATGPT'S WORDS.  " + t + "  The wording is ChatGPT's (verify/round133/wording.json). "
            "The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.")

def bump(S):
    m = re.search(r'_beta_ver(\d\d)\.txt$', S.path)
    if not m: return None
    old = int(m[1]); o = 'beta ver%02d' % old; nw = 'beta ver%02d' % (old + 1)
    k = [i for i, l in enumerate(S.L) if l.startswith('// %s (' % o)]; assert len(k) == 1, (S.name, 'head', k)
    S.ins(k[0], wrap_note(note_text(S), '// %s (%s): Round 133:' % (nw, DAY)))
    done = 0
    for i, l in enumerate(S.L[:12]):
        if re.match(r'^// .*\S.*%s' % o, l) and not l.startswith('// ' + o): S.L[i] = l.replace(o, nw, 1); done += 1; break
    c = 0
    for i, l in enumerate(S.L):
        if l.lstrip().startswith('//') or re.match(r'\s*# ', l): continue          # a comment, of PPL or of the Python inside: its history stays
        code, sep, rest = l.partition('//')
        if o in code: S.L[i] = code.replace(o, nw) + sep + rest; c += 1
    S.shown = c; return old + 1

def save(S, newpath=None):
    v = bump(S); d = os.path.dirname(S.path)
    if v:
        for f in glob.glob(os.path.join(fr.REPO, d, S.name + '_beta_ver??.txt')): os.remove(f)
        out = os.path.join(d, '%s_beta_ver%02d.txt' % (S.name, v))
    else: out = newpath or S.path
    if newpath and os.path.exists(os.path.join(fr.REPO, S.path)) and newpath != S.path and S.path not in KEEP: os.remove(os.path.join(fr.REPO, S.path))
    t = S.text(); assert t.count(fr.BEG) == t.count(fr.END) <= 1, S.name
    open(os.path.join(fr.REPO, out), 'w', encoding='utf-8', newline='').write(t.replace('\n', S.nl))
    return out

# ---------------------------------------------------------------- one program
def wait_of(S):
    "the prefix of the new routines, the lines that wait, whether they give the key, LOCAL or not, and what must stand above"
    if S.name == 'DNAMixLR': return 'dm', ['  dmDrain();', '  ntK := dmPoll();', '  dmDrain();'], True, '', ['dmPoll', 'dmDrain']
    R = S.R(); w = [r for r in R if re.search(r'(?i)waitany$', r)]
    assert len(w) == 1, (S.name, w); a, b, par, pre = R[w[0]]; ret = 'RETURN' in '\n'.join(S.L[a:b + 1])
    return w[0][:-7], (['  ntK := %s();' % w[0]] if ret else ['  ntK := 0;', '  %s();' % w[0]]), ret, ('LOCAL ' if pre == 'LOCAL ' else ''), [w[0]]

def display(n): return re.sub(r'_template_v\d|_v\d$', '', n)

def build(name):
    S = Src(name); e = S.e; info = dict(name=name)
    if name in ('CentralLimit', 'FinanceLab', 'HelloDice_v1') or name.endswith(('_Claude', '_Combined', '_ChatGPT')) or name.startswith('TouchKit'):
        info.update(special_more(S, sys.modules[__name__]) or {})
    else:
        has_open = name in OPEN or name in ('Sudoku', 'ResampLab', 'BurrLab', 'DrugSampLab')
        if has_open: info['open'] = opening(S)
        px, wait, ret, pre, needs = wait_of(S); pages = []; callers = []
        esc = '{RET}' in HELP[name][2] or '== 4' in HELP[name][2] or 'hpK := {F}()' in HELP[name][2]
        if 'help' in e:
            pages.append((px + 'FrHelp', 'Help: reading the result', e['help'], 'Any key or tap = Help pages' + (', Esc = back' if esc and ret else ''), 'the first page of Help: how to read the result'))
        if not has_open:
            pages.append((px + 'FrOpen', display(name) + ': try this first', e.get('first') or e['opening'], 'Any key or tap = start', 'the page at the start: a first activity'))
        S.block = house_block(S, px, wait, ret, pre, pages)
        callers.append(help_line(S, px + 'FrHelp'))
        if not has_open: callers.append(start_line(S, px + 'FrOpen') if name != 'Norm3' else special_more(S, sys.modules[__name__]))
        place_block(S, S.block, callers, needs)
        info['pages'] = [(p[0], p[1], fr.wrap(p[2], 2, 292), p[3]) for p in pages]; info['help'] = HELP[name][0]
    out = save(S, e.get('newpath')); info['file'] = out.replace(os.sep, '/'); info['did'] = S.did; info['shown'] = getattr(S, 'shown', None)
    return info

if __name__ == '__main__':
    names = sys.argv[1:] or list(W); done = {}; bad = []
    for n in names:
        try: done[n] = build(n)
        except (AssertionError, ImportError, KeyError, ValueError, IndexError) as x: bad.append((n, type(x).__name__ + ' ' + repr(x)[:300]))
    old = {}
    f = os.path.join(fr.HERE, 'built.json')
    if os.path.exists(f): old = json.load(open(f, encoding='utf-8'))
    old.update(done); json.dump(old, open(f, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print(len(done), 'built;', len(bad), 'not built')
    for b in bad: print('  !!', b)
