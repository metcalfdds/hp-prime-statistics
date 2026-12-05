"""Reads the net off a capture of FishLab's main page: for each of the 50 places (10 to a row, 18 pixels apart, rows 17 apart, from 130, 52),
the colour of the fish's body at (x + 4, y + 5): orange a tagged fish, gray an untagged one, white none; and whether a red tag stands on it."""
import sys
from PIL import Image
for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); tagged = plain = tags = 0
    for i in range(50):
        x, y = 130 + 18 * (i % 10), 52 + 17 * (i // 10)
        r, g, b = im.getpixel((x + 4, y + 5)); tr, tg, tb = im.getpixel((x + 4, y + 1))
        if r > 200 and 40 < g < 110 and b < 60: tagged += 1
        elif abs(r - g) < 20 and r < 140: plain += 1
        if tr > 200 and tg < 60 and tb < 60: tags += 1
    print(path, 'fish', tagged + plain, 'orange', tagged, 'gray', plain, 'red tags', tags)
