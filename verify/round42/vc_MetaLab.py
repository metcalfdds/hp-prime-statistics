# -*- coding: utf-8 -*-
"""vc_MetaLab.py -- round 42: MetaLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round42/vc/ and the
log says what tesseract read.  Round 40's vc_BenfordLab.py was the model.

    VC=/tmp/vc python3 verify/round42/vc_MetaLab.py STAGE
        start, bcg, funnel, table, cbt, one, mine, help, quit, seeded, glyph

start opens the program on the 13 BCG trials; bcg picks trials, drops and puts back TPT Madras, and steps the model and
the measure, ending where it began (RR, fixed effect); funnel and table open those pages and come back; cbt loads the 8
CBT trials and drops six of them, then is refused a seventh drop and the funnel plot; one opens all seven pages of One
study with the forms' first answers, then a refusal and a Cancel; mine asks for D1 to D6 as this calculator holds them;
help and quit begin wherever the stage before left the program.  seeded, two more runs from the Program Catalog, first
runs diagnostics/MlSeedC_beta1.txt (four tables of counts in D1 to D4) and reads them with My counts and My effects, and
is refused My means; then diagnostics/MlSeedM_beta1.txt (three studies of means in D1 to D6) and reads them with My
means.  glyph runs diagnostics/MlGlyph_beta1.txt, which returns TEXTOUT_P's own width of tau in the three fonts (on 1 Dec
2026 these steps were run by hand with vcdrive: the Program Catalog, Run, a capture read whole by tesseract and by eye, and
Enter; the capture is vc/glyph_returned.png).  A step
that does not do what it should stops the tour (vcdrive.must), because keys sent on after a miss go anywhere.

Places on the screen (MetaLab's own): the studies' rows begin at y = 22, MIN(13, IP(116/k)) pixels apart for k studies,
and a tap on a row picks that study; the Fixed row is at y = 146 and the Random row at y = 159.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('ML_VCD', os.path.join(HERE, 'vc')) + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
LAST = ['']


def shot(name, say=None):
    LAST[0] = name
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-8s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170]), flush=True)
    return t


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)


def soft(n, what):
    V.must(V.act(V.soft, n), what)
    time.sleep(0.8); V.settle(25)


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)
    time.sleep(0.5); V.settle(25)


def menu(n, what):
    soft(6, 'Menu')
    V.must(V.pick(n), what)
    time.sleep(1.0); V.settle(25)


def typed(text, enter=True):
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    if enter:
        V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)
    V.settle(20)


def ok_form():
    V.must(V.act(V.soft, 6), 'OK on the form'); time.sleep(1.0); V.settle(25)


def ok_box(what='OK on the box'):
    V.must(V.act(V.key, 'Enter'), what); time.sleep(0.8); V.settle(25)


def boxtext(path):
    """the words of a message box alone: the capture cut to the extent of the box's fill, RGB(232,241,246)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


def has(t, *words):
    return all(w.lower() in t.lower() for w in words)


def boxed(t, *words):
    """the words are on the screen, or in the message box read alone"""
    return has(t, *words) or has(V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))), *words)


def row(k, i):
    p = min(13, 116 // k)
    return 22 + (i - 1) * p + p // 2


def one_page(item, name, words, what):
    menu(6, 'One study'); V.must(V.pick(item), what); time.sleep(1.0); V.settle(25)
    t = shot(name + '_form')
    ok_form(); time.sleep(0.5); V.settle(25)
    t = shot(name); V.must(has(t, *words), what)
    press('Enter', 'a key: back to the forest plot'); time.sleep(0.8); V.settle(25)


def start_metalab():
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('MetaLab_beta_ver01'), 'MetaLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome')
    V.must(has(t, 'MetaLab') and has(t, 'betaver01'), 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)


def seed(name, words):
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program(name), '%s highlighted, and Run' % name)
    time.sleep(2.0); V.settle(25)
    t = shot(name.lower()); V.must(boxed(t, *words), '%s\'s returned line' % name)
    press('Enter', 'OK on the returned box'); time.sleep(1.0); V.settle(25)


if STAGE == 'start':
    start_metalab()
    t = shot('bcg'); V.must(has(t, 'RRBCGvaccine13of13trials', 'Fixed13RR0650'), 'the BCG trials: fixed effect, RR 0.650')
