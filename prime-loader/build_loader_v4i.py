#!/usr/bin/env python3
"""build_loader_v4i.py -- assembles PrimeLoader_v4i.html: the page template, the loader's core, the Data Loader's core
(for its zip writer), the USB core, the book's volumes and Samples, and every program file from a starter pack,
embedded so the page works offline.

    python3 build_loader_v4i.py PACK.zip [OUT.html] [--kit PATH]
v4i (31 Dec 2026, round 153): v4h's page built from starter pack v61, in which CICatcher has a new version: the level is
the method's batting average, and its line in the list of programs asks "how many capture the true value?"
(verify/round153/make_round153.py).
v4h (31 Dec 2026, round 152): v4g's page, from the same starter pack v60, with bigger and brighter Back and Home
buttons (tools/back_home_v2.html); verify/round152/make_round152.py.
v4g (30 Dec 2026, round 151): v4f's page, from the same starter pack v60, with the disclaimer of tools/disclaimer_v1.txt at
its foot (verify/round151/make_round151.py).
v4f (30 Dec 2026, round 150): v4e's page built from starter pack v60, in which the lists on the programs' screens have a
comma before their last "and" or "or"; the page's own lists have it too, and the page has a Back button and a Home
button (verify/round150/make_round150.py).
v4e (29 Dec 2026, round 148): v4d's page built from starter pack v59, in which every program and every Math Lab has a
new version (every instruction on a screen is a whole sentence; verify/round148/make_v4e.py).
v4d (29 Dec 2026, round 146): v4c's page built from starter pack v58, in which Norm3 has a new version: the first line of
its Help says "Light red" (verify/round146/make_v4d.py).
v4c (29 Dec 2026, round 145): v4b's page, from the same starter pack v57, with the icon of the Statisticles.  The 32-pixel
one is written into the page (__ICON32__, from icons/favicon-32.png), because the page must also work as one downloaded
file; index.html and the line for an iPhone or iPad name files of icons/ (verify/round145/make_icons_on_pages.py).
v4b (28 Dec 2026, night, round 144): v4a's page built from starter pack v57, without DisparityLab, which went back to
candidates/ (Roger: "Take DisparityLab out").  The Population is 71 (verify/round144/make_v4b.py).
v4a (28 Dec 2026, round 143): v3z's page built from starter pack v56, which holds seven more programs, the seven
that were candidates until this round: BetaDistLab in Volume IV, and BloodLab, DamagesLab, DisparityLab,
EyewitnessLab, JuryLab and MatchLab in Volume III.  The Population is 72 (verify/round143/make_v4a.py).
v3z (28 Dec 2026, round 142): v3y's page built from starter pack v55, in which Norm3, EpiStats and AnovaLab have a
new version (the warning on a call from Home; AnovaLab's first activity; verify/round142/make_v3z.py).
v3y (25 Dec 2026, round 141): v3x's page built from starter pack v54, in which all 65 programs have a new version
(the same warning on every first screen; verify/round141/make_v3y.py).
v3x (23 Dec 2026, round 139): v3w's page built from starter pack v53, with one more program, PhotoGramLab, in
Volume III and in its first Sample (verify/round139/make_v3x.py).
v3w (23 Dec 2026, round 138): v3v's page built from starter pack v52, with the five programs of round 138
(verify/round138/make_v3w.py).
v3v (23 Dec 2026, round 136): v3u's page built from starter pack v51, with the 27 programs of round 135
(verify/round136/make_v3v.py).
v3u (23 Dec 2026, round 134): v3t's page built from starter pack v50, with the programs and Math Labs of round
133 (verify/round134/make_v3u.py).
v3t (23 Dec 2026, round 130): v3s's page built from starter pack v49, with the programs and Math Labs of rounds
127 and 129 (verify/round130/make_v3t.py).
v3s (22 Dec 2026, round 128): v3r's page built from starter pack v48, with every program and Math Lab in its
version of 22 December 2026.  Volume III goes in two Samples by topic (LATER_SAMPLES), because its programs that
travel together grew past the limit for a Sample; and LAB_VERSION is read from each Math Lab's own version line
(verify/round128/make_v3s.py).
v3r (21 Dec 2026, round 101): v3q's page with six Math Labs whose screens say "probability" and "proportion"
where they said "chance" and "share": EuclidLab_Claude, PerfectNumberLab_Claude, PiDigitsLab_Claude and
PrimeRaceLab_Claude 1.01, FirstDigitLab_Claude and LogicLab_Claude 1.02 (LAB_VERSION; verify/round101/make_v3r.py).
v3q (21 Dec 2026, round 100): v3p's page built from starter pack v47, in which EpiStats is beta ver03, DNAMixLR
beta ver04 and BurrLab beta ver03 (the labels of their forms, whole; verify/round100/make_v3q.py).
v3p (20 Dec 2026, round 99): v3o's page built from starter pack v46, in which Norm3 and TTestLabG are beta ver02
(the usability check; verify/round99/make_v3p.py).
v3o (20 Dec 2026, round 98): v3n's page with the Math Lab FirstDigitLab_Claude 1.01 in place of BenfordLab_Claude,
whose old name is its older name (LAB_RENAMED: older, olderfiles, oldercable, and CAT.renamed), so the Virtual
Calculator's load and the cable take an old copy off, and the steps done by hand name it (verify/round98/make_v3o.py).
v3n (20 Dec 2026, round 97): v3m's page with RENAMED in the catalog (CAT.renamed), so that Firefox's unpacking
steps and the Connectivity Kit's steps name a renamed program's old names too (Codex's review of #113;
verify/round97/make_v3n.py).
v3m (20 Dec 2026, round 96): v3l's page built from starter pack v45, in which DataLoad is beta ver02, with the
Data Loader v11 (verify/round96/make_v3m.py).
v3l (20 Dec 2026, round 95): v3k's page built from starter pack v44, in which ExhibitLab beta ver01 is DrugSampLab
beta ver02; RENAMED puts ExhibitLab's and SeizureLab's names into DrugSampLab's older names (verify/round95/make_v3l.py).
v3k (19 Dec 2026, round 93): v3j's page built from starter pack v43, in which ErrorRate is beta ver03; nothing
else changed (verify/round93/make_v3k.py).
v3j (18 Dec 2026): THE MATH LABS.  The page also carries the twelve Math Labs of math-theory-claude/ (ten unsolved
problems of number theory and computing, the Collatz problem, and LogicLab, added 19 Dec 2026), which are not Statisticles and not in the starter
pack.  Their files are in math-theory-claude/MathLabs_hpprgm.zip (the repository keeps no loose .hpprgm, by its
.gitignore, as the starter pack keeps its files in a zip), <Name>.hpprgm, each written by hp-prime-kit from <Name>.txt, Checked on
the Virtual Calculator (18 and 19 Dec 2026: "No errors in the program" for all twelve) and copied back, so each carries the
calculator's compiled block.  The build stops unless each file's source is its .txt character for character and the
block is there.  The page offers them as one box under "More choices" (LABS below; the catalog's labs and
labs_checked), all twelve together, like the bonus: never in the Population, a Sample or the ticked list, and never
taken off a calculator.  ?labs=1 opens the page with that box ticked and no Statisticles chosen (the Math Labs page
links there).  Built from starter pack v42 as v3i was.
v3i (15 Dec 2026, round 88): for starter pack v42, in which CentralLimit is an ordinary program, beta ver05, and no
longer an app: its file is CentralLimit_beta_ver05.hpprgm, and it travels by the cable like the others.  Every program
gains two lists in the catalog: olderfiles, the file or folder names of its older copies (CentralLimit's, up to beta
ver04, are the app's folders, .hpappdir: APP_UNTIL), which the Virtual Calculator's load moves into the backup, and
oldercable, the names of its older copies that were programs, which the cable asks a calculator to take off
(CentralLimit's: none, because what a program delete does to an app of that name has not been tried).
(verify/round88/make_v3i.py)
v3h (14 Dec 2026, round 87): for starter pack v41, in which TestChooser is beta ver02; the Samples are the book's four
volumes (VOLUMES), Volume I in three Samples in the order of a typical course (VOLUME_I_SAMPLES), in place of the
old draft's chapters; and five descriptions in the book's words (verify/round87/make_v3h.py).
v3g (14 Dec 2026, round 86): v3f's build, for starter pack v40, in which CentralLimit is beta ver04
(verify/round86/make_v3g.py).
v3f (14 Dec 2026, round 85): v3e's build, for starter pack v39, in which CentralLimit is beta ver03
(verify/round85/make_v3f.py).
v3e (13 Dec 2026, round 81): v3d's build, for starter pack v38, in which 48 programs have the next version, with the book's
words on their screens (verify/round81/make_v3e.py).
v3d (9 Dec 2026, round 79): v3c's build, for starter pack v37, whose FinanceLab is beta ver11 (verify/round79/make_v3d.py).
v3c (9 Dec 2026, round 76): v3b's build for the template's v3c, which no longer tells a reader to tap a program's name in
order to run it (a tap opens the program's text), and for the Data Loader's v10 (verify/round76/make_round76.py).
v3b (9 Dec 2026, round 73): v3a with TTestLabG in Chapter 15 (CHAPTERS), so that Sample 5 carries it, because the
book's Chapter I.15 has the student run Welch's t-test in TTestLabG (Roger: "I agree, please add it, good job";
verify/round73/make_v3b.py).
v3a (8 Dec 2026, round 72): built from starter pack v35, which holds the 28 candidates beside the 36 programs of
before, so the Population is 64 (Roger, 8 Dec 2026: "OH I think I want them all to go in").  The six games join the
Samples for the chapters where the book uses them (CHAPTERS), the programs of the book's Sections II, III and IV
make Samples of their own after Advanced 3 (SECTIONS), and a program of more than 250,000 characters goes in a
Sample by itself (ALONE_AT): EpiStats as before, and now FDAES and FinanceLab (verify/round72/make_v3a.py).
v2z (1 Dec 2026, round 41): v2y's page, word for word, built from starter pack v34, whose FitCheck is beta ver03 (a
lineup of plots on its normality pages).  Its older names are three, the plain name, _beta_ver01 and _beta_ver02, which
_label() below gives (verify/round41/make_v2z.py).
v2y (30 Nov 2026, round 39): v2x's page, word for word, built from starter pack v33, whose BayesTree, BurrLab, FitCheck
and TrendTest are beta ver02: the line that each returns to the Program Catalog's box fits in its five lines.  Their
older names are two each, the plain name and _beta_ver01, which _label() below gives (verify/round39/make_v2y.py).
v2x (29 Nov 2026, round 31): v2w's page, word for word, with the chapter lists of the book.  CHAPTERS was the
Companion Guide's chapter plan of 31 Oct 2026, and the book's chapters have changed since: FitCheck was in no Sample
for Chapters 3, 5 and 6, which describe it; TTestLab and StudRange, which Chapters 9, 11 and 14 name, were "programs of
no chapter" and so in Advanced 3; and the tags of the list to tick differed from the book's table for 11 programs.
Now CHAPTERS is the column "In this book" of the book's table (Draft 142), ADVANCED is the 14 Statisticles of the
book's Appendix A, a Sample for chapters holds what its chapters name less the advanced ones, the build stops if a
program is named neither by a chapter nor as advanced, and the limit for a Sample is 1,500,000 characters (Roger,
29 Nov 2026, 16:26: "Then lets use a hard limit of 1.5 million for safety"; verify/round31/make_v2x.py).
v2w (29 Nov 2026, round 30): v2v's page, word for word, built from starter pack v32, which holds five programs more:
OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, the advanced Statisticles of rounds 24 to 28, which round 30
took from candidates/ into programs/ (Roger, 29 Nov 2026, 13:17: "Book and Loader now").  So the Population is 36.
They are in PROGRAMS below; no chapter of CHAPTERS names them, so the build deals them into Advanced 2 and Advanced 3
with the other advanced programs (7 and 8 programs now), and CHAPTERS no longer names SampleLab and DescribeLab as
still to come (verify/round30/make_v2w.py).
v2v (29 Nov 2026, round 29): v2u's page, word for word, built from starter pack v31, whose AgreeLab, BiNorm3D, DNAMixLR
and PowerViz are beta ver02, each with its message boxes in five lines or fewer.  They are the first programs with a
version before them, so their older names are two, the plain name and _beta_ver01, which _label() below has given
since v2u (verify/round29/make_v2v.py).
v2u (28 Nov 2026, round 23): THE LABEL.  A program's file is programs/<Name>_beta_verNN.txt, and <Name>_beta_verNN is
its name on the calculator: the name of its file in the pack (starter pack v30, tools/make_starter_pack_v7.py), the
name the cable sends and the name the Program Catalog shows (Roger, 28 Nov 2026: "show the _beta label in the catalog
so they know what they've got").  The catalog gains two things for each program, the app and the bonus: calc, that
name, and older, the names an older copy may have on a calculator (the plain name, and each earlier label), which the
page takes off or moves to the backup when the new one goes on, because a new version no longer replaces the old one
by itself.  The keys of the catalog stay the book's names.  verify/round23/make_loader_r23.py made this file.
v2t (28 Nov 2026, round 22): v2s's page with the Virtual Calculator's button named as it reads, "Load onto the
Virtual Calculator", in the seven places that said "Load" (a sentence of step 3, the fold under it and its first
sentence, two sentences of the help's answer about a program that is gone, and two error messages), as the book's
Draft 134 names it; built from starter pack v29 as before, with the Data Loader's v8 link (verify/round22/make_round22.py).
v2s (28 Nov 2026, round 21): v2r's page, word for word, built from starter pack v29, whose TTestLab beta 1n and
TTestLabG beta 1k work every number of steps 2 and 4 out from the numbers shown before it, so that each step checks
on a calculator (the book's read-through of its Draft 127, item A10; verify/round21/make_v2s.py).
v2r (27 Nov 2026, round 20): v2q's page, word for word, built from starter pack v28, whose DataLoad beta 1i asks
whether the columns are pairs or separate groups when it loads two or more columns and a blank cell stands above a
value in any of them (beta 1h left each blank out of its own column, and paired columns slid out of step).  The
Data Loader's link is its v7 page, found by the build as before (verify/round20/make_v2r.py).
v2q (26 Nov 2026, evening): no Appendix G.  The book's Draft 106 (the refocus) has no Appendix G, so the bonus's box
says what Sudoku is, "a Sudoku puzzle game that keeps a record of the games you finish" (v2p: "a Sudoku puzzle game,
the book's Appendix G"), and the page is built from starter pack v27, whose read-me drops the same words.  Every
other word and step is v2p's (verify/refocus_d106/make_v2q_v1.py).
v2p (26 Nov 2026): the bonus.  Starter pack v26 (tools/make_starter_pack_v5.py) carries Sudoku beta 2a, the book's
just-for-fun program (Appendix G), in a folder of its own, "Bonus (optional)", checked on the Virtual Calculator.
The page offers it under "More choices" as a box of its own (BONUS below; Roger, 26 Nov 2026, chose the Loader's
"More choices" for it, with the 31 Statisticles staying the Population): ticked, it goes onto the calculator with
whatever else is chosen, by the cable as a program goes (its source, verified), and on the Virtual Calculator as a
file; it is in no Sample and not in the Population, and the page never takes it off a calculator.  Its source in
the pack must be extras/sudoku/Sudoku_*.txt character for character, as a program's must be programs/'s.
v2o (23 Nov 2026): v2n's page, word for word, built from starter pack v25, whose StatDist v2.7p and EpiStats v1.7o carry
round 19 (verify/round19/README.md): StatDist's Formula page asks the CAS only with parameters that keep it quick, and
EpiStats' stratified rates grid takes a person-time of 0, or from 1 to 100,000.  The template is v2n's with its name
changed; the same loader core and usb/prime_usb_v3d.js.  Not sent to a calculator.
v2n (22 Nov 2026): v2m's page, word for word, built from starter pack v24, whose 31 programs carry round 18: each sets
the book's four Home settings when it starts and leaves them set (Digit Grouping 123,456.789, Number Format Standard,
Radians, Textbook entry), and NormExplorer and StudRange have the pragma line (verify/round18/README.md).  The template
is v2m's with its name changed; the same loader core and usb/prime_usb_v3d.js.  Not sent to a calculator.
v2m (21 Nov 2026): the template's v2m, accessibility only (the template's first comment says what): deeper orange and
green for text, a role and the page's own name for the log's box, and one heading's level.  The same pack, the same
groups, the same cable code (prime_usb_v3d.js), and not a word that a student reads is different.
v2h (18 Nov 2026, 17:45): the template's v2h, and EpiStats in a group of its own (ALONE, below): sent to the author's
G1 with two programs behind it, it would not run and the calculator reset; sent alone, it ran (Roger, 17:01 and 17:30).
prime_usb_v3d.js rests the calculator after each program.
v2g (18 Nov 2026, 16:50): the template's v2g: groups of chapters for a real HP Prime (CHAPTER_GROUPS below, and the
advanced programs dealt into three), which the cable sends after taking the book's other programs off; the Virtual
Calculator takes all the programs with nothing to choose.  prime_usb_v3d.js.
v2f (18 Nov 2026, 15:40): the template's v2f, the cable for every student (the G2 and G1 logs of 18 Nov).  It went to the author's PC
at 15:59 and wrote the logs of 16:04 and 16:11, and was never published.
v2e (18 Nov 2026, 12:30): the template's v2e, which tells a student in Firefox or Safari with a real HP Prime
that Chrome or Edge can send the programs down the cable.  The same pack and cable code.
v2d (18 Nov 2026, 04:20 to 04:35): the page template's v2d, in which the two ways are "1) The Statisticles way" and
"2) The official HP way: the Connectivity Kit" and the sentence under the step's title is Roger's, without its "and we
have tested it" until that is so (Roger: "the testing claim is not valid yet").  The same pack and cable code.
v2c (18 Nov 2026): the page template's v2c, which names the step that offers the cable and the Connectivity Kit as Roger
named it ("Two ways to load Statisticles onto a physical Prime G1 or G2 calculator") and the two ways as the first and
the second.  The same pack (v23) and the same usb/prime_usb_v3d.js.
v2b (17 Nov 2026, late): the page template's v2b and usb/prime_usb_v3d.js, on starter pack v23 as before (no program
changed).  That evening the author's G2 and his G1 took test programs of every size down their cables by one route
(usb/logs/); v2b's cable panel sends the chosen programs by that route and reads each back.  It shows only at the
test address (?usb=1) until a real chapter has loaded on a calculator, and there it stands above the Connectivity
Kit's steps, which are kept whole (Roger: "maybe we shoould keep the instructions for the COnnectivity Kit as a
backup").  The catalog now names the page's version, for the cable's log.
v2a (17 Nov 2026, night): the page template's v2a and the loader core's v3, on starter pack v23 as before.  Roger,
after the review: "i'm thinking we need to make this process as simple as is possible", then "How about let the
student choose?--1) put all the programs on the Virtual Calculator at once or 2) I'll choose which Chapter to load, one
at a time", then "we do need to make some sort of very simple loader ... to get the programs on a physical
calcuator".  The page asks two things and has one button: which calculator (the Virtual Calculator, or a real HP
Prime), and which programs (all of them, or one chapter).  All the programs are ADDED to what is on the calculator;
one chapter leaves the calculator with that chapter's programs and TestChooser, the book's other programs moved to
the backup, and a program of the student's own is never moved (loader_core_v3.js, planBook).  For a real HP Prime the
same choice downloads as one zip, with HP's Connectivity Kit steps in the page's main line.
  The build now also (a) finds where each program's source lies inside its .hpprgm (hp-prime-kit's reader), checks
that source against programs/ character for character, and writes the two offsets into the catalog, and (b) embeds
usb/prime_usb_v1.js.  Both serve sending a program straight down the USB cable, which the page shows only at its
test address (?usb=1) until it has been proved on a calculator: usb/README.md.
v1v (17 Nov 2026, the review "they must be bullet proof and as simple as possible"): the page template's v1d and the
loader core's v2, on starter pack v23 as before (no program changed).  A data file loaded on its own is ADDED, with
DataLoad, and the programs on the calculator stay (v1u moved every program to the backup and left the student with
data and no DataLoad); DataLoad goes on with any data, whatever chapter is picked; a data file is opened and checked
before it is taken; the student's own M1 wins over the sample data set; a phone, a computer that is not Windows and
a browser too old to unpack the programs each get a plain notice at the top.  The Data Loader's core is its v2 (the
zip writer is unchanged).
v1u (17 Nov 2026): starter pack v23, whose sixteen programs changed by round 17 carry their new versions.  Round 17
changed words on their screens only, to the book's house form for a statistic's letter ("F-test", "df = (n - 1)",
"p-value"): AgreeLab beta 1i, AnovaLab beta 1j, CICatcher beta 2m, EpiStats v1.7m, ExhibitLab beta 1i, FitCheck beta 1j,
PowerViz v2.5t, RankLab beta 1k, ResampLab beta 1j, ScatterLab beta 2m, StudRange beta 15n, TDist3D beta 1b, TTestLab
beta 1l, TTestLabG beta 1i, TestChooser beta 2h and TrendTest beta 3n.  The script is v1t's but for these lines and its
own name; the page template is v1c's, unchanged.
v1t (15 Nov 2026, night): starter pack v22, whose nine programs changed by round 16 carry their new versions: AnovaLab
beta 1i (Dunnett's test of every group against a control), RankLab beta 1j (Page's L for an ordered trend, and the runs
test), FitCheck beta 1i (Dixon's outlier test), CICatcher beta 2l (tolerance intervals), BiNorm3D beta 1g (a target view
with the circular error probable), and StatDist v2.7n, AgreeLab beta 1h, RiskLab beta 1h and BurrLab beta 1r, whose
headers say what was done with the programs they stand beside.  The script is v1s's but for these lines and its own
name; the page template is v1c's, unchanged.
v1s (15 Nov 2026): starter pack v21, whose seven programs changed by round 15 carry their new versions: ScatterLab
beta 2l (a 95% interval for the population's correlation on the Inference page), FitCheck beta 1h (a standard error
beside the skewness and the kurtosis), and RankLab beta 1i, AnovaLab beta 1h, ResampLab beta 1i, ExhibitLab beta 1h and
SurvLab beta 1g, whose credits say what was done with the TI-83/84 programs they follow.  The script is v1r's but for
these lines and its own name; the page template is v1c's, unchanged.
v1r (14 Nov 2026, night): starter pack v20, whose TTestLab beta 1k and TTestLabG beta 1h (round 14, part 2) add the
one-sample t-test and the one- and two-proportion z-tests.  Chapter 9 now lists TTestLabG, and its "Coming: one-sample
t in TTestLabG" is gone.  Each program's version is now read from the repository's programs/ folder when the page is
built: v1q's table still named an older version for 14 of the 31 programs (in the page's data, not on the page).
v1q (14 Nov 2026): starter pack v19, whose CICatcher beta 2k and ScatterLab beta 2k (round 14) carry the help-page
wording fix and the slope's test, the two bands and Anscombe's quartet; nothing else differs from v1p.
v1p (13 Nov 2026): starter pack v18, whose ChiTable beta 3m (round 13) gives the exact test for its 2 x 3 and 3 x 2
tables.  The catalog names that version.  The page template is v1c's, unchanged.

v1o (13 Nov 2026): starter pack v17, whose twelve programs changed by round 12 (help-page fixes from the book's
pre-submission read: AnovaLab, BayesTree, CICatcher, DataLoad, EpiStats, FitCheck, PowerViz, RankLab, RiskLab, SampDist,
StatDist, TTestLab) carry their new versions.  The catalog names those versions.  The page template is v1c's, unchanged.

v1n (9 Nov 2026): starter pack v16, whose 31 programs carry round 11: the help pages in plain words, each changed
page laid out again at the calculator's own glyph widths (GlyphProbe_v1 on the Virtual Calculator), so nothing is cut; a page that no
longer fitted became two (AnovaLab, ChiTable, PowerViz, ErrorRate, StudRange, BayesTree and BurrLab have more help
pages).  The catalog names those versions.  The page template is v1c's, unchanged.

v1m (7 Nov 2026, night): starter pack v15, with a 31st program, TDist3D beta 1 (Student's t as a surface turned
with a finger: every t curve at once, a red slice with its critical value and tail chance, a Curves view; offered
with Chapters 9 and 11), and BurrLab beta 1p (the Family map's border drawn as four lines, not a one-colour RECT_P
that filled it dark gray on the G1; deeper tints; the tail shades opaque).  The catalog names those versions and the
EVERYTHING card counts 31.  The page template is v1c's, unchanged.

v1l (5 Nov 2026): starter pack v14, whose 30 programs carry round 9: one header on every help page, "<Name> help
n/N: <Topic>", American spelling on screen, and "Roger D. Metcalf"; and round 10 of the same day: 19 of them
refuse a typed value that no real problem needs (a mean or x from -10,000 to 10,000; an SD, a df or a rate at most 1,000;
a typed sample size at most 10,000), with a sentence that gives the range.  The catalog names those versions.  The page
template is v1c's, unchanged.

v1k (4 Nov 2026, night): starter pack v13, whose 18 changed programs carry round 8: the monkey test's 1,000
runs on every program that had not had them (every form field a real number only; a D list holding a number of
more than 50 digits left out or refused with a sentence; AnovaLab's s and sigma0 from 1E-50 to 1E50; DataLoad's
SD that cannot overflow), and "t test" written "t-test" on every screen (AnovaLab, FitCheck, StudRange, PowerViz
v2.5o, TTestLab beta 1f, TTestLabG beta 1d, TestChooser beta 2e); and SeizureLab is now ExhibitLab.  The catalog
names those versions, says
"t-tests", Chapter 11 is "t-Tests: Two Samples" and Chapter 1 "Data, Sampling, and Study Design"
(the Oxford comma), as in the book.  The page template is v1c's, unchanged.

v1j (4 Nov 2026): starter pack v12, whose 5 changed programs carry round 7: TTestLab beta 1e and TTestLabG beta 1c
name the flowchart's go-ahead key Run, not OK (on the Prime's own screens OK closes the screen); EpiStats v1.7h
passes its first monkey test (every form field a real number only, sample sizes and incidence rates that cannot
underflow or overflow, layouts that fit) and names its own version; ChiTable beta 3i's party table is GSS 2000;
ErrorRate beta 1g's help says it has run on the Virtual Calculator.  The catalog names those versions.  The page
template is v1c's, unchanged.

v1i (2 Nov 2026, night): starter pack v11, whose 11 changed programs carry round 6: what a student types is
kept to sensible ranges, and refused with a sentence outside them (alpha from 0.001 to 0.2 everywhere; StudRange's
k, df and m; DNAMixLR's yes/no answers and allele names; EpiStats' and TrendTest's counts), and every menu item
fits its box; BurrLab beta 1l draws a y-axis on every plot page.  The catalog names those versions.  The page
template is v1c's, unchanged.

v1h (2 Nov 2026, night): starter pack v10, whose 30 programs carry round 5: every number of 1,000 or more on
the screen shows its commas (12,345.678; never after the decimal point, never in a year, never in text the CAS
reads), and AgreeLab and ResampLab draw d-bar.  The catalog names those versions.  The page template is v1c's,
unchanged.

v1g (2 Nov 2026): starter pack v9, whose PowerViz v2.5l, ScatterLab beta 2f, ChiTable beta 3f and GaltonBoard beta
3f carry the monkey test's fourth round (every form field takes a real number only; numbers the program cannot draw
are refused with a sentence; labels that never cut a number; GaltonBoard's board holds 5,000 balls).  The catalog
names those versions.  The page template is v1c's, unchanged.

v1f (1 Nov 2026, night): starter pack v8, whose CICatcher beta 2e, Norm3 v2.4d, NormExplorer beta 42e and StatDist
v2.7h carry the monkey test's third round (every form field takes a real number only; numbers the program cannot
draw are refused with a sentence; StatDist's limits family by family) and what testing them on the Virtual Calculator
found.  The catalog names those versions.  The page template is v1c's, unchanged.

v1e (1 Nov 2026, evening): starter pack v7, whose SampDist v2.3e and BayesTree beta 8f carry the monkey test's fixes
(every form field takes a real number only; numbers the program cannot draw or use are refused with a sentence) and
what testing them on the Virtual Calculator found.  The catalog names those versions.  The page template is v1c's,
unchanged.

v1d (1 Nov 2026): starter pack v6, whose TTestLab beta 1c and TTestLabG beta 1a carry the monkey test's fixes
(every form field takes a real number only; a number with more than 50 digits, or a typed N over 1,000,000, is
refused with a sentence).  The catalog names those versions.  The page template is v1c's, unchanged.

v1c (1 Nov 2026): the repository is published on GitHub Pages (SITE below), so the book can link to the page.  The
build also writes index.html beside the page, which sends a browser on to the current version: the fixed address
SITE + 'prime-loader/' always opens the newest page, and only this file changes when the version does.  The Data
Loader link is the web address of the newest data-loader/DataLoader_v*.html.

v1b (1 Nov 2026): the template's v1b (plain-language explanations at every step; Firefox and Safari get their own
route: one zip, named for the chapter, unpacked with Windows' Extract All into the calculator's folder; a "Something
not working?" section).  The build itself is v1a's.

v1a (1 Nov 2026): knows whether the pack's files are CHECKED (carry the Virtual Calculator's compiled block, so they
run with no Check: measured that morning, see starter-pack v5).  It finds each program's source record with
hp-prime-kit (--kit, else $HPKIT, else /tmp/kit/hp-prime-kit-HEAD) and calls a file checked when anything sits
between the 152-byte header and the source (the kit's has_compiled_block).  The page then tells students to tap a
program and Run, with the Check step only as a fallback.  A pack with any unchecked program keeps the Check step.

Roger Metcalf & Claude, 1 Nov 2026.  The chapters follow the Universal Companion Guide's Chapter Plan (its survey
table, 31 Oct 2026): for each chapter, the programs that exist now.  Chapters whose program is still to be written say
so.  The program files are taken byte for byte from the pack's "Copy these into Prime" folder and its sample matrix;
the build stops if any program the catalog names is missing from the pack, or if the pack holds one it does not name.
"""
import base64, io, json, os, sys, zipfile, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[1:]
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
if '--kit' in argv:
    i = argv.index('--kit'); KIT = argv[i + 1]; del argv[i:i + 2]
