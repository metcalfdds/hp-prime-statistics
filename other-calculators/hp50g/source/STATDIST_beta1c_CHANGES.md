# STATDIST beta 1c: changes from beta 1b (28 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude (Anthropic) in December 2026.*

**Not yet run on a calculator, real or emulated.** Everything below was checked in a model on a PC.

## 1. Answers from 500 degrees of freedom up

The calculator's built-in commands UTPT, UTPC and UTPF round each df to a whole number, and stop with "Bad Argument Value" when the result is 500 or more. HP's Advanced User's Reference says nothing about this limit. Beta 1b uses those commands for whole-number df, though its form accepts a df up to 5,000. Four more families are affected because their answers come from t, F or chi-square.

| Family | Beta 1b should stop when | Beta 1c uses there |
|---|---|---|
| Student t | df is 499.5 or more | Hill's formula (1970), then UTPN |
| Chi-square | df is a whole number, 500 or more | Temme's formula (1979), then UTPN |
| F | both df are whole and either is 500 or more | the program's own incomplete beta |
| Poisson | the count k is 249 or more | the chi-square method above |
| Poisson, k from a P | the rate is about 182 or more | the same |
| Erlang | k is 250 or more | the same |
| Gamma | k is 250 or more, and 2 times k is whole | the same |

Below these limits the methods are the same as in beta 1b.

F is the slow one. In the model an F answer from 500 df up takes 2 to 5 times as many steps as one with small df that have decimals. A percentile needs more than 40 such answers, so it may take minutes. The time has not been measured on a calculator.

## 2. Pictures with a big df

The height of the curve is scaled in the picture, so any multiplier can be left out. Beta 1b left out too much: with a big df the heights go above 1E499 or below 1E-499, which the calculator cannot hold, and the picture becomes a flat line. In the model this starts at about 453 df for chi-square, k = 255 for Erlang with a rate of 1, and a second df of about 380 for F with a small first df.

Beta 1c measures the four curves from a point near the middle. The pictures below those sizes are the same as before.

## How it was checked

`verify/verify_df500_v1.py` runs the program's own text in the PC model `rpl_model_v1.py`, in 12-digit arithmetic, and compares it with mpmath (a mathematics library on the PC) in 40 digits. Its output is `verify/verify_df500_v1_output.txt`.

- **Largest difference from the exact area:** t, 3.4E-12. Chi-square, 9.1E-11 up to 10,000 df and 9.7E-10 up to 1,000,000. F, 8.8E-7, at 1,000 and 100,000 df. The screen shows 4 decimals.
- **Whole runs:** 19 sets of numbers above the limits, each with all four questions and on both screen heights, and the percentiles for 1%, 50% and 97.5%. Every answer is right to the last digit shown.
- **Below the limits:** 16 sets of numbers with all four questions. The words are the same as in beta 1b in every one, and so is the picture wherever beta 1b's was not flat.
- **Beta 1b** stops in the model for the cases above the limits.

## Files

- `source/STATDIST_beta1c.txt`: the program text.
- `programs/STATDIST` and `Statisticles_Lite_HP50g.zip` still hold beta 1b. They wait until beta 1c has been compiled and run on an emulated 50g.