elif STAGE == 'bcg':
    tap(150, row(13, 4), 'a tap on the row of trial 4'); t = shot('pick4'); V.must(has(t, '4Hart1977'), 'trial 4, Hart 1977')
    press('Down', 'Down: trial 5'); t = shot('pick5'); V.must(has(t, '5FrimodtMoller1973'), 'trial 5, Frimodt-Moller 1973')
    press('Up', 'Up: trial 4'); t = shot('pick4b'); V.must(has(t, '4Hart1977'), 'trial 4 again')
    tap(150, row(13, 8), 'a tap on the row of trial 8'); t = shot('pick8'); V.must(has(t, '8TPTMadras1980'), 'trial 8, TPT Madras 1980')
    soft(1, 'Drop'); t = shot('drop8'); V.must(has(t, '12of13trials', 'leftout'), 'TPT Madras left out: 12 of 13 trials')
    soft(1, 'Put in'); t = shot('putin8'); V.must(has(t, '13of13trials'), 'TPT Madras put back')
    soft(2, 'Model'); t = shot('random'); V.must(has(t, 'Random13RR0490'), 'random effects: RR 0.490')
    soft(2, 'Model'); t = shot('fixed'); V.must(has(t, 'Fixed13RR0650'), 'fixed effect again')
    soft(3, 'Effect'); t = shot('or'); V.must(has(t, 'ORBCGvaccine'), 'OR')
    soft(3, 'Effect'); t = shot('rd'); V.must(has(t, 'RDBCGvaccine'), 'RD')
    soft(3, 'Effect'); t = shot('rr'); V.must(has(t, 'RRBCGvaccine'), 'RR again')
    tap(150, 159, 'a tap on the Random row'); t = shot('tap_random'); V.must(has(t, 'Random13'), 'the Random row picks random effects')
    tap(150, 146, 'a tap on the Fixed row'); t = shot('tap_fixed'); V.must(has(t, 'Fixed13'), 'the Fixed row picks the fixed effect')
    press('Up', 'Up: from trial 8 to trial 7'); t = shot('pick7'); V.must(has(t, '7Vandiviere1973'), 'trial 7, Vandiviere 1973')
elif STAGE == 'funnel':
    soft(4, 'Funnel'); t = shot('funnel'); V.must(has(t, 'Eggerstest', 'with11df'), 'the funnel plot of 13 trials, Egger\'s test with 11 df')
    press('Esc', 'Esc: back'); t = shot('back'); V.must(has(t, 'RRBCGvaccine'), 'back on the forest plot')
elif STAGE == 'table':
    soft(5, 'Table'); t = shot('table1'); V.must(has(t, 'EverystudyRR', '13'), 'the table, page 1 of 3')
    press('Enter', 'the next page'); t = shot('table2'); V.must(has(t, '23'), 'page 2 of 3')
    press('Enter', 'the next page'); t = shot('table3'); V.must(has(t, 'TheresultsRR', '33'), 'the results, page 3 of 3')
    press('Enter', 'back'); t = shot('back'); V.must(has(t, 'RRBCGvaccine'), 'back on the forest plot')
elif STAGE == 'cbt':
    menu(2, 'CBT for young offenders'); t = shot('cbt'); V.must(has(t, 'ORCBTforyoungoffenders8of8trials'), 'the 8 CBT trials, OR')
    soft(2, 'Model'); t = shot('random'); V.must(has(t, 'Random8'), 'random effects')
    soft(2, 'Model'); t = shot('fixed'); V.must(has(t, 'Fixed8'), 'fixed effect')
    soft(4, 'Funnel'); t = shot('funnel'); V.must(has(t, 'Eggerstest', 'with6df', 'Fewerthan10studies'), 'the funnel plot of 8 trials')
    press('Esc', 'Esc: back')
    soft(5, 'Table'); t = shot('table1'); V.must(has(t, 'EverystudyOR', '12'), 'the table, page 1 of 2')
    press('Enter', 'the next page'); t = shot('table2'); V.must(has(t, 'TheresultsOR', '22'), 'the results, page 2 of 2')
    press('Enter', 'back'); t = shot('back')
    for k in range(1, 7):
        soft(1, 'Drop trial %d' % k)
        press('Down', 'Down: the next trial')
    t = shot('two'); V.must(has(t, '2of8trials'), 'two trials left')
    soft(1, 'Drop a seventh trial'); time.sleep(0.5); t = shot('refuse_drop')
    V.must(boxed(t, 'Atleasttwostudies', 'wasnotleftout'), 'the seventh drop refused')
    ok_box(); t = shot('after_drop'); V.must(has(t, '2of8trials'), 'nothing changed')
    soft(4, 'Funnel'); time.sleep(0.5); t = shot('refuse_funnel')
    V.must(boxed(t, 'Thefunnelplotneeds', 'notdrawn'), 'the funnel plot refused')
    ok_box(); t = shot('after_funnel'); V.must(has(t, '2of8trials'), 'nothing changed')
    soft(3, 'Effect'); t = shot('rd2'); V.must(has(t, 'RDCBT', '2of8trials'), 'RD of the two trials')
