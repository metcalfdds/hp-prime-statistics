// see_page.js PAGE.html -- what a student can see of the chapters and the Samples on the Prime Loader page
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(process.argv[2]));
  for (const target of ['t_vc', 't_real']) {
    await p.check('#' + target);
    const vis = await p.evaluate(() => {
      const shown = id => { const e = document.getElementById(id); return !!e && !e.hidden && e.offsetParent !== null; };
      return { c_group: shown('c_group'), c_chapter: shown('c_chapter'), w_all: shown('w_all') };
    });
    console.log(target, JSON.stringify(vis));
  }
  const opts = await p.evaluate(() => Array.from(document.querySelectorAll('#group option')).map(o => o.textContent));
  console.log('\nThe Sample menu (a real HP Prime):'); opts.forEach(o => console.log('  ' + o));
  const ch = await p.evaluate(() => Array.from(document.querySelectorAll('#chapter option')).map(o => o.textContent + (o.disabled ? '  [disabled]' : '')));
  console.log('\nThe chapter menu (in the page, hidden or not):'); ch.forEach(o => console.log('  ' + o));
  await p.click('#more summary'); await p.check('#w_pick');
  const tags = await p.evaluate(() => Array.from(document.querySelectorAll('#proglist label.prog')).map(l => (l.querySelector('.name') || {}).textContent + ' | ' + ((l.querySelector('.ch') || {}).textContent || '(no tag)')));
  const listShown = await p.evaluate(() => { const e = document.getElementById('proglist'); return !e.hidden && e.offsetParent !== null; });
  console.log('\nThe list to tick is shown: ' + listShown); tags.forEach(o => console.log('  ' + o));
  await b.close();
})();
