# *Statisticles Lite* for the HP 50g

*24 December 2026. Roger D. Metcalf, DDS, JD, DFSc. Written with AI assistance: the questions, the direction, and the decisions are the author's; the code, the drafting, and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

Six little programs in User RPL, written for the HP 50g. The first five also run on the HP 49g+ and the 48gII, and (all but STATDIST, which may not have room) on the HP 48G series. Each of those five takes an idea from a *Statisticle* for the HP Prime and draws it on the 50g's smaller screen. The sixth, PCTILE, was added on 24 December 2026. It is written to run on the same calculators, but so far it has run only on emulated calculators (an HP 50g, an HP 49G, and an HP 48gII). It has no HP Prime program of its own.

**Download all six at once:** [Statisticles_Lite_HP50g.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/other-calculators/hp50g/Statisticles_Lite_HP50g.zip), which holds the six program files and a short note on putting them on the calculator. PCTILE was added to the zip on 24 December 2026, and the zip was built again later that day with NormExp beta 3b and STATDIST beta 1b.

| Program | What it does | File to copy to the SD card | Source |
|---|---|---|---|
| NORMEXP | Shades an area under a normal (bell-shaped) curve and gives it as a probability, a percent, and z | [programs/NORMEXP](programs/NORMEXP) | [NormExp_beta3b.txt](source/NormExp_beta3b.txt) |
| TTEST | The t-test from a sample's mean, SD, and size (one sample, pooled, or Welch's), with the t-curve and the decision in plain words | [programs/TTEST](programs/TTEST) | [TTEST_beta2a.txt](source/TTEST_beta2a.txt) |
| CHITAB | The chi-square test for a table with 2 rows and 2 columns, with the expected counts and a bar for each row | [programs/CHITAB](programs/CHITAB) | [CHITAB_beta2a.txt](source/CHITAB_beta2a.txt) |
| BAYES | A tree of 10,000 people for a test result: how likely a positive result is to be right | [programs/BAYES](programs/BAYES) | [BAYES_beta2a.txt](source/BAYES_beta2a.txt) |
| STATDIST | Probabilities, percentiles, the mean, and the SD for 27 distributions, with a small picture of the curve | [programs/STATDIST](programs/STATDIST) | [STATDIST_beta1b.txt](source/STATDIST_beta1b.txt) |
| PCTILE | One percentile of a list of numbers by all nine definitions that statistics programs use (Hyndman and Fan, 1996), side by side, with a picture and the quartiles. The nine answers show why R, Excel, and Minitab can differ on the same data | [programs/PCTILE](programs/PCTILE) | [PCTILE_beta1.txt](source/PCTILE_beta1.txt) |

## Putting them on the calculator

The easiest way is an ordinary SD card of 2 GB or less, and no cable, Connectivity Kit, or driver is needed: copy the files onto the card at its top level, keeping their names exactly as they are (NORMEXP, with no extension), and then copy each one from the card into HOME with the 50g's File Manager. **[loading-with-an-sd-card.md](loading-with-an-sd-card.md)** gives every step with a picture of each screen. To run a program, press VAR and then its soft key (in Algebraic mode, press ENTER after the soft key).

The files in `source/` are the same programs as text, with comments, for reading or for sending with HP's Connectivity Kit; their first line, `%%HP: T(3)A(R)F(.);`, tells the Kit how to read them.

## What has been tested

Every calculator step of the SD-card guide was done on an emulated HP 50g (Emu48+ 1.68 with HP's ROM 2.10), and the pictures are from that emulator. The steps were done again there on 24 December 2026 with NormExp beta 3b, which is when the guide's pictures were made; the program that the calculator copied from the card was the same as the file, byte for byte. Roger did the same steps on his own HP 50g on 3 December 2026, with NORMEXP, TTEST, CHITAB, and BAYES on one card, and all four programs ran. STATDIST has run only on the emulator so far. PCTILE has also run only on an emulator so far (Emu48 with HP's ROM 2.10): it has not yet run on a real HP 50g or on any HP 48, and its file has not yet been copied from a real SD card. Its notes, [source/PCTILE_beta1_CHANGES_v2.md](source/PCTILE_beta1_CHANGES_v2.md), say how it was checked and give a checklist for the first run on a real HP 50g. The change notes for BAYES and TTEST beta 2a are in `source/` (each program now turns the 50g's clock off while it draws and puts it back afterwards, because the clock was printed over the pictures).

On 24 December 2026 all six programs were run on an emulated HP 49G (ROM 1.19-6) and an emulated HP 48gII (ROM 2.10), beside the emulated HP 50g. They gave the same answers and the same text on all three. The HP 49G and the HP 48gII have a smaller screen (64 rows of dots, where the 50g has 80), so a long text takes one more screen there. The programs have not been run on a real HP 49G or HP 48gII. Neither of those has an SD card slot, so on a real one the files would go over a cable; that was not tried. HP's guide gives the HP 48gII 80 KB of memory: all six programs fit together, with about 9,600 bytes to spare, so with long lists of data it is better to load only the programs that are needed.

Those runs found one menu line of NORMEXP and two notes of STATDIST that were cut off on the screen, on the HP 50g as well. NormExp beta 3b and STATDIST beta 1b (24 December 2026) correct them, and nothing else in the two programs is changed; see [source/NormExp_beta3b_CHANGES_v2.md](source/NormExp_beta3b_CHANGES_v2.md) and [source/STATDIST_beta1b_CHANGES_v2.md](source/STATDIST_beta1b_CHANGES_v2.md). The two new versions have run only on the emulators so far.

**DISCLAIMER: these programs are teaching and demonstration aids. They are not validated for forensic, clinical, or legal use; do not rely on their results for legal purposes.**
