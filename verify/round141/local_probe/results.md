# Two rules about `LOCAL`, asked of the Virtual Calculator

24 December 2026, HP's Virtual Calculator, software revision 15751 (`VERSION(1)`), `VERSION(2)` = "Emu". Each file here is one small program. It was sent to a factory-clean calculator, Checked in the program editor, and run if Check passed. The tests were made for the check of Volume IV against the calculator.

| File | What it tries | Check | Run |
|---|---|---|---|
| `ZT22.txt` | `LOCAL csC;` at the top of the file, above `EXPORT` | Syntax Error | |
| `ZT11.txt` | `LOCAL csR, csC;` at the top of the file | Syntax Error | |
| `ZT21.txt` | `LOCAL csR;` at the top of the file | no errors | 2 |
| `ZT23.txt` | `LOCAL zqR, zqC;` at the top of the file | no errors | 6 |
| `ZT8.txt` | `LOCAL csC;` inside the routine | no errors | 1 |
| `ZT12.txt` | `LOCAL csR, csC, csX;` inside the routine | no errors | 11 |
| `ZT17.txt` | `LOCAL CSC;` inside the routine | no errors | 1 |
| `ZT7.txt` | a `LOCAL` inside `IF` | no errors | 1 |
| `ZT13.txt` | a `LOCAL` inside `CASE` | no errors | 3 |
| `ZT14.txt` | a `LOCAL` inside `FOR` | no errors | 6 |
| `ZT15.txt` | a `LOCAL` inside `IF` and inside `ELSE`, after another statement, with a value given | no errors | 7 |

## What this shows

- **`LOCAL csC` is a syntax error at the top of a file**, because `csC` is `CSC`, the cosecant, with case ignored. That is where it was first met (ChiSquare, on a G2, 10 October 2026). **Inside a routine the Virtual Calculator accepts the name**, and even `LOCAL CSC`.
- **A `LOCAL` inside `IF`, `CASE` or `FOR` passed Check and ran**, with the right answer each time.

## What it does not show

The tests ran on the Virtual Calculator only. They were not run on a G1 or a G2, and not on older software.

## What stays

Both rules stay as house rules. Every `LOCAL` goes at the top of its routine, and no name of ours spells a built-in name in any case, at the top of a file or inside a routine. The checkers (`ppl_check_v5.py`, the gate, `case_scan_v3.py`) report both as before.
