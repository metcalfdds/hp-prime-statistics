# -*- coding: utf-8 -*-
"""vc_ProfileLab.py -- round 33: ProfileLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round33/vc/, and
verify/round33/vc_record.txt says what was seen.  Round 32's vc_LRLab.py, with ProfileLab's stages.

    VC=/tmp/vc python3 verify/round33/vc_ProfileLab.py STAGE
        start, theta, bars, locus, group, common, pater (pater_rest), search, every, help, quit

Each stage after start begins on the profile of Lucy's bloodstain from Turkey (Section 14.4) with theta = 0, the way
start leaves it, and ends there, but for quit.  A step that does not do what it should stops the tour (vcdrive.must),
because keys sent on after a miss go anywhere.  ProfileLab draws no random numbers, so every number on every screen
can be set beside the PC harness's for the same keys: vc_numbers.py does that from the captures.  The Virtual
Calculator's mouse presses and lifts but does not drag, so a finger on the theta track or on the database's chart is a
tap here (the program takes a tap there as a drag of no length).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
LOG = open(os.path.join(HERE, 'vc_tour_log.txt'), 'a', encoding='utf-8')
LAST = ['']


def shot(name, say=None):
    LAST[0] = name
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    line = '%-8s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170])
    print(line, flush=True); LOG.write(line + '\n'); LOG.flush()
    return t


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)


def soft(n, what):
    V.must(V.act(V.soft, n), what)


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)


def typed(text, enter=True):
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field and
    goes to the next field of a longer one)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    if enter:
        V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


def ok_form():
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(20)


def cancel_form():
    V.must(V.act(V.soft, 5), 'Cancel on the form'); V.settle(20)


def ok_box(what='OK on the box'):
    V.must(V.act(V.key, 'Enter'), what); V.settle(20)


def boxtext(path):
    """the words of a message box alone: the box's inside is the one place on the screen in its fill, RGB(232,241,246),
    so the capture is cut to that fill's extent before tesseract reads it (round 32)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


SAID = ('nothingwas', 'wasnotchanged', 'wasnottaken', 'nonetoadd')


def refused(t, what):
    """a refusal's box: every refusal says that nothing was changed, or what was not done; the words are looked for,
    without case, in what tesseract read of the whole screen and then in what it read of the box alone"""
    if any(w in t.lower() for w in SAID): return
    b = V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))).lower()
    V.must(any(w in b for w in SAID), what)


def example(n, what):
    soft(6, 'Menu'); V.must(V.pick(5), 'Load an example'); V.must(V.pick(n), what); time.sleep(0.5); V.settle(25)


def lucy(what='Lucy\'s stain again'):
    example(1, 'example 1'); t = shot('lucy'); V.must('816502' in t, what)


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('ProfileLab_beta_ver01'), 'ProfileLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('ProfileLab' in t and 'betaver01' in t, 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.0); V.settle(25)
    t = shot('chart')
    V.must('816502' in t and 'Productrule' in t, 'the profile of Lucy\'s stain')
elif STAGE == 'theta':
    press('Right', 'Right'); shot('right_1')
    press('Right', 'Right'); press('Right', 'Right'); shot('right_3')
    press('Up', 'Up'); shot('up_10')
    press('Down', 'Down'); press('Down', 'Down'); shot('down_0')
    V.act(V.key, 'Left', must_change=True); t = shot('left_at_0'); V.must('alreadyattheend' in t, 'the note at the end of the track')
    tap(82, 170, 'a tap on the track at 0.03'); t = shot('tap_003'); V.must('39799' in t, 'Lucy\'s 1 in 39,799 with theta = 0.03')
    tap(116, 170, 'a tap on the track at 0.05'); shot('tap_005')
    tap(200, 170, 'a tap at the end of the track'); shot('tap_01')
    tap(240, 55, 'a tap on the theta line of the panel'); shot('theta_form')
    typed('0.2'); t = shot('theta_refused'); refused(t, 'the refusal of 0.2'); ok_box()
    soft(3, 'the theta key'); typed('0.0375'); V.settle(25); shot('theta_00375')
    soft(3, 'the theta key'); typed('0'); V.settle(25)
    t = shot('back_0'); V.must('816502' in t, 'theta = 0 again')
elif STAGE == 'bars':
    tap(40, 100, 'the first bar'); shot('bar_th01')
    tap(190, 100, 'the third bar'); shot('bar_vwa')
    tap(120, 100, 'the second bar'); t = shot('bar_tpox'); V.must('TPOX' in t, 'TPOX picked again')
