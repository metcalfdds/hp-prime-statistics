# TTEST beta 2b: changes from beta 2a (28 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude (Anthropic) in December 2026.*

**Not yet run on a calculator, real or emulated.** Everything below was checked in a model on a PC.

## The one change

**The t test now works with 500 or more degrees of freedom (df).** Beta 2a hands a whole-number df to the calculator's built-in command UTPT. That command rounds df to a whole number, and stops with "Bad Argument Value" when the result is 500 or more. HP's Advanced User's Reference says nothing about this limit. So beta 2a should stop for a one-sample test with 501 or more people, for a pooled test with 502 or more people in all, and for Welch's test when its df is 499.5 or more.

From 499.5 df up, beta 2b uses Hill's formula instead (G. W. Hill, "Student's t-distribution", Algorithm 395, Communications of the ACM, 1970). It turns t into the z that has the same tail area, and the built-in UTPN gives that area. The formula is short, so the answer should come as quickly as before.

Below 499.5 df nothing is changed.

## How it was checked

`verify/verify_df500_v1.py` runs the program's own text in the PC model `rpl_model_v1.py`, in 12-digit arithmetic, and compares it with mpmath (a mathematics library on the PC) in 40 digits. Its output is `verify/verify_df500_v1_output.txt`.

- **The tail area** agrees with the exact one to 0.00000000001 or better, for 74 values of df from 499.5 to 1,000,000,000 and t from -6 to 8.
- **Whole runs:** 8 tests above the limit and 7 below it, each with the three kinds of H1 and on both screen heights. The p-value and the decision are right in all of them.
- **Below the limit** every word on the screen is the same as in beta 2a.
- **Beta 2a** stops in the model for each of the 8 tests above the limit.

## Files

- `source/TTEST_beta2b.txt`: the program text.
- `programs/TTEST` and `Statisticles_Lite_HP50g.zip` still hold beta 2a. They wait until beta 2b has been compiled and run on an emulated 50g.
