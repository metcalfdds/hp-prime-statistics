#!/usr/bin/env python3
"""labkit.py -- what the verify scripts of round 154's candidates share (1 January 2027): the PC harness with the device facts of
tools/prime_facts_v1.py, the widths of the calculator's letters as the Virtual Calculator draws them (verify/round11), and the checks that
every program of the fleet gets: the static rules, the layout of every screen, the message boxes, the menus, the returned line, the words on
the screens, and the checked file.

    HPKIT=/path/to/hp-prime-kit-HEAD  must be set (CLAUDE.md, "Setting up a fresh session")."""
import io, itertools, json, os, re, subprocess, sys, tempfile, zipfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); TOOLS = os.path.join(REPO, 'tools')
sys.path.insert(0, TOOLS); os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines, returned_lines  # noqa: E402
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
KEYS = {1: (26, 228), 2: (80, 228), 3: (133, 228), 4: (186, 228), 5: (240, 228), 6: (293, 228)}      # the six soft keys, as taps
WARN = 'Teaching aid only. Not validated for clinical, forensic, or legal use.'


def px(t, f=1):
    """the width of a text in pixels, in font 1, 2, or 3"""
    return sum(GW.get(str(ord(c)), [6, 7, 8])[min(max(int(f or 1), 1), 3) - 1] for c in t)


class Report:
    def __init__(self): self.n, self.bad = 0, []
    def check(self, name, ok, detail=''):
        self.n += 1; print(('PASS ' if ok else 'FAIL ') + name + ('   ' + str(detail)[:900] if detail != '' and not ok else ''), flush=True)
        if not ok: self.bad.append(name)
    def end(self):
        print('\n%d checks, %d failed%s' % (self.n, len(self.bad), (': ' + '; '.join(self.bad)) if self.bad else '')); sys.exit(1 if self.bad else 0)


class Prog:
    """a program in the harness: run(script, seed) plays the script from the Program Catalog's Run to the end, and looks at every screen"""
    def __init__(self, path, name):
        self.path, self.name = path, name; self.label = os.path.splitext(os.path.basename(path))[0]; self.ver = self.label.rsplit('_ver', 1)[-1]   # LaunchLab_beta_ver02, 02
        self.src = io.open(path, encoding='utf-8').read(); self.lines = self.src.split('\n')
        self.code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in self.lines)
        self.bad, self.boxes, self.rets, self.texts, self.menus, self.forms, self.soft = {}, set(), set(), set(), {}, [], set(); self.nscr = 0
    def new(self, seed=1):
        h = Harness(self.path, idle_key=4, home_minus=True, seed=seed); h.max_screens = 1000000; return h
    def run(self, script, seed=1, leftover_ok=False):
        h = self.new(seed); script(h); r = h.execute(self.name + '()'); self.rets.add(r); h.ret = r; self.look(h)
        ev, ch, an = h.leftover()
        if (ch or an or ev) and not leftover_ok: self.bad.setdefault(('the script was not used up', str((ev[:3], ch[:3], an[:3]))), 1)
        return h
    @staticmethod
    def visible(s):
        """the texts that can still be seen: what was drawn after the last rectangle that covers the whole screen"""
        st = 0
        for i, it in enumerate(s.items):
            if getattr(it, 'cmd', '') == 'RECT_P' and [float(v) for v in it.args[:4]] == [0, 0, 319, 239]: st = i
        return [it for it in s.items[st:] if hasattr(it, 'text')]
    def words(self, s): return [t.text for t in self.visible(s)]
    def look(self, h):
        for s in h.screens:
            self.nscr += 1; L = []
            if s.menu: self.soft.update(x for x in s.menu if x)
            for t in self.visible(s):
                f = int(t.font or 1); w = px(t.text, f); self.texts.add(t.text)
                for c in t.text:
                    if str(ord(c)) not in GW: self.bad.setdefault(('a letter that was not measured', c), t.text)
                if t.width and w > t.width: self.bad.setdefault(('cut', t.text, f), (w, t.width, t.x, t.y))
                if t.x + w > 318 or t.x < 0 or t.y < 0: self.bad.setdefault(('edge', t.text, f), (t.x, t.x + w, t.y))
                L.append((t.x, t.y, t.x + w, t.y + {1: 11, 2: 14, 3: 17}.get(f, 12), t.text))
            for a, b in itertools.combinations(L, 2):
                ox = min(a[2], b[2]) - max(a[0], b[0]); oy = min(a[3], b[3]) - max(a[1], b[1])
                if ox > 1 and oy > 2: self.bad.setdefault(('overlap', a[4][:40], b[4][:40]), (ox, oy))
        for w in h.warnings: self.bad.setdefault(('warning', str(w)), 1)
        for e in h.log:
            if e[0] == 'MSGBOX': self.boxes.add(str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]))


