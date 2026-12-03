"""Reads the doors off a capture of MontyLab's main page: for n doors, each door's state from the colour of its left edge at y = 60
(orange closed, gray open with a goat, green open with the car) and whether it has the blue frame (your door)."""
import sys
from PIL import Image
def doors(path, n):
    im = Image.open(path).convert('RGB')
    slot = 300 // n; w = min(72, slot - 8); out = []
    for i in range(1, n + 1):
        x = 10 + slot * (i - 1) + (slot - w) // 2
        r, g, b = im.getpixel((x, 60)); fr = im.getpixel((x - 2, 60))
        kind = 'closed' if (r > 200 and 40 < g < 110 and b < 60) else 'car' if (g > 100 and r < 60) else 'goat' if abs(r - g) < 20 and r < 140 else '?'
        mine = fr[2] > 150 and fr[0] < 60
        out.append('%d:%s%s' % (i, kind, '*' if mine else ''))
    return ' '.join(out)
for a in sys.argv[2:]: print(a, doors(a, int(sys.argv[1])))
