#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzu.py -- round 42 (1 Dec 2026): Lessons Learned v7zzu from v7zzt, by exact replacements (each old text must
stand exactly once, or the build stops).  What it adds: the "What changed in v7zzu" block at the top; in section 11, a
meta-analysis's arithmetic; in section 14, rules 82 (a table's columns for the widest number, a small negative one), 83 (a
line that names a study made to fit), 84 (a statistic at the size where STRING writes its own E), 85 (a refusal names the one
rule broken), 86 (a reference's own convention checked against the source), 87 (a glyph measured before it is counted) and 88
(a refusal reads alone, because the page is not behind its box); in section 15, MetaLab beta ver01, an eighth candidate; in
section 16, MetaLab's tour.  The numbers are read from the round's records.  Then it removes v7zzt (git keeps it).
Run from the repository's root, after the checks and the tour:   python3 verify/round42/make_ll_v7zzu.py
"""
import io, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzt.md', 'docs/lessons-learned_v7zzu.md'
s = io.open(OLD, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


def rd(p):
    return io.open(p, encoding='utf-8').read()


# ---------------------------------------------------------------- the records
V = rd('verify/verify_MetaLab_beta_ver01_output.txt')
m = re.search(r'^(\d+) checks, 0 failed', V, re.M)
if not m:
    sys.exit('BUILD STOPPED: the verify script has not ended with 0 failed')
NCHK = int(m.group(1))
MO = rd('verify/monkey_MetaLab_beta_ver01_output.txt')
k = re.search(r'^\s+OK\s+(\d+)\s*$', MO, re.M)
if not k or int(k.group(1)) != 1000 or re.search(r'^\s+(CRASH|FREEZE|STALL|STATE|GUARD|HARNESS)\s', MO, re.M):
    sys.exit('BUILD STOPPED: the monkey has not ended 1,000 OK')
LB = rd('verify/round42/monkey_labels_MetaLab_output.txt')
if 'RESULT: PASS' not in LB:
    sys.exit('BUILD STOPPED: the labels under random use have not passed')
NUM = rd('verify/round42/vc_numbers_output.txt')
if 'So all 427 texts are on the captures: 424 found by tesseract and 3 read by eye.' not in NUM:
    sys.exit('BUILD STOPPED: the numbers of the tour')
REC = rd('verify/round42/vc_record.txt')
if 'The final file was Checked at 10:04' not in REC:
    sys.exit('BUILD STOPPED: the record does not name the final Check')
TAU = json.load(open('verify/round42/glyph_widths_r42.json'))['964']
if TAU != [5.0, 5.0, 6.0]:
    sys.exit('BUILD STOPPED: tau\'s widths')

# ---------------------------------------------------------------- the title and the block at the top
rep('*Roger Metcalf & Claude · v7zzt · 1 December 2026, round 41:',
    '*Roger Metcalf & Claude · v7zzu · 1 December 2026, round 42: MetaLab, an eighth program for the second volume, and what '
    'its checks and its tour found: a table\'s columns for a small negative number, a line that names a study made to fit, a '
    'statistic at the size where STRING writes its own E, a refusal that names the one rule broken and reads alone, a '
    'reference\'s own convention, and a glyph measured before it is counted (v7zzt 1 December 2026, round 41:', 'title')
rep('**What changed in v7zzt** (1 Dec 2026, morning;',
    '**What changed in v7zzu** (1 Dec 2026, morning; round 42, `verify/round42/README.md`: MetaLab beta ver01, an eighth program '
    'for the second volume of the Statisticles books, beyond the plan: meta-analysis, a forest plot of several studies of one '
    'question with the fixed-effect and random-effects models, the funnel plot with Egger\'s test, a table, and an effect size '
    'from what a paper reports; a candidate in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **A table\'s columns are sized for the widest number, which is a small negative one** (§14 rule 82). MetaLab\'s table '
    'had its numbers 38 pixels apart, and "−0.00720", which the BCG trials\' risk difference gives, is 44 pixels at the '
    'glyph widths measured on the Virtual Calculator; with two columns of weights there was no room, so the table shows the '
    'weight of the model in use. The draft on the Virtual Calculator had shown the other side of the same fault: a trial\'s '
    'name ran into the first column.\n'
    '- **A line that names a study is made to fit** (§14 rule 83). The picked study\'s line, "13 Comstock 1976: RD '
    '−0.000028 (−0.000871 to 0.000815), weight 27.6%%", is 345 pixels where the screen gives 308. It names the study '
    'by its number alone, then leaves out the weight, then the note that 0.5 was added, each try measured by the program\'s '
    '`mqTW`, which counts a %% 2 pixels narrower than the calculator draws it, so the test is 306.\n'
    '- **A statistic such as Q, t or z can reach the size at which STRING writes its own E** (§14 rule 84). For studies at '
    'the widest values that the program takes, Q came to 4.92E14, and `STRING(Q, 2, 2)` wrote "4.92ᴇ14" with the Prime\'s '
    'own E, which the fleet\'s glyph table does not have and the reader may not know. `mqSt` writes two decimals below one '
    'million and the fleet\'s "E" notation above.\n'
    '- **A refusal names the one rule that was broken** (§14 rule 85). The student\'s lists were refused in one sentence for '
    'every rule at once, seven lines, of which a message box shows five; one sentence for each rule is shorter, and it says '
    'what to fix.\n'
    '- **A reference\'s own convention is checked against the source** (§14 rule 86). statsmodels 0.15.0\'s `combine_effects` '
    '(method_re="dl") gives a negative τ² where Q is below its df, where DerSimonian and Laird, and Viechtbauer\'s '
    'metafor, set it to 0 ("truncated to zero"); its `effectsize_smd` takes the variance of g with 2(N − 3.94) where '
    'Wilson (2017) has 2N. Each was used only where it agrees with the sources, and the verify script says where.\n'
    '- **A glyph that the table of widths lacks is measured before it is counted** (§6, §14 rule 87). MetaLab writes τ²; '
    'round 11\'s GlyphProbe had not drawn τ. `diagnostics/MlGlyph_beta1.txt` returns `TEXTOUT_P`\'s own width of '
    'τ in the three fonts, %g, %g and %g pixels, beside χ, which GlyphProbe measured, as a control (5, 6 and 7, as '
    'before; `verify/round42/glyph_widths_r42.json`).\n'
    '- **A message box shows the view from which the program was started** (§16, §14 rule 88). On the Virtual Calculator the '
    'Program Catalog stood behind MetaLab\'s refusals, not the forest plot (`verify/round42/vc/cbt_refuse_drop.png`), as it had '
    'behind BenfordLab\'s and RegressLab\'s; the program draws its page again after OK. So a refusal must read alone: '
    'MetaLab\'s names the study, "so study 7 (Arbuthnot 1986) was not left out".\n\n'
    '**What changed in v7zzt** (1 Dec 2026, morning;' % tuple(TAU), 'the block at the top')

# ---------------------------------------------------------------- section 11
rep('- **The first and second digits of a value** (v7zzs; BenfordLab\'s `bjDig`).',
    '- **A meta-analysis** (v7zzu; MetaLab\'s `mqEffects`, `mqPool`, `mqEgger`). Each study\'s effect and variance from '
    'Wilson\'s (2017) formulas, with 0.5 added to each count of a table that has a 0, and no RR or OR for a table with no '
    'events in either group or events for everyone in both; weights 1/v; Q from the deviations from the fixed-effect '
    'estimate in a second pass, its p-value as TrendTest\'s finite sums of positive terms; I² and τ² (DerSimonian '
    'and Laird) set to 0 when Q is not above its df; weights 1/(v + τ²) for random effects; the prediction interval with '
    't of (k − 2) df; Egger\'s line of y/SE on 1/SE in two passes from the means. In a model of 12 digits '
    '(`verify/round42/meta12.py`) every text of the forest plot and the table is the exact numbers\' text.\n'
    '- **The first and second digits of a value** (v7zzs; BenfordLab\'s `bjDig`).', 'section 11')

# ---------------------------------------------------------------- section 14
rep('81. **Let a large file-level list go at the end** (v7zzt).',
    '81. **Let a large file-level list go at the end** (v7zzt).\x00', 'section 14')
i81 = s.index('81. **Let a large file-level list go at the end** (v7zzt).\x00')
e81 = s.index('\n', i81)
new_rules = (
    '\n82. **Size a table\'s columns for its widest number, which is often a small negative one** (v7zzu). Set the numbers '
    'that a column can hold at their widest, at the measured glyph widths ("−0.00720" is 44 pixels in font 1), and leave '
    'four pixels between columns and before a frame. Show fewer columns rather than narrower ones.\n'
    '83. **A line that names a study (or anything with a name) is made to fit** (v7zzu). Measure the whole line and drop '
    'parts in a fixed order, the least needed first, each part shown elsewhere; measure with the program\'s own estimate '
    'less what it undercounts (`mqTW` counts a % 2 pixels narrow).\n'
    '84. **Q, t, z and other statistics are written with a rule for their size** (v7zzu). `STRING(x, 2, d)` writes the Prime\'s own E '
    'from 1E12; a statistic that grows with what the student types gets two decimals below one million and E notation '
    'above (`mqSt`), and a number of three significant digits gets E notation from one million.\n'
    '85. **A refusal names the one rule that was broken** (v7zzu). Find which check failed, and give that check\'s sentence '
    'with the study or the field it is about; a sentence for every rule at once is long and does not say what to fix.\n'
    '86. **Check a reference\'s convention against the source before trusting its numbers** (v7zzu). A library can differ '
    'from the source in a rule (statsmodels leaves a negative τ² where the source sets 0) or in a formula (another '
    'variance of g); compare only where they agree, say where, and use the source\'s rule.\n'
    '87. **Measure a glyph before counting it** (v7zzu). A glyph that `verify/round11/glyph_widths_vc.json` lacks is '
    'measured on the Virtual Calculator with `TEXTOUT_P`\'s own return value, beside a measured glyph as a control, and its '
    'widths kept with the round (`diagnostics/MlGlyph_beta1.txt`).\n'
    '88. **A refusal reads alone** (v7zzu). A message box shows the view from which the program was started behind it, not '
    'the program\'s page, so the sentence names what it is about ("study 7 (Arbuthnot 1986)") and what was not done.')
s = s[:e81] + new_rules + s[e81:]
s = s.replace('81. **Let a large file-level list go at the end** (v7zzt).\x00', '81. **Let a large file-level list go at the end** (v7zzt).')
assert s.index('81. **Let a large') < s.index('82. **Size a table') < s.index('88. **A refusal reads alone**') < s.index('## 15 · Current fleet')

# ---------------------------------------------------------------- section 15
rep('**A seventh candidate, not one of the 36** (round 40, v7zzs, 30 Nov 2026):',
    '**An eighth candidate, not one of the 36** (round 42, v7zzu, 1 Dec 2026): **MetaLab** beta ver01 '
    '(`candidates/MetaLab_beta_ver01.txt`), a program for the second volume beyond the plan: meta-analysis. A forest plot '
    'of several studies of one question, each with its effect and 95%% CI, and the combined effect of the fixed-effect and '
    'the random-effects models (DerSimonian and Laird) with the 95%% prediction interval, Q, I² and τ²; a tap picks a '
    'study and Drop leaves it out; Model, Effect (RR, OR and RD for counts, g and MD for means), the funnel plot with '
    'Egger\'s test, a table, and One study, which works out an effect size from two means, a t, a p-value, a 2 x 2 table, a '
    'correlation or a 95%% CI; the 13 BCG trials, the 8 CBT trials with young offenders, and the student\'s own studies in '
    'D1 to D6; thirteen help pages; `ML_VALS` in Home. Its verify script: %d checks, 0 failed; the monkey: 1,000 runs, '
    '1,000 OK. Checked and toured on the Virtual Calculator; not yet run on a G1 or a G2.\n\n'
    '**A seventh candidate, not one of the 36** (round 40, v7zzs, 30 Nov 2026):' % NCHK, 'section 15')

# ---------------------------------------------------------------- section 16
rep('**FitCheck beta ver03 on the Virtual Calculator (v7zzt;',
    '**MetaLab beta ver01 on the Virtual Calculator (v7zzu; 1 Dec 2026, 9:19 to 10:26, `verify/round42/vc_record.txt`).** '
    'A draft was Checked at 9:19 ("No errors in the program") and looked at: its table ran "Frimodt-Moller 1973" into the RR '
    'column, and its funnel plot put "SE" under the title. The final file was Checked at 10:04 and collected before anything '
    'ran, then toured whole from the Program Catalog (107 captures): both sets of studies in every measure and both models, '
    'Drop and Put in, the funnel plot, the table, the refusals, the seven pages of One study, the help pages and Quit, and '
    'then `diagnostics/MlSeedC_beta1.txt` and `MlSeedM_beta1.txt` put studies into D1 to D6 for My counts, My means and My '
    'effects. Every text with a number, 427 in all, was the exact numbers\' text (424 found by tesseract, 3 read by eye). '
    'A message box showed the Program Catalog behind it, not the forest plot, and the page came back after OK; a line with '
    'I², τ² or a root sign is read in its parts, because tesseract does not read those glyphs.\n\n'
    '**FitCheck beta ver03 on the Virtual Calculator (v7zzt;', 'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
os.remove(OLD)
print('wrote %s (%d checks; tau %s); removed %s' % (NEW, NCHK, TAU, OLD))
