# BAYESTREE for the NumWorks, beta 1: notes (5 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

BAYESTREE is the first small *Statisticle* for the NumWorks, written to Roger's rule of 5 December 2026: less ambitious programs and simpler examples than on the HP Prime. **It has not been run on a real NumWorks yet.** It was run on NumWorks's own simulator, version 26.1.0.

## The one idea

A person tests positive. How likely is it that the person really has the condition? The answer depends on how common the condition is. When few people have the condition, most of the positive tests are false alarms, even with a good test.

## What is on the screen

- **Three numbers at the top**, each a percent:
  - "People who have it": how common the condition is.
  - "Sensitivity (catches)": of the people who have the condition, the share that test positive.
  - "Specificity (clears)": of the people who do not have the condition, the share that test negative.
- **A tree for 10,000 people.** The first split is into the people who have the condition and the people who do not. The second split is into positive tests (+) and negative tests (-). The green box holds the people who have the condition and test positive. The orange box holds the false alarms: the people who do not have the condition and test positive anyway.
- **The answer in two lines**, for example "Test positive (+): 590 people" and "95 of them have it = 16%".

The starting example: 1 person in 100 has the condition, and the test is right 95 times in 100 both ways. Of the 590 people who test positive, only 95 have the condition, which is 16%.

## Keys

- Up and Down: choose one of the three numbers.
- Left and Right: make the chosen number smaller or larger. "People who have it" steps through 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 30, and 50 percent. The two test numbers step through 50, 60, 70, 80, 90, 95, 98, 99, and 99.9 percent.
- Number keys: type any other percent for the chosen number (97.3, for example), then press OK.
- OK or EXE: a page of notes that explains sensitivity and specificity and says what the HP Prime's BayesTree adds (a second test, and dragging with a finger).
- Back: stops the program.

## One file

The program is one file. On the calculator the file is `bayestree.py` (4,839 characters). `bayestree_nw_beta1.py` is the same program with comments for students to read.

## How it was checked

1. **The counts** (`verify_bayestree_nw_beta1.py`): for all 810 combinations of the stepped values and for 2,000 random typed values, the six counts add up, and each count is the exact number rounded to whole people.
2. **Against Bayes' rule:** the percent on the screen is worked out from the whole people in the picture, so that the picture and the answer always agree. Rounding to whole people moves the percent a little. When at least 100 of the 10,000 people have the condition, the largest difference from the exact answer was 0.22 of a percentage point. Over the 810 stepped combinations the largest difference was 1.26 percentage points, at 0.1 percent, where only 10 people have the condition.
3. **On NumWorks's own simulator**, version 26.1.0: the starting picture, Left and Right, Up and Down, a typed value, the notes page, and the Back key (`screens/simulator_bayestree.png`). No error.
4. **Memory:** on 32-bit MicroPython 1.17, the program needed 20 KB of working memory. The calculator has 64 KB.

## Not tested

- No real calculator yet: the speed of redrawing and the feel of the keys are not known.
- Only software version 26.1.0 was read and run.
