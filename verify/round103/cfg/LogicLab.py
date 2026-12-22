from common import hp_steps
file = 'math-theory-claude/LogicLab_Claude_web.html'
c = dict(
 pre=[('h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/8.60));font-weight:800;overflow-wrap:break-word}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/8.90));font-weight:800;overflow-wrap:break-word}', 1),
      ('<a href="#about">About</a>', '<a href="#about">Background</a>', 1)],
 h1='LogicLab_Claude: Truth Tables and Venn Diagrams',
 split='<div class="lab">',
 guide=[
  '<p>This Lab works out the logic of statements built from letters and the words not, and, or, if-then and if and only if. It makes a truth table with a column for every step, says whether two statements are equivalent, says whether an argument is valid and shows any counterexample, and shades set expressions and syllogisms on Venn diagrams.</p>',
  '<p>Use it when you study logic, and when you read research. A valid argument cannot lead from true premises to a false conclusion, and the classic mistakes, such as affirming the consequent, are the same mistakes that a careless reading of a study\'s results makes.</p>',
  '<ul><li><b>A statement:</b> letters P to U joined by the keys on the page or by your keyboard: ~ for not, &amp; for and, | for or, -&gt; for if-then, &lt;-&gt; for if and only if, and parentheses. The words NOT, AND, OR, XOR, IMP and IFF work too.</li><li><b>An argument:</b> one or more premises and a conclusion.</li><li><b>Sets:</b> an expression in A, B and C.</li><li><b>A syllogism:</b> two premises and a conclusion chosen from lists, or a named form.</li></ul>',
  '<ul><li>A truth table, with a column for each operator.</li><li>Whether the statement is a tautology, a contradiction or contingent, how many rows are true, and the probability that it is true when each letter is a fair coin flip.</li><li>The statement rewritten as an OR of its true rows and an AND that rules out its false rows.</li><li>&ldquo;Equivalent&rdquo; or &ldquo;Not equivalent&rdquo;, and &ldquo;Valid&rdquo; or &ldquo;Not valid&rdquo;, with the rows that decide it.</li><li>Venn diagrams with the matching regions shaded.</li></ul>',
  '<p>A tautology is true in every row, a contradiction in none, and anything else is contingent. Two statements are equivalent when they agree in every row. An argument is valid when no row makes every premise true and the conclusion false; a red row is a counterexample. Valid is about form only: a valid argument with a false premise can still reach a false conclusion.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Make a truth table', steps=[
  'Type a statement in the <b>Statement</b> box, such as P -&gt; Q, or build it with the keys under the box.',
  'Read the truth table. Each row is one way to set each letter true or false.',
  'Tick <b>Show every step</b> to get a column for each operator, worked from the inside out.',
  'Read the boxes: what kind of statement it is, how many rows are true, and the probability it is true.',
  'Tick <b>Show logic symbols</b> to see the symbols &not;, &and;, &or; and &rarr; in place of the keyboard symbols.',
 ]),
 tools=[
  dict(title='Work out one row', steps=[
   'Choose a row in the <b>Row</b> list.',
   'Follow the steps under it: each operator is worked out in order, inside out, until the whole statement has its value.',
  ]),
  dict(title='The same statement, rewritten', steps=[
   'Read the first line, an OR of the true rows.',
   'Read the second line, an AND that rules out each false row.',
   'Check that both have the same truth table as your statement.',
  ]),
  dict(title='Equivalent?', steps=[
   'Type one statement in <b>Statement A</b> and another in <b>Statement B</b>, such as P -&gt; Q and ~Q -&gt; ~P.',
   'Read the answer: Equivalent or Not equivalent.',
   'If they are not equivalent, find the red rows: those are where they differ.',
  ]),
  dict(title='Valid argument?', steps=[
   'Type the first premise. Press <b>Add premise</b> for each one more, or <b>Remove last</b> to take one away.',
   'Type the <b>Conclusion</b>.',
   'Read the answer: Valid or Not valid.',
   'Look at the table. Yellow rows make every premise true; a red row is a counterexample.',
   'Press a name under <b>Standard forms</b> to load a famous argument, such as modus ponens.',
  ]),
  dict(title='Venn: sets', steps=[
   'Type a set expression in A, B and C, or build it with the keys.',
   'Look at the diagram: the shaded regions are the set you typed.',
   'Point at a region to see which sets it is in.',
  ]),
  dict(title='Venn: syllogisms', steps=[
   'Choose a <b>Named form</b>, or choose Premise 1, Premise 2 and the Conclusion yourself.',
   'Look at the three circles. Gray regions are empty, and an X marks a region with members.',
   'Read the answer: Valid or Not valid.',
   'Tick <b>Existential import</b> to assume that S, P and M each have members, and see which forms become valid.',
   'Tap a square in the grid of all 256 standard forms to load it.',
  ]),
 ],
 hp='On the HP Prime',
 hp_html=hp_steps('LogicLab_Claude'),
 refs_html='''<ol class="refs">
   <li>Cohen, J. (1994). The earth is round (<i>p</i> &lt; .05). <i>American Psychologist, 49</i>(12), 997&ndash;1003.</li>
   <li>Copi, I. M., Cohen, C., &amp; Rodych, V. (2019). <i>Introduction to logic</i> (15th ed.). Routledge.</li>
   <li>Dijkstra, E. W. (1961). <i>Algol 60 translation</i> (Report MR 35). Mathematisch Centrum.</li>
   <li>Hurley, P. J., &amp; Watson, L. (2018). <i>A concise introduction to logic</i> (13th ed.). Cengage.</li>
   <li>Popper, K. R. (1959). <i>The logic of scientific discovery</i>. Hutchinson.</li>
   <li>Venn, J. (1880). On the diagrammatic and mechanical representation of propositions and reasonings. <i>The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 10</i>(59), 1&ndash;18.</li>
  </ol>''',
)