elif STAGE == 'one':
    menu(1, 'BCG vaccine'); t = shot('bcg'); V.must(has(t, 'RRBCGvaccine13of13trials'), 'the BCG trials again')
    one_page(1, 'means', ('Onestudytwomeans',), 'two means')
    one_page(2, 't', ('Onestudyat',), 'a t')
    one_page(3, 'p', ('Onestudyapvalue',), 'a p-value')
    one_page(4, 'table', ('Onestudya2x2table', '48of216'), 'a 2 x 2 table')
    one_page(5, 'r', ('Onestudyacorrelation',), 'a correlation')
    one_page(6, 'dci', ('Onestudyadifferenceanditsci',), 'a difference and its CI')
    one_page(7, 'rci', ('Onestudyaratioanditsci',), 'a ratio and its CI')
    menu(6, 'One study'); V.must(V.pick(3), 'a p-value'); time.sleep(1.0); V.settle(25)
    typed('0', enter=False); V.must(V.act(V.key, 'Enter'), 'Enter after 0'); V.settle(20)
    t = shot('refuse_p')
    if not boxed(t, 'nothingwas'):
        ok_form(); t = shot('refuse_p2')
    V.must(boxed(t, 'Thepvaluemustbe', 'nothingwas'), 'a p-value of 0 refused')
    ok_box(); t = shot('after_p'); V.must(has(t, 'RRBCGvaccine'), 'back on the forest plot, nothing changed')
    menu(6, 'One study'); V.must(V.pick(5), 'a correlation'); time.sleep(1.0); V.settle(25)
    press('Esc', 'Esc: Cancel'); time.sleep(0.8); V.settle(25)
    t = shot('cancel'); V.must(has(t, 'RRBCGvaccine'), 'Cancel changed nothing')
    menu(6, 'One study'); press('Esc', 'Esc on the menu of One study'); time.sleep(0.8); V.settle(25)
    t = shot('esc_menu'); V.must(has(t, 'RRBCGvaccine'), 'Esc on the menu changed nothing')
elif STAGE == 'mine':
    for item, name in ((3, 'counts'), (4, 'means'), (5, 'effects')):
        menu(item, 'My %s' % name); t = shot(name)
        if boxed(t, 'nothingwas'):
            ok_box(); t = shot(name + '_after')
        else:
            soft(5, 'Table'); t = shot(name + '_table'); press('Esc', 'back'); t = shot(name + '_back')
            menu(1, 'BCG vaccine'); t = shot(name + '_bcg')
elif STAGE == 'help':
    menu(7, 'Help')
    for k in range(1, 14):
        t = shot('help_%d' % k); V.must(has(t, 'help%d13' % k), 'help page %d of 13' % k)
        press('Enter', 'the next page' if k < 13 else 'back')
    time.sleep(1.0); V.settle(25); t = shot('back')
elif STAGE == 'quit':
    menu(8, 'Quit'); time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'quit_returned.png'); t = V.norm(V.ocr(p, None, 6))
    print('quit     returned               ' + t[:300], flush=True)
    V.must(has(t, 'MetaLab', 'seeMLVALS') or has(t, 'MetaLab', 'MLVALS'), 'the returned box')
