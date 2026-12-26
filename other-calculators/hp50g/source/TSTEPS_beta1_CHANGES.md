# TSTEPS beta 1: a new program (26 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the code, the drafting and the checking were done with Claude (Anthropic) in December 2026.*

DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes.

**Status: a draft. It has NOT run on any HP 50g, real or emulated.** It has run only in a model of the calculator on a PC. It is not in the download, not in the README's table and not on the website, and there is no file for the SD card yet.

## What the program is

TSTEPS is one of the two showcases of *Statisticles Classic*, the HP 50g collection. The student gives a short list of numbers and a population mean, mu. The program then works out the mean, the variance and the one-sample t statistic, one key press at a time. Each screen says what to press, why, and what the stack looks like after it.

Every number on the way is an exact fraction, such as 22/5 or 98/33. Nothing is rounded until the square root at the very end (and not even then, when the root is itself a fraction). The p-value is a decimal, and the results page says so in words.

## What it shows

1. A menu, "Where is your sample?": the example, a pair of lists with and without an outlier, a typed list, or a list of numbers that is already on level 1 of the stack. A number on level 2 above that list is offered as mu.
2. A form with two boxes: the data and mu.
3. **MEAN**: n + 1 steps. Add the values, then divide by n.
4. **VARIANCE**: 4n steps. Each value's distance from the mean, squared, is added to a sum that waits on level 2; the sum is divided by n - 1.
5. **t STATISTIC**: 7 steps, or 8 when the mean is below mu. t squared as an exact fraction, then its square root, then the sign.
6. The results: n, df, mean, variance, t squared, SD, t and the two-sided p-value. An exact answer is shown as a fraction with its decimal value after it (22/5 = 4.4), when there is room; the others are marked "(decimal)". Then what p means, in plain words.
7. A menu: Steps again, Results again, Change numbers, Exit.

The soft keys on a step are NEXT, BACK, SKIP (to the end of this part), HELP and EXIT. Help says how the stack works, how to do the same steps on your own 50g, and what the words mean.

At the end the program puts back every setting that it changed. If the results page was reached, it leaves six labelled answers on the stack: `n`, `Mean`, `Var` and `t^2` as exact numbers, then `t` and `p`.

## Limits

2 to 30 numbers, each from -999 to 999 with at most 2 decimals, and mu the same. If all the values are equal, the variance is 0 and the program says why there is no t. A decimal such as 2.5 is shown as the fraction 5/2.

With these limits no fraction is longer than 29 characters, and a stack line has room for 30.

## The example

2, 4, 4, 5, 7 against mu = 3: mean 22/5, variance 33/10, t squared 98/33, t = 1.72328087371, df = 4, two-sided p = 0.1599.

