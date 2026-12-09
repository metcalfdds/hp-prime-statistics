#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_verify_ver02.py -- writes verify/verify_SpatterLab_beta_ver02.py from beta ver01's script (round 74's, read from git:
commit 686747e) by exact, counted replacements: the names, the five help pages, the drawn oval's new place on the page of one
stain, and a new part P for the six pictures.

    python3 verify/round75/make_verify_ver02.py
"""
import io, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
s = subprocess.run(['git', 'show', '686747e:verify/verify_SpatterLab_beta_ver01.py'], capture_output=True, text=True, check=True).stdout


def rep(old, new, n=1):
    global s
    if s.count(old) != n: sys.exit('STOP: found %d, expected %d: %s' % (s.count(old), n, old[:80]))
    s = s.replace(old, new)


rep('"""verify_SpatterLab_beta_ver01.py -- checks SpatterLab beta ver01 (9 Dec 2026, round 74), a fourth showcase program for the',
    '"""verify_SpatterLab_beta_ver02.py -- checks SpatterLab beta ver02 (9 Dec 2026, round 75: six painted stains on the page of one\n'
    'stain, as pictures inside the program, and help page 5; written from beta ver01\'s script by verify/round75/make_verify_ver02.py,\n'
    'with part P new), a fourth showcase program for the')
rep('want to show off the HP and your amazing work".\n',
    'want to show off the HP and your amazing work"; and at 12:29, of pictures in a program: "well, let\'s do version 2 so we can demo\n'
    'how to do that".\n')
rep('  T  the work of one frame while a finger drags, in PPL statements.\n',
    '  T  the work of one frame while a finger drags, in PPL statements.\n'
    '  P  the six pictures: each ICON line holds the PNG file that verify/round75/make_pictures.py paints, 120 by 54 pixels, with\n'
    '     every alpha 0 (the Prime draws a pixel only there); each painted stain is as long as its angle says; the page of one stain\n'
    '     draws the picture of the nearest angle in its frame, at each of its 81 angles; and help page 5\'s numbers.\n')
rep('    python3 verify/verify_SpatterLab_beta_ver01.py ', '    python3 verify/verify_SpatterLab_beta_ver02.py ', 2)
rep("PROG = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver01.txt')\nNAME = 'SpatterLab_beta_ver01'",
    "PROG = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver02.txt')\nNAME = 'SpatterLab_beta_ver02'")
# ---- S ----
rep("check('S1 the first line is the pragma; the header names SpatterLab beta ver01, its date, Roger\\'s words and this script; the opening '\n"
    "      'page says \"beta ver01\"; no line names a later version',\n"
    "      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// SPATTERLAB - beta ver01' in SRC\n"
    "      and '// beta ver01 (9 Dec 2026): first version.' in SRC and '\"are there any new plots you would add to the Gallery/Showcase?\"' in SRC\n"
    "      and 'verify_SpatterLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P(\"beta ver01\", G1, 244, 14, 1, sxGRAY, 64);' in SRC\n"
    "      and not re.findall(r'beta ver0[2-9]', SRC))",
    "check('S1 the first line is the pragma; the header names SpatterLab beta ver02, its date, Roger\\'s words, what changed and this script; the '\n"
    "      'opening page says \"beta ver02\"; no line names a later version',\n"
    "      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// SPATTERLAB - beta ver02' in SRC\n"
    "      and '// beta ver02 (9 Dec 2026): six painted stains on the page of one' in SRC and '// beta ver01 (9 Dec 2026): first version.' in SRC\n"
    "      and '\"well, let\\'s do version 2 so we can demo how to do that\"' in SRC and '\"Blood Spots\" (MORAVIA Education,' in SRC\n"
    "      and 'verify_SpatterLab_beta_ver02.py checks every number' in SRC and 'TEXTOUT_P(\"beta ver02\", G1, 244, 14, 1, sxGRAY, 64);' in SRC\n"
    "      and not re.findall(r'beta ver0[3-9]', SRC))")
rep("mk = subprocess.run([sys.executable, os.path.join('verify', 'round74', 'make_spatterlab.py'), '--check'], capture_output=True, text=True)\n"
    "check('S11 the program is what verify/round74/make_spatterlab.py writes, byte for byte: its help pages and opening page are set by the '\n"
    "      'measured glyph widths, and its widest bands and panel lines were measured (%s)' % ' / '.join(l for l in mk.stdout.split('\\n') if 'widest' in l),",
    "mk = subprocess.run([sys.executable, os.path.join('verify', 'round75', 'make_spatterlab_ver02.py'), '--check'], capture_output=True, text=True)\n"
    "check('S11 the program is what verify/round75/make_spatterlab_ver02.py writes from round 74\\'s template, byte for byte: its help pages and '\n"
    "      'opening page are set by the measured glyph widths (%s)' % ' / '.join(l for l in mk.stdout.split('\\n') if 'widest' in l),")
