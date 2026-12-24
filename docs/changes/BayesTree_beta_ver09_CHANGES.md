# BayesTree_beta_ver09: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round135/build.py BayesTree` builds this version from beta ver08.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. BayesTree answered all four. What it lacked is below: words that its screens used and never said in full, and six numbers on the Diagnostics page that had a name and no word on what they measure.

## What changed

**The first page of Help** ("Help: reading the result") keeps ChatGPT's sentences as they were. Under them it now says what the short forms on this program's screens stand for:

> Words: PPV, NPV = positive and negative predictive value. LR = likelihood ratio. ROC = receiver operating characteristic. AUC = area under the ROC curve. CAS = computer algebra system.

The page now has 9 of the nine lines it can hold.

**6 lines changed** (a piece of each, as the program's text has it):

| Line | It read | It now reads |
|---|---|---|
| 1874 | `"balanced accuracy" + bt_Eq(bt_Cm(bt_fmtp(bacc,3)))` | `"balanced accuracy" + bt_Eq(bt_Cm(bt_fmtp(bacc,3))) + "   (the mean of sens and spec)"` |
| 1878 | `"NND = " + bt_Cm(sNND) + "   (1/J)"` | `"NND (number needed to diagnose, 1/J) = " + bt_Cm(sNND)` |
| 1880 | `"diagnostic OR" + bt_Cm(bt_Eq(sDOR))` | `"diagnostic odds ratio" + bt_Cm(bt_Eq(sDOR))` |
| 1882 | `"F1" + bt_Eq(bt_Cm(bt_fmtp(f1,3)))` | `"F1" + bt_Eq(bt_Cm(bt_fmtp(f1,3))) + "   (harmonic mean of PPV and sens)"` |
| 1884 | `"MCC" + bt_Eq(bt_Cm(bt_fmtp(mcc,3)))` | `"MCC (Matthews correlation coefficient)" + bt_Eq(bt_Cm(bt_fmtp(mcc,3)))` |
| 1886 | `"Cohen κ" + bt_Cm(bt_Eq(sKap))` | `"Cohen κ" + bt_Cm(bt_Eq(sKap)) + "   (agreement beyond chance)"` |

The longest text such a line can show was measured in the calculator's font: 260 pixels of 305; 304 pixels of 305; 279 pixels of 305; 214 pixels of 305; 221 pixels of 305; 220 pixels of 305.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 17 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_BayesTree.py`: 25 checks, 0 failed.
- `verify/standard/tests/test_BayesTree.py`: 185 checks, 0 failed.
- The Virtual Calculator: Check, the first page of Help with its new words, and the 2×2 Diagnostics page with its six new labels (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