PACK = argv[0]
OUT = argv[1] if len(argv) > 1 else os.path.join(HERE, 'PrimeLoader_v4i.html')
SITE = 'https://metcalfdds.github.io/hp-prime-statistics/'
sys.path.insert(0, KIT)
from hpkit import program as kitprog            # hp-prime-kit (MIT, JordiRigau/hp-prime-kit)

# name: (file or app folder, version, what it does in a student's words, the name to type in Home)
PROGRAMS = {
  'AgreeLab':     ('AgreeLab.hpprgm', 'beta 1g', 'Examiner agreement: kappa and its cousins', 'AgreeLab'),
  'AnovaLab':     ('AnovaLab.hpprgm', 'beta 1f', 'ANOVA: one-way and two-way, and tests for variances', 'AnovaLab'),
  'BayesLab':     ('BayesLab.hpprgm', 'beta ver01', 'A prior, the data, and the posterior: Bayes for a proportion or a mean', 'BayesLab'),
  'BayesTree':    ('BayesTree.hpprgm', 'beta 8j', 'Bayes as a tree of 1,000 people: slide the prevalence', 'BayesTree'),
  'BiNorm3D':     ('BiNorm3D.hpprgm', 'beta 1f', 'Correlation in 3-D: rotate the bivariate normal on the touch screen', 'BiNorm3D'),
  'BurrLab':      ('BurrLab.hpprgm', 'beta 1q', 'A model for long right tails (Burr XII)', 'BurrLab'),
  'CICatcher':    ('CICatcher.hpprgm', 'beta 2i', 'Fifty confidence intervals: how many capture the true value?', 'CICatcher'),
  'CentralLimit': ('CentralLimit.hpprgm', 'beta 3g', 'The central limit theorem, one sample at a time', 'CentralLimit'),      # v3i: a program
  'ChiTable':     ('ChiTable.hpprgm', 'beta 3m', 'Chi-square for a two-way table: drag the bars', 'ChiTable'),
  'DNAMixLR':     ('DNAMixLR.hpprgm', 'beta 3j', 'Likelihood ratios for DNA mixtures', 'DNAMixLR'),
  'DataLoad':     ('DataLoad.hpprgm', 'beta 1f', 'Puts a data file into the Statistics lists, with box plots', 'DATALOAD'),
  'DescribeLab':  ('DescribeLab.hpprgm', 'beta ver01', 'Grouped data: frequency tables, histograms, and the ogive', 'DescribeLab'),
  'EpiStats':     ('EpiStats.hpprgm', 'v1.7k', 'Epidemiology: 2 x 2 tables, risk, and odds', 'EpiStats'),
  'ErrorRate':    ('ErrorRate.hpprgm', 'beta 1j', 'Error rates from proficiency tests', 'ErrorRate'),
  'FitCheck':     ('FitCheck.hpprgm', 'beta 1f', 'Goodness of fit: does the data match the model?', 'FitCheck'),
  'GaltonBoard':  ('GaltonBoard.hpprgm', 'beta 3i', 'Pour balls through pegs: the binomial becomes normal', 'GaltonBoard'),
  'Norm3':        ('Norm3.hpprgm', 'v2.4g', 'Drag x and watch the normal area', 'Norm3'),
  'NormExplorer': ('NormExplorer.hpprgm', 'beta 42j', 'The normal curve: areas, z-scores, your own data', 'NormExp'),
  'OCLab':        ('OCLab.hpprgm', 'beta ver01', 'Operating characteristic and power curves, one for each sample size', 'OCLab'),
  'PhotoGramLab': ('PhotoGramLab.hpprgm', 'beta ver02', "Estimate a person's height from a security camera photo, and map a scene to scale, each with a margin of error", 'PhotoGramLab'),
  'PowerViz':     ('PowerViz.hpprgm', 'v2.5r', 'Power: drag the curves and watch alpha, beta, and power', 'POWERVIZ'),
  'RankLab':      ('RankLab.hpprgm', 'beta 1g', 'Rank tests: sign, Wilcoxon, Mann-Whitney, Kruskal-Wallis', 'RankLab'),
  'RegressLab':   ('RegressLab.hpprgm', 'beta ver01', 'Multiple and polynomial regression, with a test for every coefficient', 'RegressLab'),
  'ResampLab':    ('ResampLab.hpprgm', 'beta 1h', 'Permutation tests and the bootstrap, drawn as they run', 'ResampLab'),
  'RiskLab':      ('RiskLab.hpprgm', 'beta 1f', 'Risk scores and ROC curves', 'RiskLab'),
  'SampDist':     ('SampDist.hpprgm', 'v2.3j', 'The sampling distribution of the mean', 'SampDist'),
  'SampleLab':    ('SampleLab.hpprgm', 'beta ver01', 'Random samples, random assignment, and data made up from a model', 'SampleLab'),
  'ScatterLab':   ('ScatterLab.hpprgm', 'beta 2j', 'Build a scatterplot on the touch screen, and fit the line', 'ScatterLab'),
  'DrugSampLab':  ('DrugSampLab.hpprgm', 'beta ver02', 'How many units of a drug seizure to test?', 'DrugSampLab'),   # v3l: was ExhibitLab
  'StatDist':     ('StatDist.hpprgm', 'v2.7l', '27 distributions, each a plot you can touch', 'StatDist'),
  'StudRange':    ('StudRange.hpprgm', 'beta 15m', "Tukey's q, the studentized range", 'StudRange'),
  'SurvLab':      ('SurvLab.hpprgm', 'beta 1f', 'Time to an event: survival curves', 'SurvLab'),
  'TDist3D':      ('TDist3D.hpprgm', 'beta 1a', "Student's t as a surface: every t-curve at once, rotated on the touch screen", 'TDist3D'),
  'TTestLab':     ('TTestLab.hpprgm', 'beta 1i', 't-tests and z-tests in five steps (the advanced version)', 'TTESTLAB'),
  'TTestLabG':    ('TTestLabG.hpprgm', 'beta 1g', 't-tests and z-tests in five steps', 'TTESTLABG'),
  'TestChooser':  ('TestChooser.hpprgm', 'beta 2g', 'Which test? A flowchart you tap', 'TestChooser'),
  'TrendTest':    ('TrendTest.hpprgm', 'beta 3m', 'Chi-square for a trend', 'TrendTest'),
  # v3a (round 72): the 28 that were candidates until round 72 (their versions, like every program's, come from
  # programs/ below)
  'BenfordLab':   ('BenfordLab.hpprgm', 'beta ver01', "Benford's law: do the first digits of the amounts look made up?", 'BenfordLab'),
  'CheckLab':     ('CheckLab.hpprgm', 'beta ver01', 'Is a published number right? Work its p-value out again', 'CheckLab'),
  'CoinLab':      ('CoinLab.hpprgm', 'beta ver01', 'A game: real or fake coin flips? The longest run tells', 'CoinLab'),
  'ConfoundLab':  ('ConfoundLab.hpprgm', 'beta ver01', 'A third variable: more police, more crime?', 'ConfoundLab'),
  'CorrLab':      ('CorrLab.hpprgm', 'beta ver01', 'A game: guess the correlation from a scatterplot', 'CorrLab'),
  'DesignChooser':('DesignChooser.hpprgm', 'beta ver01', 'From a research question to a research design: tap your answers', 'DesignChooser'),
  'DiceLab':      ('DiceLab.hpprgm', 'beta ver01', 'A game: is the die fair or loaded? Roll it and decide', 'DiceLab'),
  'FDAES':        ('FDAES.hpprgm', 'beta ver01', 'Forensic dental age estimation (FDAES)', 'FDAES'),
  'FinanceLab':   ('FinanceLab.hpprgm', 'beta ver01', 'Beyond the Iconic 12C: loans, bonds, cash flows, forecasts, and more', 'FinanceLab'),
  'FishLab':      ('FishLab.hpprgm', 'beta ver01', 'A game: catch, tag, and catch again to count the fish in a pond', 'FishLab'),
  'GlassLab':     ('GlassLab.hpprgm', 'beta ver01', 'Comparing glass: the match interval and the likelihood ratio', 'GlassLab'),
  'GraphLab':     ('GraphLab.hpprgm', 'beta ver01', 'Honest graphs and misleading graphs', 'GraphLab'),
  'HotSpotLab':   ('HotSpotLab.hpprgm', 'beta ver01', 'Crime hot spots, and what random scatter alone draws on a map', 'HotSpotLab'),
  'IDLab':        ('IDLab.hpprgm', 'beta ver01', 'Positive identification, piece by piece, as likelihood ratios', 'IDLab'),
  'LRLab':        ('LRLab.hpprgm', 'beta ver01', 'What a likelihood ratio is: two curves, one for each side', 'LRLab'),
  'LineupLab':    ('LineupLab.hpprgm', 'beta ver01', 'Is a sure witness a right one? ROC curves for police lineups', 'LineupLab'),
  'MeasureLab':   ('MeasureLab.hpprgm', 'beta ver01', 'Reliability and validity: shots at a target', 'MeasureLab'),
  'MetaLab':      ('MetaLab.hpprgm', 'beta ver01', 'Meta-analysis: many studies combined, with forest and funnel plots', 'MetaLab'),
  'MontyLab':     ('MontyLab.hpprgm', 'beta ver01', 'A game: the Monty Hall problem. Stay or switch?', 'MontyLab'),
  'NetLab':       ('NetLab.hpprgm', 'beta ver01', 'Several pieces of evidence: small Bayesian networks you tap', 'NetLab'),
  'NetworkLab':   ('NetworkLab.hpprgm', 'beta ver01', 'A network of people: who has the most ties?', 'NetworkLab'),
  'ProfileLab':   ('ProfileLab.hpprgm', 'beta ver01', 'How rare is a DNA profile? Multiply across the loci', 'ProfileLab'),
  'RRLab':        ('RRLab.hpprgm', 'beta ver01', 'Randomized response: asking about crimes without exposing anyone', 'RRLab'),
  'RTMLab':       ('RTMLab.hpprgm', 'beta ver01', 'Regression to the mean: the highest counts drift back down', 'RTMLab'),
  'RateLab':      ('RateLab.hpprgm', 'beta ver01', 'Counts or rates? Five cities of different sizes', 'RateLab'),
  'SeriesLab':    ('SeriesLab.hpprgm', 'beta ver01', 'Before and after: the interrupted time series', 'SeriesLab'),
  'TankLab':      ('TankLab.hpprgm', 'beta ver01', 'A game: estimate how many tanks were made from a few serial numbers', 'TankLab'),
  'TippettLab':   ('TippettLab.hpprgm', 'beta ver01', "Can a method's likelihood ratios be trusted? The Tippett plot", 'TippettLab'),
  # v4a (round 143): the seven that were candidates until round 143 (their versions come from programs/ below)
  # v4b (round 144): six of them; DisparityLab went back to candidates/, and its line went with it
  'BetaDistLab':  ('BetaDistLab.hpprgm', 'beta ver02', 'Compare a normal curve and a beta curve for test scores that have a lowest and a highest value, and see how far the two disagree at a cutoff', 'BetaDistLab'),
  'BloodLab':     ('BloodLab.hpprgm', 'beta ver03', 'Estimate the angle at which one drop of blood landed from the width and length of its stain, with an approximate 95% range', 'BloodLab'),
  'DamagesLab':   ('DamagesLab.hpprgm', 'beta ver03', 'How much money today replaces years of lost pay? Pay growth, the discount rate, and one lump sum', 'DamagesLab'),
  'EyewitnessLab':('EyewitnessLab.hpprgm', 'beta ver03', 'A witness chooses the suspect from a lineup and says they are sure: how much does that count?', 'EyewitnessLab'),
  'JuryLab':      ('JuryLab.hpprgm', 'beta ver04', "How often would a random draw do this? A jury pool, a lawyer's strikes, and the jury itself", 'JuryLab'),
  'MatchLab':     ('MatchLab.hpprgm', 'beta ver03', "What does a 1 in 100,000 match mean? The lab's statement beside the prosecutor's fallacy and the defender's fallacy", 'MatchLab'),
}

