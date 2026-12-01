# Round 42 (1 December 2026, morning): MetaLab beta ver01

**What Roger asked.** At 5:30 Roger asked for a review of the papers he had put in Dropbox; the review gave, among its ideas, two new programs for the second volume of the Statisticles books, on forensic statistics: MetaLab, on meta-analysis, and IDLab, on the statistics of a positive identification. At 8:06 he answered: "your ideas for new programs are great—go!" MetaLab is the first of the two, an eighth program for that volume, beyond the plan, as BenfordLab (round 40) was the seventh. IDLab, from Steadman, Adams and Konigsberg (2006), whose paper Roger attached at 8:30, is the next round.

**What was done.** `candidates/MetaLab_beta_ver01.txt`, a new program written from its formulas: a forest plot of several studies of one question, with each study's effect and 95% confidence interval (CI), the combined effect of the fixed-effect model and of the random-effects model (DerSimonian and Laird), the 95% prediction interval, Q, I² and τ²; a tap picks a study and Drop leaves it out; the funnel plot with Egger's test; a table of every study; and One study, which works out an effect size from what a paper reports. Two sets of studies come with it, the 13 trials of the BCG vaccine (Colditz et al., 1994, as Viechtbauer, 2010, prints them) and the 8 randomized trials of cognitive-behavioral therapy (CBT) with young offenders (Landenberger and Lipsey, 2005, as the R package metadat holds them), and the student's own studies are read from D1 to D6. The change note, [MetaLab_beta_ver01_CHANGES.md](../../docs/changes/MetaLab_beta_ver01_CHANGES.md), says what it does, where each formula comes from, and what to look at first on a calculator.

**What the Virtual Calculator showed.** A draft's table ran a trial's name into the next column, and its funnel plot put "SE" under the title; the verify script's checks then found nine more, most of them at the widest values that a student can give (the change note lists them), and the final file's tour showed every number right: 427 texts with a number on 107 captures, each the exact numbers' text. It also showed that a message box has the Program Catalog behind it, not the program's page, as BenfordLab's and RegressLab's boxes had; and a glyph probe measured τ, which the fleet's table of glyph widths did not have.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/MetaLab_beta_ver01.txt`, `../../candidates/MetaLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (made by `verify/round25/make_checked_zip.py`). |
| `MetaLab_template.txt`, `make_metalab.py` | the program without its two sets of studies, and the build that writes them in from `data_r42.json` (`--check` says whether the program is exactly what it writes). |
| `data_r42.py`, `data_r42.json`, `data_r42_output.txt` | the two sets of studies read from the R package metadat 1.6-0's own data files (their checksum checked), with ten checks against what Viechtbauer (2010) prints: every count, every trial's log RR and its variance, and his results. |
| `source_numbers.json` | for each source (Viechtbauer, 2010; Wilson, 2017; Higgins et al., 2003; Higgins, Thompson and Spiegelhalter, 2009; Egger et al., 1997; Sterne et al., 2011; Altman and Bland, 2011; Christmann, 2009), the numbers and the short quotations, each under 15 words, that the help pages and the comments rest on. |
| `meta_ref.py` | MetaLab's numbers worked again in Python with no code of the program's: each study's effect and variance, both models, Q and its p-value (mpmath's incomplete gamma function), I², τ², the prediction interval, Egger's test, the pages of One study, and the program's rules for writing a number. |
| `meta12.py` | a model of the Prime's 12 digits (round 40's `digits12.py`), each step in MetaLab's order, in which every text of the forest plot and the table is the exact numbers' text. |
| `../verify_MetaLab_beta_ver01.py`, `..._output.txt` | the verify script and its output (S, the source; A, the arithmetic; B, every key, tap, form, refusal and menu; D, the layout; Z, the checked file). |
| `../monkey_MetaLab_beta_ver01_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py --lists`, with random lists in D1 and D2). |
| `monkey_labels_MetaLab.py`, `monkey_labels_MetaLab_output.txt` | MetaLab's labels under random use on the final file. |
| `reach_MetaLab_output.txt` | how many of the monkey's sessions reached each page (`tools/monkey_reach_v1.py`): the seven pages of One study 0 to 2 times in 300. |
| `directed_r42.py`, `directed/`, `directed_r42_output.txt` | the directed monkey runs: sessions that start on each page of One study, and on the student's counts and effects, and then take the monkey's random keys (`tools/monkey_directed_v1.py`). |
| `gate_MetaLab_beta_ver01.txt` | the gate's lines on the final file: PASS (the kit's lint 0 errors; its parser stops at `EXPORT ML_VALS;`, its known limit). |
| `make_mlseed.py`, `../../diagnostics/MlSeedC_beta1.txt`, `../../diagnostics/MlSeedM_beta1.txt`, `../../diagnostics/MlGlyph_beta1.txt` | three diagnostics, not Statisticles: four tables of counts into D1 to D4 (with D5 and D6 emptied), three studies of means into D1 to D6, and a probe that returns `TEXTOUT_P`'s own width of τ. |
| `glyph_widths_r42.json` | τ's widths as the probe returned them on the Virtual Calculator, 5, 5 and 6 pixels in fonts 1, 2 and 3, read by the verify script beside round 11's table. |
| `vc_MetaLab.py`, `vc/`, `vc_tour_log.txt`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator, ten stages and the probe: its captures, its log, and the record of what was seen on both files. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a number of the tour's captures beside the text that the exact numbers give for that page. |
| `vc_draft_file/` | the two captures of the draft that showed its faults. |
| `make_ll_v7zzu.py` | Lessons Learned v7zzu from v7zzt, by exact replacements. |
| `make_docs_r42.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, from these records. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzu has each)

- **A table's columns for the widest number, which is a small negative one** (rule 82). The table's numbers were 38 pixels apart, and "−0.00720", which the BCG trials' RD gives, is 44; two columns of weights left no room, so the table now shows the weight of the model in use.
- **A line that names a study is made to fit** (rule 83). The picked study's line could take 345 pixels; it now names the study by its number alone, then leaves out the weight, then the note that 0.5 was added, measured by `mqTW`, which counts the % of the weight 2 pixels narrow, so the test is 306.
- **A statistic can reach the size at which `STRING` writes its own E** (rule 84). Q reached 4.92E14 for studies at the widest values, and `STRING` wrote "4.92ᴇ14"; `mqSt` writes two decimals below one million and E notation above.
- **A refusal names the one rule that was broken** (rule 85). The student's lists were refused in a sentence of seven lines that named every rule; one sentence for each rule is shorter and says what to fix.
- **A reference's own convention is checked against the source** (rule 86). statsmodels' `combine_effects` gives a negative τ² where the source sets it to 0, and its `effectsize_smd` has another variance of g; each was compared only where it agrees with the sources, and the verify script says where.
- **A glyph that the table of widths lacks is measured before it is counted** (rule 87). τ was not among round 11's 132 glyphs; a probe of a few lines returned its widths, with a measured glyph beside it as a control.
- **A message box shows the view from which the program was started** (§16). The Program Catalog stands behind the box, not the program's page, on the Virtual Calculator; the page comes back after OK.

Not run on a G1 or a G2.
