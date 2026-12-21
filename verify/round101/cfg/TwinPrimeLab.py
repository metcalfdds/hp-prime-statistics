from common import hp_steps, POST
file = 'math-theory-claude/TwinPrimeLab_Claude_web.html'
c = dict(
 h1='TwinPrimeLab_Claude: Twin Primes',
 split='<div class="lab">',
 guide=[
  '<p>This Lab counts twin primes, two primes that differ by 2, such as 11 and 13. They keep turning up however far anyone looks, but nobody has proven that they never run out. The Lab counts the twin pairs up to a number N and compares the count with a prediction, shows the numbers in a grid with the twin primes in red, and charts the gaps between neighboring primes.</p>',
  '<p>Use it to see an unsolved problem up close, and to practice comparing a count with a model\'s prediction and describing a skewed distribution. The gaps between primes have a long right tail, so their mean, median and most common value differ.</p>',
  '<ul><li><b>N:</b> how far to count, from 10 to 10,000,000. The gaps chart uses the same N.</li><li><b>The grid:</b> a number to start at, anywhere up to 1 trillion.</li></ul>',
  '<ul><li>A chart of the count of twin pairs as x grows, with the predicted count, and the ratio of the two.</li><li>The number of twin pairs and primes up to N, the prediction, the proportion of primes that are in a pair, and the largest pair.</li><li>A grid of 100 numbers, with twin primes in red and other primes in blue, and a list of the twin pairs up to N.</li><li>A bar chart of the gaps between primes, with the mean, median, most common and largest gap.</li></ul>',
  '<p>The count keeps growing as N grows, which agrees with the conjecture, but counting can never prove it. A ratio of actual to predicted near 1 means the Hardy-Littlewood prediction is close. After 3 and 5, every twin pair sits on either side of a multiple of 6. Twin pairs become rarer as the numbers grow, but they do not seem to stop.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Count the twin primes', steps=[
  'Type how far to count, from 10 to 10,000,000, in <b>Count twin primes up to N</b>, or press one of the number buttons.',
  'Look at the chart: the count of twin pairs as x grows, beside the prediction.',
  'Move across the chart to read the count and the prediction at each x.',
  'Read the boxes: the twin pairs, the prediction, and the proportion of primes in a pair.',
  'Press <b>Show ratio</b> to see actual divided by predicted, or <b>Log scale</b> to stretch out the start.',
 ]),
 tools=[
  dict(title='Number grid', steps=[
   'Type a number in <b>Start at</b>.',
   'Look at the grid of 100 numbers. Twin primes are red, other primes are blue, and numbers that are not prime are gray.',
   'Press <b>+ 100</b> or <b>&minus; 100</b> to move the grid, or <b>Next twin pair</b> to jump to the next pair.',
   'Check that each twin pair sits on either side of a multiple of 6.',
  ]),
  dict(title='Gaps between primes', steps=[
   'Set N in the box at the top of the page.',
   'Look at the bar chart of gap sizes. A gap of 2 is a twin pair.',
   'Move across the bars to read how many gaps of each size there are.',
   'Compare the mean, median and most common gap, and find the long right tail.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('TwinPrimeLab_Claude'),
 post=POST,
)
