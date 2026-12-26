"""The words of DamagesLab that make_damageslab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude, 25 December 2026, and copyedited by ChatGPT the same day; three Help pages and one question corrected on 26 December from its source audit.  The other screens are in DamagesLab_template.txt.
Every number about "the first worker" is worked out again by verify/standard/tests/test_DamagesLab.py."""
HELP = [
 ('Start Here', [
  ("BLK", "An injury or death can mean years of lost pay. A court may award a single payment called a lump sum. How much would replace that pay?"),
  ("BLUE", "1. Press Up or Down to change pay growth. Press Left or Right to change the discount rate. You can also tap the minus or plus box. Tap Case to enter your own figures."),
  ("BLUE", "2. Tap Experts. Two experts get different answers for the same worker. How much does each rate matter?"),
  ("BLUE", "3. Tap Rates for a graph. Tap Bank to see how the balance changes as payments come out each year."),
  ("GRAY", "Esc goes back. On the first screen, Esc ends the program."),
 ]),
 ('Why Not Add Up the Pay?', [
  ("BLK", "In the opening example, lost pay totals $1,383,824 over 20 years. Why is the lump sum only $822,186?"),
  ("DGRN", "The lump sum earns interest. At 5% a year, $100 today grows to $105 in a year. So $105 a year from now is worth $100 today."),
  ("BLUE", "Discounting tells you what a future payment is worth today. We call that amount its present value. Add the present values of all the payments to get the lump sum."),
  ("MAG", "Tap Bank. The account earns interest. Each year the worker withdraws that year's pay. The final balance is $0."),
 ]),
 ('One Year at a Time', [
  ("BLK", "Start with $50,000 a year. Pay grows by 3% a year and the discount rate is 5%. With year-end payments, the first payment includes a full year of growth."),
  ("MAG", "Year 1. The pay is $50,000 × 1.03 = $51,500. It is worth $51,500 ÷ 1.05 = $49,048 today."),
  ("MAG", "Year 2. The pay is $51,500 × 1.03 = $53,045. It is worth $53,045 ÷ 1.05 ÷ 1.05 = $48,113 today."),
  ("DGRN", "Repeat for all 20 years. Add the present values before rounding to get a lump sum of $822,186."),
  ("BLUE", "The net discount rate compares the two rates. Here it is 1.05 ÷ 1.03 − 1, or about 1.94%. If the two rates are equal, it is 0%, and the lump sum is 20 × $50,000 = $1,000,000."),
 ]),
 ('When Each Payment Falls', [
  ("BLK", "Workers often get paid more than once a month. The lab uses one payment a year. To choose when, tap Menu and select When each payment falls."),
  ("BLUE", "The lab starts with year-end payments. The first is a year from today and includes a year of pay growth."),
  ("BLUE", "At midyear, the first payment includes half a year of growth. At the start, it comes today with no growth."),
  ("DGRN", "If the discount rate exceeds pay growth, earlier payments require a larger lump sum. If pay grows faster than the money earns interest, you need less."),
  ("GRAY", "In FinanceLab, End means year-end. Begin means the start."),
 ]),
 ('Inflation: Treat Both Rates Alike', [
  ("BLK", "Inflation is a rise in the general level of prices. Both rates here include inflation. We call them nominal rates. A real rate leaves inflation out."),
  ("DGRN", "With 2% inflation, real pay growth is 1.03 ÷ 1.02 − 1, about 0.98%. The real discount rate is 1.05 ÷ 1.02 − 1, about 2.94%. The lump sum stays at $822,186."),
  ("DRED", "What if you mix 3% nominal pay growth with a real discount rate of about 2.94%? The lump sum jumps to about $1,006,000. That mix overstates the lump sum."),
  ("BLUE", "Ask each expert whether both rates include inflation or both leave it out."),
  ("GRAY", "On FinanceLab's Interest rates page, nominal means the stated annual rate before compounding."),
 ]),
 ('Why Honest Experts Disagree', [
  ("BLK", "Two experts can make reasonable assumptions about future rates and still disagree."),
  ("BLUE", "Pay growth. Should you look at this worker's raises, industry trends or an average over several years?"),
  ("BLUE", "Discount rate. Which safe investment would you use as a guide? Would you use today's rate or a past average?"),
  ("MAG", "Time matters. In the opening example, raising the discount rate by one percentage point cuts the lump sum by 8.8% over 20 years and 15.2% over 40 years."),
  ("DGRN", "Ask each expert two questions. Which rates did you use? Why did you choose them?"),
 ]),
 ('The Rules Differ by Court', [
  ("BLK", "These examples illustrate court rules. They offer no legal advice."),
  ("BLUE", "In Pfeifer (1983), the U.S. Supreme Court considered several ways to handle inflation. It chose no universal rule."),
  ("BLUE", "In Morgan (1988), the judge imposed a zero discount rate. The U.S. Supreme Court said the jury had to choose the rate in that railroad case."),
  ("MAG", "Kaczkowski (1980) assumed interest offsets inflation. A 2002 Pennsylvania law requires present value for future lost earnings in medical malpractice cases."),
  ("DGRN", "In Texas, evidence of lost earnings must show the loss after federal income tax (Sec. 18.091(a))."),
  ("GRAY", "Rules change. Look up the rule for your court."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Taxes. The lab uses the pay you enter. It does not deduct taxes. Some courts require after-tax pay."),
  ("BLK", "Benefits. Health insurance and a pension can be worth a lot."),
  ("BLUE", "Work-life expectancy. We count every year you enter. Economists can allow for retirement and the probability that a person will be alive and working each year."),
  ("BLUE", "Other work. Pay from a new job makes the loss smaller."),
  ("BLUE", "Personal spending. After a death, the part of the pay that the person would have spent on their own needs may be left out."),
  ("DGRN", "Pay growth and interest rates can change each year. This lab holds both rates constant."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "Tap Menu, then Check it in FinanceLab. Follow the steps for the payment timing you chose."),
  ("BLUE", "Use FinanceLab's Cash flows page to enter a different amount each year if pay growth varies."),
  ("BLUE", "FinanceLab's Amortization page tracks a loan balance much as Bank tracks the lump sum."),
  ("DGRN", "The business part of Volume III explains present value in its chapters on the time value of money and on cash flows."),
  ("DGRN", "On exit, DMG_VALS in Home saves your case, total lost pay, the lump sum, the net discount rate, both experts' lump sums and your quiz score."),
 ]),
 ('Sources', [
  ("BLK", "Jones & Laughlin Steel Corp. v. Pfeifer, 462 U.S. 523 (1983). Monessen Southwestern Ry. Co. v. Morgan, 486 U.S. 330 (1988)."),
  ("BLK", "Kaczkowski v. Bolubasz, 491 Pa. 561, 421 A.2d 1027 (1980). 40 P.S. Section 1303.510. Texas Civil Practice and Remedies Code Section 18.091."),
  ("BLK", "M. A. Allen, R. E. Hall and V. A. Lazear (2011). Reference Guide on Estimation of Economic Damages. Reference Manual on Scientific Evidence, 3rd ed., pages 425 to 502. A 4th edition came out in 2025."),
  ("GRAY", "The workers, the pay and the rates are made up. DamagesLab beta ver03, December 2026. Roger D. Metcalf."),
 ]),
]
# (answer: 1 up, 2 the same, 3 down; the question; why)
QUIZ = [
 (1, "The worker loses 25 years of pay instead of 20.",
     "Five more years of lost pay raise the lump sum from $822,186 to $982,882."),
 (1, "An expert removes inflation from the discount rate alone.",
     "Only the discount rate falls. The estimate is too high because pay growth still includes inflation. Treat both rates alike."),
 (2, "In one case both rates are 3%. In another both are 5%. Does the lump sum change?",
     "When rates match, growth and discounting cancel out. At either rate the lump sum is 20 × $50,000 = $1,000,000."),
 (2, "An expert removes 2% inflation from both rates in the same way.",
     "Removing inflation from both rates leaves the net discount rate unchanged. The lump sum stays at $822,186."),
 (3, "The discount rate goes from 5% to 6%.",
     "At 6%, the money earns more interest. You need less today. The lump sum falls to $749,919."),
 (3, "Pay growth falls from 3% to 0%.",
     "With no raises, there is less pay to replace. The lump sum falls to $623,111."),
]
