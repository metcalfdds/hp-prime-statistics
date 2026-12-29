# EXACTLAB beta 1: a new program (26 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude (Anthropic) in December 2026.*

DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes.

**Status: a draft. The program has run only in a PC model of the calculator. It has not run on an emulated or a real HP 50g.** It is one of two showcase programs for *Statisticles Classic* that Roger chose on 26 December 2026. It is not in the zip, the README's table, the website or any download. Roger decided the same day that nothing is merged until it has run on the emulated 50g.

## What it is

ExactLab shows what an HP 50g does that a 12-digit calculator cannot: it keeps a whole number of any size, with nothing rounded. The student picks a whole number D, and the program finds the smallest whole numbers x and y (y not 0) that make x² − D·y² = 1. For D = 61, x is 1,766,319,049. For D = 661, x has 38 digits.

The idea came from ChatGPT's request of 26 December 2026. Similar free solvers exist (below). What this one adds is the lesson: every step, a check that the student can read, plain words, and no extra library.

## What it shows

1. A menu: Solve for a D, Unfold a fraction, Help, Exit. Once a D has been solved, the menu also offers See the answer and See the steps.
2. **The answer** comes first, with every digit of x and y and how many digits each has.
3. **The check.** x² and D·y² are written out in full, and their exact difference is 1. Then the same check is done in ordinary 12-digit numbers. For D = 661 those give 1.E63 in the PC model. The program works this out on the calculator each time, so a real 50g may show another wrong number there.
4. **The steps.** The square root of D is unfolded into a continued fraction, one line for each term.
5. **A picture** of the terms as bars. It shows that they repeat, that each pass ends with a tall bar (twice the first term), and that the rest of a pass reads the same from both ends.
6. **The fractions p/q** that the terms build, each with its test number p² − D·q². The first one whose test is 1 is the answer.
7. What it means: x/y beside the square root of D, a little history, other values of D to try, and EuclidLab on the HP Prime.
8. **Unfold a fraction** does the same for an ordinary fraction. 355/113 gives the terms 3, 7 and 16, and the simpler fractions 3/1 and 22/7 on the way.

A perfect square, such as D = 4, is refused on a page that gives the reason. F1 goes on, F5 (SKIP) leaves the long steps, F6 (EXIT) ends the program. At the end the program puts back every setting that it changed and leaves x and y (and CF, the terms of the last fraction) on the stack with labels.

Pictures from the PC model, in letters drawn for the model and not HP's: `verify/EXACTLAB_beta1/screens/`.

## ChatGPT's wording (26 December 2026)

ChatGPT edited the screen and Help text the same day (`Statisticles_Classic_Screen_Copy_Dec26.md`, section EXACTLAB). All of its replacements are in the program, Help word for word. The arithmetic, the keys and the limits did not change. Five small things around its words are ours:

- The words "To 9 digits" moved from the text to the note at the bottom of the page of simpler fractions, because the values there are rounded.
- That note is short on purpose. A longer one was not fully covered by "Working...". The checks found this.
- On the refusal page, (x-2*y) is written without spaces, so that it is not broken over two lines.
- The page that compares x/y with the square root now ends after the comparison, because the new text did not fit on it with the sentences that followed.
- "Compare D = 61 with D = 60" starts a page of its own.

Each fact in the new wording that arithmetic can test was tested: D = 60 gives 31 and 4, with 961 and 960 on the check page; 22/7 is 1/791 above 355/113; in the PC model, the 12-digit check gives 1 only when x² has 12 digits or fewer; the terms before the tall bar read the same in reverse; and a session of fractions alone leaves CF and not x or y.

## Limits

- D is a whole number from 2 to 1,000 that is not a perfect square. The longest case is D = 661, with 77 steps after the first term.
- The two numbers of a fraction are whole, from 1 to 999,999. That keeps every division on one line of the screen.
- It is written for the HP 49G, 49g+, 48gII and 50g. It cannot run on the HP 48G series, which has no exact whole numbers.

## How it was checked

Everything here was done on a computer, in Python, by `verify/EXACTLAB_beta1/verify_EXACTLAB_beta1.py`. Its output is beside it: 57 checks, none failed.

The script runs the program's own text in `rpl50_model_v1.py`, a small model of the calculator's User RPL that was written for this program. **The model is not an emulator.** It holds none of HP's code or ROM, and it follows HP's *Advanced User's Reference Manual* for the commands that it knows. It stops with an error on any command, name or kind of number that it does not know, and it refuses to mix exact and ordinary numbers. As a test of the model itself, it ran PCTILE beta 1, and got the nine answers that PCTILE's note records from the emulated 50g.

