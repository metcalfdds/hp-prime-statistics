# -*- coding: utf-8 -*-
"""vc_SampleLab.py -- round 27: SampleLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round27/vc/, and
verify/round27/vc_record.txt says what was seen.  Round 26's vc_RegressLab.py, with SampleLab's stages.

    VC=/tmp/vc python3 verify/round27/vc_SampleLab.py STAGE
        seed (SmpSeed_beta1 fills C1, C2, D1, D2 and D5 first), start, seedform, lab1, lab2, lab3, lab4, refuse, help, quit
        (lab1end: lab 1's last steps, from the page of a million units, where the first tour stopped on a check that
        looked for commas in text that vcdrive.norm keeps only letters and digits of)

Each stage after start begins where the stage before it ended (SampleLab's menu).  A step that does not do what it
should stops the tour (vcdrive.must), because keys sent on after a miss go anywhere.  The calculator's random numbers
are HP's own (diagnostics/RandProbe_beta1a.txt), so a page's numbers are read off the page itself and checked there by
vc_numbers.py; where a tap must land on one square, its place is worked out in the PC harness from the same program.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)


def cell(N, band, u):
    """the top left corner of unit u's square in a picture of N (the PC harness, the same program)"""
    os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
    sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
    from ppl_run_v3e import Harness
    h = Harness(os.path.join(ROOT, 'candidates', 'SampleLab_beta_ver01.txt'), idle_key=4, home_minus=True, seed=1)
    h.execute('smpInit()'); h.execute('smpGeom(%d,%d)' % (N, band))
    v = h.execute('smpCell(%d)' % u)
    return int(v[0]), int(v[1])


def shot(name, say=None):
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-9s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170]), flush=True)
    return t


def soft_row():
    return V.ocr(V.cap(V.TMP + 'soft.png'), (320, 20, 0, 220), 7)


def at_menu():
    t = V.norm(V.ocr(V.cap(V.TMP + 'menu.png'), None, 6))
    return 'Asimplerandomsample' in t and 'Synthetic' in t


def typed(text, close=False):
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


def ok_form():
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(20)


def ok_box():
    V.must(V.act(V.key, 'Enter'), 'OK on the box'); V.settle(20)


def timed_soft(k, what, wait=120):
    t0 = time.time()
    V.must(V.act(V.soft, k, wait=wait), what); V.settle(40)
    return time.time() - t0


def back_to_menu():
    V.must(V.act(V.soft, 6), 'Back'); V.settle(20)
    V.must(at_menu(), "SampleLab's menu")


STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
if STAGE == 'seed':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('SmpSeed_beta1'), 'SmpSeed_beta1 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('returned', 'the line SmpSeed returns')
    V.must('SmpSeed' in t, 'SmpSeed ran')
elif STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('SampleLab_beta_ver01'), 'SampleLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('SampleLab' in t and 'betaver01' in t, 'the opening page')
    V.must(V.act(V.key, 'Enter'), 'a key on the opening page'); V.settle(20)
    shot('menu')
    V.must(at_menu(), "SampleLab's menu")
elif STAGE == 'seedform':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(5), 'Seed for the random numbers'); shot('form')
    typed('7'); t = shot('box_7')
    V.must('Seed7' in t, 'the sentence for seed 7'); ok_box()
    V.must(at_menu(), "SampleLab's menu")
