// pages_font.js [WHICH] -- when the page's font comes late, do the charts end up in it?
//
//   node verify/round106/pages_font.js            the pages in the working tree
//   node verify/round106/pages_font.js e56cb61    the pages of a commit
//
// On a first visit the web font arrives after the page has drawn its charts, so their letters are first drawn in a
// substitute.  The font is held back for a second and a half here.  When it has come and the page is quiet, each chart's
// picture is taken; then the page is made to draw everything again (the window is made narrower and set back), and
// the picture is taken once more.  If the two differ, the reader was looking at letters in the wrong font.
const kit = require('./pages_kit.js'); const crypto = require('crypto');
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let bad = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ', the web font held back for 1.5 seconds.');
  for (const rel of kit.pages()) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: 'light' }); const page = await ctx.newPage();
    await page.addInitScript(() => { let s = 7; Math.random = () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; });
    await kit.keepFonts(ctx, 1500);
    await page.goto('file:///' + kit.pagePath(rel, which).replace(/\\/g, '/'));
    const shots = async () => page.evaluate(() => [...document.querySelectorAll('canvas')].map(c => [c.id, c.toDataURL()])); const h = x => crypto.createHash('sha1').update(x).digest('hex').slice(0, 8);
    await page.waitForTimeout(2600); const font = await page.evaluate(async () => { await document.fonts.ready; return [...document.fonts].some(f => f.status === 'loaded'); }); await kit.settle(page, 400, 20000);
    const a = await shots();
    await page.setViewportSize({ width: 1100, height: 900 }); await page.waitForTimeout(500); await kit.settle(page, 300, 15000); await page.setViewportSize({ width: 1280, height: 900 }); await page.waitForTimeout(500); await kit.settle(page, 400, 20000);
    const z = await shots(); const off = a.filter((x, i) => z[i] && h(x[1]) !== h(z[i][1])).map(x => x[0]); if (off.length) bad++;
    console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + (font ? '' : '(the font did not load) ') + (off.length ? 'changes when drawn again: ' + off.join(', ') : 'all ' + a.length + ' charts as they should be'));
    await ctx.close();
  }
  await b.close(); console.log('\n' + (bad ? bad + ' of 17 pages have a chart whose picture changes when it is drawn again.' : 'On all 17 pages the charts end up in the right font.')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