- **Every D from 1 to 1,000:** the 969 answers are exact, and each equals the smallest solution that SymPy finds by its own method. The 31 perfect squares are refused. For the 55 smallest cases, trying y = 1, 2, 3 and so on finds the same pair.
- **The numbers in the request:** D = 61 gives 1,766,319,049 and 226,153,980; D = 661 gives 16,421,658,242,965,910,275,055,840,472,270,471,049 and 638,728,478,116,949,861,246,791,167,518,480,580; D = 4 is refused with a reason; 355/113 gives 3, 7, 16.
- **Every line of every page** for 147 values of D on an 80-row screen and 10 on a 64-row screen (2,293 pages) was read back and worked out again. No line is cut off or covered.
- **362 fractions:** every division, term, simpler fraction and lowest-terms sentence.
- **Settings and the stack:** four different starting settings; EXIT and the ON key on each of 24 pages; Cancel in every menu and form; 13 kinds of wrong input.
- **400 sessions of random keys and input** (9,254 pages), with no error and nothing left behind.
- **Three faults put in on purpose.** With two of them checks failed, as they should. With the third, a wrong step in building q, the program never reached an answer and the run did not end.

## What has NOT been tested

- **Any HP 50g, emulated or real.** The emulator and HP's ROM are on Roger's PC, and HP's license does not let anyone pass the ROM on.
- **Speed.** Nothing is known about it yet. The 77 steps of D = 661 need timing.
- **How the calculator itself does these things**, which the model takes from the manual or from our earlier programs: `R→I` and `I→R` on numbers of up to 38 digits; `→STR` of an exact whole number (plain digits, no point); a form opened in approximate mode and exact mode set again afterwards; `4. FIX` in use while exact numbers are on the stack.
- **Overlap with the HHC 2026 files**, which are only on Roger's PC.
- **The newest RPL Lessons Learned (v10a)**, also only on the PC. Version 7 was used.
- The compiled file for an SD card (`programs/EXACTLAB`) does not exist yet. It has to be made on the emulator.

## Checklist for the first run on the emulated 50g

1. Load `source/EXACTLAB_beta1.txt` and compile it with `STR→`. It should compile without an error in exact mode and in approximate mode, and give the same checksum in both.
2. Read Help. Then put 3.5 on the stack, set 3 FIX and approximate mode, and turn the clock on. Run EXACTLAB, choose Solve for a D, and leave 61. The answer should be the pair above.
3. Go through every page with F1. Compare each with `EXACTLAB_beta1_D61_model.png`. Note the number that the ordinary 12-digit check gives.
4. Choose Exit. x and y should be on the stack above 3.5, with 3 FIX, approximate mode and the clock as they were.
5. Run D = 661, with the emulator at the real calculator's speed. Time from OK to the answer, and the slowest page after it.
6. Try D = 4, 0, 1,001 and 2.5, and an empty box. Press Cancel in each form and menu, and ON on a page. The settings should be put back each time.
7. Unfold 355/113, 6/4, 113/355 and 832,040/514,229 (28 divisions).
8. Repeat steps 2 and 3 on the emulated 49G or 48gII (64 rows).
9. Save the compiled program as `programs/EXACTLAB`.

## Sources

- J. J. O'Connor and E. F. Robertson, "Pell's equation", MacTutor History of Mathematics Archive, University of St Andrews (read 26 December 2026): Brahmagupta 628, Bhaskara II 1150 with D = 61 among his examples, Fermat's challenge of 1657 with D = 61, Lagrange, and why Euler's name for it is thought to be a mix-up.
- Hewlett-Packard, *HP 50g / 49g+ / 48gII graphing calculator advanced user's reference manual*: `R→I`, `I→R`, `→STR`, `→TAG`, `FLOOR` and the system flags.
- Other free programs, not used or read as code: Pellian Equations and Convergents of Continued Fraction (John Keith), and Ratio to Continued Fraction (Joseph K. Horn), all at hpcalc.org.

## Files

- `source/EXACTLAB_beta1.txt`: the program text.
- `source/EXACTLAB_beta1_CHANGES.md`: this note.
- `verify/EXACTLAB_beta1/`: the model, the checking script, its output and two sheets of pictures.

## All the words on the screen, after ChatGPT's edit

A line holds 32 letters at most. A soft-key label holds 5, the note beside the soft keys 21 (16 beside SKIP), a menu choice 21. Text that is broken across lines here is broken the same way in the program.

