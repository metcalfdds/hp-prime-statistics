from common import hp_steps, POST
file = 'math-theory-claude/EuclidLab_Claude_web.html'
c = dict(
 h1="EuclidLab_Claude: Euclid's Algorithm",
 split='<div class="lab">',
 guide=[
  '<p>This Lab runs Euclid\'s algorithm, the oldest method still in use for finding the greatest common divisor (gcd) of two whole numbers. You divide, keep the remainder, and repeat until the remainder is 0. The Lab shows each division and draws it as a rectangle cut into squares. It also draws random pairs of numbers and counts how often they share no factor, which turns out to estimate &pi;.</p>',
  '<p>Use it to learn how the gcd is found, and to see a sample proportion at work. The proportion of random pairs with gcd 1 is 6/&pi;<sup>2</sup>, so the Lab gives you a known true value to test an estimate, a confidence interval and a one-proportion <i>z</i> test against.</p>',
  '<ul><li><b>Two numbers, a and b:</b> whole numbers of at least 1, up to 30 digits each.</li><li><b>Random pairs:</b> how many pairs to draw (10 to 100,000) and how large the numbers may be (up to 1,000,000,000).</li><li><b>The grid:</b> a size N from 2 to 400, set with a slider.</li></ul>',
  '<ul><li><b>For two numbers:</b> the list of divisions, the gcd, the number of steps, and a picture of the squares.</li><li><b>For random pairs:</b> the proportion that are coprime, an estimate of &pi;, a chart of the running proportion with its 95% band, a <i>z</i> test, and a histogram of the steps each pair took.</li><li><b>For the grid:</b> every pair up to N, dark where the gcd is 1, with the exact proportion.</li></ul>',
  '<p>The last nonzero remainder is the gcd. Neighbors in the Fibonacci sequence take the most steps for their size. For random pairs, the running proportion wobbles and then settles near 0.6079, and the 95% band narrows as you add pairs. If the test says &ldquo;Do not reject H<sub>0</sub>&rdquo;, the sample fits 6/&pi;<sup>2</sup>; about 1 time in 20 a fair sample will be rejected anyway.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Euclid\'s algorithm on two numbers', steps=[
  'Type one whole number in box <b>a</b> and another in box <b>b</b>, for example 1071 and 462.',
  'Press <b>Run Euclid</b>.',
  'Press <b>Next step</b> to see one division at a time, or <b>Show all</b> to see them all.',
  'Watch the rectangle: each division cuts off squares, and the last, smallest square is the gcd.',
  'Read the boxes for the gcd and the number of steps.',
 ]),
 tools=[
  dict(title='The worst case: Fibonacci pairs', steps=[
   'Look at the chart. Each gray dot is a random pair; the colored dots are Fibonacci pairs.',
   'Find the line for Lam&eacute;\'s bound, 5 times the digits. No pair goes above it.',
   'Read the table of the smallest pair that needs each number of steps. Every pair in it is two neighbors in the Fibonacci sequence.',
  ]),
  dict(title='Random pairs: how often are they coprime?', steps=[
   'Type how many pairs to draw in <b>Pairs</b>, and how large the numbers may be in <b>Numbers from 1 to</b>.',
   'Press <b>Draw new pairs</b>.',
   'Read the proportion that are coprime and the estimate of &pi;.',
   'Look at the running proportion chart. The line should stay inside the shaded 95% band most of the time.',
   'Read the result of the test.',
   'Press <b>Add the same again</b> to add more pairs, and watch the band narrow.',
  ]),
  dict(title='Every pair up to <span id="gN">100</span>', steps=[
   'Move the <b>N</b> slider to choose how many rows and columns to show.',
   'Look at the grid. A dark square means its row and column numbers share no factor.',
   'Read the exact proportion, and watch it settle toward 6/&pi;<sup>2</sup> as N grows.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('EuclidLab_Claude'),
post=POST,
)
