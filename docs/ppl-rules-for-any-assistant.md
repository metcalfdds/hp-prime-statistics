# HP Prime PPL: the rules, condensed for any AI assistant

*Version 5, 16 December 2026, with two rules about `LOCAL` corrected on 24 December 2026, one on the words of an instruction added on 29 December 2026, and one on a name declared twice added on 2 January 2027: a distillation of the Lessons Learned (`docs/lessons-learned_v7zzzw.md`) for a model with a small context window: about 6,200 words of rules and of the steps by which we test a program, and an example program of about 150 lines. Flat rules, no history, no evidence; the long document has both. Every rule here was found on an HP Prime G1 or G2 running the 2026-09-09 firmware, or on HP's Virtual Calculator of the same build. Version 1 (5 November 2026) was made from v7q; version 2 added number-only input fields, the limits of `STRING` and `STUDENT_CDF`, the second-pass standard deviation, the built-in apps' lists, more on touch and on the Python bridge; version 3 added a menu's eight items and 31-character title and the box of a returned line; version 4 (17 November 2026, from v7zx) added how a statistic's letter is written on the screen and the change-sign key in a form. Version 5 adds what the Lessons Learned found from v7zy to v7zzzw: the first line and the four Home settings that every program sets, the syntax that Check refuses (`MOD(a, b)`, `STEP -1`, a parameter named after a command, a variable spelled like a routine), lists (`SIZE`, arithmetic element by element, `DIFFERENCE`, `EQ`), how many of the 12 digits a screen may show, how a message box and `TEXTOUT_P` cut text, pictures inside a program, ordinary programs rather than apps, and the steps by which we test a program (section 12; Lessons Learned section 17 has them in full); its example is version 4 since 29 December 2026. Roger Metcalf, 2026; written with AI assistance (Anthropic Claude).*

**How to use this file with a model.** Put the whole file in the system prompt. Set the context length to at least 32,768 tokens and, for a reasoning model, the output budget to at least 16,384. Ask for one small program at a time. Run the checks of section 12 on what comes back (at the least the gate and the case scan) and paste their error lines into the next turn. The example at the end passes all of them; ask the model to imitate it. A program that passes every check on a PC can still fail on the calculator, so call it tested only after it has been Checked and run on HP's Virtual Calculator or on a calculator.

## 1. What PPL is and is not

