from common import hp_steps, POST
file = 'math-theory-claude/PerfectNumberLab_Claude_web.html'
c = dict(
 h1='PerfectNumberLab_Claude: Perfect Numbers',
 split='<div class="lab">',
 guide=[
  '<p>This Lab adds up the divisors of a number, leaving out the number itself. If the sum equals the number, the number is perfect: 6 = 1 + 2 + 3. If the sum is larger, the number is abundant; if smaller, deficient. Only 52 perfect numbers are known, all of them even, and nobody knows whether an odd one exists. The Lab also sorts every number up to a limit, tests Mersenne numbers for primes, lists amicable pairs, and follows aliquot chains.</p>',
  '<p>Use it to explore an unsolved problem, and to practice reading a histogram and a running proportion. About a quarter of all whole numbers are abundant, and the running proportion shows how a sample proportion settles toward its long-run value.</p>',
  '<ul><li><b>One number n:</b> a whole number from 1 to 1,000,000,000,000.</li><li><b>Classify 1 to N:</b> N from 10 to 1,000,000 (the amicable pairs use the same N).</li><li><b>Lucas&ndash;Lehmer test:</b> a prime p from 3 to 5,000.</li><li><b>Aliquot chain:</b> a starting number from 2 to 1,000,000,000.</li></ul>',
  '<ul><li>The divisors of n, their sum s(n), and whether n is perfect, abundant or deficient.</li><li>Counts of deficient, perfect and abundant numbers up to N, a histogram of abundancy &sigma;(n)/n, and the running proportion of abundant numbers.</li><li>Whether 2<sup><i>p</i></sup> &minus; 1 is prime, and the perfect number it makes.</li><li>The amicable pairs up to N, and the chain of sums from a starting number, on a log-scale chart.</li></ul>',
  '<p>A number with s(n) = n is perfect; its abundancy &sigma;(n)/n is exactly 2. Bins below 2 hold deficient numbers, and bins at 2 or above hold abundant ones. The proportion of abundant numbers wobbles at first and settles near 0.2476. When the Lucas&ndash;Lehmer test ends at 0, 2<sup><i>p</i></sup> &minus; 1 is prime and gives a new even perfect number. A chain that keeps growing has not been shown to end.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Divisors of one number', steps=[
  'Type a whole number in <b>Type a number n</b>, such as 28.',
  'Read whether it is perfect, abundant or deficient.',
  'Look at the divisors and their sum s(n). Compare s(n) with n.',
  'Press <b><i>n + 1</i></b> or <b><i>n &minus; 1</i></b> to move to the next number.',
  'Press <b>Next perfect</b> to jump to the next perfect number.',
 ]),
 tools=[
  dict(title='Classify 1 to N', steps=[
   'Type N, from 10 to 1,000,000, in the <b>N</b> box.',
   'Read the counts of deficient, perfect and abundant numbers.',
   'Look at the histogram of abundancy. Blue bins are deficient; red bins are abundant. Move across the bars to read a bin.',
   'Look at the red line of the proportion that is abundant, and watch it settle near the gray line at 0.2476.',
   'Press <b>Log scale</b> to stretch out the start of that chart.',
  ]),
  dict(title='Euclid and Mersenne', steps=[
   'Type a prime p, from 3 to 5,000, in the <b>p</b> box.',
   'Press <b>Test</b>.',
   'Read whether 2<sup><i>p</i></sup> &minus; 1 is prime. If it is, read the perfect number it makes.',
   'Read the table of the first eight perfect numbers, and the list of all 52 known exponents p.',
  ]),
  dict(title='Amicable pairs', steps=[
   'Set N in <b>Classify 1 to N</b> above.',
   'Read the list of amicable pairs whose smaller number is at most N.',
   'Check one pair: add the proper divisors of each number and see that you get the other.',
  ]),
  dict(title='Aliquot chains', steps=[
   'Type a starting number in <b>Start</b>, such as 12 or 276.',
   'Look at the chart of the chain, which uses a log scale. Move across it to read each step.',
   'Read how the chain ends: at 1, at a perfect number, in a cycle, or still growing.',
   'Open <b>Every term of the chain</b> to see all of its numbers.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('PerfectNumberLab_Claude'),
 post=POST,
)