# v1r: each program's version is read from the repository's programs/ folder, so the catalog cannot fall behind a
# program again.  A program with no file there, or with two, stops the build.
# v2u (round 23): the file is programs/<Name>_beta_verNN.txt, and <Name>_beta_verNN is the program's name on the
# calculator (CALC): the name of its file in the pack, the name the cable sends and the name the Program Catalog
# shows.  OLDER: the names an older copy of it may have on a calculator, which are the plain name (every pack and
# Loader before this one gave it that) and each earlier label; the page takes those off, or moves them to the backup,
# when the new one goes on.  The table above keeps the plain file name, and the label is put on here.
import glob, re
CALC, OLDER = {}, {}
def _label(k, folder):
    m = [re.match('^' + re.escape(k) + r'_beta_ver(\d\d)\.txt$', os.path.basename(p))
         for p in glob.glob(os.path.join(os.path.dirname(HERE), folder, k + '_*.txt'))]
    m = [x for x in m if x]
    if len(m) != 1: sys.exit('STOP: %s holds %d files for %s' % (folder, len(m), k))
    n = int(m[0].group(1))
    if n < 1: sys.exit('STOP: %s carries the label ver00; the first label is ver01' % k)
    CALC[k] = '%s_beta_ver%02d' % (k, n)
    OLDER[k] = [k] + ['%s_beta_ver%02d' % (k, j) for j in range(1, n)]
    return 'beta ver%02d' % n
