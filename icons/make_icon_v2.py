# make_icon_v2.py  --  the Statisticles icon for every place that shows one
#
# v1 (16 Dec 2026) drew the icon as a rounded purple square for the browser tab and for
# a Windows shortcut (statisticles_favicon.ico, statisticles_favicon_256.png).
# v2 (28 Dec 2026) draws the same flower in the three other shapes that phones and the
# Mac ask for, and writes the lines for the site's <head>:
#
#   rounded   the v1 shape: rounded square, clear corners      browser tabs, Windows, Android "any"
#   full      purple to every edge, no clear pixel             iPhone and iPad Home Screen, Mac Dock (Safari)
#   maskable  purple to every edge, flower in the safe circle  Android, which cuts its own shape
#   mac       rounded square with Apple's margin round it      a Mac shortcut file (.icns)
#
# Run:  python3 -I make_icon_v2.py OUTDIR
import math, os, sys, json
import cairocffi as cairo
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
INK = (0x3B / 255, 0x12 / 255, 0x40 / 255)
PURPLE = '#7B2D9B'


def hexc(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def rounded_square(c, m, r):
    c.new_path()
    c.arc(m + r, m + r, r, math.pi, 1.5 * math.pi)
    c.arc(256 - m - r, m + r, r, 1.5 * math.pi, 2 * math.pi)
    c.arc(256 - m - r, 256 - m - r, r, 0, 0.5 * math.pi)
    c.arc(m + r, 256 - m - r, r, 0.5 * math.pi, math.pi)
    c.close_path()


def flower(c, N):
    """The six petals and the bell curve, exactly as v1 drew them, on a 256 grid."""
    cols = ['#FF5DB1', '#F7941D', '#FFD21F', '#8CC63F', '#19B5C8', '#E6197F']
    lw = 8 if N >= 48 else 12
    for k in range(6):
        a = k * math.pi / 3 - math.pi / 2
        c.save(); c.translate(128, 128); c.rotate(a + math.pi / 2)
        c.save(); c.translate(0, -62); c.scale(36, 58); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*hexc(cols[k])); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()
    c.arc(128, 128, 42, 0, 2 * math.pi)
    c.set_source_rgb(*hexc('#FFF4DC')); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if N >= 32:
        c.new_path()
        for i in range(61):
            x = -30 + i
            y = -34 * math.exp(-(x / 11.0) ** 2 / 2)
            (c.move_to if i == 0 else c.line_to)(128 + x, 146 + y)
        c.set_source_rgb(*hexc('#C2185B')); c.set_line_width(8 if N >= 64 else 11)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.move_to(96, 148); c.line_to(160, 148)
        c.set_source_rgb(*INK); c.set_line_width(5 if N >= 64 else 8); c.stroke()
    else:
        c.arc(128, 128, 14, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()


# how much of the 256 grid the flower takes in each shape (1.0 = as in v1)
FLOWER_SCALE = {'rounded': 1.0, 'full': 0.86, 'maskable': 0.78, 'mac': 206 / 248}


def paint(c, N, shape):
    if shape == 'rounded':
        rounded_square(c, 4, 56)
        c.set_source_rgb(*hexc(PURPLE)); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    elif shape in ('full', 'maskable'):
        c.rectangle(0, 0, 256, 256); c.set_source_rgb(*hexc(PURPLE)); c.fill()
    elif shape == 'mac':
        # Apple's grid: the body is 824 of 1024, so 206 of 256, with 25 clear all round
        rounded_square(c, 25 + 4, 46)
        c.set_source_rgb(*hexc(PURPLE)); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    s = FLOWER_SCALE[shape]
    c.save(); c.translate(128, 128); c.scale(s, s); c.translate(-128, -128)
    flower(c, N if shape != 'mac' else N * s)
    c.restore()


def draw(N, shape, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N)
    c = cairo.Context(s); c.scale(N / 256, N / 256)
    paint(c, N, shape)
    s.write_to_png(path)
    im = Image.open(path)
    if shape in ('full', 'maskable'):
        im = im.convert('RGB')          # no clear pixel at all: the phone cuts the corners itself
        if shape == 'full':
            # 96 flat colours are enough for this drawing, and the file is a third of the size
            im = im.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        im.save(path, optimize=True)
    return im


made = []


def out(name):
    made.append(name)
    return os.path.join(OUT, name)


# 1. browser tabs (Safari, Firefox, Chrome, Edge, on any computer) and Windows
for n in (16, 32, 48, 96):
    draw(n, 'rounded', out(f'favicon-{n}.png'))
ico = [draw(n, 'rounded', os.path.join(OUT, f'_t{n}.png')).convert('RGBA') for n in (16, 24, 32, 48, 64, 128, 256)]
ico[-1].save(out('favicon.ico'), sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)], append_images=ico[:-1])
for n in (16, 24, 32, 48, 64, 128, 256):
    os.remove(os.path.join(OUT, f'_t{n}.png'))
svg = cairo.SVGSurface(out('statisticles-icon.svg'), 256, 256)
paint(cairo.Context(svg), 256, 'rounded'); svg.finish()

# 2. iPhone and iPad Home Screen, and Safari's "Add to Dock" on a Mac
draw(180, 'full', out('apple-touch-icon.png'))

# 3. Android Home screen
draw(192, 'rounded', out('android-icon-192.png'))
draw(512, 'rounded', out('android-icon-512.png'))
draw(512, 'maskable', out('android-icon-maskable-512.png'))
json.dump({
    "name": "Statisticles", "short_name": "Statisticles",
    "start_url": "https://statisticles.com/", "display": "browser",
    "background_color": "#7B2D9B", "theme_color": "#7B2D9B",
    "icons": [
        {"src": "android-icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "android-icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "android-icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ]}, open(out('site.webmanifest'), 'w'), indent=2)

# 4. a Mac shortcut: the icon file, and the shortcut itself
mac = [draw(n, 'mac', os.path.join(OUT, f'_m{n}.png')).convert('RGBA') for n in (16, 32, 64, 128, 256, 512, 1024)]
mac[-1].save(out('Statisticles.icns'), format='ICNS', append_images=mac[:-1])
mac[-1].save(out('mac-icon-1024.png'))
for n in (16, 32, 64, 128, 256, 512, 1024):
    os.remove(os.path.join(OUT, f'_m{n}.png'))
open(out('Statisticles.webloc'), 'w', newline='\n').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
    '<plist version="1.0">\n<dict>\n\t<key>URL</key>\n\t<string>https://statisticles.com/</string>\n</dict>\n</plist>\n')

print('\n'.join(made))
