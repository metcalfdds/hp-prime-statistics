# JuryLab beta ver02 on the Virtual Calculator

**Not done yet.** It needs Roger's PC. One run of these steps covers the newest version, so beta ver01's list need not be run. Start with a clean calculator that holds only this program, and keep a picture of each step. Afterwards put the calculator's folder back as it was. Write what each step showed in the last column.

**Before step 1, on a computer that has hp-prime-kit:** run the whole gate and the monkey test (the two commands at the end of `README.md` in this folder), because two of the gate's five steps have not been run yet. Mend what they find first.

| Step | Do | It should show | It showed |
|---|---|---|---|
| 1 | Paste `candidates/JuryLab_beta_ver02.txt` into a new program named `JuryLab_beta_ver02`. Edit, **Check**. Close, and collect the `.hpprgm` before anything is run. | "No errors in the program" | |
| 2 | Run it from the Program Catalog. Then Esc twice, and run it by typing `JuryLab` in Home, without parentheses. | The opening page both times, "beta ver02", "How Often Would a Random Draw Do This?", no line cut, with "Teaching aid only. Not validated for clinical, forensic or legal use." | |
| 3 | Any key. | Step 1. The Pool: 60 small people, 21 of them magenta. "Expect 30 (60 × 50%). The count is 9 lower." 1.4%, about 1 in 71. "Unusual if random: below 5%" and "Tap for math", which do not touch. The signs × and ÷ are whole. | |
| 4 | **Strikes**, then **Jury**. | 36 people, 10 with a red X, 2.4%, about 1 in 42. Then 12 people, 3 magenta, 20%, "Not unusual if random: 5% or more". | |
| 5 | **Strikes**. Up four times, then Down eleven times. Tap the plus box and the minus box. | It stops at 10 and at 0, with "The count can range from 0 to 10." in orange. "Changed. Original = 7" at the top right until the number is 7 again. | |
| 6 | Menu, **Start over**. Tap the colored box. Then the same on Strikes and Jury. | How It Is Calculated. Pool: 15 percentage points, 30%, exactly 21: 0.69%, both sides 2.7%. Strikes: 50 ÷ 13.64 = 3.67, both sides 2.6%. Jury: 0.52, both sides 29.2%. No line runs out of its page: the program wraps these lines itself. | |
| 7 | **Pool**, **Deal**. Tap **1**, **100**, then **500**, and take the time of the 500. | Bars grow while it deals, with "Dealing. Press Esc to stop." 601 deals, and a percent near 1.4%. The green lines lie near the tops of the bars. After the first tap, "Tap 100 or 500 to deal more." stands on a line of its own under "Exact". | |
| 8 | **500** again, and press Esc while it deals. | It stops within about a second and says "You stopped the deals." The deals so far stay. | |
| 9 | **Clear**. Back. **Strikes**, **Deal**, **500**. | Each bar 24 pixels wide, "Count = 7" under its bar, a percent near 2.4%. | |
| 10 | Still there, tap **500** until it stops at 5,000 deals (about ten more taps). | "Limit of 5,000 deals. Tap Clear to start over." in orange, on a line of its own and whole. | |
| 11 | Menu, **Cases**: each of the five court cases. Look at every step. | Whitus: 0.00045%, about 1 in 220,000. J.E.B.: 0.00025%, about 1 in 400,000. Miller-El: 0.00066%, about 1 in 150,000, and the jury 9.7%. Berghuis: 6.1%. Flowers: 0.053%, about 1 in 1,900, and the jury 11.7%. A step without numbers says so. | |
| 12 | Menu, **Type my own numbers**, on Pool: 0, 60, 21; then 12.345; then 33.33, 299, 188. | Two refusals: "Enter the group's percentage in the community, 0.1 to 99.9 …", whole in the box. Then small squares and "under 0.00000001%, under 1 in 10 billion", inside the box. | |
| 13 | The same on Pool: 0.1, 300, 300. Then **Deal**, **500**. | A few bars side by side at the left end above 0, and "Count = 300" at the right end. (Beta ver01 drew all of them on one spot in the middle.) | |
| 14 | Back, **Strikes**, then Menu, **Type my own numbers**: 60, 41, 10, 5; then 20, 5, 10, 4; then 50, 50, 99, 50. | "Group and Others total 101. The limit is 100 eligible people."; "from 5 to 10"; then 100 people in four rows, 99 with an X. | |
| 15 | Menu, **Quiz**. Answer all six, two of them wrong on purpose. Then **Help** from a main page: all 10 pages with the right arrow, one step back with the left arrow, then Esc. | Each answer has its reason, and 4 of 6 are right at the end. The soft key **Too far** is whole. Every line of Help is inside its page. | |
| 16 | Menu, **Quit JuryLab**. Type `JB_VALS` in Home. | The returned line in a box of at most five lines. Nine numbers in `JB_VALS`. | |

**On a G1 and a G2, later:** how long do 500 deals take? By a count of its statements, about 11 seconds for the first pool and 6 for the strikes on a G1, and up to 44 for the largest pool that can be typed. Can a finger tell the minus box from the plus box?