- PPL is the HP Prime's own language. It is **not** Python, TI-BASIC, or BASIC. Blocks are `BEGIN … END;`, `IF … THEN … ELSE … END;`, `FOR i FROM a TO b DO … END;`, `WHILE … DO … END;`, `REPEAT … UNTIL …;`, `CASE IF … THEN … END; … DEFAULT … END;`. Every statement ends with `;`. Assignment is `:=`. Equality test is `==`. Not-equal is `<>`. Comments are `//` to end of line.
- A program file holds one or more routines. `EXPORT Name()` makes a routine appear in the program catalog; helpers are declared without `EXPORT`. Every routine in every program on the calculator shares one name pool, matched ignoring case, so helper names must be unique across programs: prefix them (`tbCalc`, `tbShow`).
- **Every program's first line is `#pragma mode( separator(.,;) integer(h32) )`**, which fixes the decimal point and the separators for that program whatever Home's settings are (a program without it stopped the Virtual Calculator at Run). **Every `EXPORT` routine then sets Home's four settings as its first statement after its `LOCAL` lines:** `HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;` (digit grouping 123,456.789, Standard number format, Radians, Textbook entry). With a comma as Home's decimal mark, `STRING` writes a comma inside a running program too, and a routine that puts commas into big numbers then puts them into the decimals as well: 0.9772 came out as 0,9,772.
- **A program that students load is an ordinary program, not an app.** An app that arrives as files (dragged by the Connectivity Kit, or copied into the Virtual Calculator's folder) brings its program uncompiled, so the app opens on a view of its own until its program is pasted in again; an ordinary program is compiled the first time it runs.
- Reals carry 12 significant digits, so `x := x + step` leaves x unchanged once the step is below x's last digit: a stepped loop can then run for ever. Count the steps instead, or keep the step far above x's 12th digit. There is no integer type. Lists are `{1, 2, 3}`, indexed from 1, `L(2)`. `SIZE(L)` is a list's length (`DIM` of a list gives a list of 1s), and `L(0)` is its last element. Strings are `"…"`, `DIM(s)` is a string's length, `+` concatenates, `MID`, `LEFT`, `RIGHT`, `INSTRING` are the tools.
- Use PPL for everything that draws or reacts to keys. Use MicroPython only for a compute-heavy engine that needs a real speed-up, and keep a pure-PPL fallback (section 8). Use the CAS only for exact or symbolic text, behind a guard (section 9).

## 2. Structure and syntax that the Prime rejects

- At most **16 arguments** on any routine or built-in call. Pack more into a list.
- `LOCAL` lines carry at most **6 names**, our rule (the calculator takes 8 and refuses 9). Split longer lists across several `LOCAL` lines.
- Put every `LOCAL` **at the top of its routine**, before any statement: our rule, and our checker reports any other place. (The Virtual Calculator accepted a `LOCAL` inside `IF`, `FOR`, and `CASE` on 24 December 2026.) Declare at the top, assign later.
- A routine **cannot change its caller's variables**: parameters pass by value. State shared between routines lives in file-level variables declared with `LOCAL` after the `EXPORT` line, or in `EXPORT`ed globals.
- **Never write a `//` comment inside an open bracket**, such as inside a multi-line `CHOOSE` list or a `{ … }` list. The editor reports a syntax error at the closing bracket.
- Write exponents with a capital `E`: `1E10`, `-1E10`. Lowercase `e` is a reserved name.
- `FOR i FROM 2 TO 1 DO … END;` runs zero times, which is fine; `STEP` is a keyword, so `FOR … STEP 4` is the only place it may appear.
- **Count down with `DOWNTO`**: `FOR i FROM 10 DOWNTO 1 DO … END;`. `FOR i FROM 10 TO 1 STEP -1` runs no times at all, and Check does not say so.
- **`MOD` goes between its two numbers**: `17 MOD 5` is 2. `MOD(17, 5)` is "Syntax Error" at Check.
- **Define a helper above the first routine that calls it.** Our programs keep to this order, which needs no forward declaration. (A build of ours that called a routine defined further down the file was Checked and ran on the Virtual Calculator, so this is our habit rather than a limit that we have seen the calculator enforce.)
- These pass a casual reading and are "Syntax Error" at Check: a file-level variable spelled exactly like a routine of the same file (`LOCAL tpCm;` beside a routine `tpCm`), a file-level variable that is declared twice (`LOCAL awMn;` in two places), a parameter named after a built-in command (`MAX` as a parameter), and `EXPORT` of one of Home's letters A to Z (`EXPORT G;`).
- Keep executable code ASCII. Symbols belong in strings and comments only. Write π as `3.14159265359`.
- `EXPORT` on a helper puts it in the Program Catalog, where a student can run it by mistake. Export only the entry point and the results a student is meant to read from Home.
- Distribute programs as plain `.txt` files pasted into the HP Connectivity Kit's program editor. Never rename a `.txt` to `.hpprgm`; that format is binary.

## 3. Names

- A name must not match a **built-in command or function, ignoring case**. `LOCAL csC` at the top of a file is a syntax error because `CSC` is the cosecant (inside a routine the Virtual Calculator let it pass on 24 December 2026; do not rely on that); `ans`, `ci`, `fp`, `ip`, `ln`, `re`, `im`, `sign`, `e`, `i`, `x`, `K`, `G1` to `G9` are all taken. Check every new name against the built-in list (`tools/HP_Prime_Builtin_Names.txt`).
- A parameter name is checked more strictly than a `LOCAL`: `fp` fails as a parameter even where `LOCAL fp` parses.
- Avoid bare single-letter lowercase names altogether: `x` is the CAS variable, `i` the imaginary unit, `e` the constant.
- Prefix every helper routine with a two- to four-letter tag for the program (`tbShow`, `cs_Grid`, `sr_SRCDF`; letters only, the fleet checker reads `tb` or `cs_` as the tag), and every local with a tag for its routine (`shX`, `drT`), so names never collide and greps are easy.
- **No two names of one program may differ only in case** (`glOd` and `glOD`): the calculator matches names ignoring case and takes one for the other. Check a new name against the CAS's commands too, some of which the built-in list lacks (`idn`).
- Never use `K`, `X`, `A` to `Z` as loop or `MAKELIST` counters; they are Home's variables and the program overwrites them. Use a `LOCAL`.

## 4. Numbers and built-ins

- `STRING(value, 2, d)` prints `d` fixed decimals. Mode 1 ignores `d`. A value below 10^(-d) in mode 2 prints in scientific form, so print a tiny p as `"p < 0.0001"` instead of letting it switch. **`d` can be at most 12**: `STRING(0.5, 2, 13)` is "Invalid input", so cap a number of decimals worked out from the data. Fixed output also holds at most 12 significant digits and turns scientific from 1E12. The safe form is `STRING(ROUND(x, d), 2, d)`. `STRING(value, 3, d)` is scientific: `STRING(0.00015, 3, 1)` is "1.5ᴇ-4".
- `STRING()` writes a minus sign as `CHAR(8722)`, not ASCII 45, and the exponent's E as `CHAR(7431)` (ᴇ). Test for the scientific form with `INSTRING(s, CHAR(7431)) > 0`, never by matching the text. Never build text for the CAS or for Python with `STRING()`.
- `ROUND(x, d)` rounds halves away from zero. `IP`, `FP`, `FLOOR`, `CEILING` exist. `x^0.5` is the square root to use in code (the √ sign is not ASCII).
- **Never compute an upper tail as `1 - CDF`**: with 12 digits the difference is exactly 0 once the tail is below about 5E-13. Normal upper tail: `NORMALD_CDF(m, s, 2*m - t)`. Chi-square with 1 df: `2*NORMALD_CDF(0, 1, -(x^0.5))`; with 2 df: `EXP(-x/2)`; with more df, the finite sum of positive terms (even df: `EXP(-x/2)` times `1 + h + h^2/2! + …` with `h = x/2`; odd df: `2*NORMALD_CDF(0,1,-(x^0.5)) + (2*x/3.14159265359)^0.5 * EXP(-x/2) * (1 + x/3 + x^2/15 + …)`). A right-tail quantile is `-NORMALD_ICDF(0, 1, alpha)`, not `NORMALD_ICDF(0, 1, 1 - alpha)`.
- Build probabilities from **positive terms**; an alternating sum loses all its digits when the answer is small.
- **Take a standard deviation from the deviations, in a second pass**: compute the mean first, then the sum of `(x - mean)^2`. The shortcut `Σx² - n·mean²` loses its digits when the mean is large next to the SD (data near 10^8 with s = 3.03 came out as 2.98). Wrap a variance in `MAX(0, …)` before the square root.
- **Work in logarithms** where a power or a product can pass 1E499, and **scale before squaring**: `(s1^2/n1 + s2^2/n2)^0.5` with s = 1E-300 squares to 0, and with 1E300 to infinity; factor out the larger s first. An exact test that multiplies binomial coefficients builds each log coefficient from the one before, `LN C(m, k+1) = LN C(m, k) + LN((m - k)/(k + 1))`: no factorial, nothing overflows.
- `CHISQUARE(df, x)` is the **density**, not a tail. `CHISQUARE_CDF`, `CHISQUARE_ICDF`, `FISHER_CDF`, `FISHER_ICDF` accept **whole-number df only**; the densities and the Student functions take any df.
- `STUDENT_CDF` loses its digits at a huge df: at t = -1.96 it is right to 8 digits at df 10^6, gives 0.023 for 0.025 at df 10^12, and 0.5 from df 10^15. Cap a typed sample size (a million keeps the df below 2×10^6).
- `BINOMIAL(n, p, k)` and `BINOMIAL_CDF(n, p, k)` take (n, p, k) in that order; HP's own manual prints it wrong. `POISSON_CDF(lambda, k)` with k < 0 is an error, not 0.
- `NORMALD_ICDF(0, 1, 1)` and an overflow return infinity, not an error, and `IFERR` does not see it. Clamp probabilities inside (0, 1) before an inverse CDF. **Division by zero is an error** that stops the program: refuse a zero before you divide by it.
- Available and reliable: `NORMALD`, `NORMALD_CDF`, `NORMALD_ICDF`, `STUDENT`, `STUDENT_CDF`, `STUDENT_ICDF`, `FISHER`, `FISHER_CDF`, `BINOMIAL`, `BINOMIAL_CDF`, `POISSON`, `POISSON_CDF`, `COMB`, `IFTE`, `MAKELIST`, `CONCAT`, `RANDOM`, `RANDINT`, `RANDSEED`, `MAX`, `MIN`, `SORT`, `MAKEMAT`, `TICKS` (milliseconds, no parentheses). `STUDENT_CDF` and `STUDENT_ICDF` take 1 degree of freedom or more: below 1 the program stops with "Error: Invalid input". On a calculator that is new or was reset, `RANDOM` starts at the same place.
- Not available: `GEOMETRIC*` (compute `p*(1-p)^(k-1)` by hand), `LNGAMMA` outside the CAS (carry a Lanczos helper, or work in logs as above).
- `INSTRING(s, sub)` with `s = ""` is a **run-time error**. Guard every call: `IF DIM(s) > 0 THEN … END;`. `INSTRING("abc", "")` returns 1, so an empty search string loops forever in a replace routine; guard that too.
- `LEFT(s, 0)` and `RIGHT(s, 0)` return the **whole string**, not `""`. Guard a count that can be 0. `MID(s, 0, n)` is an error: MID starts at 1.
- **Not equal is `<>`.** `!=` is a factorial and a test: `3 != 0` gives 0, and `999 != 0` stops with "Numerical overflow".
- `AND` stopped at a false left side when tried in Home, but nothing should depend on it inside a program: guard with a nested `IF`, `IF DIM(s) > 0 THEN IF INSTRING(s, "a") > 0 THEN … END; END;`.
- A trailing-zero stripper must check that the string contains a `.` first; `STRING(140000000000, 2, 1)` has none.
- **Arithmetic on lists is element by element**: `+`, `-`, `*`, `/`, and `^` work between two lists of one length and between a list and a number, and `MAX(L)` is the largest element. One statement then moves every element, which is far quicker than a loop. `DIFFERENCE(a, b)` is the symmetric difference: the elements of `a` that are not in `b` are `DIFFERENCE(a, INTERSECT(a, b))`. Compare two lists as sets with `EQ(SORT(a), SORT(b))`; `==` between two lists gives a list, not a yes or no.
- **Show no more digits than the 12 keep.** A result worked out over many steps keeps about 10 of its 12 digits (one of our programs wrote 9,405,207,084 where the exact number is 9,405,207,088), so write a large result with three significant digits and a power of ten from the size at which a model of 12-digit arithmetic (Python's `decimal` module, each step in the program's order) finds its last digit going wrong. Set a value that is exactly 0 or 1 by the logic of the problem instead of working it out (an upper limit for k successes in k trials came out a hair below 1). A probability that is not certain stays below 1 on the screen (0.99999999999, never 100%).
- **Keep a power of ten from 10^-499 to 10^499**: `FLOOR(LOG(x))` is 500 for the largest number the Prime holds, and 10^500 is beyond its range. Read a number's digits by dividing it by that power, never from the fraction of its `LOG` (the fraction of `LOG(200)` can call 200 a 1). Where a small number is a difference from 1, use `EXPM1` and `LNP1`; where a small number stands by itself, work it out by itself, not as 1 plus something.
- **`HAngle := 0` does not make `SIN` and `ASIN` work in radians when the current app has an Angle Measure of its own** (the Solve app set to Degrees). A program that uses trigonometry measures the unit, `ASIN(1) / 1.5707963267949`, and scales by it, and never reads `HAngle`.
- **A command's name in HP's User Guide may not be the firmware's**: the 2025 guide names `CalcPMT`, which the 2026-09-09 firmware refuses, because it knows the function as `TvmPMT`. Try an uncertain name through `EXPR` inside `IFERR` in a small test program first, with each value of any optional argument (the seventh argument of the Finance functions works the other way from the guide).
- Check a value's `TYPE` before using it wherever a student could have put text or a list in its place.

## 5. Input and dialogs

- `INPUT({v1, v2}, "Title", {"label 1", "label 2"}, {"help 1", "help 2"}, {default 1, default 2})`. The first argument is a list of **variable names**, which `INPUT` writes back in place. Value lists give "Invalid Input". `INPUT` returns 0 when the user cancels: test it and return.
- **Make every number field take numbers only: `{name,[0]}`.** `INPUT({{v1,[0]}, {v2,[0]}}, …)` refuses a list typed into the field ("Invalid input", and the field keeps its value). A plain name accepts any type, so a list typed where a number belongs goes into the arithmetic and stops the program or prints nonsense.
- **Never `INPUT` into a routine parameter**; it fails silently. Copy to a `LOCAL`, `INPUT` that.
- There is no blank input field: a real always shows a value. Default to 0 unless 0 is illegal for the field (a confidence level defaults to 0.95, an alpha to 0.05).
- About 14 characters of a label show before the Prime cuts it with "…", and about 47 of the help line. Keep labels short ("n:", "Mean:") and put the detail, and the field's range, in the help line.
- **Refuse a value outside its range with a sentence that gives the range, and change nothing**; never clamp it without a word. Sensible ranges for a course: a mean or a bound from -10,000 to 10,000; an SD, a df, or a rate above 0 and at most 1,000; a sample size at most 10,000; a count in a table at most 100,000; alpha from 0.001 to 0.2. Data loaded into the lists are not limited.
- `CHOOSE(idx, "Title", {"item 1", "item 2", …})` is the list form and takes any number of items; the simple form stops at 14. `CHOOSE` numbers the items itself (1 to 9, then A, B, C), so do not number them in the strings. **An item shows at most about 30 characters**: the box sizes itself to about 214 pixels and cuts the rest. **The title shows 31 characters and no more**, so count the longest title a program can build. **The box shows eight items**; a longer menu scrolls, and an item that must be in sight goes among the first eight. Set `idx := 0` before the call and test `idx` afterwards; Cancel leaves it 0. Never test `CHOOSE`'s return value for a specific number.
- `MSGBOX(text)` wraps its own words, at about 225 pixels of its 14-pixel font, and shows **5 lines**; a sixth line is lost without a mark, even from one sentence with no line break in it. Measure a long sentence with the glyph widths (section 6) before trusting it to a box. Longer output goes on a screen of your own. `MSGBOX(text, 1)` shows OK and Cancel and returns 1 or 0.
- A guard message should teach: say what was wrong with the value and what would be right. A message box opens over the screen from which the program was started, not over the program's page, so the sentence names what it is about (the field, or the study) and gives the one rule that was broken, not every rule at once.
- An `INPUT` form shows its numbers with Home's digit grouping, so a year 2020 shows as "2,020" there. In a form of several fields, Enter moves to the next field and OK closes the form.

## 6. Screens and graphics

- The screen is 320 × 240, origin top left, y increasing **downward**. Fonts: `TEXTOUT_P(text, G, x, y, font, colour)` with font 1 (small), 2 (medium), 3 (large); it returns the x just past the text. Its optional width argument, `TEXTOUT_P(text, G, x, y, font, colour, width)`, must be a whole number of 0 or more ("Invalid input" otherwise), and text past that width is dropped without a sign. Colours are `RGB(r, g, b)`; write `#FFFFFFh`-style literals only in strings or not at all.
- **Compose off screen, blit once.** `DIMGROB_P(G1, 320, 240, RGB(255,255,255));` then draw every element to `G1`, then `BLIT_P(G0, 0, 0, G1);`. Drawing straight to `G0` tears. A whole-screen blit takes about 1 ms on a G2 and 5 ms on a G1.
- `RECT_P(G, x1, y1, x2, y2, edge, fill)`, `LINE_P(G, x1, y1, x2, y2, colour)`, `PIXON_P(G, x, y, colour)`, `ARC_P(G, x, y, r, colour)`. **A `RECT_P` with one colour fills the rectangle**; for an outline, give two colours or draw four `LINE_P`. No dotted lines: draw them with `PIXON_P` in a `STEP 4` loop. Concentric `ARC_P` rings do not make a solid disc; use `FILLPOLY_P` or small filled `RECT_P` bars.
- `FILLPOLY_P(G, {{x1,y1}, {x2,y2}, …}, colour, alpha)` fills a polygon, translucent with alpha 0 to 255; a one-colour `TRIANGLE_P` also works on both calculators.
- Soft keys: `DRAWMENU({"Edit", "Run", "", "", "", "Quit"})` after the blit; it paints the bottom strip itself, so repeat it after every blit (a `BLIT_P` of a whole page afterwards paints over the keys). The six slots are 53 pixels wide; a tap at x lands in slot `MIN(6, IP(x/53.4) + 1)`.
- Shade a region by iterating **pixel columns**, not sample points, or gaps appear. Cache a curve's heights once per frame if two passes need them, and compute a slow curve at every second or third column and join the points with lines.
- Axis ticks: step 1, 2, or 5 times a power of ten; first tick `CEILING(xmin/stp)*stp`. Fit both axes before drawing a reference curve.
- **Measure text by its glyphs, not by counting characters.** Use the x that `TEXTOUT_P` returns: draw a line once off screen (to `G1` or a small `DIMGROB_P` grob) and read where it ends. The widths of 132 characters in fonts 1 to 3, measured that way, are in `verify/round11/glyph_widths_vc.json`. Keep text lines 14 pixels apart at font 2, and keep a statistic's name ("t crit") on one line. Lay out every text whose length depends on what a student types at its widest, size a table's columns for their widest number (often a small negative one), and where a label stands beside a mark whose place depends on the data, try the whole range of the data and keep the two apart.
- **A picture inside a program**: a line `ICON name <the PNG file in hexadecimal>;` before the first routine holds it, and `BLIT_P(G0, x, y, "name")` draws it. **The Prime draws a pixel only where the PNG's alpha is 0**, the opposite of the PNG standard, so save the picture with alpha 0 (a tRNS chunk of zeros for a palette image, or an alpha channel of zeros); an ordinary PNG passes Check and draws nothing. A picture of 72 × 54 pixels in 64 colours takes about 5,700 characters; keep pictures small.
- `RECT()` with no arguments clears the screen to white, not black.

## 7. Waiting for a key or a touch

- `GETKEY` returns -1 when no key is down. Reliable codes: Esc 4, Up 2, Down 12, Left 7, Right 8, Enter 30, Plus 50, Minus 45, 0 47 (corrected 24 Dec 2026; it said 42, which is the 1 key). Route anything else through a `CHOOSE` menu.
- `UNTIL k == -1` drains; `UNTIL k > -1` waits. They look alike and do opposite things.
- **Drain, wait, drain**, because the key that closed an `INPUT` or `CHOOSE` is still in the buffer and would skip the screen you just drew:
  ```
  REPEAT k := GETKEY; UNTIL k == -1;    // drain the stale key
  REPEAT k := GETKEY; UNTIL k > -1;     // wait for a real one
  REPEAT k := GETKEY; UNTIL k == -1;    // drain it
  ```
- `FREEZE` is not a pause; it only holds the screen when the program ends. `WAIT(n)` waits n seconds; `WAIT(-1)` blocks until a key or a touch and returns a key code or a list.
- Touch with `MOUSE`: `m := MOUSE; IF SIZE(m(1)) > 0 THEN x := m(1,1); y := m(1,2); END;`. Poll keys and touch in one loop: `REPEAT k := GETKEY; m := MOUSE; UNTIL k > -1 OR SIZE(m(1)) > 0;`. After handling a touch, wait for the finger to lift with a time limit: `t := TICKS; REPEAT UNTIL MOUSE(1) == -1 OR TICKS - t > 1000;`.
- `WAIT(-1)` touch lists are `{type, x, y}` with type 0 press, 1 drag, 2 lift (may be `{2}` alone, so check `SIZE` before reading x and y), 3 click, 7 long press. Compare `TYPE(kk) == 6` to tell a list from a key code. The numbers are integers, which `STRING()` prints in hexadecimal: add `0.0` before printing one.
- **`MOUSE` numbers its events differently**: its fifth element is 0 new, 1 completed, 2 drag, 3 stretch, 4 rotate, 5 long click. Say in a comment which table a handler reads.
- **Soft keys under `WAIT(-1)` arrive only as a click**, `{3, x, y}` with y ≥ 218: no press and no lift. Once a program has drawn a `DRAWMENU`, a tap on that strip arrives this way for the rest of the run, even on a screen that shows no soft keys.
- A `GETKEY` drain does not drain touch, and `WAIT(-1)` returns -1 by itself after about a minute with no event. Hold a page with one helper that drains keys and touch, waits for either, and drains again.
- **A long job is counted before it is written.** A G1 takes about 0.17 ms for a PPL statement, so 26 statements for each of 1,000 points take about 4.4 seconds and 6 statements about 1 second. Aim for about 10 seconds or less at a program's usual size and a minute or less at its largest; show a box that says the job is running, read Esc every few seconds, and remember an Esc that comes before the job may stop, instead of dropping it.
- On HP's Virtual Calculator about one key press in eight does nothing on a page that waits by polling `GETKEY`; `WAIT(-1)` loses none. Whether a G1 or G2 loses presses is not known.
- The footer must say only what the keys really do on that screen. End a program with `RETURN`, not `PRINT`, unless there is Terminal output to scroll; returning a short summary string leaves it in Home's history. After a run from the Program Catalog the calculator shows that string in a box of five lines, after the program's name, wrapped at spaces at about 180 pixels, and drops the rest. Set the longest string the program can return and keep it within five lines, end no line with a sign (write "over 99.9%", not "> 99.9%"), and write "at time 10.0" rather than "t = 10.0" where the box might break the line at the `=`.
- **To run a program from the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.** A tap on a program's name opens its text in the editor, where the key in Run's place is Check; press Esc to go back. Write a student's instructions that way.

## 8. MicroPython inside a program

- The interpreter is **MicroPython 1.9.4**, tracking CPython 3.4. No f-strings, no `random` module (use `urandom`), no `time` (use `eval('ticks()')`), no `os`, no `fsum`, `isclose`, `factorial`, `comb`. `math` has `erf`, `erfc`, `lgamma`, `gamma`.
- Embed it as `#PYTHON name … #END` in the program file, called by a PPL wrapper `PYTHON(name)`. Pass only small integers or short text as arguments: they arrive in `sys.argv` as display-formatted strings (`'−2.5'` with a Unicode minus, `'1ᴇ20'`), which `float()` rejects. Read real numbers and lists from PPL globals with `hpprime.eval("name")`; write back with `hpprime.eval('NAME:=' + "%.6f" % x)`. Never use `repr()` on a float crossing the bridge.
- **`hpprime.eval` sees only `EXPORT`ed names.** A file-level `LOCAL` read from Python comes back as its own name, as text, so `float()` raises. Put the values Python reads in exported globals.
- **Hand back a few numbers, not hundreds.** A crossing is cheap once but adds up: a curve of 480 values written back one at a time made every key press take 3 to 4 seconds, where the same curve in PPL took under 1. Python pays for a fit or a simulation that returns a handful of results; anything per pixel stays in PPL.
- **A Python exception does not raise a PPL error.** `IFERR` around `PYTHON(…)` catches nothing; the program carries on with whatever the output variable held. So: clear the output variable before the call, validate by using the result inside `IFERR` afterwards, and always carry a pure-PPL fallback. Report on screen which engine answered.
- A top-level `import` of a missing module, a quote inside a string concatenated into `eval`, or a PPL list containing a string handed raw to Python, each close the app with no message.
- `matplotl` is unusable for charts; draw with PPL `_P` commands or `hpprime`'s `line`, `fillrect`, `pixon`.

## 9. The CAS, behind a guard

- `CAS(s)` with `s` a string variable hands the text back **unevaluated**. Call it through one routine instead: `IFERR r := STRING(EXPR("CAS(" + CHAR(34) + "string(" + s + ")" + CHAR(34) + ")")); THEN r := ""; END;`. Strip the surrounding quotes. Treat an answer containing `undef`, `rror`, or the ∞ character as a failure and fall back to the PPL number. Test the answer only when `DIM(r) > 0`.
- Build CAS text from **integers only**: write 0.95 as `95/100`. Home's `STRING(-2.5)` carries a Unicode minus the CAS may not read.
- The Prime prints CAS answers its own way: `e^(…)`, `√2`, `{1/20}`, never `exp(`, `sqrt(`, or `list[`. Check an answer by its **value** against the program's own number, never by its text, and show a badge, "exact (CAS)" or "decimal".
- CAS variables persist for the student. Use tagged names (`ctq`), never `x`, `n`, `p`, `k`, `t`, and never assign them.
- Call the CAS on events (a page opens, a value changes), never on every frame, and cache the text. Numbers for arithmetic come from PPL; the CAS supplies display text.

## 10. The built-in apps, and what a program keeps

- **The Statistics lists are reachable**: `D1` to `D9` (Statistics 1Var) and `C1` to `C9` (Statistics 2Var) can be read and written from a program. Wrap the first read in `IFERR`: a list does not exist until its app has been opened once. `D2 := {}` empties a list, and a program that reads every list that holds data must clear the ones left from an earlier load. `STARTAPP("Statistics 1Var")` opens the app with the data in place.
- **App settings are not reachable.** `H1Type` and `SetSample` in a standalone program are a syntax error at paste time, which `IFERR` cannot catch. Tell the student the setting instead. Do not make the program an app for this: students cannot load an app simply (section 1).
- **With a copy of Statistics 1Var as the current app, a program's `D1` is that copy's `D1`.** Read the student's lists only where the student asks for them, copy them, and keep a program's own lists in file-level variables, not in `D1` to `D9`, where students keep their data.
- The matrices `M0` to `M9` can be read as `M1(r, c)`, with `SIZE(M1)` giving `{rows, columns}`; a program can spread a matrix's columns into the lists.
- **File-level variables keep their values between runs**, until the program is checked or sent again, and they travel inside a checked file. That is useful for remembering a student's last choices and wrong for anything that describes the current run: reset that at the start of the main routine. A full calculator has little room, so set a large file-level list to `{0}` at Quit when the next run makes it again anyway.

## 11. Style

- On screen, write the symbol, not its name: χ² is `CHAR(967) + CHAR(178)`, √ `CHAR(8730)`, ≥ ≤ ≠ `CHAR(8805)`, `CHAR(8804)`, `CHAR(8800)`, ± `CHAR(177)`, × `CHAR(215)`, → `CHAR(8594)`, ∞ `CHAR(8734)`, μ σ θ ρ λ `CHAR(956)`, `CHAR(963)`, `CHAR(952)`, `CHAR(961)`, `CHAR(955)`, subscript ₀ ₁ ₂ `CHAR(8320)` to `CHAR(8322)`, x̄ `CHAR(57344)`, p̂ `CHAR(57345)`, ŷ `CHAR(375)`, ȳ `CHAR(563)`. A combining bar over a letter does not stack; use these single characters.
- Spaces round `=`: `"p = 0.0432"`. A tiny p prints as `"p < 0.0001"`, never `"p = < 0.0001"` and never `"p = 0"`.
- Every number of 1,000 or more on screen carries its commas (12,345.678; 1,000,000). `STRING` never adds them, so add them with a small routine of your own where the number becomes text; never in text the CAS or `EXPR` reads, and never in a year.
- Every program starts with a comment header: name and version, one line on what it does, the author, the licence line, and what has and has not been tested on a calculator.
- A hyphen joins a statistic's letter to its noun: `"t-test"`, `"F-test"`, `"z-values"`, and `"p-value"` with a small p, at the start of a title too; `"t critical value"` takes none. An expression such as n − 1 stands in parentheses of its own: `"df = (n - 1)"`, `"(k - 1) df"`. In a text the program wraps itself, write it without spaces, `"(k-1)"`, so that no line breaks inside it. The Prime's own names keep the Prime's spelling (Linear t test, T-Test: 1 μ).
- On the screen, write "probability" and "proportion", never "chance" or "share" (our book's rule): say what is random where chance did something.
- **An instruction on the screen is a whole sentence**: it begins with what to do, names the thing as a student sees it, and says what happens. "Press the left or right arrow key to move the line", never "Left/Right = move"; "Press Enter for the menu", never "Ent = menu"; "button", never "soft key". Where a number is typed, the screen says so.
- Give every version the next number (our programs are labeled `Name_beta_verNN`); never change a file silently.

## 12. Before delivering a program, and how we test it

1. Every new name checked against keywords and built-ins, ignoring case; every helper carries the program's letter tag.
2. Every `LOCAL` at the top of its routine, 6 names a line.
3. No comment inside a bracket; no lowercase `e` exponent; code ASCII; `<>`, never `!=`; `a MOD b`; `DOWNTO` to count down; the first line and the four Home settings in place.
4. Every `INSTRING` guarded; every `INPUT` target a variable, every number field `{name,[0]}`, every typed value checked against its range with a sentence; every `CHOOSE` index reset to 0 first.
5. No `1 - CDF`; probabilities clamped before an inverse CDF; no division by a value that can be 0; standard deviations from a second pass.
6. Draw to `G1`, blit once; drain, wait, drain.
7. The formulas checked against SciPy or a textbook example before the program is pasted, with a reference that gives the same answer twice (one that changes is a simulation).
8. Test it, in this order. The tools are in the repository https://github.com/metcalfdds/hp-prime-statistics, free for teaching and personal use and not to be sold, and the Lessons Learned, section 17, gives each step in full with its setup, what a pass looks like, and what the step cannot show.
   1. **The gate**: `python3 ppl_gate_v1e.py Program.txt` ends `RESULT: PASS` (a "PARSE FAIL" at the √ sign, a `#RRGGBB:24h` colour, a forward declaration, or a file-level variable after an `EXPORT` list is the checking kit's limit, not an error).
   2. **The names**: `python3 tools/case_scan_v3.py --strict Program.txt` reports no errors, and `python3 tools/fleet_names_v2.py programs/*.txt Program.txt` reports 0 collisions with every other program. `python3 tools/declared_twice_v1.py Program.txt` finds no name declared twice, and `python3 tools/softkey_fit_v1.py Program.txt` no soft key whose word is wider than its button (50 pixels of the largest font, about seven letters).
   3. **The PC harness**: `python3 tools/ppl_run_v3e.py Program.txt --call "Name()" --idle-key 4` runs it with no warning and no error, and a verify script calls each formula's routine through the harness (`h.execute('tbPVal(3.84)')`), compares it with SciPy or an exact answer, and drives every Esc, every Cancel, and every refusal. Find the right answer in another way than the program does, and give each border a test of its own: a tie, two counts of 0 in a row, an even number of values, and values that are all the same.
   4. **The monkey test**: `python3 tools/monkey_v1b.py Program.txt "Name()" --runs 1000 --lists` ends with 1,000 of 1,000 runs OK: random keys, taps, drags, menu picks, and odd typed values (0, negatives, 1E300, a list where a number belongs).
   5. **HP's Virtual Calculator**: Check says "No errors in the program", and a run through every page shows what the harness showed, number for number.
   6. **A person at a G1 or a G2** runs it. Only that person can say that it ran.

   None of the PC checks is the calculator: they count in 16 digits where the Prime keeps 12, they have no Home settings, and their statistics commands are SciPy's, so agreement with SciPy there shows that a formula is right, not that the Prime's command agrees.

## 13. A complete example that passes the checks

A 2 × 2 table analyzer: the first line and the four Home settings, one `INPUT` form with number-only fields and two refusals that each name the rule broken, the chi-square with and without Yates's correction, the odds ratio with its 95% interval, a result screen with commas in its big numbers that waits for a key or a tap, a short line returned to the Program Catalog, and a clean exit. Each helper is defined above the routine that calls it. It passes the gate (`tools/ppl_gate_v1e.py`) and `tools/case_scan_v3.py --strict`, runs in the PC harness (`tools/ppl_run_v3e.py`) with the default table, a Cancel, a count over 100,000, a count of 2.5, a row of zeros, a cell of 0, the largest counts and large unequal counts, and passes 1,000 runs of the monkey test (`verify/round90/check_steps.py`, 16 December 2026). It has not yet been Checked on HP's Virtual Calculator or run on a calculator.

```
#pragma mode( separator(.,;) integer(h32) )
// ============================================================
// TBL2X2 - version 4
// Chi-square and odds ratio for a 2 x 2 table (a b / c d)
// ============================================================
// Author: Roger Metcalf, 2026. Written with AI assistance (Anthropic
//   Claude). Free for educational and personal use; no warranty.
// Checked by ppl_gate_v1e and case_scan_v3, run in the PC harness
//   (ppl_run_v3e) and 1,000 runs of the monkey test; not yet on a
//   calculator.

// tbCm(cmS): the text cmS with a comma before every three digits in
//   each run of 4 or more digits, but not in the digits after a point
tbCm(cmS)
BEGIN
  LOCAL cmO, cmI, cmJ, cmN, cmR, cmK;
  cmN := DIM(cmS);
  IF cmN < 4 THEN RETURN cmS; END;
  cmO := ""; cmI := 1;
  WHILE cmI <= cmN DO
    IF INSTRING("0123456789", MID(cmS, cmI, 1)) > 0 THEN
      // a run of digits from cmI to cmJ
      cmJ := cmI;
      WHILE cmJ < cmN AND INSTRING("0123456789", MID(cmS, cmJ + 1, 1)) > 0 DO cmJ := cmJ + 1; END;
      cmR := MID(cmS, cmI, cmJ - cmI + 1);
      IF DIM(cmR) >= 4 AND (cmI == 1 OR MID(cmS, MAX(1, cmI - 1), 1) <> ".") THEN
        // the first group takes 1 to 3 digits, then a comma before every three
        cmK := DIM(cmR) MOD 3;
        IF cmK == 0 THEN cmK := 3; END;
        cmO := cmO + LEFT(cmR, cmK);
        WHILE cmK < DIM(cmR) DO
          cmO := cmO + "," + MID(cmR, cmK + 1, 3);
          cmK := cmK + 3;
        END;
      ELSE
        cmO := cmO + cmR;
      END;
      cmI := cmJ + 1;
    ELSE
      cmO := cmO + MID(cmS, cmI, 1);
      cmI := cmI + 1;
    END;
  END;
  RETURN cmO;
END;

// the upper tail of chi-square with 1 df, as a lower normal tail:
// it keeps its digits where 1 - CHISQUARE_CDF would be exactly 0
tbPVal(pvX)
BEGIN
  RETURN 2 * NORMALD_CDF(0, 1, -(pvX^0.5));
END;

// p as text: four decimals, or "p < 0.0001"
tbPStr(psP)
BEGIN
  IF psP < 0.0001 THEN RETURN "p < 0.0001"; END;
  RETURN "p = " + STRING(psP, 2, 4);
END;

// a number as text, with nmD decimals and commas in its big numbers
tbNum(nmX, nmD)
BEGIN
  RETURN tbCm(STRING(nmX, 2, nmD));
END;

// tbDrain: wait, for one second at the most, until no finger touches
//   the screen (TICKS is the clock in milliseconds)
tbDrain()
BEGIN
  LOCAL drT;
  drT := TICKS;
  REPEAT UNTIL MOUSE(1) == -1 OR TICKS - drT > 1000;
END;

// tbWaitAny: drain, wait for a key or a tap, and drain again. A GETKEY
//   drain does not drain the touch screen, so the MOUSE drain is here too.
tbWaitAny()
BEGIN
  LOCAL waK, waM, waM1, waK2;
  REPEAT waK := GETKEY; UNTIL waK == -1;          // the key that closed INPUT
  tbDrain();
  REPEAT
    waK := GETKEY;
    waM := MOUSE;
    waM1 := waM(1);
  UNTIL waK > -1 OR SIZE(waM1) > 0;               // a key, or a finger on the screen
  tbDrain();
  REPEAT waK2 := GETKEY; UNTIL waK2 == -1;
  RETURN waK;
END;

tbShow(shA, shB, shC, shD, shX2, shYt)
BEGIN
  LOCAL shOR, shSE, shLo, shHi, shY, shH;
  // odds ratio with Woolf's interval; 0.5 added to every cell if one is 0
  shH := 0;
  IF MIN(shA, shB, shC, shD) == 0 THEN shH := 0.5; END;
  shOR := (shA + shH) * (shD + shH) / ((shB + shH) * (shC + shH));
  shSE := (1 / (shA + shH) + 1 / (shB + shH) + 1 / (shC + shH) + 1 / (shD + shH))^0.5;
  shLo := shOR * EXP(-1.959964 * shSE);
  shHi := shOR * EXP(1.959964 * shSE);
  DIMGROB_P(G1, 320, 240, RGB(255, 255, 255));
  TEXTOUT_P("2 x 2 table", G1, 10, 6, 3, RGB(0, 0, 160));
  shY := 34;
  TEXTOUT_P("a = " + tbNum(shA, 0) + "   b = " + tbNum(shB, 0), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("c = " + tbNum(shC, 0) + "   d = " + tbNum(shD, 0), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 24;
  TEXTOUT_P(CHAR(967) + CHAR(178) + " = " + tbNum(shX2, 3) + " (1 df),  " + tbPStr(tbPVal(shX2)), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("Yates " + CHAR(967) + CHAR(178) + " = " + tbNum(shYt, 3) + ",  " + tbPStr(tbPVal(shYt)), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 24;
  TEXTOUT_P("Odds ratio = " + tbNum(shOR, 3), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("95% CI from " + tbNum(shLo, 3), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  TEXTOUT_P("          to " + tbNum(shHi, 3), G1, 10, shY, 2, RGB(0, 0, 0)); shY := shY + 16;
  IF shH > 0 THEN
    TEXTOUT_P("(0.5 added to every cell, because a cell was 0)", G1, 10, shY, 1, RGB(90, 90, 90));
  END;
  TEXTOUT_P("Press any key or tap the screen to quit.", G1, 10, 222, 1, RGB(90, 90, 90));
  BLIT_P(G0, 0, 0, G1);
  tbWaitAny();
END;

EXPORT TBL2X2()
BEGIN
  LOCAL tbA, tbB, tbC, tbD, tbOK, tbR1;
  LOCAL tbR2, tbC1, tbC2, tbN, tbX2, tbYt;
  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;     // the book's four Home settings
  tbA := 10; tbB := 20; tbC := 30; tbD := 15;
  tbOK := INPUT({{tbA,[0]}, {tbB,[0]}, {tbC,[0]}, {tbD,[0]}}, "2 x 2 table",
                {"a", "b", "c", "d"},
                {"Row 1, column 1: 0 to 100,000", "Row 1, column 2: 0 to 100,000",
                 "Row 2, column 1: 0 to 100,000", "Row 2, column 2: 0 to 100,000"},
                {10, 20, 30, 15});
  IF tbOK == 0 THEN RETURN "TBL2X2: no table"; END;     // Cancel
  IF MIN(tbA, tbB, tbC, tbD) < 0 OR MAX(tbA, tbB, tbC, tbD) > 100000 THEN
    MSGBOX("Each count of the 2 x 2 table must be from 0 to 100,000, so nothing was worked out.");
    RETURN "TBL2X2: nothing worked out";
  END;
  IF FP(tbA) <> 0 OR FP(tbB) <> 0 OR FP(tbC) <> 0 OR FP(tbD) <> 0 THEN
    MSGBOX("Each count of the 2 x 2 table must be a whole number, so nothing was worked out.");
    RETURN "TBL2X2: nothing worked out";
  END;
  tbR1 := tbA + tbB; tbR2 := tbC + tbD;
  tbC1 := tbA + tbC; tbC2 := tbB + tbD;
  tbN := tbR1 + tbR2;
  IF MIN(tbR1, tbR2, tbC1, tbC2) == 0 THEN
    MSGBOX("A row or column total of the 2 x 2 table is 0, so the chi-square cannot be worked out.");
    RETURN "TBL2X2: nothing worked out";
  END;
  // Pearson chi-square and Yates's correction, 1 df
  tbX2 := tbN * (tbA * tbD - tbB * tbC)^2 / (tbR1 * tbR2 * tbC1 * tbC2);
  tbYt := tbN * MAX(0, ABS(tbA * tbD - tbB * tbC) - tbN / 2)^2 / (tbR1 * tbR2 * tbC1 * tbC2);
  tbShow(tbA, tbB, tbC, tbD, tbX2, tbYt);
  RETURN "Chi-square = " + tbNum(tbX2, 3) + ", " + tbPStr(tbPVal(tbX2));
END;
```