elif STAGE == 'lab1':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(1), 'A simple random sample'); t = shot('first')
    V.must('Asimplerandomsample' in t and 'seed7' in t, 'lab 1, seed 7 in the title bar')
    back_to_menu()
    V.must(V.pick(1), 'A simple random sample, again'); t2 = shot('first_again', 'the same keys, the same sample')
    V.must(V.act(V.soft, 1), 'Draw'); shot('draw')
    V.must(V.act(V.soft, 3), 'Order'); t = shot('sorted')
    V.must('Sorted' in t, 'sorted')
    x, y = cell(100, 1, 14)
    V.must(V.act(V.tap, x + 3, y + 3), 'a tap on unit 14'); t = shot('tap_14')
    V.must('Unit14' in t, 'unit 14 read')
    V.must(V.act(V.soft, 3), 'Order again'); shot('drawn_order')
    d = timed_soft(4, 'x100'); t = shot('tally_100', 'after %.1f s' % d)
    V.must('Howofteneachwas' in t, 'the tally')
    V.must(V.act(V.tap, x + 3, y + 3), 'a tap on unit 14'); t = shot('tally_tap_14')
    V.must('Unit14waschosen' in t, 'unit 14 counted')
    d = timed_soft(4, 'x100 again'); shot('tally_200', 'after %.1f s' % d)
    V.must(V.act(V.soft, 2), 'Size'); shot('size_form')
    typed('1750'); typed('25'); ok_form(); t = shot('band')
    V.must('rowbyrow' in t, 'the band of twenty rows')
    V.must(V.act(V.tap, 10, 53), 'a tap on row 3'); t = shot('band_row_3')
    V.must('Units176to263' in t, 'row 3 read')
    d = timed_soft(4, 'x100 on the band'); t = shot('band_tally', 'after %.1f s' % d)
    V.must(V.act(V.tap, 10, 100), 'a tap on row 11'); t = shot('band_tally_row_11')
    V.must('Units876to963' in t, 'row 11 counted')
    V.must(V.act(V.soft, 2), 'Size'); typed('1000000'); typed('100'); ok_form(); t = shot('million')
    V.must('1to1000000' in t, 'a million units')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_2')
    V.must('help28' in t, 'help page 2')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20); shot('after_help')
    back_to_menu()
elif STAGE == 'lab1end':
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_2')
    V.must('help28' in t, 'help page 2')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20); shot('after_help')
    back_to_menu()