for _k in sorted(PROGRAMS):
    _ext = os.path.splitext(PROGRAMS[_k][0])[1]
    assert PROGRAMS[_k][0] == _k + _ext and _ext in ('.hpprgm', '.hpappdir'), _k
    _ver = _label(_k, 'programs')
    PROGRAMS[_k] = (CALC[_k] + _ext, _ver) + PROGRAMS[_k][2:]
# v3l (round 95): a program that had another name.  Its older copies on a calculator may carry the old name, plain or
# labelled, and they hold its routines under the same names, so they go into its OLDER list too.  DrugSampLab beta
# ver02 is ExhibitLab beta ver01 (Roger's name for it, 20 Dec 2026), which was SeizureLab until beta 1d (4 Nov 2026).
# The old names go oldest first, as a program's own older names do, so that the last is the newest.
RENAMED = {'DrugSampLab': ['SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']}
for _k in RENAMED:
    OLDER[_k] = OLDER[_k] + RENAMED[_k]

# v3i (round 88): a program that was an app until some version.  CentralLimit was an app, built on Statistics 1Var, under
# its plain name and as beta ver01 to beta ver04, and is an ordinary program from beta ver05 (Roger, 15 Dec 2026: an app
# dragged onto a calculator by the Connectivity Kit started on its Symbolic view).  So its older copies are FOLDERS,
# <name>.hpappdir, which the Virtual Calculator's load moves into the backup by those names (OLDER_FILES), and the cable
# asks a calculator to take off only its older copies that were programs (OLDER_CABLE): it sends no program delete for
# the name of an app, because what a calculator does with one has not been tried.
APP_UNTIL = {'CentralLimit': 4}
OLDER_FILES, OLDER_CABLE = {}, {}
for _k in PROGRAMS:
    _ext = os.path.splitext(PROGRAMS[_k][0])[1]
    _files, _cable = [], []
    for _n in OLDER[_k]:
        _m = re.match(r'^.*_beta_ver(\d\d)$', _n)
        _v = int(_m.group(1)) if _m else 0
        if _k in APP_UNTIL and _v <= APP_UNTIL[_k]:
            _files.append(_n + '.hpappdir')
        else:
            _files.append(_n + _ext)
            _cable.append(_n)
    OLDER_FILES[_k], OLDER_CABLE[_k] = _files, _cable
