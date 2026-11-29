#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzh.py -- round 29 (29 Nov 2026): Lessons Learned v7zzh from v7zzg, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzh" block at the top; in section 3
a message box's line of 225 pixels; in section 14 rule 50, every box of the fleet read at its widest; in section 15 the
current set of 29 November and the rows of the four programs at beta ver02; in section 16 what the Virtual Calculator
showed of them, and the cable's deletes before a Sample (64 - c).  Then it removes v7zzg (git keeps it).  It reads v7zzg from main once pull request #47 was merged
(R29_BASE, e2f1aae), as make_round29.py does.

Run from the repository's root:   python3 verify/round29/make_ll_v7zzh.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R29_BASE', 'e2f1aae')
OLD, NEW = 'docs/lessons-learned_v7zzg.md', 'docs/lessons-learned_v7zzh.md'
s = subprocess.run(['git', 'show', BASE + ':' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzg · 29 November 2026, the fifth candidate: a width the Prime will not take, a message box '
    'that wraps its own words, and classes that need no margin (v7zzf 29 November 2026',
    '*Roger Metcalf & Claude · v7zzh · 29 November 2026, round 29: four programs\' message boxes in five lines, a line of 225 '
    'pixels, and every box of the fleet read at its widest (v7zzg 29 November 2026, the fifth candidate: a width the Prime will '
    'not take, a message box that wraps its own words, and classes that need no margin; v7zzf 29 November 2026', 'the title')

BLOCK = '''**What changed in v7zzh** (29 Nov 2026, late morning; round 29, `verify/round29/README.md`: the message boxes that the calculator cut at five lines, in four programs a student gets, AgreeLab, BiNorm3D, DNAMixLR and PowerViz, each now beta ver02):

- **A box's line holds 225 pixels** (§3; `tools/msgbox_fit_v1.py`). With Shrout and Fleiss's judges, AgreeLab's note on ICC(2,1) took five lines on the Virtual Calculator, and its fourth line, "offset counts as error. F = 11.03 on", is 225 pixels wide in the box's font: the widest line yet seen whole (`verify/round29/vc_before/agreelab_icc21_box.png`). The model wraps at 225 now, where it wrapped at 223; it still gives the calculator's count of lines for the 44 boxes of round 28's tours, and for all 51 boxes of round 29's tours of the new versions (`verify/round29/vc_after_check.txt`).
- **Find a box that is too long in two ways** (§14 rule 50). The monkey, with every box set by the model, found the boxes that random use shows: over the whole fleet, with the model at 223 pixels, 86 different boxes over five lines, all of them in AgreeLab, DNAMixLR and PowerViz, and at 225 pixels 85, in DNAMixLR and PowerViz (`verify/round29/msgbox_sweep.py`). It cannot find a box that needs a value that no run reaches, such as BiNorm3D's timing box once a frame from above takes 1,000 ms: the Virtual Calculator takes a few milliseconds a frame, and no calculator's frame has been timed. So every MSGBOX of the fleet and the candidates is also read from its source with every number taken as a 12-digit number with a power of ten (`verify/round29/msgbox_static.py`: 648 boxes in 37 files, 17 then over five lines), and each box that the reading lists is set again with the widest values its program allows: 14 are within five lines so (a curve's degree is at most 5, a table has at most 6 categories; DescribeLab's five by its own verify script's D11), and the other three are boxes this round fixed, which its T3, T4 and T6 check (round 29's verify script, T12).
- **What the four programs do now.** PowerViz's box at the end is two boxes, the result in five lines, one item a line, and the names put in Home in a sentence of four (it needed six lines with every test and seven with some, and the Virtual Calculator dropped "EP_ALPHA EP_DELTA EP_ZCRIT"). AgreeLab's note of a tap on an ICC's row is two boxes, what the ICC measures and its F-test as a sentence. DNAMixLR's worked example ends its note with a clause, "..., as Results shows.", where "Now see Results and the plots." took a sixth line with a small θ. BiNorm3D's timing box gives one time a line.
- **A claim in a comment, counted, can be wrong** (§13, §14 rule 50). Counting each claim of the new headers and comments before the round ended found six of the first drafts' wrong: "as on a G1" for a frame of a second (no frame time has been measured on a calculator), "a d of 12 digits" (PowerViz allows at most 2,000,000), "eleven decimals" for DNAMixLR's longest θ (ten: a θ below 0.000000001 shows as 0.000), "the Virtual Calculator showed three of them cut" (two), six lines for ICC(3,1) with F = 245.67 on 29 and 87 df (five), and "took six lines" for boxes that the model sets in six but no screen has shown. And one claim of the code's own, older than the round: DNAMixLR's `dmThS` said that every typed θ below 0.0001 gets two significant digits, and the Virtual Calculator showed "Coancestry θ = 0.000" for 0.00000000003. Each is now what was counted, and the verify script counts it (T3b, T3c, T4b, T5b, T6b). Say "needs six lines" for what the model sets, and "took" or "showed" only for what a screen showed.
- **Read a box by its own region** (§16). Tesseract read the last line of a box poorly over the Program Catalog behind it (PowerViz's "POWER = ..." line was missing from its reading of the whole screen); read the region of the box's background, (232, 241, 246), alone (`verify/round29/vc_after.py`, `shot_box`).
- **A program's older names are a list** (the Prime Loader v2v; `prime-loader/README.md`). The four are the first programs with a version before them, so each can stand on a calculator under three names, its plain name, `_beta_ver01` and `_beta_ver02`. The Loader takes the two older ones away on either route, and the cable's deletes before a Sample of c programs are 64 − c where they were 60 − c.

'''
rep('**What changed in v7zzg** (29 Nov 2026, morning;', BLOCK + '**What changed in v7zzg** (29 Nov 2026, morning;', 'the What changed block')

rep('**The lines are the box\'s own** (v7zzg): it wraps its words at a space, at 223 to 228 pixels of its 14-pixel font,',
    '**The lines are the box\'s own** (v7zzg): it wraps its words at a space, at 225 to 228 pixels of its 14-pixel font (v7zzh: '
    'AgreeLab\'s note on ICC(2,1) showed a line of 225 pixels whole; 229 broke),', 'section 3, the box\'s width')

rep('Set a box\'s words with `tools/msgbox_fit_v1.py`, which the calculator\'s own boxes fixed, and check each MSGBOX of a program '
    'with its numbers at their widest, not only the boxes a run happened to show.',
    'Set a box\'s words with `tools/msgbox_fit_v1.py`, which the calculator\'s own boxes fixed, and check each MSGBOX of a program '
    'with its numbers at their widest, not only the boxes a run happened to show. For the whole fleet (v7zzh), read every MSGBOX '
    'from its source with every number at 12 digits and a power of ten (`verify/round29/msgbox_static.py`), and set each box it '
    'lists again with the widest values its program allows: a value taken as 12 digits may never be so long.', 'rule 50')

rep('**One current set, 28 November 2026, evening** (round 23: all 31 and the bonus under one kind of label, `_beta_ver01`, each the '
    'version before under a new name; the table gives the version that each one was). Before that,',
    '**One current set, 29 November 2026** (round 29: AgreeLab, BiNorm3D, DNAMixLR and PowerViz beta ver02, each with its message '
    'boxes in five lines or fewer). Before that, **one current set, 28 November 2026, evening** (round 23: all 31 and the bonus under one '
    'kind of label, `_beta_ver01`, each the version before under a new name; the table gives the version that each one was). Before that,',
    'section 15, the current set')

ROWS = {
    'PowerViz': ('v2.5v', 'the box at the end is two boxes, the result in five lines, one item a line, and "PowerViz stored its results in Home as '
                 'EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations." in four (by the model the one box needed six lines with every '
                 'test, and after test 1 the Virtual Calculator dropped "EP_ALPHA EP_DELTA EP_ZCRIT"). Virtual Calculator: Check clean, both boxes whole after each of the five tests.'),
    'DNAMixLR': ('beta 3k', 'the worked example\'s note ends "..., as Results shows." (it took six lines with θ = 0.000000025, and the Virtual Calculator '
                 'dropped "the plots."); the note on `dmThS` says that a θ below 0.000000001 shows as 0.000. Virtual Calculator: Check clean, the note whole '
                 'with the longest θ it shows.'),
    'BiNorm3D': ('beta 1h', 'the timing box gives one time a line, five lines with times of up to 99,999 ms (by the model the old box needs six once the '
                 'frame from above takes 1,000 ms; no frame time has been measured on a calculator). Virtual Calculator: Check clean, the box whole.'),
    'AgreeLab': ('beta 1j', 'a tap on an ICC\'s row shows what the ICC measures and then its F-test as a sentence, two boxes (one box needs six '
                 'lines for ICC(2,1) with a larger F, by the model). Virtual Calculator: Check clean, both boxes whole for each of the six rows.'),
}
for name, (was, what) in ROWS.items():
    rep('| **%s** | beta ver01 (was %s) | **28 Nov, evening (round 23):** the same program under its new label, `%s_beta_ver01`;' % (name, was, name),
        '| **%s** | beta ver02 | **29 Nov (round 29), beta ver02:** %s **28 Nov, evening (round 23), beta ver01 (was %s):** the same program '
        'under its new label, `%s_beta_ver01`;' % (name, what, was, name), 'section 15, ' + name)

VC = ('**Round 29\'s four programs on the Virtual Calculator (v7zzh; 29 Nov 2026, morning, `verify/round29/vc_after_record.txt`).** '
      'Each new file was Checked ("No errors in the program") and collected before anything ran, then run from the Program Catalog and every box '
      'it changed captured: PowerViz\'s two boxes after each of its five tests, AgreeLab\'s two for each of the six ICC rows of the Shrout-Fleiss '
      'preset, DNAMixLR\'s note with θ = 0.000000025 and with 0.0000000099, and BiNorm3D\'s timing box. Nothing was cut, and each box took the '
      'lines that `tools/msgbox_fit_v1.py` gives the harness\'s text for the same keys (`vc_after_check.txt`). Comments found wrong while the '
      'round was checked were corrected after those tours, so DNAMixLR, PowerViz and AgreeLab were Checked twice and BiNorm3D three times; '
      'each earlier file\'s code is the final file\'s line for line, and its tour is kept (`vc_after_earlier_files/`). One of those tours found that '
      'DNAMixLR shows a θ of 0.00000000003 as 0.000 (the block at the top of this version). The frames of BiNorm3D\'s timing took 2 to 5 ms there.')
rep('\n---\n\n*Free for educational and personal use.', '\n' + VC + '\n\n---\n\n*Free for educational and personal use.', 'section 16')
rep('- **The cable takes off (60 − c) names before a Sample of c programs** (v7zzb), 0.3 s apart: about 17 s for a Sample of four, where it was 8 s.',
    '- **The cable takes off (64 − c) names before a Sample of c programs** (v7zzh; it was 60 − c from v7zzb, when every program had one older '
    'name, and four programs have two since round 29), 0.3 s apart: about 18 s for a Sample of four, where it was 8 s before v7zzb.', 'section 16, the deletes')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)):
    os.remove(os.path.join(ROOT, OLD))
print('wrote', NEW, len(s.split('\n')), 'lines; removed', OLD)
