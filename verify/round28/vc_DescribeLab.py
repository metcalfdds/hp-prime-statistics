# -*- coding: utf-8 -*-
"""vc_DescribeLab.py -- round 28: DescribeLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round28/vc/, and
verify/round28/vc_record.txt says what was seen.  Round 27's vc_SampleLab.py, with DescribeLab's stages.

    VC=/tmp/vc python3 verify/round28/vc_DescribeLab.py STAGE
        seed (DscSeed_beta1 fills C3, D2 to D6 first), start, pages, work, keys, rossi, mylist, mytable, forms, fine, help,
        quit

Each stage after start begins where the stage before it ended (the table of the Rossi men's ages, but for quit, which
begins on any page).  A step that does not do what it should stops the tour (vcdrive.must), because keys sent on after a
miss go anywhere.  DescribeLab draws no random numbers, so every number on every screen can be set beside the PC
harness's for the same keys: vc_numbers.py does that from the captures.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''


def shot(name, say=None):
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-8s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170]), flush=True)
    return t


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)


def soft(n, what):
    V.must(V.act(V.soft, n), what)


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)


def typed(text):
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


def ok_form():
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(20)


def ok_box(what='OK on the box'):
    V.must(V.act(V.key, 'Enter'), what); V.settle(20)


def page(word):
    return word in V.norm(V.ocr(V.cap(V.TMP + 'pg.png'), (320, 20, 0, 0), 7))


if STAGE == 'seed':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('DscSeed_beta1'), 'DscSeed_beta1 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('returned', 'the line DscSeed returns')
    V.must('DscSeed' in t, 'DscSeed ran')
elif STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('DescribeLab_beta_ver01'), 'DescribeLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('DescribeLab' in t and 'betaver01' in t, 'the opening page')
    press('Enter', 'a key on the opening page'); t = shot('table')
    V.must('TableRossiageatrelease' in t, 'the table of the ages')
elif STAGE == 'pages':
    soft(2, 'Histo'); t = shot('histo'); V.must('Histogram' in t, 'the histogram')
    soft(3, 'Ogive'); t = shot('ogive'); V.must('Ogive' in t, 'the ogive')
    soft(4, 'Stats'); t = shot('stats'); V.must('Statistics' in t, 'page 4')
    soft(1, 'Table'); shot('table')
elif STAGE == 'work':
    soft(4, 'Stats')
    press('Up', 'Up to row 1'); press('Enter', 'the work of row 1'); t = shot('n_box'); ok_box()
    names = ['mean', 'median', 'mode', 'q1', 'q3']
    for nm in names:
        press('Down', 'Down'); press('Enter', 'the work of the %s' % nm); t = shot(nm)
        V.must('Howthe' in t or 'HowQ' in t, 'the %s\'s work page' % nm)
        tap(160, 120, 'back to page 4')
    press('Down', 'Down to the IQR'); press('Enter', 'the IQR\'s first box'); shot('iqr_box1'); ok_box()
    shot('iqr_box2'); ok_box('OK on the second box')
    press('Down', 'Down to s'); press('Enter', 'the work of s'); t = shot('s'); V.must('Howscomes' in t, 's\'s work page')
    tap(160, 120, 'back to page 4')
    press('Down', 'Down to s squared'); press('Enter', 'the work of s squared'); shot('s2'); tap(160, 120, 'back to page 4')
    press('Down', 'Down to the range'); press('Enter', 'the range\'s first box'); shot('range_box1'); ok_box()
    shot('range_box2'); ok_box('OK on the second box')
    press('Down', 'Down to Sheppard'); press('Enter', 'Sheppard\'s box'); shot('sheppard_box'); ok_box()
    t = shot('stats_after')
    soft(1, 'Table')
elif STAGE == 'keys':
    press('Plus', '+'); shot('plus_4')
    press('Minus', '-'); shot('minus_3')
    press('Minus', '- to 2'); press('Minus', '- to 1'); t = shot('width_1')
    V.must('Width128classes' in t or '28classes' in t, '28 classes of width 1')
    for _ in range(12): press('Down', 'Down')
    shot('down_12')
    press('Minus', '- at width 1'); shot('unit_note')
    press('Plus', '+ to 2'); press('Plus', '+ to 3'); shot('back_3')
    press('Right', 'Right'); shot('right_1')
    press('Right', 'Right'); press('Right', 'Right'); shot('right_3')
    press('Left', 'Left'); shot('left_1')
    soft(2, 'Histo'); tap(100, 100, 'a tap on a bar'); shot('histo_tap')
    press('Down', 'Down'); shot('histo_down')
    soft(3, 'Ogive'); press('Up', 'Up'); press('Up', 'Up'); shot('ogive_52')
    tap(150, 60, 'a finger on the ogive at y 60'); shot('ogive_77')
    soft(6, 'Menu'); V.must(V.pick(2), "Classes by Sturges' rule, back to width 3 from 15"); shot('sturges_again')
    soft(1, 'Table')
elif STAGE == 'rossi':
    soft(5, 'Data'); shot('data_menu')
    V.must(V.pick(2), 'Rossi: prior convictions'); t = shot('prio'); V.must('priorconvictions' in t, 'the priors')
    soft(4, 'Stats'); shot('prio_stats')
    soft(5, 'Data'); V.must(V.pick(3), 'Rossi: weeks to re-arrest'); t = shot('week'); V.must('weekstorearrest' in t, 'the weeks')
    soft(2, 'Histo'); shot('week_histo')
    soft(4, 'Stats'); shot('week_stats')
    soft(5, 'Data'); V.must(V.pick(1), 'Rossi: age at release'); shot('age')
    soft(1, 'Table')
elif STAGE == 'mylist':
    soft(5, 'Data'); V.must(V.pick(4), 'My list'); t = shot('c3_box', 'C3 holds 1E50')
    V.must('C3holdsanumber' in t, 'the sentence for C3'); ok_box()
    t = shot('list_menu'); V.must('Whichlistholds' in t, 'the list menu')
    V.must(V.pick(3), 'D4'); t = shot('d4'); V.must('ListD4' in t, 'D4\'s table')
    soft(2, 'Histo'); shot('d4_histo')
    soft(3, 'Ogive'); shot('d4_ogive')
    soft(4, 'Stats'); shot('d4_stats')
    press('Down', 'Down to the median'); press('Down', 'Down to the mode'); press('Enter', 'the mode\'s work'); shot('d4_mode')
    tap(160, 120, 'back to page 4')
    press('Down', 'Down to Q1'); press('Enter', 'Q1\'s work'); shot('d4_q1'); tap(160, 120, 'back to page 4')
    press('Down', 'Down to Q3'); press('Down', 'Down to the IQR'); press('Enter', 'the IQR\'s first box'); shot('d4_iqr_box1'); ok_box()
    shot('d4_iqr_box2'); ok_box('OK on the second box')
    press('Down', 'Down to s'); press('Down', 'Down to s squared'); press('Down', 'Down to the range')
    press('Enter', 'the range\'s first box'); shot('d4_range_box1'); ok_box(); shot('d4_range_box2'); ok_box('OK on the second box')
    press('Down', 'Down to Sheppard'); press('Enter', 'Sheppard\'s box'); shot('d4_sheppard_box'); ok_box()
    soft(5, 'Data'); V.must(V.pick(4), 'My list again'); ok_box('OK on C3\'s sentence again')
    V.must(V.pick(4), 'D5'); t = shot('d5_box'); V.must('tooclose' in t, 'D5 refused'); ok_box()
    soft(5, 'Data'); V.must(V.pick(1), 'the ages again')
    soft(1, 'Table')
elif STAGE == 'mytable':
    soft(5, 'Data'); V.must(V.pick(5), 'My table'); ok_box('OK on C3\'s sentence')
    # tesseract reads the items of a menu, not always its white title on blue (the first tour)
    t = shot('marks_menu'); V.must('D24numbers' in t, 'the menu for the marks')
    V.must(V.pick(1), 'D2'); t = shot('counts_menu'); V.must('D34numbers' in t, 'the menu for the counts')
    V.must(V.pick(1), 'D3'); t = shot('table'); V.must('TableD2D3' in t, 'the table D2, D3')
    soft(3, 'Ogive'); shot('ogive')
    soft(4, 'Stats'); shot('stats')
    press('Enter', 'the mean\'s work'); shot('mean'); tap(160, 120, 'back to page 4')
    soft(1, 'Table'); press('Plus', '+ on a table'); shot('plus_note')
    soft(6, 'Menu'); V.must(V.pick(1), 'Classes: first and width'); t = shot('classes_box'); ok_box()
    soft(5, 'Data'); V.must(V.pick(1), 'the ages again')
    soft(1, 'Table')
elif STAGE == 'mytable_rest':
    # the first tour's mytable, from the menu for the counts, where its check of the title stopped it
    V.must(V.pick(1), 'D3'); t = shot('table'); V.must('TableD2D3' in t, 'the table D2, D3')
    soft(3, 'Ogive'); shot('ogive')
    soft(4, 'Stats'); shot('stats')
    press('Enter', 'the mean\'s work'); shot('mean'); tap(160, 120, 'back to page 4')
    soft(1, 'Table'); press('Plus', '+ on a table'); shot('plus_note')
    soft(6, 'Menu'); V.must(V.pick(1), 'Classes: first and width'); t = shot('classes_box'); ok_box()
    soft(5, 'Data'); V.must(V.pick(1), 'the ages again')
    soft(1, 'Table')
elif STAGE == 'forms':
    soft(6, 'Menu'); t = shot('menu'); V.must('Classesfirstandwidth' in t, 'the menu')
    V.must(V.pick(1), 'Classes: first and width'); shot('form')
    typed('15'); typed('2.5'); ok_form(); t = shot('width_2_5'); ok_box()
    soft(6, 'Menu'); V.must(V.pick(1), 'Classes again'); typed('18'); typed('3'); ok_form(); t = shot('limit_18'); ok_box()
    shot('limit_18_box2'); ok_box('OK on the second box')
    soft(6, 'Menu'); V.must(V.pick(1), 'Classes again'); typed('14'); typed('4'); ok_form(); t = shot('width_4')
    V.must('Width48classes' in t or '8classes' in t, '8 classes of width 4')
    soft(6, 'Menu'); V.must(V.pick(2), 'Classes by Sturges\' rule'); shot('sturges')
    soft(6, 'Menu'); V.must(V.pick(3), 'A percent for the ogive'); shot('pct_form'); typed('90'); t = shot('ogive_90')
    soft(6, 'Menu'); V.must(V.pick(3), 'A percent again'); typed('0'); t = shot('pct_0'); ok_box()
    soft(1, 'Table')
elif STAGE == 'fine':
    soft(5, 'Data'); V.must(V.pick(4), 'My list'); ok_box('OK on C3\'s sentence')
    V.must(V.pick(5), 'D6'); t = shot('d6'); V.must('ListD6' in t, 'D6\'s table')
    soft(4, 'Stats'); shot('d6_stats')
    soft(6, 'Menu'); V.must(V.pick(1), 'Classes'); t = shot('form'); typed('52'); typed('5'); ok_form(); t = shot('start_52'); ok_box()
    shot('start_52_box2'); ok_box('OK on the second box')
    soft(5, 'Data'); V.must(V.pick(1), 'the ages again')
    soft(1, 'Table')
elif STAGE == 'help':
    soft(6, 'Menu'); V.must(V.pick(4), 'Help')
    for k in range(1, 9):
        t = shot('help_%d' % k); V.must('help%d8' % k in t, 'help page %d' % k)
        press('Enter', 'the next page')
    shot('after_help')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(5), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what DescribeLab returns')
    V.must('DescribeLab' in t, 'the returned line')
else:
    sys.exit(__doc__)
