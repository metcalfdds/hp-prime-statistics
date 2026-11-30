# Round 32 (29 November 2026, night): a candidate for the second volume, LRLab beta ver01

**What Roger asked.** 29 Nov, 18:08, of the plan for a second volume of the Statisticles books, on forensic statistics, which starts with this program: "this is beyond awesome--let's get started!!!!!"

**What was done.** `candidates/LRLab_beta_ver01.txt`: the likelihood ratio, or LR, the number that a forensic scientist uses to say how many times more likely the evidence is if the prosecution's account of what happened (Hp) is true than if the defense's account (Hd) is true. For a measurement, two normal curves, one for each account, and the LR as the ratio of their heights at the value that was seen, with a strip under the curves that shows the LR at every value at once; for counted evidence (a blood group, a make of shoe, a kind of air weapon), the two chances, with 1,000 squares for how common the type is; a ladder of odds before and after the evidence, where one LR is a step of the same length wherever the odds stand; a table of one LR against many starting odds; a page of every number; David Lucy's eight examples; the ENFSI scale's words for an LR; seven help pages; and `LR_VALS` in Home. Its change note is `docs/changes/LRLab_beta_ver01_CHANGES.md`, with a device checklist. It is a candidate, so it is in no starter pack and on no page of the Prime Loader, and the book does not count it.

**What was read** (the change note has the details): Lucy (2005), *Introduction to Statistics for Forensic Scientists*, Sections 12.1 to 12.5 and 9.1 for the examples, Table 11.1, Section 9.3, Section 13.1 and Table 11.4; Aitken and Taroni (2020), Chapter 1 of the *Handbook of Forensic Statistics*, p. 21, for the ENFSI scale; Aitken and Taroni (2004), Table 3.10, for the scale of Evett and others (2000); and the library on `D:\HP-Prime`, where no program outside the fleet works out a likelihood ratio.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/LRLab_beta_ver01.txt`, `../../candidates/LRLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (178,536 bytes, made by `verify/round25/make_checked_zip.py`). |
| `../verify_LRLab_beta_ver01.py`, `..._output.txt` | the verify script and its output: 52 checks, 0 failed (S the source, with the checked file in its zip and Lucy's printed LRs beside the exact ones; A every height, LR, crossing point, chance and text against SciPy, exact fractions and mpmath; B every key, page, tap, drag, form, menu, Cancel and refusal; D the layout, and every message box set as the calculator sets it). `--no-zip` leaves out S10, for a run before the file is Checked. |
| `../monkey_LRLab_beta_ver01_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py`): 1,000 runs of 120 random events, 1,000 OK, 503 s. |
| `monkey_labels_LRLab.py`, `monkey_labels_LRLab_output.txt` | LRLab's labels under random use, round 28's script with the name changed: 300 runs, 300 OK, PASS: 4,030 different screens and 8,313 different texts, no overlap, and no text wider than its width argument or past the screen's edge at the glyph widths measured on the Virtual Calculator. |
| `gate_LRLab_beta_ver01.txt` | the gate's lines: PASS (the kit's lint 0 errors; its parser stops at the `EXPORT` of `LR_VALS`, its known limit). |
| `vc_LRLab.py`, `vc/`, `vc_tour_log.txt`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator (Checked 19:35; toured 19:37 to 19:48, every stage from the opening page to Quit with no stop, 83 captures), and what was seen. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a digit of the final tour's pages, boxes and returned line beside the harness's for the same keys: 75 captures, 912 texts, 858 found by tesseract and 54 to read by eye. |
| `vc_look.py`, `vc_look_1.png` to `vc_look_5.png` | the 54 texts that tesseract did not find, each cut from its capture where the harness drew it, three times the size, with the harness's text under it: all 54 read as the harness drew them. |
| `vc_first_file/` | the first file's tour (Checked 19:01; 83 captures, and its log): it worked on the firmware page by page, and its ladder's P(Hp) = 0.6715 beside P(Hd) = 0.328 led to four decimals for both. |
| `make_ll_v7zzk.py` | Lessons Learned v7zzk from v7zzj, by exact replacements. |
| `make_docs_r32.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, by exact replacements, with the numbers read from the records above. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzk has each)

1. **A textbook's arithmetic is worked again before a program uses it.** Three of Lucy's LRs differ a little from the exact ones because Lucy rounds each step (the height 1.947 against his 1.97, the pellets 1,052 against 1,070, the rare trousers 172.4 against about 173), and one is a slip: his 2,777.3 for the shoe mark is 97,200,000 / 34,998 alone, with the top of the fraction, P(E | Hp) = 2/6 = 1/3, left out, and the LR is 925.8. Help page 7 says so in plain words.
2. **The roots of a quadratic as sums of numbers of one sign.** The crossing points of two normal curves by the textbook formula lost digits to a difference of two nearly equal numbers (2.6E−9 against mpmath at 50 digits); written as sums of numbers of one sign, with the second root from the product of the roots, the error is 2.4E−14.
3. **Two chances that add up to 1 are shown alike.** The first file's ladder showed P(Hp) = 0.6715 beside P(Hd) = 0.328; both get four decimals now.
4. **A number that grows takes a power of ten where its box ends, and a power of ten has an end too.** The labels run found, on three files one after another, an LR of 245,376,658,173 in a box of 110 pixels, "1 in 245,000,000,000", odds of 1 to 121,578,972,671, and odds of 1 to 3.74E153067611; each is shorter now, and the verify script's B23 to B25 check them.
5. **A message box over the Program Catalog is read alone.** tesseract did not read the refusal "k must be a whole number from 0 to n, so nothing was changed." at all over the catalog's rows, so the first tour stopped there; the tour now cuts a capture to the box's own fill, RGB(232, 241, 246), before it reads the box.
6. **A screen's state is set up by replaying its keys.** `vc_numbers.py` gives the harness every key, tap and typed value that the tour sent before a capture, with no idle key, so that the harness stops with `HarnessStall` at the page that the calculator was showing.

## Not done

- No G1, no G2: the device checklist in the change note waits for a calculator, and above all a finger dragged along the chart and up the ladder, which the Virtual Calculator's mouse did not do.
- DNAMixLR and LRLab put an LR into words on two different scales; which one the books use is Roger's choice.
- The second volume's text for LRLab is not written yet.
