#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_same_screens.py -- round 28: two tours of DescribeLab beta ver01 side by side, capture by capture, pixel for
pixel.  Every tour pressed the same keys on the same lists (diagnostics/DscSeed_beta1.txt's), and DescribeLab draws no
random numbers, so a screen that differs differs because the program does, or because of what is not the program.

    python3 verify/round28/vc_same_screens.py OLD NEW        (folders of verify/round28/; writes vc_same_screens_NEW.txt)
    python3 verify/round28/vc_same_screens.py                (vc_second_file vc_third_file, then vc_third_file vc)

A difference is put down to what lies where it is: the title bar's clock; the Program Catalog behind a dialog (outside
the dialog's box: its column of sizes, the program's own size in it); inside a message box, its words, where the newer
file changed them (CHANGED below); the two help pages whose words the third file changed (1 and 7); and the table of
one-unit classes, which the third file names "19" where the second named them "19-19", and whose columns the widest
name sets.  Anything else is listed as DIFFERENT, with its box.
"""
import os, sys
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (232, 241, 246)          # a message box's background
# what each newer file changed, by capture: (old folder, new folder) -> {capture of the new tour: why it differs}
CHANGED = {
    ('vc_second_file', 'vc_third_file'): {
        'help_help_1.png': 'help page 1, whose words the third file changed',
        'help_help_7.png': 'help page 7, whose words the third file changed',
        'keys_width_1.png': 'one-unit classes named "19", not "19-19", and the columns that the widest name sets',
        'keys_down_12.png': 'one-unit classes named "19", not "19-19", and the columns that the widest name sets',
        'keys_unit_note.png': 'one-unit classes named "19", not "19-19", and the columns that the widest name sets'},
    ('vc_third_file', 'vc'): {
        'work_iqr_box1.png': 'the IQR\'s box, now the table\'s IQR alone (the raw values\' is the second box)',
        'work_sheppard_box.png': 'Sheppard\'s box, whose last sentence is shorter',
        'forms_limit_18.png': 'the refusal, now the reason alone (the limits are the second box)',
        'fine_start_52.png': 'the refusal, now the reason alone (the limits are the second box), which the third file cut at five lines'},
}
# a capture of the new tour that stands for one of the old tour under another name
ALIAS = {('vc_third_file', 'vc'): {'work_iqr_box1.png': 'work_iqr_box.png'}}


def box_of(im):
    """the message box's region (its background colour), or None"""
    W, H = im.size
    pts = [(x, y) for y in range(22, 220) for x in range(0, W, 2) if im.getpixel((x, y)) == BG]
    if len(pts) < 200: return None
    return (min(p[0] for p in pts) - 3, min(p[1] for p in pts) - 3, max(p[0] for p in pts) + 4, max(p[1] for p in pts) + 4)


def compare(old, new):
    A, B = os.path.join(HERE, old), os.path.join(HERE, new)
    changed, alias = CHANGED.get((old, new), {}), ALIAS.get((old, new), {})
    out, counts = [], {}
    olds = set(n for n in os.listdir(A) if n.endswith('.png'))
    for name in sorted(n for n in os.listdir(B) if n.endswith('.png')):
        oname = alias.get(name, name)
        # the second tour ran its mytable stage in two parts after its check of a menu's title stopped it (mytable_rest)
        if oname not in olds and name.startswith('mytable_') and 'mytable_rest_' + name[len('mytable_'):] in olds:
            oname = 'mytable_rest_' + name[len('mytable_'):]
        if oname not in olds:
            k = 'only in the newer tour'
        else:
            a = Image.open(os.path.join(A, oname)).convert('RGB'); b = Image.open(os.path.join(B, name)).convert('RGB')
            d = ImageChops.difference(a, b)
            d.paste((0, 0, 0), (270, 0, 320, 20))                     # the clock
            clock = ImageChops.difference(a, b).crop((270, 0, 320, 20)).getbbox() is not None
            ba, bb = box_of(a), box_of(b)
            inside = None
            if ba or bb:
                # inside the box, or outside it (the catalog behind)
                reg = [r for r in (ba, bb) if r]
                x0, y0 = min(r[0] for r in reg), min(r[1] for r in reg); x1, y1 = max(r[2] for r in reg), max(r[3] for r in reg)
                inside = d.crop((x0, y0, x1, y1)).getbbox() is not None
                d.paste((0, 0, 0), (x0, y0, x1, y1))
            outside = d.getbbox()
            if inside is None and outside is None:
                k = 'the clock in the title bar' if clock else 'the same, pixel for pixel'
            elif inside is None:
                # a menu over the catalog: the program's own size in the catalog's column of sizes
                k = changed.get(name) or ('the Program Catalog\'s column of sizes' if outside[0] >= 280 else 'DIFFERENT %s' % (outside,))
            else:
                parts = []
                if inside: parts.append(changed.get(name) or 'DIFFERENT inside the box')
                if outside:
                    # behind a dialog the catalog's rows are not the program's
                    parts.append('the Program Catalog behind the box')
                k = '; '.join(parts) if parts else ('the clock in the title bar' if clock else 'the same, pixel for pixel')
        out.append('%-34s %s' % (name, k)); counts[k] = counts.get(k, 0) + 1
    used = set(alias.get(n, n) for n in os.listdir(B)) | set('mytable_rest_' + n[len('mytable_'):] for n in os.listdir(B) if n.startswith('mytable_'))
    gone = sorted(olds - used)
    for n in gone:
        out.append('%-34s only in the older tour' % n); counts['only in the older tour'] = counts.get('only in the older tour', 0) + 1
    txt = ('%s (older) beside %s (newer)\n\n' % (old, new) + '\n'.join(out) + '\n\n'
           + '\n'.join('%4d  %s' % (v, k) for k, v in sorted(counts.items(), key=lambda x: -x[1])))
    path = os.path.join(HERE, 'vc_same_screens_%s.txt' % new)
    open(path, 'w', encoding='utf-8').write(txt + '\n')
    print(txt + '\n')
    return counts


if __name__ == '__main__':
    pairs = [tuple(sys.argv[1:3])] if len(sys.argv) >= 3 else [('vc_second_file', 'vc_third_file'), ('vc_third_file', 'vc')]
    for o, n in pairs:
        if os.path.isdir(os.path.join(HERE, o)) and os.path.isdir(os.path.join(HERE, n)):
            compare(o, n)