elif STAGE == 'lab2':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(2), 'Random assignment'); t = shot('own')
    V.must('20subjectsin2groups' in t, '20 subjects in 2 groups')
    x, y = cell(20, 0, 3)
    V.must(V.act(V.tap, x + 5, y + 5), 'a tap on subject 3'); t = shot('tap_3')
    V.must('Subject3isingroup' in t, 'subject 3 read')
    V.must(V.act(V.soft, 1), 'Again'); shot('again')
    V.must(V.act(V.soft, 2), 'Size'); shot('size_form')
    typed('31'); typed('4'); ok_form(); t = shot('own_31_4')
    V.must('31subjectsin4groups' in t, '31 subjects in 4 groups')
    V.must(V.act(V.soft, 3), 'Rossi'); t = shot('rossi')
    V.must('Rossi' in t and '2497' in t, 'the Rossi experiment')
    V.must(V.act(V.soft, 4), 'View before any re-run'); t = shot('view_first')
    V.must('first' in t, 'the sentence that asks for x100 first')
    d = timed_soft(3, 'x100, the re-runs'); t = shot('reruns_100', 'after %.1f s' % d)
    V.must('100reruns' in t, '100 re-runs')
    times = []
    for k in range(9):
        times.append(timed_soft(3, 'x100 (%d)' % (k + 2)))
    t = shot('reruns_1000', 'after %s s' % ', '.join('%.1f' % x for x in times))
    V.must('1000reruns' in t, '1,000 re-runs')
    V.must(V.act(V.soft, 3), 'x100 once more'); V.settle(20); t = shot('reruns_most')
    V.must('isthemost' in t, 'the sentence of the limit')
    V.must(V.act(V.soft, 4), 'View: the men'); shot('men')
    x, y = cell(432, 0, 100)
    V.must(V.act(V.tap, x + 2, y + 2), 'a tap on man 100'); t = shot('man_100')
    V.must('Man100' in t, 'man 100 read')
    V.must(V.act(V.soft, 2), 'Own'); t = shot('own_again')
    V.must('31subjectsin4groups' in t, 'the 31 subjects again')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_3')
    V.must('help38' in t, 'help page 3')
    V.must(V.act(V.key, 'Enter'), 'the next page'); t = shot('help_4')
    V.must('help48' in t, 'help page 4')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'lab3':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(3), 'Six ways to sample a town'); t = shot('town')
    V.must('Sixwaystosampleatown' in t, 'the town')
    V.must(V.act(V.tap, 100, 100), 'a tap on a home'); t = shot('home')
    V.must('Street' in t, 'a home read')
    for m, name in ((2, 'systematic'), (3, 'stratified'), (4, 'cluster'), (5, 'convenience'), (6, 'selfselected'), (1, 'simple')):
        V.must(V.act(V.soft, 2), 'Method'); V.settle(20)
        if m == 2: shot('method_menu')
        V.must(V.pick(m), name); shot(name)
    d = timed_soft(3, 'x100'); t = shot('means_simple', 'after %.1f s' % d)
    V.must('offby' in t, 'the means of each way')
    V.must(V.act(V.tap, 100, 55), 'a tap on the first row'); t = shot('means_row_1')
    V.must('100means' in t, 'the first row read')
    for m in (2, 3, 4, 5, 6):
        V.must(V.act(V.soft, 2), 'Method'); V.must(V.pick(m), 'way %d' % m)
        d = timed_soft(3, 'x100 for way %d' % m); print('           x100 for way %d: %.1f s' % (m, d), flush=True)
    t = shot('means_all')
    V.must(V.act(V.soft, 4), 'n'); shot('n_menu')
    V.must(V.pick(3), '80 homes'); t = shot('n80')
    V.must('n80' in t, 'n = 80')
    d = timed_soft(3, 'x100 at n = 80'); shot('means_n80', 'after %.1f s' % d)
    V.must(V.act(V.soft, 1), 'Draw'); shot('draw_n80')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_5')
    V.must('help58' in t, 'help page 5')
    V.must(V.act(V.key, 'Enter'), 'the next page'); t = shot('help_6')
    V.must('help68' in t, 'help page 6')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'lab4':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(4), 'Synthetic data'); t = shot('normal')
    V.must('Normal' in t, 'Normal(100, 15)')
    V.must(V.act(V.tap, 132, 150), 'a tap on a bar'); t = shot('bar')
    V.must('themodelgives' in t, 'a bar read')
    V.must(V.act(V.soft, 1), 'New'); shot('new')
    V.must(V.act(V.soft, 2), 'Model'); shot('model_menu')
    V.must(V.pick(2), 'Uniform'); shot('uniform_form'); typed('0'); typed('10'); ok_form(); t = shot('uniform')
    V.must('Uniformfrom0to10' in t, 'Uniform from 0 to 10')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(3), 'Exponential'); typed('10'); V.settle(20); t = shot('exponential')
    V.must('Exponential' in t, 'Exponential, mean 10')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(4), 'Binomial'); typed('10'); typed('0.3'); ok_form(); t = shot('binomial')
    V.must('Binomial' in t, 'Binomial(10, 0.3)')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(5), 'Poisson'); typed('4'); V.settle(20); t = shot('poisson')
    V.must('Poisson' in t, 'Poisson(4)')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(6), 'Your table'); V.settle(20); t = shot('table')
    V.must('Yourtable6valuesin' in t, 'the die in C1 and C2')
    V.must(V.act(V.soft, 3), 'n'); t0 = time.time(); typed('2000'); V.settle(60); t = shot('table_2000', 'after %.1f s' % (time.time() - t0))
    V.must('n2000' in t, '2,000 values')
    V.must(V.act(V.soft, 4), 'Store'); shot('store_menu')
    V.must(V.pick(1), 'D1'); t = shot('d1_holds')
    V.must('Keepthem' in t, 'D1 holds 3 values: Replace them, Keep them (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep them'); t = shot('d1_kept')
    V.must('kept' in t, 'D1 kept')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(1), 'D1'); V.must(V.pick(1), 'Replace them'); t = shot('d1_stored')
    V.must('StoredinD1' in t, 'stored in D1')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(2), 'D2'); t = shot('d2_holds')
    V.must('Keepit' in t, 'D2 holds 1 value: Replace it, Keep it (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep it'); V.settle(20)
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(5), 'D5'); t = shot('d5_stored')
    V.must('StoredinD5' in t, 'stored in D5')
    V.must(V.act(V.soft, 3), 'n'); typed('1'); V.settle(20); t = shot('one_value')
    V.must('none' in t, 'one value has no SD')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_7')
    V.must('help78' in t, 'help page 7')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'lab4b':
    # lab 4 from the table's page, where the first tour stopped on an OCR's reading of "C1." as "Cin"
    V.must(V.act(V.soft, 3), 'n'); t0 = time.time(); typed('2000'); V.settle(60); t = shot('table_2000', 'after %.1f s' % (time.time() - t0))
    V.must('n2000' in t, '2,000 values')
    V.must(V.act(V.soft, 4), 'Store'); shot('store_menu')
    V.must(V.pick(1), 'D1'); t = shot('d1_holds')
    V.must('Keepthem' in t, 'D1 holds 3 values: Replace them, Keep them (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep them'); t = shot('d1_kept')
    V.must('kept' in t, 'D1 kept')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(1), 'D1'); V.must(V.pick(1), 'Replace them'); t = shot('d1_stored')
    V.must('StoredinD1' in t, 'stored in D1')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(2), 'D2'); t = shot('d2_holds')
    V.must('Keepit' in t, 'D2 holds 1 value: Replace it, Keep it (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep it'); V.settle(20)
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(5), 'D5'); t = shot('d5_stored')
    V.must('StoredinD5' in t, 'stored in D5')
    V.must(V.act(V.soft, 3), 'n'); typed('1'); V.settle(20); t = shot('one_value')
    V.must('none' in t, 'one value has no SD')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_7')
    V.must('help78' in t, 'help page 7')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'lab4c':
    # from the open menu "D1 holds 3 values", where the second stage stopped on its white title, which OCR does not read
    V.must(V.pick(2), 'Keep them'); t = shot('d1_kept')
    V.must('kept' in t, 'D1 kept')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(1), 'D1'); V.must(V.pick(1), 'Replace them'); t = shot('d1_stored')
    V.must('StoredinD1' in t, 'stored in D1')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(2), 'D2'); t = shot('d2_holds')
    V.must('Keepit' in t, 'D2 holds 1 value: Replace it, Keep it (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep it'); V.settle(20)
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(5), 'D5'); t = shot('d5_stored')
    V.must('StoredinD5' in t, 'stored in D5')
    V.must(V.act(V.soft, 3), 'n'); typed('1'); V.settle(20); t = shot('one_value')
    V.must('none' in t, 'one value has no SD')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_7')
    V.must('help78' in t, 'help page 7')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'lab4b':
    # lab 4 from the table's page, where the first tour stopped on an OCR's reading of "C1." as "Cin"
    V.must(V.act(V.soft, 3), 'n'); t0 = time.time(); typed('2000'); V.settle(60); t = shot('table_2000', 'after %.1f s' % (time.time() - t0))
    V.must('n2000' in t, '2,000 values')
    V.must(V.act(V.soft, 4), 'Store'); shot('store_menu')
    V.must(V.pick(1), 'D1'); t = shot('d1_holds')
    V.must('Keepthem' in t, 'D1 holds 3 values: Replace them, Keep them (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep them'); t = shot('d1_kept')
    V.must('kept' in t, 'D1 kept')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(1), 'D1'); V.must(V.pick(1), 'Replace them'); t = shot('d1_stored')
    V.must('StoredinD1' in t, 'stored in D1')
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(2), 'D2'); t = shot('d2_holds')
    V.must('Keepit' in t, 'D2 holds 1 value: Replace it, Keep it (the highlighted item and the white title are not read)')
    V.must(V.pick(2), 'Keep it'); V.settle(20)
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(5), 'D5'); t = shot('d5_stored')
    V.must('StoredinD5' in t, 'stored in D5')
    V.must(V.act(V.soft, 3), 'n'); typed('1'); V.settle(20); t = shot('one_value')
    V.must('none' in t, 'one value has no SD')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_7')
    V.must('help78' in t, 'help page 7')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'lab4d':
    # from the open menu "D2 holds 1 value", where the third stage stopped on its highlighted item, which OCR does not read
    V.must(V.pick(2), 'Keep it'); V.settle(20)
    V.must(V.act(V.soft, 4), 'Store'); V.must(V.pick(5), 'D5'); t = shot('d5_stored')
    V.must('StoredinD5' in t, 'stored in D5')
    V.must(V.act(V.soft, 3), 'n'); typed('1'); V.settle(20); t = shot('one_value')
    V.must('none' in t, 'one value has no SD')
    V.must(V.act(V.soft, 5), 'Help'); t = shot('help_7')
    V.must('help78' in t, 'help page 7')
    V.must(V.act(V.key, 'Enter'), 'back to the lab'); V.settle(20)
    back_to_menu()