# v3s: beta ver05 and later were programs, so since beta ver06 CentralLimit has older copies of both kinds.
_app = ['CentralLimit.hpappdir'] + ['CentralLimit_beta_ver%02d.hpappdir' % j for j in range(1, 5)]
assert PROGRAMS['CentralLimit'][0].endswith('.hpprgm') and OLDER_FILES['CentralLimit'][:5] == _app and \
    OLDER_FILES['CentralLimit'][5:] == [_n + '.hpprgm' for _n in OLDER_CABLE['CentralLimit']] and \
    OLDER_CABLE['CentralLimit'] == OLDER['CentralLimit'][5:]

# v3h (round 87): the book's four volumes (Roger, 14 Dec 2026, 19:34: "Ok I want to only use the Statisticles that work
# for the undergraduate statistics class.  We can put the more advanced ones and the forensics and business in later
# volumes"; 20:00: ConfoundLab to Volume 2, TTestLab to Volume 3, BiNorm3D to Volume 4).  Volume I is the A-to-Z
# edition's 26 Statisticles and DataLoad; the later volumes are the first sort of that evening (the manuscript's
# records, REORG_PLAN_v8.md).  (the volume's number, a few words for it, its programs)
VOLUMES = [
  ('I',   'the course', ['AnovaLab', 'BayesTree', 'CentralLimit', 'ChiTable', 'CICatcher', 'CoinLab', 'CorrLab', 'DataLoad',
                         'DescribeLab', 'DiceLab', 'FishLab', 'FitCheck', 'GaltonBoard', 'MontyLab', 'Norm3', 'NormExplorer',
                         'PowerViz', 'RankLab', 'ResampLab', 'SampDist', 'SampleLab', 'ScatterLab', 'StatDist', 'TankLab',
                         'TDist3D', 'TestChooser', 'TTestLabG']),
  ('II',  'research methods', ['AgreeLab', 'CheckLab', 'ConfoundLab', 'DesignChooser', 'GraphLab', 'HotSpotLab', 'MeasureLab',
                               'NetworkLab', 'RateLab', 'RRLab', 'RTMLab', 'SeriesLab']),
  ('III', 'applied statistics', ['BenfordLab', 'BloodLab', 'DamagesLab', 'DNAMixLR', 'DrugSampLab', 'ErrorRate',
                                 'EyewitnessLab', 'FDAES', 'FinanceLab', 'GlassLab', 'IDLab', 'JuryLab', 'LineupLab',
                                 'LRLab', 'MatchLab', 'MetaLab', 'NetLab', 'PhotoGramLab', 'ProfileLab', 'RiskLab',
                                 'SurvLab', 'TippettLab', 'TTestLab']),
  ('IV',  'advanced statistics', ['BayesLab', 'BetaDistLab', 'BiNorm3D', 'BurrLab', 'EpiStats', 'OCLab', 'RegressLab',
                                  'StudRange', 'TrendTest']),
]
# v3h: Volume I's Samples for a real HP Prime, in the order of a typical course, so that the programs a class uses at the
# same time travel together (Roger, 14 Dec 2026, about 22:00, chose "By topic, course order" over the alphabet):
# (a few words for the Sample, its programs).  The flowchart, TestChooser, goes with each of them.
VOLUME_I_SAMPLES = [
  ('data, probability, and distributions', ['SampleLab', 'TankLab', 'FishLab', 'DescribeLab', 'DataLoad', 'BayesTree',
                                            'CoinLab', 'MontyLab', 'GaltonBoard', 'StatDist', 'Norm3', 'NormExplorer']),
  ('sampling, estimates, and tests for means', ['CentralLimit', 'SampDist', 'CICatcher', 'TDist3D', 'PowerViz', 'TTestLabG',
                                                'ResampLab']),
  ('counts, relationships, and groups', ['ChiTable', 'DiceLab', 'FitCheck', 'CorrLab', 'ScatterLab', 'AnovaLab', 'RankLab']),
]
ALWAYS_OFFERED = 'TestChooser'      # the flowchart fits every Sample of Volume I: it goes with each
# v3s (round 128): a later volume whose programs, less those that go alone, no longer fit in one Sample goes in more
# than one, by topic, as Volume I does.  Volume III's 15 were 1,460,572 characters in v3r and are 1,565,931 now.
LATER_SAMPLES = {
  # v3x (round 139): PhotoGramLab, taken in from candidates/, joins the first of the two.
  # v4a (round 143): BloodLab, EyewitnessLab and MatchLab join the first, and DamagesLab, DisparityLab and JuryLab
  # the second.
  # v4b (round 144): DisparityLab leaves the second.
  'III': [('evidence and likelihood ratios', ['BloodLab', 'DNAMixLR', 'EyewitnessLab', 'GlassLab', 'IDLab', 'LineupLab',
                                              'LRLab', 'MatchLab', 'NetLab', 'PhotoGramLab', 'ProfileLab',
                                              'TippettLab']),
          ('data, error rates, and risk', ['BenfordLab', 'DamagesLab', 'DrugSampLab', 'ErrorRate', 'JuryLab',
                                           'MetaLab', 'RiskLab', 'SurvLab', 'TTestLab'])],
}