elif STAGE == 'locus':
    soft(1, 'Locus'); shot('locus_menu')
    V.must(V.pick(1), 'Choose its two alleles'); shot('first_allele')
    V.must(V.pick(5), 'allele 11'); shot('second_allele')
    V.must(V.pick(2), 'allele 8'); t = shot('tpox_8_11'); V.must('0506' in t, 'TPOX 8, 11 with 0.506')
    soft(1, 'Locus'); V.must(V.pick(2), 'Type alleles and frequencies'); shot('type_form')
    typed('9.25'); typed('9'); typed('0.1'); typed('0.1'); ok_form(); t = shot('type_refused'); refused(t, 'the refusal of 9.25'); ok_box()
    soft(1, 'Locus'); V.must(V.pick(2), 'Type alleles and frequencies')
    typed('6'); typed('9'); typed('0.006'); typed('0.094'); ok_form(); t = shot('typed'); V.must('typed' in t, 'the typed locus')
    soft(1, 'Locus'); V.must(V.pick(3), 'Take it out'); shot('taken_out')
    soft(1, 'Locus'); V.must(V.pick(4), 'Add a locus'); shot('add_list')
    V.must(V.pick(1), 'CSF1PO'); shot('csf1po_form')
    typed('10'); typed('12'); typed('0.25'); typed('0.3'); ok_form(); shot('csf1po_added')
    lucy()
elif STAGE == 'group':
    soft(2, 'Group'); shot('group_menu')
    V.must(V.pick(2), 'Asian'); t = shot('asian_refused'); refused(t, 'the refusal of the Asian group'); ok_box()
    soft(2, 'Group'); V.must(V.pick(1), 'African American'); t = shot('african_american'); V.must('AfricanAmerican' in t, 'the African American group')
    lucy()
elif STAGE == 'common':
    example(4, 'Common types, 20 loci'); t = shot('common'); V.must('AfricanAmerican' in t, 'the 20 loci of the African American group')
    tap(116, 170, 'theta 0.05'); shot('common_005')
    press('Left', 'Left'); shot('common_0049')
    tap(196, 100, 'the last bar'); shot('common_bar20')
    tap(36, 100, 'the first bar'); shot('common_bar1')
    soft(6, 'Menu'); V.must(V.pick(4), 'Show every number')
    for k in range(1, 6):
        t = shot('common_every_%d' % k); V.must('Everynumber' in t, 'page %d of every number' % k)
        press('Enter', 'the next page')
    shot('common_after_every')
    lucy()
elif STAGE == 'pater':
    example(4, 'Common types, 20 loci')
    soft(4, 'Pater.'); t = shot('common_pater'); V.must('Paternity' in t, 'the paternity page')
    press('Right', 'Right'); press('Right', 'Right'); shot('common_pater_3')
    tap(36, 100, 'the first bar'); shot('common_pater_1')
    soft(3, 'Chance'); t = shot('common_chances'); V.must('Chancebefore' in t, 'the chances page'); ok_box('back from the chances')
    soft(1, 'Trio'); shot('trio_menu'); V.must(V.pick(1), 'Type the trio\'s alleles'); shot('trio_form'); cancel_form()
    soft(1, 'Trio'); V.must(V.pick(1), 'Type the trio\'s alleles')
    for v in ('10', '12', '11', '12', '7', '11'): typed(v)
    ok_form(); t = shot('excluded'); V.must('excluded' in t, 'an exclusion')
    soft(1, 'Trio'); V.must(V.pick(1), 'Type the trio\'s alleles')
    for v in ('10', '12', '11', '13', '12', '12'): typed(v)
    ok_form(); t = shot('mother_refused'); refused(t, 'a mother without the child\'s alleles'); ok_box()
    # Lucy's case: the PI of 60.31 stands in the big type, which tesseract misread the first time (23:14), so the chance
    # after, 0.9837, is what is looked for
    example(3, 'Lucy\'s paternity case'); t = shot('lucy_pater'); V.must('09837' in t, 'Lucy\'s case, 0.9837 after 1/2 before')
    soft(3, 'Chance'); t = shot('lucy_chances'); ok_box('back from the chances')
    soft(1, 'Trio'); V.must(V.pick(2), 'Take this locus out'); shot('lucy_out_1')
    soft(1, 'Trio'); V.must(V.pick(2), 'Take this locus out'); shot('lucy_out_2')
    soft(1, 'Trio'); V.must(V.pick(2), 'Take this locus out'); t = shot('lucy_out_refused'); refused(t, 'the last locus kept'); ok_box()
    soft(1, 'Trio'); V.must(V.pick(3), 'Add a locus'); V.must(V.pick(1), 'CSF1PO'); t = shot('lucy_add_refused'); refused(t, 'a locus Lucy\'s table lacks'); ok_box()
    example(3, 'Lucy\'s paternity case again')
    soft(2, 'Group'); V.must(V.pick(2), 'Asian'); t = shot('lucy_pater_asian'); refused(t, 'the refusal of the Asian group'); ok_box()
    soft(4, 'Profile'); t = shot('back_to_profile'); V.must('Productrule' in t, 'back to the profile')
    lucy()
