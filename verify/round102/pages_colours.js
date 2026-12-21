// pages_colours.js [WHICH] -- does any page hand a canvas a colour that some browsers cannot read?
//
//   node verify/round102/pages_colours.js            the pages in the working tree
//   node verify/round102/pages_colours.js e56cb61    the pages of a commit
//
// A canvas that is given a colour it cannot read keeps the colour it had, which at first is black.  Chrome 156 cannot
// read light-dark(#ffffff,#121b25) there; Chromium 161, in which these tests run, can.  So a picture alone does not show the fault
// here, and this looks at the words instead: every value a page gives to fillStyle, strokeStyle, shadowColor or a
// gradient, as the page opens and after each of its buttons and lists has been used once.  A value passes when it
// is a plain colour (#..., rgb(...), hsl(...) or a colour's name).
const kit = require('./pages_kit.js');
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let bad = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ', opened and every button and list used once.');
  for (const rel of kit.pages()) {
    const s = await kit.open(b, rel, { which, seed: 7, width: 1280 }); await kit.settle(s.page);
    await s.page.evaluate(async () => { const wait = ms => new Promise(r => setTimeout(r, ms));
      for (const e of document.querySelectorAll('select')) { e.selectedIndex = e.options.length - 1; e.dispatchEvent(new Event('change', { bubbles: true })); await wait(30); }
      for (const e of [...document.querySelectorAll('button')]) if (e.isConnected && !e.disabled) { e.click(); await wait(30); } });
    await kit.settle(s.page, 300, 15000);
    const r = await s.page.evaluate(() => window.__colours); const values = Object.keys(r);
    const odd = values.filter(v => !/^(#[0-9a-f]{3,8}|rgba?\([\d., /%]+\)|hsla?\([\d., /%a-z]+\)|[a-z]+)$/i.test(v)); if (odd.length) bad++;
    console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + String(values.length).padStart(3) + ' colours, ' + (odd.length ? odd.length + ' THAT SOME BROWSERS CANNOT READ, on ' + [...new Set(odd.flatMap(v => r[v]))].join(', ') + ': ' + odd.slice(0, 3).join('  ') + (odd.length > 3 ? '  ...' : '') : 'all plain'));
    await s.ctx.close();
  }
  await b.close(); console.log('\n' + (bad ? bad + ' of 17 pages give a canvas a colour that some browsers cannot read.' : 'All 17 pages give their canvases plain colours only.')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