DATA = {
  'rossi': ('Sample data (optional)/M1.hpmat', 'M1.hpmat',
            'The Rossi re-arrest study: 432 men released from prison, 5 columns (week of re-arrest, arrested, '
            'financial aid, age, prior convictions)'),
}

# v2p: the bonus (not one of the 31): name: (file in the pack, name on the calculator, what it is, the name to type in Home,
# its folder in the repository).  Its version is read from that folder's file name, as a program's is from programs/.
BONUS = {
  'Sudoku': ('Bonus (optional)/Sudoku.hpprgm', 'Sudoku.hpprgm', 'a Sudoku puzzle game that keeps a record of the games you finish', 'Sudoku',
             'extras/sudoku'),
}
BONUS_VER = {}
for _k, _v in list(BONUS.items()):               # v2u: the bonus carries its label as a program does
    assert _k not in PROGRAMS, _k
    assert _v[0] == 'Bonus (optional)/' + _k + '.hpprgm' and _v[1] == _k + '.hpprgm', _k
    BONUS_VER[_k] = _label(_k, _v[4])
    BONUS[_k] = ('Bonus (optional)/' + CALC[_k] + '.hpprgm', CALC[_k] + '.hpprgm') + _v[2:]

# v3j: the Math Labs, from math-theory-claude/ (not the pack): the book's names are their names on the calculator,
# with no version label, so they have no older names.
LABS_DIR = 'math-theory-claude'
# v3s: LAB_VERSION, below, is read from each lab's own newest "// Version" line; until v3r it was typed here by hand.
# v3o (round 98): a Math Lab that had another name, oldest first.  Its old copy on a calculator holds the same lab, so
# the Virtual Calculator's load moves it into the backup and the cable takes it off, as for DrugSampLab's old names.
LAB_RENAMED = {'FirstDigitLab_Claude': ['BenfordLab_Claude']}
LABS = {
  'CollatzLab_Claude':       'The Collatz (3n + 1) problem',
  'EuclidLab_Claude':        "Euclid's algorithm: steps, Fibonacci worst cases, coprime pairs",
  'FirstDigitLab_Claude':    "Benford's law: how often each leading digit appears",
  'GoldbachLab_Claude':      "Goldbach's conjecture: even numbers as sums of two primes",
'LogicLab_Claude':         'Logic: truth tables, equivalence, valid arguments, Venn diagrams of sets and syllogisms',
  'PerfectNumberLab_Claude': 'Perfect, abundant, and deficient numbers; aliquot chains',
  'PiDigitsLab_Claude':      'Are the digits of pi random?',
  'PrimeRaceLab_Claude':     'Prime races: 4k + 1 against 4k + 3, and last digits',
  'PrimeSpiralLab_Claude':   'The Ulam spiral and prime-rich quadratics',
  'PvsNPLab_Claude':         'P vs NP: checking an answer against searching for one',
  'RiemannLab_Claude':       'The Riemann hypothesis: zeta zeros and counting primes',
  'TwinPrimeLab_Claude':     'The twin prime conjecture',
}
_labdir = os.path.join(os.path.dirname(HERE), LABS_DIR)
_have = sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(_labdir, '*Lab_Claude.txt')))
assert _have == sorted(LABS), 'LABS names every program of %s, and no other: %s' % (LABS_DIR, _have)
LAB_VERSION = {}
for _k in LABS:                                  # the first "// Version N.NN" line of a lab is its newest
    _m = re.search(r'^// Version (\d+\.\d+)\b', open(os.path.join(_labdir, _k + '.txt'), encoding='utf-8').read(), re.M)
    if not _m: sys.exit('STOP: %s.txt has no "// Version" line' % _k)
    LAB_VERSION[_k] = _m.group(1)
