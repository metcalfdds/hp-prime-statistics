"""The words of DamagesLab that make_damageslab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude, 25 December 2026, for ChatGPT's copyedit.  The other screens are in DamagesLab_template.txt.
Every number about "the first worker" is worked out again by verify/standard/tests/test_DamagesLab.py."""
HELP = [
 ('Start Here', [
  ("BLK", "An injury or a death can take away years of future pay. A court may award one lump sum today to replace that pay. How large should it be?"),
  ("BLUE", "1. Change pay growth with Up and Down. Change the discount rate with Left and Right. You can also tap the boxes with a minus and a plus, or tap Case to type your own numbers."),
  ("BLUE", "2. Tap Experts. Two experts study the same worker and get different answers. See which rate makes the difference."),
  ("BLUE", "3. Tap Rates for a graph. Tap Bank to watch the lump sum pay out, year by year."),
  ("GRAY", "Esc goes back one step. On the first page it ends the program."),
 ]),
 ('Why Not Add Up the Pay?', [
  ("BLK", "The first worker loses $1,383,824 of pay over 20 years. Why is the lump sum only $822,186?"),
  ("DGRN", "The reason is interest. If money earns 5% a year, $100 today grows to $105 in one year. So $105 a year from now is worth $100 today."),
  ("BLUE", "Discounting means working out what future money is worth today. The answer is called the present value. The lump sum is the present value of all the lost pay."),
  ("MAG", "Tap Bank to check it. The lump sum earns interest, the lost pay comes out every year, and nothing is left after the last year."),
 ]),
 ('One Year at a Time', [
  ("BLK", "The first worker earns $50,000 a year today. Pay growth is 3%, the discount rate is 5%, and each payment falls at the end of its year."),
  ("MAG", "Year 1. The pay is $50,000 × 1.03 = $51,500. It is worth $51,500 ÷ 1.05 = $49,048 today."),
  ("MAG", "Year 2. The pay is $51,500 × 1.03 = $53,045. It is worth $53,045 ÷ 1.05 ÷ 1.05 = $48,113 today."),
  ("DGRN", "Do the same for all 20 years and add the answers. The lump sum is $822,186."),
  ("BLUE", "The net discount rate compares the two rates. Here it is 1.05 ÷ 1.03 − 1, or about 1.94%. If the two rates are equal, it is 0%, and the lump sum is 20 × $50,000 = $1,000,000."),
 ]),
 ('When Each Payment Falls', [
  ("BLK", "Real pay comes every week or two. This lab makes one payment a year, and you choose when. Tap Menu, and then When each payment falls."),
  ("BLUE", "The end of each year is how the lab starts. The first payment is one year away, and it has one year of growth."),
  ("BLUE", "The middle of each year is halfway between. At the start of each year, the first payment comes today and has no growth yet."),
  ("DGRN", "If the discount rate is above pay growth, paying sooner takes a larger lump sum. If it is below pay growth, paying sooner takes a smaller one."),
  ("GRAY", "FinanceLab has the end (End) and the start (Begin)."),
 ]),
 ('Inflation: Treat Both Rates Alike', [
  ("BLK", "Inflation means that prices rise. In this lab both rates include inflation. Economists call these nominal rates. A rate with inflation taken out is a real rate."),
  ("DGRN", "You can take 2% inflation out of both rates: 1.03 ÷ 1.02 and 1.05 ÷ 1.02. The lump sum is still $822,186."),
  ("DRED", "Never take it out of only one. With 3% growth and a real discount rate of about 2.94%, the lump sum jumps to about $1,006,000. That is a mistake."),
  ("BLUE", "When two experts disagree, first ask whether each one's two rates treat inflation in the same way."),
  ("GRAY", "FinanceLab's Interest rates page also says nominal. There it means a yearly rate before compounding."),
 ]),
 ('Why Honest Experts Disagree', [
  ("BLK", "Nobody knows the future. Every expert has to choose, and more than one choice can be reasonable."),
  ("BLUE", "Pay growth. Should you use this worker's own raises, the raises in the whole industry, or an average of past years?"),
  ("BLUE", "Discount rate. Should you use today's interest rates or an average of past years? Which safe investment should you use?"),
  ("MAG", "A small change matters more over more years. One more point on the discount rate lowers the first worker's lump sum by 8.8%. Over 40 years the drop is 15.2%."),
  ("DGRN", "So ask each expert two questions. Which rates did you use? Why did you choose them?"),
 ]),
 ('The Rules Differ by Court', [
  ("BLK", "No single rule covers every court. These are examples and not advice."),
  ("BLUE", "Pfeifer (1983). The U.S. Supreme Court looked at several ways to treat inflation and did not choose one for every case."),
  ("BLUE", "Morgan (1988). In a federal case about a railroad worker, a judge told the jury that it need not reduce future losses to present value. The Supreme Court called that an error."),
  ("MAG", "Pennsylvania's Kaczkowski (1980) told state courts to presume that inflation and interest cancel out. A 2002 law has another rule for medical malpractice."),
  ("DGRN", "Texas. Evidence of lost earnings must show a net loss, after federal income tax."),
  ("GRAY", "Rules change. Look up the rule for your court."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Taxes. The lab uses one pay figure. Some courts want pay after tax."),
  ("BLK", "Benefits. Health insurance and a pension can be worth a lot."),
  ("BLUE", "Work-life expectancy. The lab assumes that the worker would have worked every year you type. Real people get sick, lose jobs and retire early. Economists use tables for this."),
  ("BLUE", "Other work. Pay from a new job makes the loss smaller."),
  ("BLUE", "Personal spending. After a death, the part of the pay that the person would have spent on their own needs may be left out."),
  ("DGRN", "Changing rates. Real raises and interest rates move from year to year. Here they stay the same."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "FinanceLab gives the same lump sum. Tap Menu, and then Check it in FinanceLab, for the numbers to type."),
  ("BLUE", "FinanceLab's Cash flows page takes a different amount for each year. Use it when the pay does not grow at one steady rate."),
  ("BLUE", "FinanceLab's Amortization page follows a loan as Bank follows the lump sum."),
  ("DGRN", "The business part of Volume III explains present value in its chapters on the time value of money and on cash flows."),
  ("DGRN", "When the program ends, DMG_VALS in Home holds your case, the pay added up, the lump sum, the net discount rate, both experts' lump sums and your quiz score."),
 ]),
 ('Sources', [
  ("BLK", "Jones & Laughlin Steel Corp. v. Pfeifer, 462 U.S. 523 (1983). Monessen Southwestern Ry. Co. v. Morgan, 486 U.S. 330 (1988)."),
  ("BLK", "Kaczkowski v. Bolubasz, 491 Pa. 561, 421 A.2d 1027 (1980). 40 P.S. Section 1303.510. Texas Civil Practice and Remedies Code Section 18.091."),
  ("BLK", "M. A. Allen, R. E. Hall and V. A. Lazear (2011). Reference Guide on Estimation of Economic Damages. Reference Manual on Scientific Evidence, 3rd ed., pages 425 to 502. A 4th edition came out in 2025."),
  ("GRAY", "The workers, the pay and the rates are made up. DamagesLab beta ver01, December 2026. Roger D. Metcalf."),
 ]),
]
# (answer: 1 up, 2 the same, 3 down; the question; why)
QUIZ = [
 (1, "The worker could have worked for 25 more years, not 20.",
     "There are five more years of pay to replace. The lump sum goes from $822,186 to $982,882."),
 (1, "An expert takes inflation out of the discount rate, but leaves it in pay growth.",
     "This is a mistake. The discount rate is now too low next to pay growth, so the lump sum comes out too large. Treat both rates alike."),
 (2, "Suppose both rates are 3%. Then both rise to 5%.",
     "When the two rates are equal, growth and interest cancel out. The lump sum is 20 × $50,000 = $1,000,000 both times."),
 (2, "An expert takes 2% inflation out of both rates in the same way.",
     "The two rates compare just as they did before, so the net discount rate is the same. The lump sum stays at $822,186."),
 (3, "The discount rate goes from 5% to 6%.",
     "Money that earns more interest grows faster, so less is needed today. The lump sum falls to $749,919."),
 (3, "An expert leaves out raises and uses 0% for pay growth.",
     "Without raises there is less pay to replace. The lump sum falls to $623,111."),
]