# ---- A12: the drawn oval stands at 100 now ----
rep("           and abs(max(p[0] for p in top) - (160 + 12 / sn)) < 1e-9 and abs(min(p[0] for p in top) - (160 - 12 / sn)) < 1e-9",
    "           and abs(max(p[0] for p in top) - (100 + 12 / sn)) < 1e-9 and abs(min(p[0] for p in top) - (100 - 12 / sn)) < 1e-9")
# ---- B9: five help pages ----
rep("T4 = ['SpatterLab help 1/4: What you see', 'SpatterLab help 2/4: The angle of impact', 'SpatterLab help 3/4: Strings and gravity',\n"
    "      'SpatterLab help 4/4: How it is drawn']",
    "T4 = ['SpatterLab help 1/5: What you see', 'SpatterLab help 2/5: The angle of impact', 'SpatterLab help 3/5: Strings and gravity',\n"
    "      'SpatterLab help 4/5: How it is drawn', 'SpatterLab help 5/5: A picture in a program']")
rep("    h.tap(*K5); h.press('Enter', 'Enter', 'Enter', 'Enter')\n", "    h.tap(*K5); h.press('Enter', 'Enter', 'Enter', 'Enter', 'Enter')\n")
rep("alltext = ' '.join(t.text for s in hp[:4] for t in sorted(s.texts, key=lambda t: t.y))\n"
    "check('B9 the four help pages, in order,",
    "alltext = ' '.join(t.text for s in hp[:5] for t in sorted(s.texts, key=lambda t: t.y))\n"
    "check('B9 the five help pages, in order,")
rep("validated for forensic or legal use\": %s' % hp_titles[:4],", "validated for forensic or legal use\", and page 5 tells of the pictures: %s' % hp_titles[:5],")
rep("      and 'above 0.95' in alltext and not eB, (hp_titles, eB))",
    "      and 'above 0.95' in alltext and 'only where its alpha is 0' in alltext and 'it is not a photograph' in alltext and not eB, (hp_titles, eB))")