**An outlier, in two lists** (from Gemini's design): 8, 9, 10, 11, 22 has the mean 12 and the variance 65/2. Without the 22 the mean is 19/2 and the variance 5/3. One value moves the mean by 5/2. The form starts these two with mu = 0, which the student can change.

## What came from Gemini's design of 26 December

Gemini's "HP 50g Showcase Extras" spec was read after the first draft. Taken into it: the two outlier lists, mu from level 2 of the stack, `n` among the answers left on the stack, the decimal value beside each fraction on the results page, and the approved wording of the teaching-aid line. Its numbers were checked and are right (12, 19/2, a shift of 2.5).

Kept as they were, for Roger to decide:

- **mu when none is given:** the spec uses 0. The draft leaves the box empty and asks, so that nobody tests against 0 without knowing it.
- **t:** the spec shows a root sign where the root is clean. The draft shows t squared as a fraction, and t as a fraction when the root is exact.
- **Folder:** the spec wants an "HP 50g Showcase" folder of its own. The draft sits beside the other 50g programs, outside the download, as ExactLab does.

## What came from ChatGPT's copy of 26 December

ChatGPT edited the words on the steps, the form, the message for equal values, the p-value page and Help (`Statisticles_Classic_Screen_Copy_Dec26.md` in Drive, section RPNSTACK). All of it is in the program, matched by its text, with these four differences:

- **"probability", not "chance".** The p-value page reads "p is the probability of a t this far from zero or farther, in either direction", because "probability" is the word the *Statisticles* use.
- **The teaching-aid line** keeps the approved wording, "Teaching aid only. Not validated for clinical, forensic or legal use."
- **Help has three rows more**, on taking the list and mu from the stack, which the program could not do yet when the copy was written. It has 44 rows, five pages on a 50g.
- **Six labelled answers are left on the stack, not five.** `n` came in with Gemini's design.

What the copy asks to have checked was checked in the PC model: mu = 3, 5.8 and 4.4 with the example (t = 1.7233, -1.7233 and 0; p = 0.1599, 0.1599 and 1.0000; one more step when t is below 0), the refusal of { 4 4 4 }, and HELP from four different steps and back. The key presses that Help describes for the student's own 50g (R= and R~, EVAL, the square, ->NUM) can only be checked on an emulator or a calculator.

## How the exact arithmetic is done

- This is the first of our 50g programs that needs exact mode (flag -105 clear). Every number in the text is still written with a decimal point, and an exact whole number is made only by `R→I`, so the text compiles to the same program in exact or in approximate mode.
- The data are multiplied by 1, 10 or 100, so that everything is done in exact whole numbers; `GCD` brings each fraction to its lowest terms. No algebraic object is used on the way, because the 50g can leave a sum such as `22/5-3` as it is until EVAL is pressed. Help tells the student that.
- The input form runs in approximate mode (our Lessons Learned, rule 6), and exact mode is set again after it.
- Flags changed and put back: -3, -17, -40, -51, -102, -103, -105, -120 and the number format, also after an error or the ON key.
- `R→I`, `I→R` and `GCD` are not on the HP 48G series, so the program does not run there.

## How it was checked

All of this was on a PC, by `verify/verify_TSTEPS_beta1.py` (its output is beside it).

**The model.** `verify/rpl_model_v1.py` reads the program's own text and runs it. It was written from HP's *Advanced User's Reference* and our Lessons Learned. It holds no HP ROM or code, and it stops at any command or any kind of argument that it does not know. As a test of the model, PCTILE beta 1 gives in it the same nine answers, digit for digit, that are on record from the emulator, and TTEST beta 2a gives its usual result line.

**The checks** (47,781, none failed):

- More than 170 whole lessons, step by step: the example, whole numbers, decimals, numbers below 0, 30 values at the ends of the range, exact roots, t = 0. A small RPN machine follows the words on the screen ("Type 22/5, press -") in Python's own exact fractions and must end each step with the stack that the screen shows. The results are compared with Python's fractions and, for p, with mpmath.
- TTEST beta 2a, given the mean 4.4 and the SD 1.81659021246, agrees: t = 1.723, df = 4, p = 0.1599.
- BACK shows the same pages as NEXT did; SKIP, HELP and the menus go where they say.
- 88 stops by EXIT and by the ON key, from four different sets of settings: every setting came back and the stack below was not touched.
- 12 kinds of wrong input: each is refused with a sentence, and the form keeps what was typed.
- No text is wider than the screen or lies on another, on the 80-row screen and on a 64-row screen.
- Ten faults were put into copies of the program on purpose. The checks caught all ten.

`verify/TSTEPS_beta1_model_screens.png` shows eight screens as the model draws them. The letters are a PC font, not HP's.

## What has NOT been tested

- **Any HP 50g, real or emulated.** So these are open: whether the text compiles there; how long a step takes to draw and how long 30 values take to work out; how the small font, the menus and the form look; whether `GCD`, `R→I` and the ON key behave as the manual says; and whether the lines in Help about R= and R~, EVAL, the square and ->NUM match what the calculator shows.
- **The file for the SD card** (`programs/TSTEPS`) must be made on the emulator from the source.
- **The HP 49G, 49g+ and 48gII.** The program allows for a 64-row screen, but that was tried only in the model.
- **Overlap with the HHC 2026 programs** and with RPL Lessons Learned v10a, which are only on Roger's PC.

## First run on the emulator or a real HP 50g

1. Load the source and compile it. Note its size and checksum.
2. Put the calculator in approximate mode, 3 FIX, with the clock on. Run TSTEPS and choose "Example, 5 values", then OK.
3. NEXT through the 33 steps. Step 6 of MEAN should show 22/5, step 20 of VARIANCE 33/10, and step 6 of t STATISTIC 98/33. Time one step from key to picture.
4. Results: mean 22/5 = 4.4, variance 33/10 = 3.3, t squared 98/33, about 2.9697, SD 1.8166, t 1.7233, p 0.1599.
5. Exit. The stack should hold the six answers, and approximate mode, 3 FIX and the clock should be back.
6. Run it again and press ON in the middle of a step. The settings should be back.
7. Run it from exact mode with 3 on level 2 and { 2 4 4 5 7 } on level 1, and choose "List on the stack".
8. Type 30 values with 2 decimals, and time "Working...".
9. Do the steps by hand on the stack in exact mode, as Help says, and compare each one with the screen.

## The name

TSTEPS is Roger's choice (26 December 2026). The program was drafted as RPNSTACK, and Gemini's design still uses that name. TSTEPS is not a word in HP's *Advanced User's Reference* or *User's Guide*, so it is not one of the 50g's own commands.

## Text on the screens, after ChatGPT's copyedit

A line holds 32 characters, a menu line 21, and a message box 6 lines of 15. A number in angle brackets is filled in by the program.

**Steps.** Top lines: `MEAN: step <i> of <m>`, `VARIANCE: step <i> of <m>`, `t STATISTIC: step <i> of <m>`

| What to press | Why |
|---|---|
| Type <value> | Start with the first value. |
| Type <value>, press + | Value <i> goes into the sum. |
| (the same, for a decimal) | Value <i> is <2.5>. |
| Type <n>, press / (divide) | Mean = sum divided by n. |
| Type <value> | Value <i> of <n>. |
| Type <mean>, press - | Value minus the sample mean. |
| Press the x^2 key | Square this difference. |
| Press + | Add to the sum of squares. |
| Type <n - 1>, press / (divide) | Divide by n-1 for the variance. |
| Type <mean> | Start with the sample mean. |
| Type <mu>, press - | Sample mean minus mu. |
| Press the x^2 key | Square the difference. |
| Type <variance> | Use the sample variance. |
| Type <n>, press / (divide) | Sample variance / n = SE^2. |
| Press / (divide) | This gives t^2 exactly. |
| Press root key, then ->NUM | This root needs rounding. |
| Press the square root key | The root gives the size of t. |
| Press the +/- key | Mean below mu. Make t negative. |

Under the stack: `Level 1 is <4.4>`, `Level 1 is about <2.9697>`, `A decimal, rounded`, `Exact value`.

**Results.** `RESULTS: n = <5>, df = <4>`, `Mean`, `Variance`, `t squared`, `The fractions are exact.`, `SD`, `t`, `p`, `<22/5> = <4.4>`, `<98/33>, about <2.9697>`, `(decimal)`, `< 0.0001`, then:

> The p-value is always a decimal on this screen.
>
> If the test assumptions hold and the population mean is <3>, p is the probability of a t this far from zero or farther, in either direction.

**Menus and form.** `Where is your sample?`, `What next?`, `One-sample t test`, `Data:` (2 to 30 values, e.g. { 2 4 7 }), `mu:` (Mean to test against), `Working...`; choices: `Example, 5 values`, `With an outlier`, `Outlier left out`, `Type a list`, `List on the stack`, `Steps again`, `Results again`, `Change numbers`, `Exit`

**Message boxes.**

- Please fill in both boxes.
- Please give at least 2 numbers.
- Please give 30 numbers or fewer.
- Use ordinary numbers only, like { 2 4 4.5 }.
- Each number must be from -999 to 999, with at most 2 decimals.
- All the values are equal. SD is 0, so t is undefined.

**Help.**

```
HOW THE STACK WORKS
Follow a one-sample t test.
Press NEXT to see each step.
Watch now. Try the keys later.
RPN puts the numbers first.
Example: 3 ENTER 4 + gives 7.
Level 1 holds the result.
Read the stack from the bottom.
- means level 2 minus level 1.
/ means level 2 over level 1.

TRY IT ON YOUR OWN 50g
Use RPN entry and exact mode.
Look for R= at the top.
To get R= from R~, hold right
shift and press ENTER.
For 22/5, press 22 ENTER 5 /.
If you see 22/5-3, press EVAL.
The result is 7/5.
For x^2, press left shift,
then the square root key.
For ->NUM, tap right shift,
then ENTER for a decimal.

IN THIS LESSON
NEXT and BACK move one step.
SKIP jumps to each part's end.
HELP opens these pages.
EXIT restores your settings.
n counts the sample values.
mu is the mean you are testing.
SD measures the sample spread.
Variance is SD squared.
SE = SD divided by sqrt(n).
t = (sample mean - mu) / SE.
If t is negative, the sample
mean is below mu.
df = n - 1 for this test.
To use a list from the stack,
put mu on level 2 and the list
on level 1 before you start.
Teaching aid only. Not validated
for clinical, forensic or legal
use.
```

## Files

- `source/TSTEPS_beta1.txt`: the program text. `source/TSTEPS_beta1_CHANGES.md`: this note.
- `verify/rpl_model_v1.py`, `verify/verify_TSTEPS_beta1.py`, `verify/verify_TSTEPS_beta1_output.txt`: the model, the checks and their output.
- `verify/TSTEPS_beta1_model_screens.png`: sample screens from the model.