elif STAGE == 'refuse':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(1), 'lab 1'); V.must(V.act(V.soft, 2), 'Size'); typed('1'); typed('10'); ok_form(); t = shot('refuse_N1')
    V.must('nothingwaschanged' in t, 'the sentence that refuses N = 1'); ok_box()
    back_to_menu()
    V.must(V.pick(2), 'lab 2'); V.must(V.act(V.soft, 2), 'Size'); typed('201'); typed('2'); ok_form(); t = shot('refuse_201')
    V.must('200' in t, 'the sentence that refuses 201 subjects'); ok_box()
    back_to_menu()
    V.must(V.pick(4), 'lab 4'); V.must(V.act(V.soft, 3), 'n'); typed('0'); V.settle(20); t = shot('refuse_n0')
    V.must('nothingwaschanged' in t, 'the sentence that refuses n = 0'); ok_box()
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(1), 'Normal'); typed('10001'); typed('15'); ok_form(); t = shot('refuse_mean')
    V.must('10000' in t, 'the sentence that refuses a mean of 10,001'); ok_box()
    back_to_menu()
    V.must(V.pick(5), 'Seed'); typed('10000'); V.settle(20); t = shot('refuse_seed')
    V.must('9999' in t, 'the sentence that refuses seed 10,000'); ok_box()
    V.must(at_menu(), "SampleLab's menu")