elif STAGE == 'seeded':
    seed('MlSeedC_beta1', ('MlSeedC', 'D1toD4hold4tables'))
    start_metalab(); t = shot('bcg')
    menu(3, 'My counts (D1 to D4)'); t = shot('counts'); V.must(has(t, 'RRMycountsD1toD43of4studies'), 'four tables, three with an RR')
    t = shot('counts_s1'); V.must(has(t, 'noeventsineithergroup'), 'study 1 has no events in either group')
    tap(150, row(4, 4), 'a tap on the row of study 4'); t = shot('counts_s4'); V.must(has(t, 'Study4', '05added'), 'study 4: 0.5 added')
    soft(3, 'Effect'); t = shot('counts_or'); V.must(has(t, 'ORMycounts', '3of4studies'), 'OR')
    soft(3, 'Effect'); t = shot('counts_rd'); V.must(has(t, 'RDMycounts', '4of4studies'), 'RD: all four studies')
    soft(5, 'Table'); t = shot('counts_table1'); V.must(has(t, 'EverystudyRD'), 'the table of the four studies')
    press('Enter', 'the next page'); t = shot('counts_table2'); V.must(has(t, 'TheresultsRD'), 'the results')
    press('Enter', 'back'); t = shot('counts_back')
    soft(4, 'Funnel'); t = shot('counts_funnel'); V.must(has(t, 'Eggerstest'), 'the funnel plot of four studies')
    press('Esc', 'Esc: back')
    menu(4, 'My means (D1 to D6)'); time.sleep(0.5); t = shot('means_refused')
    V.must(boxed(t, 'D1toD6musteachhold', 'nothingwas'), 'My means refused: D5 and D6 are empty')
    ok_box(); t = shot('means_after'); V.must(has(t, 'RDMycounts'), 'nothing changed')
    menu(5, 'My effects (D1, D2)'); t = shot('effects'); V.must(has(t, 'EffectMyeffectsD1D24of4studies'), 'D1 and D2 as effects and SEs')
    soft(3, 'Effect'); time.sleep(0.5); t = shot('effects_refused')
    V.must(boxed(t, 'noothermeasure'), 'no other measure for typed effects')
    ok_box(); t = shot('effects_after')
    soft(5, 'Table'); t = shot('effects_table1'); press('Enter', 'the next page'); t = shot('effects_table2'); press('Enter', 'back')
    menu(8, 'Quit'); time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'seeded_quit_counts.png'); t = V.norm(V.ocr(p, None, 6))
    print('seeded   returned               ' + t[:300], flush=True)
    press('Enter', 'OK on the returned box'); time.sleep(1.0); V.settle(25)
    seed('MlSeedM_beta1', ('MlSeedM', 'D1toD6hold3studiesofmeans'))
    start_metalab(); t = shot('bcg2')
    menu(4, 'My means (D1 to D6)'); t = shot('means'); V.must(has(t, 'gMymeansD1toD63of3studies'), 'three studies of means, g')
    soft(5, 'Table'); t = shot('means_table1'); press('Enter', 'the next page'); t = shot('means_table2'); press('Enter', 'back')
    soft(3, 'Effect'); t = shot('means_md'); V.must(has(t, 'MDMymeans'), 'MD')
    soft(2, 'Model'); t = shot('means_md_random'); V.must(has(t, 'Random3'), 'random effects')
    soft(5, 'Table'); t = shot('means_md_table1'); press('Enter', 'the next page'); t = shot('means_md_table2'); press('Enter', 'back')
    menu(8, 'Quit'); time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'seeded_quit_means.png'); t = V.norm(V.ocr(p, None, 6))
    print('seeded   returned               ' + t[:300], flush=True)
elif STAGE == 'glyph':
    # diagnostics/MlGlyph_beta1.txt returns TEXTOUT_P's own width of tau, CHAR(964), in fonts 1, 2 and 3, beside chi as a control
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('MlGlyph_beta1'), 'MlGlyph_beta1 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'glyph_returned.png'); t = V.norm(boxtext(p))
    print('glyph    returned               ' + t[:300], flush=True)
    V.must(has(t, 'MlGlyph', 'tau', 'chi567'), 'the probe\'s returned box, with chi at 5, 6 and 7 as GlyphProbe measured it')
    press('Enter', 'OK on the returned box')
else:
    sys.exit(__doc__)
