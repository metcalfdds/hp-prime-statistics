#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_looks.py [NAME...] -- round 81 (13 Dec 2026), parts 2 and 3: the changed places that only a calculator can show,
looked at on the cloud Virtual Calculator.

The harness measures a drawn line and counts a message box's lines, but it cannot show how the calculator sets the help
line at the foot of an INPUT form, an item of a CHOOSE menu, a soft key's label or the line that a program returns.
For each program below, the script starts the program from the Program Catalog (the highlight on its labeled name,
then Run), goes to the place by the listed steps, captures the calculator's 320 x 240 screen into verify/round81/vc/,
and prints the text that OCR reads from each step, so that a step that went somewhere else is seen.  It then leaves
the program by Esc and captures the box with the returned line.

Steps: E = Enter, X = Esc, D U L R = the arrow keys, sN = soft key N, pN = item N of an open menu, tX,Y = a tap at
(X, Y) of the screen, hX,Y = a tap held for 1.2 s, cNAME = capture to vc/NAME.png, w = wait 3 s, V = the View key.

    python3 verify/round81/vc_looks.py            (all the programs of PLAN)
    python3 verify/round81/vc_looks.py OCLab NetLab
    python3 verify/round81/vc_looks.py --second   (the programs of PLAN2)
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep

PLAN = [
  ('OCLab', 'OCLab_beta_ver02', 'E E p2 coc_plans s5 coc_form1 D coc_form2 D D coc_form4 X'),
  ('RateLab', 'RateLab_beta_ver02', 'E crate_cities s3 crate_towns s6 crate_menu X s5 E E crate_help3 X'),
  ('ProfileLab', 'ProfileLab_beta_ver03', 'E E p2 cprof_trio s3 cprof_father E E p3 cprof_search'),
  ('NetLab', 'NetLab_beta_ver03', 'E cnet_main s4 cnet_every E s3 cnet_tables t100,36 cnet_form X E E cnet_menu X'),
  ('LineupLab', 'LineupLab_beta_ver03', 'E E clineup_menu p2 clineup_sure s4 clineup_guilty p2 clineup_form X'),
  ('IDLab', 'IDLab_beta_ver03', 'E cid_main'),
  ('GaltonBoard', 'GaltonBoard_beta_ver02', 'E E cgalton_menu p7 cgalton_form X'),
  ('GlassLab', 'GlassLab_beta_ver03', 'E E p2 cglass_ri s3 cglass_form X'),
  ('BayesLab', 'BayesLab_beta_ver02', 'E E p3 cbayes_two'),
  ('TippettLab', 'TippettLab_beta_ver04', 'E ctippett_main'),
  ('LRLab', 'LRLab_beta_ver04', 'E E p2 clr_counted s1 clr_form_hp X s2 clr_form_hd X'),
  ('RTMLab', 'RTMLab_beta_ver02', 'E crtm_main'),
  ('RRLab', 'RRLab_beta_ver02', 'E crr_main'),
  ('HotSpotLab', 'HotSpotLab_beta_ver02', 'E chot_main s3 chot_many'),
  ('FitCheck', 'FitCheck_beta_ver04', 'E cfit_menu'),
]

# A second pass, for the places that the first pass did not reach (a key that was not the menu's on that page, a page
# of three screens), and for four more forms: DNAMixLR's two help lines, which the round made shorter, and two of the
# fleet's widest help lines, to see where the room ends.
PLAN2 = [
  ('NetLab', 'NetLab_beta_ver03', 'E s4 E E E s3 cnet_tables t100,36 cnet_form X E s6 cnet_menu X'),
  ('ProfileLab', 'ProfileLab_beta_ver03', 'E s5 cprof_search'),
  ('GlassLab', 'GlassLab_beta_ver03', 'E s6 p2 cglass_ri s3 cglass_form X'),
  ('TippettLab', 'TippettLab_beta_ver04', 'E ctippett_main'),
  ('IDLab', 'IDLab_beta_ver03', 'E cid_main'),
  ('DNAMixLR', 'DNAMixLR_beta_ver03', 'cdna_menu p2 cdna_locus_form X p3 cdna_theta_form X'),
  ('BenfordLab', 'BenfordLab_beta_ver02', 'E s6 p3 D cbenford_seed_form X'),
  ('FitCheck', 'FitCheck_beta_ver04', 'E p1 cfit_gof_menu X p9 cfit_mydata_menu X'),
]


def see(tag):
    t = V.norm(V.ocr(V.cap(V.TMP + 'look.png'), None, 6)); print('   %-14s %s' % (tag, t[:300]), flush=True)
    return t


def do(s):
    if s == 'E': V.act(V.key, 'Enter')          # sent again when the screen did not change: a page that polls GETKEY loses a press now and then
    elif s == 'X': V.act(V.key, 'Esc', retry=1)
    elif s == 'V': V.key('View')
    elif s == 'w': time.sleep(3)
    elif s in ('D', 'U', 'L', 'R'): V.key({'D': 'Down', 'U': 'Up', 'L': 'Left', 'R': 'Right'}[s])
    elif s[0] == 's': V.act(V.soft, int(s[1:]))
    elif s[0] == 'p': V.pick(int(s[1:]))
    elif s[0] == 't': x, y = s[1:].split(','); V.tap(int(x), int(y))
    elif s[0] == 'h': x, y = s[1:].split(','); V.tap(int(x), int(y), hold=1.2)
    elif s[0] == 'c':
        time.sleep(0.5); V.cap(OUT + s[1:] + '.png'); print('   captured %s' % s[1:], flush=True); return
    time.sleep(1.0); V.settle(20); see(s)


def leave(tag):
    """Esc until the program has ended and the box with its returned line shows; capture the box; Enter"""
    for k in range(8):
        V.key('Esc'); time.sleep(1.3); V.settle(15)
        t = V.norm(V.ocr(V.cap(V.TMP + 'leave.png'), None, 6))
        if 'ProgramCatalog' in t:
            V.cap(OUT + tag + '_returned.png'); print('   returned       %s' % t[:300], flush=True)
            V.key('Enter'); time.sleep(1.0); V.settle(10)
            return True
    print('   !! the program did not end after 8 Esc', flush=True)
    return False


if __name__ == '__main__':
    want = [a for a in sys.argv[1:] if a != '--second']
    for name, label, steps in (PLAN2 if '--second' in sys.argv else PLAN):
        if want and name not in want: continue
        print('%s  %s  (%s)' % (time.strftime('%H:%M:%S'), label, steps), flush=True)
        if not V.catalog():
            print('   !! the Program Catalog did not open', flush=True); continue
        if not V.run_program(label):
            print('   !! %s was not found in the catalog' % label, flush=True); continue
        time.sleep(2.0); V.settle(25); see('start')
        for s in steps.split():
            do(s)
        leave(name.lower())