# ---- T, D, Z ----
rep("worst_ < 3000 and min(cost.values()) > 50, cost)", "worst_ < 3000 and min(cost.values()) > 50 and cost['a frame of one stain'] < 200, cost)")
rep("    zp = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver01_checked.zip')", "    zp = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver02_checked.zip')")
rep("            data = z.read('SpatterLab_beta_ver01.hpprgm')", "            data = z.read('SpatterLab_beta_ver02.hpprgm')")
rep("    check('Z1 extras/showcase/SpatterLab_beta_ver01_checked.zip holds", "    check('Z1 extras/showcase/SpatterLab_beta_ver02_checked.zip holds")
# ---- P: the pictures ----
rep("# ================================================================ D. layout\n",
    r'''# ================================================================ P. the pictures
print('=== P. the pictures')
import binascii, struct, zlib  # noqa: E402
from PIL import Image  # noqa: E402
sys.path.insert(0, os.path.join('verify', 'round75'))
import make_pictures as MP  # noqa: E402
ANG6 = (10, 20, 30, 45, 60, 90)
icon_lines = re.findall(r'(?m)^ICON (\w+) ([0-9A-F]+);$', SRC)
png6 = {nm: binascii.unhexlify(hx) for nm, hx in icon_lines}
painted = MP.pictures()


def chunks(b):
    k, out = 8, {}
    while k + 8 <= len(b):
        n_, t_ = struct.unpack('>I4s', b[k:k + 8]); out[t_.decode()] = b[k + 8:k + 8 + n_]; k += 12 + n_
    return out


okp = [nm for nm, hx in icon_lines] == ['sxP%d' % a for a in ANG6]
for a in ANG6:
    b = png6.get('sxP%d' % a, b'')
    filed = open(os.path.join('verify', 'round75', 'pictures', 'sxP%d.png' % a), 'rb').read()
    ch = chunks(b) if b[:8] == b'\x89PNG\r\n\x1a\n' else {}
    okp = okp and b == filed == painted[a] and struct.unpack('>IIBBBBB', ch['IHDR']) == (120, 54, 8, 3, 0, 0, 0)
    okp = okp and len(ch['PLTE']) <= 96 and ch['tRNS'] == bytes(32) and len(ch['PLTE']) // 3 <= len(ch['tRNS'])
hP = fresh()
first_routine = min(SRC.index('\n' + n + '(') for n in heads)
check('P1 six ICON lines, sxP10 to sxP90, before EXPORT and before the first routine; each holds, byte for byte, the PNG file that '
      'verify/round75/make_pictures.py paints and that is filed in verify/round75/pictures/: 120 by 54 pixels, a palette of 32 colours '
      'at most, and a tRNS chunk of 32 zeros, so that every pixel\'s alpha is 0, where the Prime draws (%s characters of hexadecimal '
      'digits in all)' % commas(str(sum(len(hx) for nm, hx in icon_lines))),
      okp and all(v['drawn'] == 1.0 and (v['w'], v['h']) == (120, 54) for v in hP.icons.values()) and len(hP.icons) == 6
      and SRC.rindex('\nICON ') < SRC.index('\nEXPORT SX_VALS;') < first_routine, {k: v for k, v in hP.icons.items()})
badp = []
for a in ANG6:
    rgb = np.array(Image.open(io.BytesIO(png6['sxP%d' % a])).convert('RGB')).astype(int)
    stain = (rgb[:, :, 0] - rgb[:, :, 1]) > 60
    colh = stain.sum(axis=0)
    body = int((colh >= 9).sum())                  # the columns where the stain is 9 pixels high or more: its body without its tail
    est = body / math.sqrt(1 - (9 / 16) ** 2)     # an oval 16 high is 9 high or more over this share of its length
    want = 16 / math.sin(math.radians(a))
    if not (abs(est - want) <= 2 + 0.06 * want and 14 <= colh.max() <= 18 and (stain.any(axis=0).sum() > est + 4) == (a < 75)):
        badp.append((a, body, round(est, 1), round(want, 1), int(colh.max())))
check('P2 each picture, read back from its PNG file, shows what its angle says: the stain is 16 pixels wide (14 to 18 measured), its body '
      'is 16 / sin A pixels long (within 2 pixels and 6 percent, for its soft edge: 92.1 at 10 degrees, 16 at 90), and it has a tail for every '
      'angle but 90 degrees',
      not badp, badp)
badp, hO2 = [], fresh()
for ang in range(10, 91):
    setg(hO2, 'sxAng', float(ang)); hO2.screens[:] = []
    hO2.execute('sxOneDraw()')
    s_ = [s for s in hO2.screens if s.func == 'sxOneDraw'][-1]
    near = 10 if ang <= 15 else 20 if ang <= 25 else 30 if ang <= 37 else 45 if ang <= 52 else 60 if ang <= 75 else 90
    ic = [x for x in s_.shapes if x.cmd == 'ICON']
    fr = [k for k, x in enumerate(s_.shapes) if x.cmd == 'RECT_P' and [float(v) for v in x.args[:4]] == [193, 123, 314, 178]]
    cap_ = [t for t in s_.texts if t.text.startswith('Painted by computer')]
    polys = [x.args[0] for x in col(s_, BLD) if x.cmd == 'FILLPOLY_P']
    right = max(float(p[0]) for p in polys[1])
    wl = [t for t in s_.texts if t.text == 'W'][0]
    ok_ = (len(ic) == 1 and ic[0].args[:5] == ['sxP%d' % near, 194.0, 124.0, 120.0, 54.0] and ic[0].args[5] == 1.0 and len(fr) == 1
           and fr[0] < s_.shapes.index(ic[0]) and len(cap_) == 1 and cap_[0].text == 'Painted by computer: %d%s' % (near, DEG)
           and (cap_[0].x, cap_[0].y) == (194, 109) and wl.x + px('W') <= 192 and right < 180)
    if not ok_: badp.append((ang, near, ic, [t.text for t in cap_]))
check('P3 the page of one stain at each of its 81 angles: one picture, that of the nearest of the six angles (10 up to 15 degrees, 20 up to '
      '25, 30 up to 37, 45 up to 52, 60 up to 75, and 90 above), drawn at (194, 124) inside its frame, which is drawn first; its caption '
      '"Painted by computer:" names the picture\'s own angle; and the drawn oval with its "W" ends left of the frame', not badp, badp[:2])
mean_ = sum(len(hx) for nm, hx in icon_lines) / 6
try: hP.execute('BLIT_P(G1, 0, 0, "sxP11")'); unknown = 'no error'
except Exception as e_: unknown = str(e_)
check('P4 help page 5\'s numbers: "120 by 54 pixels with 32 colors, about 6,500 characters of program" (the six lines hold %s characters '
      'each on average); the whole program is %s characters; and in the harness a BLIT_P from a name with no ICON line is an error'
      % (commas(str(round(mean_))), commas(str(len(SRC)))),
      abs(mean_ - 6500) < 250 and 'about 6,500 characters of program' in alltext and '120 by 54 pixels with 32 colors' in alltext
      and 'no ICON line of that name' in unknown and len(SRC) < 100000, (mean_, unknown, len(SRC)))

# ================================================================ D. layout
''')
io.open(os.path.join('verify', 'verify_SpatterLab_beta_ver02.py'), 'w', encoding='utf-8', newline='\n').write(s)
print('wrote verify/verify_SpatterLab_beta_ver02.py')