def lines_of(x):
    return len(x) if hasattr(x, '__len__') else x


def static(R, P, tag, exports, build=None):
    """S: the rules that every program keeps"""
    src, lines, code, name = P.src, P.lines, P.code, P.name
    if build: R.check('S0 the file is what its build script writes', build() == src)
    R.check('S1 the first line is the pragma; the header and the opening page say beta ver%s' % P.ver, lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// %s - beta ver%s\n' % (name.upper(), P.ver) in src and 'TEXTOUT_P("beta ver%s"' % P.ver in src and src.count('beta ver' + P.ver) >= 2)
    m = re.search(r'EXPORT %s\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)' % name, src)
    R.check('S2 the first statement sets the four Home settings', bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
    bare = '\n'.join(re.sub(r'"[^"\n]*"', '', l) for l in lines)
    R.check('S3 no "!=", no FREEZE, and nothing but ASCII outside quotation marks', '!=' not in code and 'FREEZE' not in code and all(ord(c) < 127 for c in bare))
    loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
    R.check('S4 every one of the %d LOCAL lines has at most 6 names and stands at the top of its routine or of the file' % len(loc), all(len(l.split('//')[0].split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
    forms = re.findall(r'(?s)INPUT\(\{(.*?)\}\}?, "', src)
    R.check('S5 every field of the %d forms takes numbers only' % len(forms), len(forms) == code.count('INPUT(') and all(f.count(',[0]') == len(re.findall(r'\{\w+,', f + ',')) for f in forms), forms)
    heads = re.findall(r'(?m)^(?:EXPORT )?([A-Za-z]\w*)\(', src); own = [h for h in heads if h != name]
    run = lambda *a: subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd=REPO)
    import glob
    others = [p for p in sorted(glob.glob(REPO + '/programs/*.txt') + glob.glob(REPO + '/candidates/*.txt')) if '/' + name + '_' not in p]
    cs, fn = run('tools/case_scan_v3.py', '--strict', P.path), run('tools/fleet_names_v2.py', *others, P.path)
    R.check('S6 only %s are EXPORTed; the other %d routines begin with %s; case_scan_v3 --strict finds nothing; no clash with %d other programs' % (' and '.join(exports), len(own), tag, len(others)),
            re.findall(r'(?m)^EXPORT (\w+)', src) == exports and all(h.startswith(tag) for h in own) and cs.returncode == 0 and ' 0 collisions, 0 untagged' in fn.stdout, (cs.stdout[-300:], fn.stdout[-300:]))
    used = [os.path.basename(p) for p in others if re.search(r'(?m)^(?:EXPORT )?%s\w*\(|\b%s_VALS\b' % (tag, tag.upper()), io.open(p, encoding='utf-8', errors='ignore').read())]
    R.check('S7 no other program has a routine that begins with %s' % tag, not used, used)
    R.check('S8 every routine is called, and stands above its first call', all(re.search(r'\b%s\(' % h, code).start() == re.search(r'(?m)^%s\(' % h, code).start() and len(re.findall(r'\b%s\(' % h, code)) > 1 for h in own),
            [h for h in own if len(re.findall(r'\b%s\(' % h, code)) < 2 or re.search(r'\b%s\(' % h, code).start() != re.search(r'(?m)^%s\(' % h, code).start()])
    R.check('S9 one MSGBOX, in %sMsg; %sAfter() follows every form and every menu' % (tag, tag), code.count('MSGBOX(') == 1 and all(tag + 'After();' in src[i.start():i.start() + 1400] for i in re.finditer(r'(?<!\w)(?:INPUT|CHOOSE)\(', src)))
    R.check('S10 the opening page has the line "%s"' % WARN, src.count(WARN) == 1)


def layout(R, P, more_texts=()):
    """D: every screen that the runs of B drew"""
    R.check('D1 %s screens: no text is cut, leaves the page, or lies on another one; no warning of the harness; every scripted key was used' % format(P.nscr, ','), not P.bad, list(P.bad.items())[:8])
    R.check('D2 the %d message boxes take at most 5 lines' % len(P.boxes), all(lines_of(box_lines(b)) <= 5 for b in P.boxes), [b for b in P.boxes if lines_of(box_lines(b)) > 5])
    label = P.label
    R.check('D3 the returned line takes at most 5 lines in the Program Catalog\'s box, and none ends with a sign', all(lines_of(returned_lines(label, r)) <= 5 for r in P.rets) and not any(str(r).rstrip()[-1:] in '=<>~' for r in P.rets), sorted(P.rets, key=len)[-1:])
    menus = [(a, re.findall(r'"([^"]*)"', b)) for a, b in re.findall(r'(?s)CHOOSE\(\w+, ((?:"[^"]*"(?: \+ [\w(). ]+)?(?: \+ "[^"]*")?)), \{(.*?)\}\)', P.src)]
    R.check('D4 the %d menus with fixed items have at most 8 lines of at most 30 characters, and titles of at most 31' % len(menus), all(len(b) <= 8 and all(len(z) <= 30 for z in b) for _, b in menus) and all(len(''.join(re.findall(r'"([^"]*)"', a))) <= 31 for a, _ in menus), menus)
    R.check('D5 the %d soft-key labels have room: %s' % (len(P.soft), ', '.join(sorted(P.soft))), all(px(s, 2) <= 50 for s in P.soft), [(s, px(s, 2)) for s in P.soft])
    every = list(P.texts) + list(P.boxes) + [str(r) for r in P.rets] + [z for _, b in menus for z in b] + list(more_texts)
    bad = [t for t in every if re.search(r'(?<![\d,.])\d{4,}(?![\d,])', t) and not re.search(r'\b1[89]\d\d\b|\b20\d\d\b', t)]
    R.check('D6 every number of 1,000 or more has its comma (years have none)', not bad, bad[:5])
    bad = [t for t in every if re.search(r'\bchances?\b|\bshares?\b|\bsignifican|soft key|any key = ', t, re.I)]
    R.check('D7 the screens say "probability" and "proportion", never "chance", "share", "significant", or "soft key"', not bad, bad[:5])
    run = lambda *a: subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd=REPO).stdout
    cw, st = run('tools/clear_words_v1.py', P.path), run('tools/screen_text_v1.py', P.path)
    R.check('D8 clear_words_v1 and screen_text_v1 find nothing', ' 0 texts in the short form' in cw and 'places against the rules: 0 ' in st, (cw[-200:], st[-200:]))


def checked(R, P):
    """Z: the file that the Virtual Calculator wrote back after Check holds the source"""
    z = os.path.join(os.path.dirname(P.path), P.label + '_checked.zip')
    if not os.path.exists(z): R.check('Z1 the checked file is beside the program', False, z); return
    with tempfile.TemporaryDirectory() as d:
        zipfile.ZipFile(z).extractall(d); f = os.path.join(d, P.label + '.hpprgm'); o = os.path.join(d, 'back.txt')
        subprocess.run([sys.executable, os.path.join(os.environ['HPKIT'], 'hpprime.py'), 'read', f, '-o', o], capture_output=True)
        back = io.open(o, encoding='utf-8').read().replace('\r\n', '\n').rstrip()
        R.check('Z1 the checked file (Check on the Virtual Calculator) holds the source, character for character', back == P.src.rstrip())
        R.check('Z2 the checked file is larger than the source in its container, so it has the compiled part', os.path.getsize(f) > 2 * len(P.src) + 2000, os.path.getsize(f))


def monkey(R, P, runs=60, seed=5):
    """M: a short monkey test (the long one's output is beside this script)"""
    r = subprocess.run([sys.executable, 'tools/monkey_v1b.py', P.path, P.name + '()', '--runs', str(runs), '--lists'], capture_output=True, text=True, cwd=REPO, timeout=1500)
    R.check('M1 %d sessions of random keys, taps, and answers end without an error' % runs, re.search(r'OK\s+%d\b' % runs, r.stdout) is not None, r.stdout[-400:])
