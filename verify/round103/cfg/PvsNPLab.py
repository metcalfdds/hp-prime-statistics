from common import hp_steps, POST
file = 'math-theory-claude/PvsNPLab_Claude_web.html'
c = dict(
 pre=[('h1{font-size:clamp(34px,5vw,52px);font-weight:800}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/9.63));font-weight:800;overflow-wrap:break-word}', 1),
      ('\n<nav class="nav scroll" aria-label="Sections"><a href="#puzzle">The Puzzle</a><a href="#watch">Watch the Search</a><a href="#grow">How Fast It Grows</a><a href="#tsp">Traveling Salesperson</a><a href="#about">About P vs NP</a></nav>\n', '', 1),
      ('  <div class="refs">\n   <p>Cook', '  <div class="panel"><h3>References</h3><div class="refs">\n   <p>Cook', 1),
      ('\n  </div>\n </div>\n</section>\n\n<footer', '\n  </div></div>\n </div>\n</section>\n\n<footer', 1)],
 h1='PvsNPLab_Claude: Checking Is Fast, Finding Is Slow',
 split='<div class="lab">',
 guide=[
  '<p>This Lab explores the P versus NP problem, one of the great unsolved questions of mathematics and computer science, with two puzzles. In the Subset Sum puzzle you ask whether some group of numbers adds up to exactly a target. In the traveling salesperson puzzle you look for the shortest tour of a set of cities. For both, checking a proposed answer is quick, but finding one by trying everything takes a number of tries that doubles, or worse, with each item you add.</p>',
  '<p>Use it to see exponential growth, and to read a straight line on a log scale. It shows why some problems become impossible to solve by brute force as they grow, which is why so much of modern security rests on problems that are easy to check and hard to solve.</p>',
  '<ul><li><b>Subset Sum:</b> a target, and a list of items: a random puzzle of 3 to 24 items, the 10-item example, or items you type yourself.</li><li><b>How Fast It Grows:</b> the largest n on the chart, set with a slider.</li><li><b>Traveling salesperson:</b> 4 to 10 cities.</li></ul>',
  '<ul><li>Whether the group you tapped adds up to the target, the number of groups the search tried, the number of possible groups (2<sup><i>n</i></sup>), the answers found and the search time.</li><li>The search shown one group at a time, written in binary.</li><li>A log-scale chart of 2<sup><i>n</i></sup> against n, a table of search times, and real times measured in your browser with a fitted line.</li><li>The length of your tour, the shortest tour, and the number of tours tried.</li></ul>',
  '<p>Checking a group takes at most n additions, but a full search may take all 2<sup><i>n</i></sup> groups, and each extra item doubles that. On a log scale the search time is a straight line, rising about 0.301 for each item. The P versus NP question asks whether every problem that is quick to check is also quick to solve. Nobody knows, and most experts believe the answer is no.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The Subset Sum puzzle', steps=[
  'Read the target at the top of the puzzle: which numbers add up to exactly this?',
  'Tap numbers to build a group. The page adds them up and checks your group as you go.',
  'Press <b>Clear picks</b> to start a new group.',
  'Press <b>Search</b> to let the page find an answer, or <b>Search all</b> to try every group. Read how many groups it tried.',
  'To change the puzzle, type a new <b>Target</b> and press <b>Set</b>; type a number of items from 3 to 24 and press <b>New</b>; or type your own items and press <b>Use</b>. Press <b>10-item example</b> to go back to the example.',
 ]),
 tools=[
  dict(title='Watch the search', steps=[
   'Press <b>Next</b> to try one group. The binary number shows which items are in it: reading right to left, a 1 means that item is in the group.',
   'Press <b>Run</b> to play the groups until the search finds the first answer.',
   'Press <b>Next</b> to keep going past it, or <b>Again</b> to start over.',
  ]),
  dict(title='How fast it grows', steps=[
   'Move the slider to set the largest n on the chart.',
   'Look at the chart. On the log scale, 2<sup><i>n</i></sup> is a straight line, and the line for checking stays near the bottom.',
   'Read the table of times to search at 1 billion groups a second.',
   'Press <b>Time it</b> to time real searches in this browser for n = 12 to 24, and read the fitted line.',
  ]),
  dict(title='Traveling salesperson', steps=[
   'Type a <b>Number of cities</b> from 4 to 10, and press <b>New map</b>.',
   'Tap the cities in the order you would visit them, starting anywhere.',
   'Read the length of your tour.',
   'Press <b>Search all tours</b> to find the shortest, and read how many tours it tried.',
   'Press <b>Clear my tour</b> to try again.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('PvsNPLab_Claude'),
 post=POST + [('</header>\n', '</header>\n\n' + '<nav class="nav scroll" aria-label="Sections"><a href="#guide">What it does</a><a href="#puzzle">The Puzzle</a><a href="#watch">Watch the Search</a><a href="#grow">How Fast It Grows</a><a href="#tsp">Traveling Salesperson</a><a href="#about">Background</a></nav>' + '\n', 1)],
)
