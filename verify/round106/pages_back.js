// pages_back.js [WHICH] -- after the Back button, do the controls still say what the page shows?
//
//   node verify/round106/pages_back.js            the pages in the working tree
//   node verify/round106/pages_back.js e56cb61    the pages of a commit
//
// A browser may put back what a reader had typed or chosen when the reader leaves a page and returns with Back
// (Firefox also does it on a reload). The lab pages work everything out when they open, from the values the controls
// start with. So a control that is put back disagrees with the results beside it, until it is touched again.
// Every control of each page is given another value, the page is left for a blank one, and Back is pressed.
// A page passes when every control stands at its starting value again.
const kit = require('./pages_kit.js');
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let bad = 0, n = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ': every control changed, then away and Back.');
  for (const rel of kit.pages()) {
    const s = await kit.open(b, rel, { which, seed: 7 }); await kit.settle(s.page);
    const sig = () => s.page.evaluate(() => [...document.querySelectorAll('input,select,textarea')].map((e, i) => ({ i, id: e.id || e.name || '(' + e.tagName.toLowerCase() + ' ' + i + ')', type: e.tagName === 'INPUT' ? e.type : e.tagName.toLowerCase(), v: e.type === 'checkbox' || e.type === 'radio' ? String(e.checked) : e.value, ac: e.getAttribute('autocomplete') })));
    const start = await sig();
    // set by hand, without the page's own handlers: what matters is what the browser remembers
    await s.page.evaluate(() => { for (const e of document.querySelectorAll('input,select,textarea')) {
      if (e.type === 'checkbox' || e.type === 'radio') e.checked = !e.checked;
      else if (e.tagName === 'SELECT') e.selectedIndex = e.options.length ? (e.selectedIndex + 1) % e.options.length : -1;
      else if (e.type === 'range') e.value = String(+e.value === +e.max ? +e.min : +e.max);
      else e.value = e.type === 'number' ? '5' : '7'; } });
    await s.page.goto('about:blank'); await s.page.goBack(); await s.page.evaluate(() => document.fonts.ready); await kit.settle(s.page);
    const now = await sig(); const off = [];
    for (const a of start) { const z = now.find(q => q.i === a.i); n++; if (!z || z.v !== a.v) off.push(a.id + ' (' + a.type + '): starts at "' + a.v.slice(0, 20) + '", after Back "' + (z ? z.v.slice(0, 20) : 'gone') + '"'); }
    if (off.length) bad++;
    console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + String(start.length).padStart(3) + ' controls, ' + (off.length ? off.length + ' put back: ' + off.join('; ') : 'all at their starting values') + (s.errors.length ? '  ERRORS ' + s.errors.join(' | ') : ''));
    await s.ctx.close();
  }
  await b.close(); console.log('\n' + (bad ? bad + ' of 17 pages have controls that disagree with the page after Back.' : 'All ' + n + ' controls of the 17 pages start afresh after Back.'));
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