assert all(k in LABS and not set(v) & set(LABS) for k, v in LAB_RENAMED.items()), 'LAB_RENAMED: a new name, and old names no lab has'
for _k in LABS:
    assert _k not in PROGRAMS and _k not in BONUS, _k

_vol = [p for _, _, ps in VOLUMES for p in ps]                            # v3h
assert len(_vol) == len(set(_vol)) and sorted(_vol) == sorted(PROGRAMS), 'every program is in exactly one volume'
_s1 = [p for _, ps in VOLUME_I_SAMPLES for p in ps]
assert len(_s1) == len(set(_s1)) and sorted(_s1 + [ALWAYS_OFFERED]) == sorted(VOLUMES[0][2]), \
    "Volume I's Samples hold Volume I's programs, each once, and the flowchart goes with every one"

# Samples for a real HP Prime, because neither of Roger's calculators held all the programs (the G1 full after 15, the
# G2 stopped after 13: usb/logs/, 18 Nov 2026).  v2g to v3g made them from the old draft's chapters (Roger, 18 Nov 2026:
# "for a physical G1 or G2 choose 1) Ch 1-3, 2) Ch 4-6 ..."); v3h makes them from the volumes: Volume I in the three
# Samples of VOLUME_I_SAMPLES, each with the flowchart, and each later volume in one Sample, less any program that goes
# alone (ALONE_AT, below), which is a Sample of its own after it.  EpiStats went alone from v2h (Roger, 18 Nov 2026,
# 17:25: "I wounder if we maybe should handle EpiStats separately from the others?"; with ErrorRate and TrendTest sent
# behind it, his G1 would not run it and reset, and sent alone it ran).
# v3a (round 72): a program of more than ALONE_AT characters goes in a Sample by itself.  Until v3a EpiStats, the
# longest program, was the only one; FinanceLab (310,124) and FDAES (275,392) came with round 72.  The number is
# chosen, not measured: EpiStats (293,172) is the only long program that a calculator has been seen to refuse with
# programs behind it, and the next longest of the 36 of before, StatDist, is 229,362.
# v3v (round 136): 260,000, where it was 250,000 from v3a to v3u.  StatDist, a program of Volume I's first Sample, is
# 250,369 characters since round 135 (249,562 before); the number was chosen, not measured, and the programs that go
# alone are the same three, the shortest of them FDAES with 294,003 (verify/round136/make_v3v.py).
ALONE_AT = 260000
# v2x: the most characters that a Sample may send down the cable, a hard limit (Roger, 29 Nov 2026, 16:26: "Then lets
# use a hard limit of 1.5 million for safety").  It is not a limit of the calculator: on 18 Nov 2026 his G1 held 15
# programs (2,104,376 characters) and kept only the name of the 16th, and his G2 stopped at the 14th, at about 1.9
# million, having slowed from 0.4 s an answer to 22 s.  It was 1,300,000 from v2g to v2w.
LIMIT = 1500000

# ---- take the files from the pack ----
zin = zipfile.ZipFile(PACK)
prefix = 'Copy these into Prime/'
packed = {}
for info in zin.infolist():
    if info.filename.startswith(prefix) and not info.is_dir():
        packed[info.filename[len(prefix):]] = zin.read(info)
top = {p.split('/')[0] for p in packed}
named = {v[0] for v in PROGRAMS.values()}
missing, extra = named - top, top - named
if missing or extra:
    sys.exit(f'STOP: catalog and pack differ. Missing from pack: {sorted(missing)}; not in catalog: {sorted(extra)}')
for key, (src, dst, _) in DATA.items():
    packed[dst] = zin.read(src)
for key, v in BONUS.items():                     # v2p: the bonus, from its own folder of the pack
    if v[0] not in zin.namelist():
        sys.exit('STOP: the pack has no %s' % v[0])
    assert v[1] not in packed, v[1]
    packed[v[1]] = zin.read(v[0])

_labzip = zipfile.ZipFile(os.path.join(_labdir, 'MathLabs_hpprgm.zip'))      # v3j: the Math Labs
if sorted(_labzip.namelist()) != sorted(k + '.hpprgm' for k in LABS):
    sys.exit('STOP: %s/MathLabs_hpprgm.zip must hold exactly the files of LABS' % LABS_DIR)
for k in LABS:
    assert k + '.hpprgm' not in packed, k
    packed[k + '.hpprgm'] = _labzip.read(k + '.hpprgm')

def checked_file(data):
    _, _, start, _ = kitprog.read(data)
    return kitprog.has_compiled_block(data, start)

checked = {}
for k, v in PROGRAMS.items():
    prg = [p for p in packed if p.split('/')[0] == v[0] and (p.endswith('.hpprgm') or p.endswith('.hpappprgm'))]
    assert len(prg) == 1, (k, prg)
    checked[k] = checked_file(packed[prg[0]])

# v2a: where each program's source lies in its file, for the USB route (a program travels down the cable as its source,
# not as its .hpprgm: hp-prime-kit, docs/topics/usb.md).  The source found there must be the repository's own,
# character for character, or the build stops.  An app is three files and does not travel this way.
src_at = {}
src_len = {}        # the characters each program sends down the cable
for k, v in PROGRAMS.items():
    if not v[0].endswith('.hpprgm'):
        continue
    text, _, start, end = kitprog.read(packed[v[0]])
    mine = glob.glob(os.path.join(os.path.dirname(HERE), 'programs', k + '_*.txt'))
    # (blank space after a program's last line does not count: make_starter_pack_v8.py compares the same way, and
    # programs/ResampLab_beta1j.txt ends in one blank line more than its checked file)
    want = kitprog.normalize_source(open(mine[0], encoding='utf-8').read()).rstrip()
    if kitprog.normalize_source(text).rstrip() != want:
        sys.exit('STOP: the source inside %s is not programs/%s' % (v[0], os.path.basename(mine[0])))
    if packed[v[0]][start:end].decode('utf-16-le').rstrip('\0') != text:
        sys.exit('STOP: the offsets of %s do not give its source' % v[0])
    src_at[k] = [start, end]
    src_len[k] = len(text)

# v2p: the bonus's source must be the repository's, and it travels down the cable the same way.
bonus_src, bonus_len, bonus_checked = {}, {}, {}
for k, v in BONUS.items():
    text, _, start, end = kitprog.read(packed[v[1]])
    mine = glob.glob(os.path.join(os.path.dirname(HERE), v[4], k + '_*.txt'))
    mine = [p for p in mine if re.match('^' + re.escape(k) + r'_beta_ver\d\d\.txt$', os.path.basename(p))]
    want = kitprog.normalize_source(open(mine[0], encoding='utf-8').read()).rstrip()
    if kitprog.normalize_source(text).rstrip() != want:
        sys.exit('STOP: the source inside %s is not %s/%s' % (v[0], v[4], os.path.basename(mine[0])))
    if packed[v[1]][start:end].decode('utf-16-le').rstrip('\0') != text:
        sys.exit('STOP: the offsets of %s do not give its source' % v[1])
    bonus_src[k] = [start, end]
    bonus_len[k] = len(text)
    bonus_checked[k] = bool(checked_file(packed[v[1]]))

# v3j: each Math Lab's source must be its .txt in math-theory-claude/, and it must carry the calculator's compiled block.
labs_src, labs_len, labs_checked = {}, {}, {}
for k in LABS:
    data = packed[k + '.hpprgm']
    text, _, start, end = kitprog.read(data)
    want = kitprog.normalize_source(open(os.path.join(_labdir, k + '.txt'), encoding='utf-8').read()).rstrip()
    if kitprog.normalize_source(text).rstrip() != want:
        sys.exit('STOP: the source inside %s.hpprgm (MathLabs_hpprgm.zip) is not %s.txt' % (k, k))
    if data[start:end].decode('utf-16-le').rstrip('\0') != text:
        sys.exit('STOP: the offsets of %s.hpprgm do not give its source' % k)
    labs_checked[k] = bool(checked_file(data))
    if not labs_checked[k]:
        sys.exit('STOP: %s.hpprgm carries no compiled block: Check it on the Virtual Calculator, copy it back and zip it again' % k)
    labs_src[k] = [start, end]
    labs_len[k] = len(text)

# v3h: the groups (VOLUMES and VOLUME_I_SAMPLES, above), sized by the characters each program sends down the cable.
def _chars(k):
    return src_len.get(k, 0)
GROUPS = []
for words, progs in VOLUME_I_SAMPLES:
    GROUPS.append({'title': 'Volume I (%s)' % words, 'programs': sorted(set(progs) | {ALWAYS_OFFERED}, key=str.lower)})
for num, words, progs in VOLUMES[1:]:
    rest = [k for k in progs if _chars(k) <= ALONE_AT]
    if num in LATER_SAMPLES:                                   # v3s
        assert sorted(p for _, ps in LATER_SAMPLES[num] for p in ps) == sorted(rest), \
            "Volume %s's Samples hold its programs that do not go alone, each once" % num
        for w, ps in LATER_SAMPLES[num]:
            GROUPS.append({'title': 'Volume %s (%s)' % (num, w), 'programs': sorted(ps, key=str.lower)})
    elif rest:
        GROUPS.append({'title': 'Volume %s (%s)' % (num, words), 'programs': sorted(rest, key=str.lower)})
    for k in sorted((k for k in progs if _chars(k) > ALONE_AT), key=str.lower):
        GROUPS.append({'title': 'Volume %s (%s by itself)' % (num, k), 'programs': [k]})
