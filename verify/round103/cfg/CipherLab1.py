from common import hp_cipher
file = 'cipherlab/CipherLab1_Claude_web.html'
c = dict(
 pre=[('h1{font-size:clamp(34px,5vw,52px);font-weight:800}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/10.56));font-weight:800;overflow-wrap:break-word}', 1),
      ('<a href="#about">About</a>', '<a href="#about">Background</a>', 1)],
 h1='CipherLab1_Claude: Old Codes',
 split='<div class="lab">',
 guide=[
  '<p>This Lab locks a message four old ways, the shift code, the keyword code, the Enigma machine and the homophonic code, and then breaks in by counting letters, the way codebreakers did. It also weighs the evidence for each possible key one letter at a time, on Alan Turing\'s scale of decibans.</p>',
  '<p>Use it to see statistics do real work: the chi-square statistic, the index of coincidence and the likelihood ratio are the tools that broke these codes. Weighing evidence in decibans is the same idea that forensic science uses when it reports a likelihood ratio.</p>',
  '<ul><li><b>A message:</b> up to 450 characters, typed or chosen from the samples.</li><li><b>A key:</b> a shift from 0 to 25; a keyword of 1 to 12 letters; Enigma\'s rotors, start letters and plug pairs; or a homophonic key, a whole number from 1 to 9999.</li></ul>',
  '<ul><li>The locked text.</li><li>Bar charts of the message\'s letter counts beside English, and the chi-square for all 26 shifts.</li><li>The index of coincidence, a measure of how often two letters match.</li><li>For the keyword code, the likely keyword length and the keyword itself.</li><li>For Enigma, the path of the current and the whole message through the machine.</li><li>The leading shift with its weight of evidence, likelihood ratio and probability.</li></ul>',
  '<p>A small chi-square means the letter counts look like English, so the shift that gives the smallest chi-square is almost always the key. An index of coincidence near 0.066 means English letters; near 0.038 means random letters. A weight of evidence of 20 decibans is a likelihood ratio of 100 to 1. The flatter the counts, as with Enigma and the homophonic code, the harder counting alone breaks the code.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The shift code', steps=[
  'Type a message in <b>The message</b> box, up to 450 characters, or press one of the sample buttons, such as <b>Two sentences</b>.',
  'Move the <b>Lock with shift</b> slider to choose a key. Read the locked text.',
  'Move the <b>Moved back</b> slider until the purple bars match the gray bars of English. The message reads again.',
  'Look at the chart of chi-square for all 26 shifts. The shortest bar is the likely key. Click a bar to slide there.',
  'Read the index of coincidence. It stays the same for every shift.',
 ]),
 tools=[
  dict(title='The keyword code', steps=[
   'Type a <b>Keyword</b> of 1 to 12 letters. Read the locked text and its index of coincidence.',
   'Look at the chart in Step 1. The tallest bars sit at the keyword\'s length and its multiples. Click a bar, or press <b>Pick it for me</b>.',
   'In Step 2, read the keyword the page finds by breaking each column as a shift code.',
  ]),
  dict(title='Enigma', steps=[
   'Click a letter on the keyboard, or click the board once and type. Watch which lamp lights.',
   'Look at the path of the current: in through the rotors, off the reflector, and back to a lamp.',
   'Choose the <b>Rotors</b>, <b>Start letters</b> and <b>Plug pairs</b> to set the machine.',
   'Press <b>Unlock</b> to read your typing back, or <b>Reset</b> to start over.',
   'Press <b>Show it unlocked</b> and read the counts for the whole message. They come out nearly flat.',
  ]),
  dict(title='Weigh the evidence', steps=[
   'Press <b>Read one letter</b>. Each of the 26 shifts moves up or down.',
   'Keep pressing, or press <b>Run</b> to read the whole message.',
   'Read the leading shift, its weight of evidence in decibans, its likelihood ratio and its probability.',
   'Find the green line at 20 decibans, a likelihood ratio of 100 to 1.',
   'Press <b>Reset</b> to start again.',
  ]),
  dict(title='The homophonic code', steps=[
   'Look at the two charts of the same message: the shift code on the left, the homophonic code on the right.',
   'Compare the tallest bars and the two indexes of coincidence.',
   'Type a <b>Key</b> from 1 to 9999, or press <b>&minus;</b> and <b>+</b>, and read the table of each letter\'s codes.',
   'Type codes in <b>Unlock</b> to read them back with the table, or press <b>Back to the locked message</b>.',
  ]),
 ],
 warning='A fair warning',
 things='Things to try',
 hp='On the HP Prime',
 refs='For further information',
 hp_html=hp_cipher('CipherLab1_Claude'),
)
