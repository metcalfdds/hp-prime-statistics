# SpatterLab beta ver02: six painted stains, pictures inside the program (9 December 2026, round 75)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

What SpatterLab is, its sources and its first checks are in [beta ver01's change note](SpatterLab_beta_ver01_CHANGES.md). This note says what beta ver02 changed.

## Why

While beta ver01 was written, Roger asked whether our programs can use photographs, and a probe on the Virtual Calculator showed how a program carries a picture (round 74, `diagnostics/IconProbe_beta1.txt`). He first kept beta ver01's drawings ("These disgrams you drew would be better", 12:24), then said that the probe's pictures "worked ok too" (12:27), and at 12:29: "well, let's do version 2 so we can demo how to do that". So beta ver02 puts pictures into the program, where a programmer can see how it is done.

## What changed

- **The page of one stain shows a painted stain** at the right of the drawn oval, in a frame, with the caption "Painted by computer:" and the picture's angle. There are six pictures, for 10, 20, 30, 45, 60 and 90 degrees, and the page shows the one whose angle is nearest (10 up to 15 degrees, 20 up to 25, 30 up to 37, 45 up to 52, 60 up to 75, and 90 above). The drawn oval moved from the middle of the page to the left (its middle from 160 to 100 pixels across) to make room. Lines 703 to 777 of the program (`sxOneDraw`).
- **Six `ICON` lines** before `EXPORT SX_VALS;` hold the pictures (lines 139 to 144): each is a PNG file of 120 by 54 pixels with a palette of 32 colours, written as hexadecimal digits, 39,224 characters in all. Each file has a tRNS chunk of 32 zeros, because the Prime draws a pixel of a picture only where its alpha is 0.
- **Help has five pages.** The new page 5, "A picture in a program", tells what the painted stain is, how a picture gets into a program, the rule about alpha, and what a picture costs in characters (`sxHelp`, from line 924).
- **The header** says what changed, tells how the pictures are held, and names the worksheet "Blood Spots" (MORAVIA Education, 2014) in its credits, as beta ver01's change note promised.
- **The opening page** says "beta ver02". Nothing else changed: the floor, the side view, the menu, `SX_VALS` and the returned line are beta ver01's.

The program grew from 42,879 to 85,871 characters.

## The pictures are painted, not photographed

`verify/round75/make_pictures.py` paints each picture with numpy from a fixed seed: paper with uneven light and grain, and a stain 16 pixels wide and 16 / sin A long, with a darker rim, and a tail and a small drop for every angle but 90 degrees. The caption on the page and help page 5 both say that a computer painted them. The six files are in `verify/round75/pictures/`, and `verify/round75/pictures_x3.png` shows them at 3 times their size. All six share one palette, because the round stain of 90 degrees came out pale when each picture was given a palette of its own.

## How it was built

`verify/round75/make_spatterlab_ver02.py` writes the program from round 74's template by 12 exact, counted replacements, puts in the six `ICON` lines from `make_pictures.py`, and sets the five help pages by the measured glyph widths. `--check` says whether the program's file is what the script writes.

## Verification

- **The gate**: PASS (`verify/round75/gate_SpatterLab_beta_ver02.txt`); `tools/case_scan_v3.py --strict`: nothing.
- **`verify/verify_SpatterLab_beta_ver02.py`**: 55 checks, 0 failed. It is beta ver01's script, changed by `verify/round75/make_verify_ver02.py`, with a new part P: each `ICON` line is, byte for byte, the PNG file that `make_pictures.py` paints, 120 by 54 pixels, with every alpha 0 (P1); each painted stain, read back from its file, is 16 pixels wide and as long as its angle says (P2); at each of the page's 81 angles the page draws one picture, the nearest one, at (194, 124) inside its frame, with its own angle in the caption, and the drawn oval ends left of the frame (P3); and help page 5's numbers (P4).
- **The harness learned to read pictures** (`tools/prime_facts_v1.py`, fact 15): it reads past `ICON` lines, keeps each picture's size and the share of its pixels whose alpha is 0, and records a `BLIT_P` from a picture's name. Beta ver01's 51 checks still pass with it.
- **The monkey test**: 1,000 runs of 120 events, 1,000 OK (`verify/round75/monkey_SpatterLab_beta_ver02.txt`).
- **The Virtual Calculator** (2.4.2, build 2026-09-09; `verify/round75/vc_record_r75.txt`): Check said "No errors in the program" at 12:46, and the file that the calculator wrote back, collected before anything ran, is `extras/showcase/SpatterLab_beta_ver02_checked.zip`. The tour of 12:48 to 12:50 has 18 captures in `verify/round75/vc_spatterlab/`. **`verify/round75/read_pictures.py` compares each picture on the screen with its PNG file: all 6,480 pixels are the same, to the last bit, in each of 7 captures.**

## Device checklist (not yet run on a G1 or a G2)

1. Run SpatterLab from the Program Catalog. Does it start with no Check, and does the opening page say "beta ver02"?
2. Soft key Stain. Is there a painted stain in the frame at the right, and is its paper off-white and its stain dark red?
3. Press + and - through the angles. Does the picture change at 15, 25, 37, 52 and 75 degrees, and does the page keep up with the keys?
4. Slide a finger left and right on that page. Does the page follow the finger as fast as beta ver01's did?
5. The steps of beta ver01's checklist, which have not been run either.

## Not yet done

- **A G1 and a G2.** No picture of ours has been drawn on either. Their screens may show the pictures' colours differently from the Virtual Calculator.
- **A name put together by the program**, such as "sxP" joined to a number, was not tried; the program writes each picture's name out.
- **The chaos game and the Lorenz attractor**, the two other new showcase programs.
