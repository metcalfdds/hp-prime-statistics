from common import hp_steps, POST
file = 'math-theory-claude/PrimeSpiralLab_Claude_web.html'
c = dict(
 h1='PrimeSpiralLab_Claude: The Ulam Spiral',
 split='<div class="lab">',
 guide=[
  '<p>This Lab writes a number in the middle of a grid, winds the next numbers around it in a square spiral, and marks the primes. The primes line up along diagonals far more than random dots would. It tests whether that pattern is real by comparing the real spiral with many random ones, counts the primes made by quadratic formulas such as n<sup>2</sup> + n + 41, and draws the same numbers on a smooth spiral.</p>',
  '<p>Use it to learn how a simulation test works. Your eye finds patterns everywhere, so the Lab builds random spirals that are fair copies of the real one and asks how often random dots look as patterned as the primes do. It also shows how to compare an observed count with a model\'s prediction.</p>',
  '<ul><li><b>The spiral:</b> a center number from 1 to 1,000,000,000, a size (11 to 401 numbers across), and the dots to mark (primes, random or random odd).</li><li><b>The test:</b> a center number, 10 to 1,000 random spirals, and a spiral size.</li><li><b>A formula a n<sup>2</sup> + b n + c:</b> a from 1 to 1,000, b and c, and how many values to test (10 to 10,000).</li><li><b>The smooth spiral:</b> how many numbers to draw.</li></ul>',
  '<ul><li>A picture of the spiral with its primes, or with random dots.</li><li>A histogram of the statistic for the random spirals, with the real spiral\'s value as a red line.</li><li>For a formula, a chart of the primes found against a random guess and the Hardy-Littlewood prediction, and a table of its first values.</li><li>The Sacks spiral, with Euler\'s values in red.</li></ul>',
  '<p>If the real spiral\'s red line sits far to the right of every blue bar, random odd dots almost never look that patterned, so the diagonals are real and not a trick of the eye. A formula whose blue line runs far above the red random guess is prime-rich; the green Hardy-Littlewood line usually follows it closely, though nobody has proved that it must.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The spiral', steps=[
  'Type a <b>Center number</b>, or press one of the number buttons, such as 41.',
  'Choose a <b>Size</b> for the spiral.',
  'Look for the diagonal lines of primes. Move across the spiral to read each number.',
  'Press <b>Random odd</b> to swap the primes for random dots on the odd cells, and compare. Press <b>New random</b> for another set of dots.',
  'Press <b>Primes</b> to go back, and press <b>Show n&sup2; + n + start</b> to mark Euler\'s formula.',
 ]),
 tools=[
  dict(title='Real vs random', steps=[
   'Type a <b>Center number</b> and how many <b>Random spirals</b> to make, from 10 to 1,000.',
   'Choose a <b>Spiral size</b>.',
   'Press <b>Run the test</b>.',
   'Look at the histogram. The blue bars are the random odd-dot spirals; the red line is the real spiral.',
   'Read how many random spirals scored as high as the real one, and the p-value.',
  ]),
  dict(title='Prime-rich formulas', steps=[
   'Type <b>a</b>, <b>b</b> and <b>c</b> for the formula a n&sup2; + b n + c, such as 1, 1 and 41.',
   'Type how many <b>Values</b> to test, up to 10,000.',
   'Look at the chart. Blue is the primes found, red the random guess, and green the Hardy-Littlewood prediction.',
   'Read the table of the first values, and see which ones are prime.',
  ]),
  dict(title='The Sacks spiral', steps=[
   'Choose how many numbers to draw in <b>Numbers up to</b>.',
   'Find the line pointing right: it holds the perfect squares 1, 4, 9, 16 and so on.',
   'Press <b>Show n&sup2; + n + 41</b> to mark Euler\'s values in red, and follow the curve they make.',
   'Move across the spiral to read the nearest number.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('PrimeSpiralLab_Claude'),
 post=POST,
)