for _n, g in enumerate(GROUPS, start=1):         # the page numbers the Samples in this order; the Kit's zip is HP_Prime_Sample_N
    g['id'], g['file'] = 'g%d' % _n, 'Sample_%d' % _n
assert all(_chars(k) <= ALONE_AT for k in VOLUMES[0][2]), 'no program of Volume I goes alone'
for g in GROUPS:
    g['chars'] = sum(_chars(k) for k in g['programs'])
    assert len(g['programs']) == 1 or all(_chars(k) <= ALONE_AT for k in g['programs']), g['title']   # v3a
    if g['chars'] > LIMIT:                                     # both calculators gave out near 2,000,000 (18 Nov)
        sys.exit('STOP: %s would send %s characters, and the limit for a Sample is %s' % (g['title'], format(g['chars'], ','), format(LIMIT, ',')))
assert sorted(set(k for g in GROUPS for k in g['programs'])) == sorted(PROGRAMS), 'every program is in a group'

buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for name in sorted(packed):
        zi = zipfile.ZipInfo(name, date_time=(2026, 11, 1, 12, 0, 0))
        zi.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(zi, packed[name])
emb = buf.getvalue()

catalog = {
  'programs': {k: {'file': v[0], 'version': v[1], 'what': v[2], 'home': v[3], 'calc': CALC[k], 'older': OLDER[k],
                   'olderfiles': OLDER_FILES[k], 'oldercable': OLDER_CABLE[k],      # v3i
                   'files': sorted(p for p in packed if p.split('/')[0] == v[0]),
                   'bytes': sum(len(packed[p]) for p in packed if p.split('/')[0] == v[0]),
                   'src': src_at.get(k)}
               for k, v in PROGRAMS.items()},
  'checked': {k: bool(c) for k, c in checked.items()},
  'all_checked': all(checked.values()),
  'chapters': [],                                # v3h: the book has no chapters now; the page's hidden chapter list stays empty
  'volumes': [{'num': n, 'words': w, 'programs': p} for n, w, p in VOLUMES],         # v3h
  'alone_at': ALONE_AT,                          # v3a
  'limit': LIMIT,                                # v2x
  'always': ALWAYS_OFFERED,
  'groups': GROUPS,
  'data': {k: {'file': v[1], 'what': v[2], 'bytes': len(packed[v[1]])} for k, v in DATA.items()},
  'bonus': {k: {'file': v[1], 'version': BONUS_VER[k], 'what': v[2], 'home': v[3], 'files': [v[1]], 'calc': CALC[k], 'older': OLDER[k],
                'bytes': len(packed[v[1]]), 'src': bonus_src[k]} for k, v in BONUS.items()},
  'bonus_checked': bonus_checked,
  'labs': {k: {'file': k + '.hpprgm', 'version': LAB_VERSION[k], 'what': LABS[k], 'home': k, 'files': [k + '.hpprgm'], 'calc': k,
               'older': LAB_RENAMED.get(k, []), 'olderfiles': [n + '.hpprgm' for n in LAB_RENAMED.get(k, [])],      # v3o
               'oldercable': LAB_RENAMED.get(k, []), 'bytes': len(packed[k + '.hpprgm']), 'src': labs_src[k]}
           for k in sorted(LABS)},                                                   # v3j
  'labs_checked': labs_checked,
  'pack': os.path.basename(PACK),
  'renamed': dict({k: list(v) for k, v in RENAMED.items()}, **{k: list(v) for k, v in LAB_RENAMED.items()}),     # v3n: old names, oldest first; v3o: and the Math Lab's
  'loader': 'v4i',
  'pack_sha256': hashlib.sha256(open(PACK, 'rb').read()).hexdigest()[:12],
}

t = open(os.path.join(HERE, 'loader_template_v4i.html'), encoding='utf-8').read()
import glob as _glob
_dl = sorted(_glob.glob(os.path.join(HERE, '..', 'data-loader', 'DataLoader_v*.html')),
             key=lambda p: [int(x) if x.isdigit() else x for x in __import__('re').split(r'(\d+)', os.path.basename(p))])
if not _dl:
    sys.exit('STOP: no data-loader/DataLoader_v*.html beside this folder')
DL_URL = SITE + 'data-loader/' + os.path.basename(_dl[-1])
# v2u: the Data Loader sends a student to tap DataLoad in the Program Catalog, by the name the catalog shows: that name
# must be this pack's, or a student is sent to a name that is not there
if CALC['DataLoad'] not in open(_dl[-1], encoding='utf-8').read():
    sys.exit('STOP: %s does not name %s. Rebuild the Data Loader (data-loader/build_page_v*.py) and build this page again.'
             % (os.path.basename(_dl[-1]), CALC['DataLoad']))
assert t.count('__DATALOADER_URL__') == 1
t = t.replace('__DATALOADER_URL__', DL_URL)
# the Data Loader's core (its zip writer): in the repository it is ../data-loader/dl_core_v2.js
dl = next(p for p in (os.path.join(HERE, '..', 'data-loader', 'dl_core_v2.js'), os.path.join(HERE, 'dl_core_v2.js'))
          if os.path.exists(p))
parts = {
  '__ICON32__': 'data:image/png;base64,' + base64.b64encode(open(os.path.join(HERE, '..', 'icons', 'favicon-32.png'), 'rb').read()).decode('ascii'),   # v4c
  '/*LOADERCORE*/': open(os.path.join(HERE, 'loader_core_v3.js'), encoding='utf-8').read(),
  '/*DLCORE*/': open(dl, encoding='utf-8').read(),
  '/*PRIMEUSB*/': open(os.path.join(HERE, 'usb', 'prime_usb_v3d.js'), encoding='utf-8').read(),
  '/*CATALOG*/': json.dumps(catalog, ensure_ascii=False),
  '/*PACK*/': json.dumps(base64.b64encode(emb).decode('ascii')),
}
for k, v in parts.items():
    assert t.count(k) == 1, k
    t = t.replace(k, v)
open(OUT, 'w', encoding='utf-8').write(t)
page = os.path.basename(OUT)
# v2a: the redirect carries on whatever follows the address (the Data Loader links to .../prime-loader/?data=1, and
# the author's test address ends ?usb=1); a browser with scripts off still gets there, without it.
redirect = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>HP Prime Loader</title>\n'
            '<link rel="icon" type="image/png" sizes="32x32" href="../icons/favicon-32.png">\n'
            '<link rel="icon" type="image/png" sizes="192x192" href="../icons/android-icon-192.png">\n'
            '<link rel="apple-touch-icon" sizes="180x180" href="../icons/apple-touch-icon.png">\n'
            '<script>location.replace("' + page + '" + location.search + location.hash);</script>\n'
            '<noscript><meta http-equiv="refresh" content="0; url=' + page + '"></noscript>\n'
            '<link rel="canonical" href="' + SITE + 'prime-loader/' + page + '">\n'
            '<style>body{font:16px/1.5 system-ui,sans-serif;margin:2rem;color:#172033;background:#f6f8fb}'
            '@media (prefers-color-scheme:dark){body{color:#e8edf6;background:#0f1420}a{color:#7d9cff}}</style>\n'
            '</head>\n<body>\n<!-- Written by build_loader_v4i.py: sends the browser on to the current Prime Loader, so the '
            'address .../prime-loader/ never changes. -->\n'
            '<p>Opening the HP Prime Loader&hellip; If nothing happens, <a href="' + page + '">click here</a>.</p>\n'
            '</body>\n</html>\n')
open(os.path.join(os.path.dirname(os.path.abspath(OUT)), 'index.html'), 'w', encoding='utf-8').write(redirect)
print('index.html -> ' + page + '; Data Loader link: ' + DL_URL)
for _i, g in enumerate(GROUPS):                  # v2x: the Samples, for the round's record
    print('Sample %d, %s: %d program%s, %s characters by cable: %s' % (_i + 1, g['title'].replace('\u2013', '-'), len(g['programs']), '' if len(g['programs']) == 1 else 's', format(g['chars'], ','), ', '.join(g['programs'])))
print('the limit for a Sample: %s characters; the largest Sample: %s' % (format(LIMIT, ','), format(max(g['chars'] for g in GROUPS), ',')))
print('bonus: ' + ', '.join('%s %s (%s, %d characters by the cable)' % (k, BONUS_VER[k], 'checked' if bonus_checked[k] else
      'NOT checked', bonus_len[k]) for k in BONUS))
print('Math Labs: %d, all checked, %s characters by the cable' % (len(LABS), format(sum(labs_len.values()), ',')))
print(f'checked files: {sum(checked.values())} of {len(checked)}' + ('' if all(checked.values()) else
      '  (unchecked: ' + ', '.join(k for k, c in checked.items() if not c) + ')'))
print(f'{os.path.basename(OUT)}: {len(t.encode("utf-8")):,} bytes; {len(packed)} files embedded '
      f'({sum(len(b) for b in packed.values()):,} bytes, {len(emb):,} zipped); pack {catalog["pack"]} {catalog["pack_sha256"]}')
