#!/usr/bin/env python3
"""tour.py -- plays a list of steps on the cloud Virtual Calculator and keeps its screens (written for the five court programs, 25 December 2026).

    python3 verify/court_vc/tour.py verify/jurylab_ver03/JuryLab_beta_ver03.txt verify/jurylab_ver03/vc/tour_steps.txt OUTDIR [FROM_LINE]

The calculator stands ready with its Program Catalog in front (tools/vc_cloud_v2/README.md), and $VC names its folder.  A step is one line:

    run NAME           run a program from the Program Catalog        key K              press a key, and see that the screen changed
    soft N             soft key 1 to 6                               same K             press a key that may change nothing
    menu N             item N of a CHOOSE box                        steps K N          press a key N times, or until nothing changes
    tap X Y            a finger at X, Y (320 by 240)                 num X              type a number (~ is the minus) and press Enter
    drag X1 Y1 X2 Y2   the finger goes down, moves and comes up      ok                 OK
    wait S             seconds                                       home TEXT NAME     type TEXT in Home, press Enter, keep the screen
    shot NAME          keep the screen as OUTDIR/NAME.png            timed S NAME       soft key S, and how long the screen moved
    escwhile S T NAME  soft key S, and Esc T seconds after it (0: at once); the screens NAME-while (not at 0) and NAME
    quiz TAG 2,5 [S [W,H,X,Y]]   opens the quiz with soft key S (4; 0 when it is open), reads each quote in the box W by H at X, Y, and answers all
                       six, with a wrong answer at the places named ("-" for none)

In a form with one field, the Enter that "num" presses is OK.  Waiting for the screen to change, and pressing again when it did not, is vcdrive.py's."""
import difflib, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
from PIL import Image  # noqa: E402
SRC = open(sys.argv[1], encoding='utf-8').read(); STEPS = [z.rstrip() for z in open(sys.argv[2], encoding='utf-8')]; OUT = sys.argv[3]
FIRST = int(sys.argv[4]) if len(sys.argv) > 4 else 1
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
V.KEYS['Neg'] = (399, 817); DIG = {'~': 'Neg', '.': 'Dot'}
RAW = os.path.join(OUT, '.quote.png')


def shot(name, raw=False):
    global n
    V.settle(timeout=60); f = V.cap(os.path.join(OUT, name + '.png')); im = Image.open(f).convert('RGB'); n += 1
    im = im if im.size == (320, 240) else im.resize((320, 240), Image.NEAREST); im.save(f)
    if raw: im.save(RAW)
    print('      %-26s %5.0f s' % (name, time.time() - t0), flush=True)


norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower())


def quiz(tag, wrong, sk=4, box=(312, 58, 4, 35)):
    Q = [' '.join(re.findall(r'"([^"]*)"', z)) for z in re.findall(r'\w\wQT := CONCAT\(\w\wQT, (.*)\);', SRC)]
    G = [int(x) for x in re.search(r'\w\wQG := \{([\d, ]+)\}', SRC)[1].split(',')]; assert len(Q) == 6 and len(G) == 6, (len(Q), G)
    order, right = [], 0
    if sk: V.must(V.act(V.soft, sk, wait=60), 'Quiz')
    for k in range(1, 7):
        shot(f'{tag}-q{k}', True); t = V.ocr(RAW, box); s = [difflib.SequenceMatcher(None, norm(t), norm(q)).ratio() for q in Q]; b = s.index(max(s))
        if not (max(s) > .75 and max(s) - sorted(s)[-2] > .08): raise V.TourStop('a quote that was not recognized: ' + repr(t) + repr(s))
        a = G[b] if k not in wrong else G[b] % max(G) + 1; order.append(b + 1); right += a == G[b]
        V.must(V.act(V.soft, a, wait=60), f'answer {a}'); shot(f'{tag}-a{k}', True); r = V.ocr(RAW, (312, 74, 4, 146))
        print('      ', k, 'quote', b + 1, 'answered', a, 'right' if a == G[b] else 'wrong', '|', re.sub(r'\s+', ' ', r)[:210], flush=True)
        if k < 6: V.must(V.act(V.soft, 4, wait=60), 'Next')
    print('       order', order, '; right by this script:', right, flush=True); os.remove(RAW)


