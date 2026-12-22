from common import hp_steps
file = 'math-theory-claude/PiDigitsLab_Claude_web.html'
c = dict(
 pre=[('  <h3 style="margin-top:26px">References</h3>\n  <ul class="refs">', '  <div class="panel"><h3>References</h3><ul class="refs">', 1),
      ('  </ul>\n </div>\n</section>\n\n<footer', '  </ul></div>\n </div>\n</section>\n\n<footer', 1)],
 h1='PiDigitsLab_Claude: Are the Digits of Pi Random?',
 split='<div class="lab">',
 guide=[
  '<p>This Lab asks whether the digits of pi act like random digits. It lets each digit steer a walker across the screen, then puts the digits through five tests of randomness: frequency, pairs, poker, runs and gaps. It runs the same tests on e, the square root of 2, the fraction 22/7 and two random number generators, so you can compare them. It also searches pi for your birthday.</p>',
  '<p>Use it to learn what a test of randomness can and cannot show, and to practice the chi-square goodness-of-fit test and the runs test. The same tests are used to check the random number generators behind simulations, games and lotteries.</p>',
  '<ul><li><b>The digits:</b> pi, e, &radic;2, 22/7, a good random generator or a poor one.</li><li><b>How many decimals:</b> 100 to 100,000.</li><li><b>The gaps test:</b> which digit, 0 to 9, to follow.</li><li><b>Your birthday:</b> a month, day and year, or any digits, up to 10 of them.</li></ul>',
  '<ul><li>A random walk drawn by the digits.</li><li>For each of the five tests, a chart, the test statistic and a p-value.</li><li>A table of all five tests on all six sources, with p-values below 0.05 marked in red.</li><li>The position of your birthday in the first 100,000 decimals of pi.</li></ul>',
  '<p>A p-value below 0.05 rejects &ldquo;these digits act random&rdquo; at the 5% level. Truly random digits are also rejected about 1 time in 20, so one small p-value is not proof of a pattern. Passing the tests does not prove that the digits are random either: it only means these tests found no pattern. Nobody has proven that pi is normal, meaning that every string of digits turns up equally often in the long run.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Let the digits walk', steps=[
  'Choose the digits in <b>Digits to test</b>, such as pi.',
  'Type how many decimals to use, from 100 to 100,000, in <b>How many decimals</b>.',
  'Press <b>Test the digits</b>.',
  'Look at the walk. Each digit d moves one step in the direction d &times; 36&deg;; early steps and later steps are in different colors.',
  'For a random generator, press <b>New sample</b> to draw new digits.',
 ]),
 tools=[
  dict(title='Five tests of randomness', steps=[
   'Read the <b>Frequency</b> test: does each digit make up 10% of the digits?',
   'Read the <b>Pairs</b> test: is each pair from 00 to 99 about 1%? Red cells came up more than expected; blue cells, less.',
   'Read the <b>Poker</b> test: do hands of five digits have the right mix of pairs and three of a kind?',
   'Read the <b>Runs</b> test: do high digits (5 to 9) and low digits (0 to 4) switch about as often as random digits would?',
   'For the <b>Gaps</b> test, choose a digit and read whether the gaps between its copies are the right lengths.',
   'For each test, compare the p-value with 0.05.',
  ]),
  dict(title='Compare all six', steps=[
   'Press <b>Compare all six</b>.',
   'Read the table: the same five tests on every source, with the same number of decimals.',
   'Find the red cells. Those are p-values below 0.05.',
   'Look at 22/7 and the poor generator, and read the note under the table on why they fail.',
  ]),
  dict(title='Find your birthday in pi', steps=[
   'Choose a format in <b>Search for</b>, such as Month and day (MMDD).',
   'Type your <b>Month</b> and <b>Day</b>, and the <b>Year</b> if the format uses it. For Any digits, type up to 10 digits.',
   'Press <b>Search pi</b>.',
   'Read the position. Position 1 is the 1 right after &ldquo;3.&rdquo;',
   'Press <b>The Feynman point</b> to jump to the famous run of six 9s.',
  ]),
 ],
 things='Things to try',
 refs='References',
 hp_html=hp_steps('PiDigitsLab_Claude'),
 post=[('PiDigitsLab_Claude, version 1.01, 21 December 2026.', 'PiDigitsLab_Claude, version 1.01, 21 December 2026. Page layout revised 21 December 2026.', 1)],
)