elif STAGE == 'refuse2':
    # from the open box that refuses n = 0, where the first stage stopped on the OCR's reading of "2,000"
    ok_box()
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(1), 'Normal'); typed('10001'); typed('15'); ok_form(); t = shot('refuse_mean')
    V.must('Themeanisfrom' in t, 'the sentence that refuses a mean of 10,001'); ok_box()
    back_to_menu()
    V.must(V.pick(5), 'Seed'); typed('10000'); V.settle(20); t = shot('refuse_seed')
    V.must('Aseedis' in t, 'the sentence that refuses seed 10,000'); ok_box()
    V.must(at_menu(), "SampleLab's menu")
elif STAGE == 'refuse3':
    # from the open box that refuses a mean of 10,001 (the box's words stand beside the catalog's, and the OCR reads the
    # two columns into one line, so a check looks for words of one line of the box)
    ok_box()
    back_to_menu()
    V.must(V.pick(5), 'Seed'); typed('10000'); V.settle(20); t = shot('refuse_seed')
    V.must('Aseedis' in t, 'the sentence that refuses seed 10,000'); ok_box()
    V.must(at_menu(), "SampleLab's menu")
elif STAGE == 'help':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(6), 'Help')
    for i in range(1, 9):
        t = shot('help_%d' % i)
        V.must('help%d8' % i in t, 'help page %d' % i)
        V.must(V.act(V.key, 'Enter'), 'the next page')
    V.settle(20)
    V.must(at_menu(), "SampleLab's menu")
elif STAGE == 'extra':
    # a second look at the continuous models with 2,000 values each, after Uniform(0, 10) with 50 values came out
    # lumpy (18, 4, 14, 10 and 4 in its five bars; chi-square p = 0.004); a new start, seed 0
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(4), 'Synthetic data'); V.settle(20)
    V.must(V.act(V.soft, 3), 'n'); typed('2000'); V.settle(60); shot('normal_2000')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(2), 'Uniform'); typed('0'); typed('10'); ok_form(); V.settle(60); t = shot('uniform_2000')
    V.must('Uniformfrom0to10' in t and 'n2000' in t, 'Uniform(0, 10), 2,000 values')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(3), 'Exponential'); typed('10'); V.settle(60); t = shot('exponential_2000')
    V.must('Exponential' in t, 'Exponential, mean 10, 2,000 values')
    V.must(V.act(V.soft, 1), 'New'); V.settle(60); shot('exponential_2000_new')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.pick(2), 'Uniform'); typed('0'); typed('10'); ok_form(); V.settle(60); shot('uniform_2000_again')
    back_to_menu()
elif STAGE == 'quit':
    V.must(at_menu(), "SampleLab's menu")
    V.must(V.pick(7), 'Quit'); V.settle(20)
    shot('returned_box')
    print('title after the run:', V.title_text())
else:
    sys.exit(__doc__)