def drag(p):
    X = lambda c: str(323 + int(c)); Y = lambda c: str(339 + int(c)); D = lambda *a: subprocess.run(['xdotool'] + list(a))
    D('mousemove', X(p[0]), Y(p[1])); time.sleep(.25); D('mousedown', '1'); time.sleep(.35); x, y = map(int, p[:2])
    for i in range(2, len(p), 2):
        u, v = int(p[i]), int(p[i + 1]); m = max(abs(u - x), abs(v - y)) // 6 + 1
        for j in range(1, m + 1): D('mousemove', X(x + (u - x) * j / m), Y(y + (v - y) * j / m)); time.sleep(.07)
        x, y = u, v
    time.sleep(.5); D('mouseup', '1'); time.sleep(.4)


def unlock():
    """letters typed on the PC's keyboard leave the calculator in its letter mode, so that Shift, 1 types a letter: clear the line, end the mode, try again"""
    for _ in range(3):
        V.key('Esc'); time.sleep(.8); V.key('Alpha'); time.sleep(.8)
        if V.catalog(): return True
    return False


def home(text, name):
    V.act(V.key, 'Home', must_change=False); time.sleep(1)
    for ch in text: subprocess.run(['xdotool', 'type', '--delay', '90', ch]); time.sleep(.42)
    V.settle(timeout=20); V.key('Enter'); time.sleep(2.5); shot(name)


def play(z):
    w = z.split(); c = w[0]
    if c == 'run': V.must(V.catalog() or unlock(), 'the Program Catalog'); time.sleep(1); V.must(V.run_program(w[1]), 'run ' + w[1]); time.sleep(2); V.settle(timeout=30)
    elif c == 'key': V.must(V.act(V.key, w[1], wait=60), z)
    elif c == 'same': V.act(V.key, w[1], must_change=False)
    elif c == 'soft': V.must(V.act(V.soft, int(w[1]), wait=90), z)
    elif c == 'ok': V.must(V.act(V.soft, 6, wait=90), z)
    elif c == 'menu': V.must(V.pick(int(w[1]), wait=90), z)
    elif c == 'tap': V.must(V.act(V.tap, int(w[1]), int(w[2]), wait=90), z)
    elif c == 'wait': time.sleep(float(w[1]))
    elif c == 'drag': drag(w[1:])
    elif c == 'quiz': quiz(w[1], {int(x) for x in w[2].split(',')} if len(w) > 2 and w[2] != '-' else set(), int(w[3]) if len(w) > 3 else 4, *([tuple(int(v) for v in w[4].split(','))] if len(w) > 4 else []))
    elif c == 'home': home(w[1], w[2])
    elif c == 'steps':
        for k in range(int(w[2])):
            if not V.act(V.key, w[1], retry=2): print('      %s: press %d changed nothing' % (z, k + 1), flush=True); break
    elif c == 'num':
        for ch in w[1]: V.must(V.act(V.key, DIG.get(ch, ch), 0.2), z + ' (' + ch + ')')
        V.must(V.act(V.key, 'Enter', wait=90), z + ' (Enter)')
    elif c == 'shot': shot(w[1])
    elif c == 'escwhile':
        V.soft(int(w[1]))
        if float(w[2]): time.sleep(float(w[2])); V.cap(os.path.join(OUT, w[3] + '-while.png'))
        t = time.time(); V.key('Esc'); V.settle(timeout=90)
        print('       Esc, and the screen was still after %.1f s' % (time.time() - t), flush=True); shot(w[3])
    elif c == 'timed':
        t = time.time(); V.soft(int(w[1])); time.sleep(.3); V.settle(timeout=120); print('       soft key %s: still after %.1f s' % (w[1], time.time() - t), flush=True); shot(w[2])
    else: raise V.TourStop('a step that this script does not know: ' + z)


for i, z in enumerate(STEPS, 1):
    if i < FIRST or not z or z.startswith('#'): continue
    try: play(z)
    except V.TourStop as e:
        V.cap(os.path.join(OUT, 'STOP.png')); print('STOP at line %d: %s' % (i, e), flush=True); sys.exit(1)
print('done: %d pictures in %.0f s' % (n, time.time() - t0))
