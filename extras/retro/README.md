# RetroRPN: an old-time calculator inside the HP Prime (a bonus program)

**RetroRPN** (`RetroRPN_beta_ver02.txt`, `RetroRPN()`) draws a gray-green LCD with dot-matrix letters and works as an RPN calculator: a stack, soft keys, and some statistics. It is a bonus, just for fun, like Sudoku and the casino games. It is **not one of the *Statisticles***, and it is in no starter pack, in no Sample of the Prime Loader and in no volume of the book.

Roger asked for it on 25 December 2026 (19:29 Pacific), after the question whether an emulator of the HP 48, 49 or 50 could run on the Prime: "Oh oh how about this-- a little app that does run under PPL but we make the screen look old timey with monochrome LCD look, the old dot matrix looking typeface, a stack and so forth". And at 20:25: "the RetroRPN does not have to accept every key press from the Primes keyboard--just the ones that an old calculator would recognize--others could display 'Not a valid RetroRPN input' or similar".

It is not an emulator. No ROM, no code and no picture of any other calculator is in it, and the typeface (5 by 7 dots) was drawn for it (`build/font57.py`).

## How to use it

Type the numbers first and then the operation: **3 Enter 4 +** leaves 7. The Prime's keys do what is printed on them, Shift included. A key that an old calculator would not know says "Not a valid RetroRPN input. Help has the keys." **View** changes the LCD (green, blue-gray, amber), **Help** opens five short pages, and **Esc** goes back and then leaves. The stack, the data and the settings are still there the next time, until the program is Checked again.

| Soft key | What it holds |
|---|---|
| STK | SWAP, DROP, ROLL, OVER, UNDO |
| MATH | percent, percent change, MOD, INT, RND |
| PROB | nCr, nPr, x!, RAND, and TAIL: the area above z, t, chi-square or F, and INV for the value with a given area above it |
| STAT | Σ+, Σ-, MEAN, SDEV (divided by n - 1), and MORE: total, median, smallest, largest, clear |
| MODE | STD, FIX, SCI, ENG, degrees or radians |

## The files

| File | What it is |
|---|---|
| `RetroRPN_beta_ver02.txt` | The program. |
| `RetroRPN_beta_ver02_checked.zip` | The file that the Virtual Calculator wrote back after Check, collected before anything ran, with a note on how to load it. |
| `build/RetroRPN_template.txt`, `build/font57.py`, `build/make_retrorpn.py` | The program without its tables, the drawing of the typeface, and the script that puts them together. |
| `verify_RetroRPN_beta_ver02.py` and its output | The checks. |
| `build/make_edge.py` | Writes the calculator's own test of the two ends of its range: 140 questions with mpmath's answers. |
| `vc_2026-12-25/`, `vc_2026-12-26/` | Screens from the Virtual Calculator: beta ver01, and beta ver02. |

## Beta ver02 (26 December 2026)

Codex's review of pull request #171 found two answers of 0 that should not be 0. Both were right, and a test on the calculator found their neighbors. Beta ver02 repairs them all.

| What | Beta ver01 | Beta ver02 |
|---|---|---|
| e^x for x from -1,140 to -1,148.98, and 10^-499 | 0 | the answer, down to 1E-499 |
| SDEV of very small data, like 1E-300 and 2E-300 | 0 | 7.07106781E-301 |
| SDEV of very large data, like 1E300 and 2E300 | 9.99999999999E249, a wrong number | 7.07106781E299 |
| Total, mean and median of data near 9E499 | could run over on the way | right, or "too big" when the answer is |
| Percent and percent change near the ends | could run over or fall to 0 | right |
| MOD of a large number: 1E30 MOD 7 | 1E18 | 1, from the Prime's own MOD |

**For ordinary numbers nothing changed**, except that a large angle in degrees is now brought down exactly.

`build/make_edge.py` puts the arithmetic of a version into a program with 140 questions. On the Virtual Calculator beta ver01 missed 29 of them and beta ver02 none (`vc_2026-12-26/edge_test_ver01_and_ver02.png`).

## What was checked

- **The PC runner** (`verify_RetroRPN_beta_ver02.py`): the numbers against mpmath and exact whole numbers; random sessions against a second calculator written in Python, which must end with the same stack and the same data; 4,000 numbers typed at random; 6,000 numbers written for the display; every text inside the glass; every refusal, with the stack unchanged after it.
- **Random use** (`tools/monkey_v1b.py`): 60 runs of 120 events, no stop.
- **The gate**: PASS.
- **HP's Virtual Calculator 2.4.2**: Check says "No errors in the program" for both versions. On 25 December 2026, with beta ver01, a tour of the keys, the help pages, the three LCDs, leaving and coming back. On 26 December, with beta ver02, the 140 questions and a short tour of the keys that changed.
- **Not tried yet:** a real G1 or G2, an iPhone or an iPad. How quick the keys feel on a G1 is the first thing to look at.

## What the Virtual Calculator taught

- A graphic has no size until `DIMGROB_P` gives it one. A `BLIT_P` into one without a size copies nothing and gives no error; the first build looked frozen because its screen was never drawn (`tools/prime_facts_v1.py`, fact 27).
- A parameter named `taN` is a "Syntax Error" at Check, because `TAN` is a function of the Prime.
- `STRING` writes anything worked out from `Time` as degrees, minutes and seconds (fact 26).
- `STRING(x, 4, d)`, the engineering form, and the point where the standard form goes over to a power of ten (facts 28 and 29; `diagnostics/EngProbe_beta1.txt`, `StrProbe_beta1.txt`, `StdProbe_beta1.txt`, `LcdProbe_beta1.txt`).
- The Prime's own `MOD` is exact, for 1E300 MOD 7 as well as for 0.3 MOD 0.1, and `EXP` and `^` answer 0 by themselves below 1E-499 (fact 30; `diagnostics/EdgeProbe_beta1.txt`).