elif STAGE == 'pater_rest':
    # the paternity stage from Lucy's case on: the first tour of the first file stopped there (23:14), on that page
    soft(3, 'Chance'); t = shot('lucy_chances'); ok_box('back from the chances')
    soft(1, 'Trio'); V.must(V.pick(2), 'Take this locus out'); shot('lucy_out_1')
    soft(1, 'Trio'); V.must(V.pick(2), 'Take this locus out'); shot('lucy_out_2')
    soft(1, 'Trio'); V.must(V.pick(2), 'Take this locus out'); t = shot('lucy_out_refused'); refused(t, 'the last locus kept'); ok_box()
    soft(1, 'Trio'); V.must(V.pick(3), 'Add a locus'); V.must(V.pick(1), 'CSF1PO'); t = shot('lucy_add_refused'); refused(t, 'a locus Lucy\'s table lacks'); ok_box()
    example(3, 'Lucy\'s paternity case again')
    soft(2, 'Group'); V.must(V.pick(2), 'Asian'); t = shot('lucy_pater_asian'); refused(t, 'the refusal of the Asian group'); ok_box()
    soft(4, 'Profile'); t = shot('back_to_profile'); V.must('Productrule' in t, 'back to the profile')
    lucy()
elif STAGE == 'search':
    soft(5, 'Search'); t = shot('search'); V.must('18000000' in t, 'N = 18,000,000')
    press('Right', 'Right'); shot('right')
    press('Left', 'Left'); press('Left', 'Left'); shot('left_2')
    press('Up', 'Up'); shot('up'); press('Down', 'Down'); shot('down')
    tap(60, 100, 'a tap on the chart'); shot('tap_60')
    tap(150, 100, 'a tap farther right'); shot('tap_150')
    soft(1, '1 in'); shot('p_form'); typed('1'); t = shot('p_refused'); refused(t, 'the refusal of 1 in 1'); ok_box()
    soft(1, '1 in'); typed('1000000'); V.settle(25); shot('p_million')
    soft(2, 'N'); typed('2.5'); t = shot('n_refused'); refused(t, 'the refusal of 2.5 people'); ok_box()
    soft(2, 'N'); typed('10000'); V.settle(25); t = shot('n_10000'); V.must('000995' in t, 'Aitken and Taroni\'s 0.00995')
    soft(3, 'Prof. p'); t = shot('profile_p'); V.must('again' in t, 'the note')
    example(6, 'the Handbook\'s search'); shot('handbook')
    example(5, 'Aitken and Taroni\'s search'); shot('aitken_taroni')
    example(4, 'Common types, 20 loci'); example(7, 'Search: 18 million profiles'); t = shot('common_ndis')
    V.must('stayson0' in t or 'stays' in t, 'the note of a curve that stays on 0')
    lucy()
elif STAGE == 'every':
    soft(6, 'Menu'); V.must(V.pick(4), 'Show every number')
    for k in range(1, 4):
        t = shot('every_%d' % k); V.must('Everynumber' in t, 'page %d' % k)
        press('Enter', 'the next page')
    t = shot('after_every'); V.must('Productrule' in t, 'back to the profile')
elif STAGE == 'help':
    soft(6, 'Menu'); V.must(V.pick(6), 'Help')
    for k in range(1, 9):
        t = shot('help_%d' % k); V.must('help%d8' % k in t, 'help page %d' % k)
        press('Enter', 'the next page')
    t = shot('after_help'); V.must('Productrule' in t, 'back to the profile')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(7), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what ProfileLab returns')
    V.must('ProfileLab' in t, 'the returned line')
else:
    sys.exit(__doc__)
