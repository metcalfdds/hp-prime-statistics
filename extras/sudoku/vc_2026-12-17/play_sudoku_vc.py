"""play_sudoku_vc.py -- on the cloud Virtual Calculator (tools/vc_cloud_v2), run Sudoku_beta_ver01 from the Program
Catalog, finish puzzles of the levels given by pressing Hint (soft key 3) until each is solved, and capture the
"Solved!" box of each game and the My games page at the end (17 Dec 2026, for Figure D.3 of Draft 201 v20 and the
website's Sudoku page).  Every game is a real game of the program: its clock ran while the board was on the screen.
    python3 play_sudoku_vc.py OUTDIR LEVEL...        (LEVEL 1 Easy, 2 Medium, 3 Hard, 4 Expert)"""
import os, sys, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'vc_cloud_v2'))
os.environ.setdefault('VC', '/tmp/vc')
import vcdrive as v
from PIL import Image

OUT = sys.argv[1]; LEVELS = [int(x) for x in sys.argv[2:]]
os.makedirs(OUT, exist_ok=True)
log = open(os.path.join(OUT, 'play_log.txt'), 'a')
def say(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(s, flush=True); log.write(s + '\n'); log.flush()

FILL = (255, 240, 220)
def solved_box(path):
    im = Image.open(path).convert('RGB')
    pts = [(35, 70), (285, 70), (35, 168), (285, 168)]
    return all(sum(abs(a - b) for a, b in zip(im.getpixel(p), FILL)) <= 12 for p in pts)

v.settle(20)
say('start; alive', v.alive())
v.key('Esc'); v.settle(5)
# The catalog lists Function (App) and Sudoku_beta_ver01; vcdrive.run_program read the highlight of a two-row list
# at the wrong row (17 Dec 2026), so the highlight is put on Sudoku's row (the second, centred at y = 51) by looking at
# its colour, and then Run (soft key 6) is tapped.
v.must(v.catalog(), 'the Program Catalog opened')
HL = (173, 204, 255)
ok = False
for _k in range(6):
    p = v.cap(v.TMP + 'cat_now.png')
    im = Image.open(p).convert('RGB')
    if im.getpixel((200, 51)) == HL and im.getpixel((200, 31)) != HL:
        ok = True
        break
    v.key('Down', hold=0.2); v.settle(5)
v.must(ok, 'the highlight on the row of Sudoku_beta_ver01')
v.soft(6)
v.settle(20)
v.cap(os.path.join(OUT, '00_first_menu.png'))
games = []
for gi, lv in enumerate(LEVELS, 1):
    if gi == 1:
        v.must(v.pick(lv), 'first menu: New puzzle, level %d' % lv)
    else:
        v.must(v.act(v.soft, 1), 'New (soft key 1)')
        v.must(v.pick(lv), 'New puzzle menu: level %d' % lv)
    v.settle(10)
    v.cap(os.path.join(OUT, 'g%d_start.png' % gi), x3=True)
    presses = 0; done = False
    t0 = time.time()
    while presses < 160:
        v.act(v.soft, 3, wait=15)
        presses += 1
        p = v.cap(v.TMP + 'now.png')
        if solved_box(p):
            done = True
            break
    say('game %d, level %d: %s after %d presses of Hint, %.0f s' % (gi, lv, 'SOLVED' if done else 'NOT solved', presses, time.time() - t0))
    v.must(done, 'game %d solved' % gi)
    v.cap(os.path.join(OUT, 'g%d_solved.png' % gi), x3=True)
    games.append({'game': gi, 'level': lv, 'presses': presses, 'seconds': round(time.time() - t0)})
    v.must(v.act(v.tap, 160, 120), 'a tap after the Solved box')
    v.settle(5)
json.dump(games, open(os.path.join(OUT, 'games.json'), 'w'), indent=1)
# My games: Esc to the first menu, whose last item is My games
v.must(v.act(v.key, 'Esc'), 'Esc from the board to the first menu')
v.cap(os.path.join(OUT, 'zz_menu_after.png'))
v.must(v.pick(8), 'first menu: My games (item 8)')
v.settle(10)
v.cap(os.path.join(OUT, 'my_games.png'), x3=True)
v.cap(os.path.join(OUT, 'my_games_1x.png'))
say('My games captured')
