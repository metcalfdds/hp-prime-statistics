import sys
from PIL import Image
def lists(path):
    im = Image.open(path).convert('RGB')
    assert im.size == (320, 240), im.size
    out = []
    for top in (33, 93):
        L, red = [], []
        for i in range(200):
            x, y = 22 + 7 * (i % 40), top + 10 * (i // 40)
            c = im.getpixel((x + 3, y + 4)); e = im.getpixel((x + 1, y + 1))
            L.append(0 if c[0] > 200 and c[1] > 200 and c[2] > 200 else 1)
            red.append(e[0] > 200 and e[1] < 80 and e[2] < 80)
        out.append((L, red))
    return out
def longest(x):
    b, p, c, q, s = 1, 1, 1, 1, 0
    for i in range(1, len(x)):
        if x[i] == x[i-1]: c += 1
        else: c, q, s = 1, i + 1, s + 1
        if c > b: b, p = c, q
    return b, p, s
for f in sys.argv[1:]:
    for nm, (L, red) in zip('AB', lists(f)):
        b, p, s = longest(L)
        rr = [i + 1 for i, r in enumerate(red) if r]
        print(f, nm, 'longest', b, 'switches', s, 'red squares', len(rr), 'red = the first longest run:', rr == list(range(p, p + b)) or not rr)
