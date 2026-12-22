from common import hp_steps, POST
file = 'math-theory-claude/FirstDigitLab_Claude_web.html'
c = dict(
 h1='FirstDigitLab_Claude: the First-Digit Law',
 split='<div class="lab">',
 guide=[
  '<p>This Lab counts the first digits of a list of numbers and tests them against Benford\'s Law, the first-digit law. In many real collections of numbers, about 30% start with 1 and fewer than 5% start with 9. The Lab compares the counts with that pattern using a chi-square goodness-of-fit test and the mean absolute deviation (MAD) that auditors use.</p>',
  '<p>Use it to learn the chi-square goodness-of-fit test, and to see how forensic accountants screen invoices, expense claims and tax returns for invented amounts. It works on numbers that spread over several powers of 10 and grow by multiplying, such as money, populations and areas. It does not fit heights, phone numbers, ZIP codes or amounts with set limits.</p>',
  '<ul><li><b>A built-in list:</b> powers of a number (choose the base), Fibonacci numbers, factorials, or simulated real-world or made-up amounts, with how many terms or amounts to use (up to 10,000).</li><li><b>Your own data:</b> numbers pasted into the box, one after another. Use at least 110 numbers so that every expected count is at least 5.</li></ul>',
  '<ul><li>A bar chart of the observed proportion of each first digit beside Benford\'s expected proportion.</li><li>A table of the counts, the expected counts and each digit\'s contribution to chi-square.</li><li>The chi-square statistic with 8 degrees of freedom, its p-value, and a decision at the 0.05 level.</li><li>The MAD, placed on Nigrini\'s ranges from close conformity to nonconformity.</li></ul>',
  '<p>A small chi-square and a large p-value mean the first digits fit Benford\'s Law. A p-value below 0.05 means they do not fit. With very large samples the test rejects even tiny, harmless gaps, so auditors also read the MAD. A misfit is a reason to look closer, not proof of fraud: honest data can misfit too, for example when a policy caps an amount.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Count the first digits', steps=[
  'Choose a list in <b>Numbers to test</b>, such as Powers of a number.',
  'For powers, type the <b>Base</b>, such as 2. Type how many <b>Terms</b> to use, such as 1000.',
  'To test your own numbers, choose <b>Your own data</b> and paste them into the box, or press <b>Fill with 300 simulated invoices</b>.',
  'Press <b>Count the digits</b>.',
  'Compare the blue bars (what you counted) with the red points (what Benford\'s Law expects). Move across the bars to read each digit.',
  'For a simulated list, press <b>New sample</b> to draw another one.',
 ]),
 tools=[
  dict(title='The counts', steps=[
   'Read the table: for each first digit, the count, the expected count, and its contribution to chi-square.',
   'Find the digits with the largest contributions. They are where the data and the law disagree most.',
  ]),
  dict(title='The chi-square test', steps=[
   'Read the chi-square statistic, its degrees of freedom (8) and its p-value.',
   'Read the decision. If p is below 0.05, the digits do not fit Benford\'s Law.',
   'Read the MAD and find where it falls on the colored scale of Nigrini\'s ranges.',
  ]),
  dict(title='Honest vs. made-up amounts', steps=[
   'Type how many amounts to put in each sample in <b>Amounts in each sample</b>, such as 500.',
   'Press <b>Draw new samples</b>.',
   'Compare the two charts: real-world style amounts on the left, invented amounts on the right.',
   'Read the test result under each chart.',
   'Press <b>Draw new samples</b> several times, and count how often each sample fails.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('FirstDigitLab_Claude'),
 post=POST,
)
