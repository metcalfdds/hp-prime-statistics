from common import hp_steps, POST
file = 'math-theory-claude/CollatzLab_Claude_web.html'
c = dict(
 h1='CollatzLab_Claude: the 3n + 1 Problem',
 split='<div class="lab">',
 guide=[
  '<p>This Lab follows one simple rule over and over. If the number is even, divide it by 2. If it is odd, multiply it by 3 and add 1. Every starting number anyone has tried ends at 1, but nobody has proven that every number must. The Lab draws the path of a number down to 1, walks through the rule one step at a time, and counts the steps for a whole range of starting numbers.</p>',
  '<p>Use it to see an unsolved problem up close, and to practice describing data. The step counts for a range of starting numbers are skewed to the right, so the mean and the median tell different stories, and you can watch that happen.</p>',
  '<ul><li><b>One number:</b> any whole number from 1 up to 60 digits long.</li><li><b>A range:</b> a lowest and a highest starting number, up to 20,000 numbers, none above 10,000,000.</li></ul>',
  '<ul><li><b>For one number:</b> a chart of its path down to 1, the number of steps, its highest value and the step where it got there, how many steps went up and how many went down, and the first step where it dropped below its start.</li><li><b>For a range:</b> a dot plot of the steps for each starting number, a histogram of the step counts, and their mean, median, standard deviation, most and fewest steps, and highest peak.</li></ul>',
  '<p>Every path you try ends at 1, which agrees with the conjecture, but trying numbers can never prove it, because there are infinitely many. In a range, most numbers need few steps and a smaller group needs many, so the histogram has a long right tail. That tail pulls the mean above the median, and the median is the better summary of a typical number.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The path of one number', steps=[
  'Type a starting number in the <b>Starting number</b> box, or press one of the number buttons, such as <b>27</b>.',
  'Look at the chart. The line climbs when a number is odd and falls when it is even, and it ends at 1.',
  'Move your pointer or finger across the chart to read each step.',
  'Read the boxes beside the chart: the steps to reach 1, the highest value, and when it got there.',
  'Press <b><i>n + 1</i></b> to see the next starting number, and compare the two paths.',
  'To draw a second path on the same chart, type a number in <b>Compare with</b>.',
  'If the path climbs very high, press <b>Log scale</b> to see all of it.',
 ]),
 tools=[
  dict(title='Step by step', steps=[
   'Type a number in the <b>Start at</b> box.',
   'Press <b>Next step</b>. The big number changes, and the line under it says which rule was used.',
   'Keep pressing <b>Next step</b>, or press <b>Play</b> to let it run.',
   'Watch the colors: a red number is odd, so the next one is larger; a blue number is even, so the next one is smaller.',
   'Press <b>Start over</b> to begin again.',
  ]),
  dict(title='A range of numbers', steps=[
   'Type the lowest starting number in <b>From</b> and the highest in <b>To</b>, or press <b>Try 1 to 10,000</b>.',
   'Press <b>Run</b>.',
   'Look at the dot plot: each dot is one starting number and its count of steps. Move across it to read a dot.',
   'Look at the histogram of the step counts, and find its long right tail.',
   'Compare the mean steps with the median steps in the boxes below the charts.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('CollatzLab_Claude', extra='\n  <p>The calculator version takes starting numbers up to 1,000,000.</p>'),
post=POST,
)
