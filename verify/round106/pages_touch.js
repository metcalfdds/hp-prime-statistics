// pages_touch.js [WHICH] -- can a finger scroll the page when it starts on a chart, and can it still read the chart?
//
//   node verify/round106/pages_touch.js            the pages in the working tree
//   node verify/round106/pages_touch.js e56cb61    the pages of a commit
//
// Each lab page is opened as a phone would show it (375 x 667, a touch screen).  For every chart (canvas) that is
// on the page, a finger is laid on the middle of it and moved 200 px up, then lifted: the page should scroll.
// Then the finger is moved 120 px sideways: a chart that reads the pointer should hear it move (the count of
// pointermove events), and the page should stay where it is.  Last, one tap: the chart should hear it (pointerdown).
// A chart with touch-action:none swallows the up-and-down drag, and on a phone much of the screen is chart.
const kit = require('./pages_kit.js');
(async () => {
  const which = process.argv[2] || 'new';
  const b = await kit.launch(); let stuck = 0, deaf = 0, rows = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ', 375 x 667, touch screen. One line for each chart.');
  console.log('page'.padEnd(20) + 'chart'.padEnd(12) + 'touch-action'.padEnd(14) + 'up-drag scrolls'.padEnd(17) + 'sideways: moves heard'.padEnd(23) + 'page moved'.padEnd(12) + 'tap heard');
  for (const rel of kit.pages()) {
    const name = rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '');
    const s = await kit.open(b, rel, { which, seed: 7, width: 375, height: 667, touch: true });
    await kit.settle(s.page);
    const ids = await s.page.evaluate(() => [...document.querySelectorAll('canvas')].filter(c => c.offsetWidth > 40 && c.offsetHeight > 40).map((c, i) => { if (!c.id) c.id = 'canvas_' + i; return c.id; }));
    for (const id of ids) {
      const prep = async () => s.page.evaluate(id => { const c = document.getElementById(id); c.scrollIntoView({ block: 'center' });
        if (!c.__n) { c.__n = { move: 0, down: 0, cancel: 0 }; c.addEventListener('pointermove', () => c.__n.move++); c.addEventListener('pointerdown', () => c.__n.down++); c.addEventListener('pointercancel', () => c.__n.cancel++); }
        c.__n.move = 0; c.__n.down = 0; c.__n.cancel = 0;
        const r = c.getBoundingClientRect(); return { x: r.left + r.width / 2, y: Math.min(Math.max(r.top + r.height / 2, 40), innerHeight - 40), sy: scrollY, ta: getComputedStyle(c).touchAction }; }, id);
      const heard = () => s.page.evaluate(id => Object.assign({ sy: scrollY, sx: scrollX }, document.getElementById(id).__n), id);
      let p = await prep(); await s.page.waitForTimeout(150); p = await prep();
      await kit.finger(s.page, p.x, p.y, 0, -200); const up = await heard();
      const p2 = await prep(); await s.page.waitForTimeout(150);
      await kit.finger(s.page, p2.x - 60, p2.y, 120, 0); const side = await heard();
      const p3 = await prep(); await s.page.waitForTimeout(150);
      await kit.finger(s.page, p3.x, p3.y, 0, 0); const tap = await heard();
      const scrolled = Math.round(up.sy - p.sy);
      rows++; if (scrolled < 100) stuck++;
      console.log(name.padEnd(20) + id.padEnd(12) + p.ta.padEnd(14) + ((scrolled >= 100 ? 'yes' : 'NO') + ' (' + scrolled + ' px)').padEnd(17) + String(side.move).padEnd(23) + (Math.round(side.sy - p2.sy) + ' px').padEnd(12) + (tap.down ? 'yes' : 'no'));
    }
    if (s.errors.length) console.log('   errors: ' + s.errors.join(' | '));
    await s.ctx.close();
  }
  await b.close();
  console.log('\n' + rows + ' charts; ' + stuck + ' where a finger that starts on the chart cannot scroll the page.');
  process.exit(stuck ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