```
[Helpers]
Working...      
 term 
 digits/
 digits

[1: the menu]
ExactLab: find x, y
Solve for a D
Unfold a fraction
Help
Exit
See the answer
See the steps

[2: ask for D, then find x and y]
Solve x^2 - D*y^2 = 1
2 to 1,000. Skip squares.
Please type a number for D.
D must be a whole number from 2 to 1,000.
 is a perfect square: 
 times 
So x^2 - 
*y^2 is the same as (x-
*y) times (x+
Two integers with product 1
must both be 1 or both be -1.
So the two factors are equal.
That forces y to be zero.
We want positive x and y.
Choose a number from 2 to
1,000 that is not a square.
Try 2, 3 or 5.
NEW D
No positive pair
Working...

[3: the answer]
Smallest answer for D = 
Digits: x has 
, y has 
CHECK
Nothing rounded

[4: the check, exactly and then in 12-digit decimals]
Exactly: x^2 - 
The 12-digit decimal check
also gives 1 in this case.
Will it always work?
The same check with 12-digit decimals gives 
. Compare it with the exact answer, 1.
STEPS
The check

[5: the terms of the square root]
Let r be the square root of 
. Its decimal value is about 
The whole part, 
, is term 0. Divide 1 by the part left over. That gives 
about 
. Its whole part is 
. Repeat.
We keep (r+m)/d exact.
Here m and d are integers.
Read the decimal as an estimate.
The term is the whole part.
SKIP goes back to the menu.
NEXT
Terms
NEXT
To 4 decimals

[6: a picture of the terms, and what it shows]
Terms 1 to 
, tallest 
NEXT
High bar ends it
The terms after term 0 repeat forever. One pass has 
 term.
 terms.
A pass always ends with twice term 0: 2 * 
Read the terms before the peak
in reverse order. You get the
same list.
NEXT
The pattern

[7: the fractions p/q that the terms build]
Build a fraction p/q with each
new term. Watch how the values
approach r.
new p = term * last p
        + the p before it
new q = term * last q
        + the q before it
Test each one: p^2 - 
*q^2. Stop when the test is 1. That p is x, and that q is y.
Read each row from the left:
term number, p/q, then test.
Long entries show digit counts.
NEXT
Fractions
NEXT
p/q, then test

[8: what it means]
Compare x/y with the square root of 
. Here are the decimal estimates.
root = 
The displayed values match.
This is the smallest pair of
positive integers that works.
There are infinitely many.
Brahmagupta worked on this in
628. Bhaskara II solved D = 61
in a book of 1150, and Fermat
set it as a challenge in 1657.
It is called Pell's equation.
Compare D = 61 with D = 60.
How many digits does x lose?
Then try 13, 109, 661 and 991.
On the HP Prime, EuclidLab
uses the same kind of steps on
two whole numbers.
MENU
What it means

[10: ask for a fraction, then unfold it]
Unfold a fraction
Top:
A whole number, 1 to 999,999
Bottom:
A whole number, 1 to 999,999
Please fill in both boxes.
Use whole numbers from 1 to 999,999.

[11: the divisions]
Divide. Then divide the last
divisor by the remainder. Stop
when the remainder is 0:
NEXT
Divisions

[12: the terms, and the fractions that they build]
 unfolds to these terms, the whole parts of the divisions: 
Each row uses one more term.
Compare the decimal values.
NEXT
To 9 digits

[13: what the fraction's terms mean]
The last divisor, 
, is the largest whole number that divides both 
 and 
 In lowest terms the fraction is 
A fraction's terms always end.
For a nonsquare integer D > 0,
the terms of sqrt(D) repeat.
Try 355/113. Its terms are
3, 7 and 16. Stop before 16
and you get 22/7. The two
fractions differ by just
1/791. Both are close to pi.
On the HP Prime, EuclidLab
shows the same divisions.
MENU
What it means

[15: Help]
ExactLab beta 1
Statisticles Classic
WHAT CAN ROUNDING HIDE?
Give D a value. We find x and
y so x^2 is 1 more than D*y^2.
Can you see that 1 using only
12 digits?
SOLVE FOR A D
Choose Solve for a D.
Enter 2 to 1,000. Skip squares.
Press OK (F6). Look for the
smallest positive integers with
x^2 - D*y^2 = 1.
Press F1 to check the answer.
Compare D = 60 with D = 61.
What changes with 12 digits?
UNFOLD A FRACTION
Choose Unfold a fraction.
Enter 355 on top and 113 on
the bottom. Press OK (F6).
F1 shows the next page.
Look for the terms 3, 7, 16.
Try stopping after 3 and 7.
Which fraction do you get?
KEYS AND RESULTS
F1 moves forward.
F5 goes to the menu when
SKIP appears above the key.
F6 exits on a lesson page.
On exit, a solved D leaves x
and y on the stack. A fraction
leaves its terms labeled CF.
Teaching aid only. Not for
forensic, clinical or legal use.
MENU
Help
```
