// pages_keys.js -- can every chart that a mouse can read also be read with the keyboard and with a tap?
//
//   node verify/round106/pages_keys.js
//
// For each chart that hears the pointer move:
//   Tab       pressing Tab from the top of the page reaches the chart, and the focus ring shows round it;
//   right x5  five presses of the right arrow give five different readings (on the Venn diagram, a new one until the last
//             region is reached), and the words a screen reader is given
//             (aria-valuetext) are the words on the page each time;
//   left      one press of the left arrow goes back to the reading before;
//   ends      End and Home give the readings at the two ends (which are the same on two charts by their nature: the
//             widest arc, and the region outside the circles), and a further press past the end changes nothing;
//   down      where the chart is read up and down as well, the down arrow gives a new reading;
//   slowest   the longest time one press took, in milliseconds;
//   tap       on a phone's screen (375 x 667), one tap in the chart gives a reading.
const kit = require('./pages_kit.js');
(async () => {
  const b = await kit.launch(); let bad = 0, n = 0; const say = [];
  console.log('page'.padEnd(18) + 'chart'.padEnd(8) + 'Tab'.padEnd(6) + 'right x5'.padEnd(10) + 'left'.padEnd(6) + 'ends'.padEnd(6) + 'down'.padEnd(6) + 'slowest'.padEnd(9) + 'tap'.padEnd(5) + 'a reading');
  for (const rel of kit.pages()) {
    const name = rel.endsWith('index.html') ? 'CipherLab5' : rel.split('/')[1].replace('_Claude_web.html', '');
    const s = await kit.open(b, rel, { seed: 7 }); const page = s.page; await kit.settle(page);
    const src = require('fs').readFileSync(kit.pagePath(rel, 'new'), 'utf8');
    const charts = [...src.matchAll(/readable\('(\w+)','(\w+)'(,true)?\);/g)].map(m => ({ id: m[1], out: m[2], two: !!m[3] }));
    if (!charts.length) { if (/addEventListener\('pointermove'/.test(src)) { console.log(name + ': hears the pointer but has no readable()'); bad++; } await s.ctx.close(); continue; }
    const text = id => page.evaluate(i => document.getElementById(i).textContent, id);
    const spoken = id => page.evaluate(i => document.getElementById(i).getAttribute('aria-valuetext'), id);
    // press Tab from the top and note the charts on the way
    await page.evaluate(() => { window.scrollTo(0, 0); if (document.activeElement) document.activeElement.blur(); }); const met = {};
    for (let i = 0; i < 400 && Object.keys(met).length < charts.length; i++) { await page.keyboard.press('Tab');
      const f = await page.evaluate(() => { const e = document.activeElement, cs = getComputedStyle(e); return { id: e.id, tag: e.tagName, ring: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor, body: e === document.body }; });
      if (f.body && i > 5) break; if (f.tag === 'CANVAS') met[f.id] = f.ring; }
    // the same page on a phone, for the tap
    const p = await kit.open(b, rel, { seed: 7, width: 375, height: 667, touch: true }); await kit.settle(p.page);
    for (const c of charts) { n++; const no = [];
      const tab = met[c.id] && /solid 3px/.test(met[c.id]); if (!tab) no.push('Tab: ' + (met[c.id] || 'never reached'));
      await page.evaluate(i => { const e = document.getElementById(i); e.focus({ preventScroll: true }); e.scrollIntoView({ block: 'center' }); }, c.id);
      const T = []; let slow = 0; const press = async k => { const t = Date.now(); await page.keyboard.press(k); await page.evaluate(() => new Promise(r => requestAnimationFrame(r))); slow = Math.max(slow, Date.now() - t); return text(c.out); };
      const start = await text(c.out); let same = true;
      for (let i = 0; i < 5; i++) { T.push(await press('ArrowRight')); if ((await spoken(c.id)) !== T[i]) same = false; }
      const few = c.id === 'vsC' ? T.findIndex((v, i) => i && v === T[i - 1]) : -1, n5 = few > 0 ? few : 5; // the diagram has only so many regions to the right of its middle
      const five = new Set(T).size === n5 && (n5 === 5 || n5 >= 4) && !T.includes(start) && same; if (!five) no.push('right: ' + JSON.stringify(T) + (same ? '' : ', the spoken words differ'));
      const back = await press('ArrowLeft'), left = back === T[n5 - 2]; if (!left) no.push('left: "' + back + '" instead of "' + T[3] + '"');
      const end = await press('End'), past = await press('ArrowRight'), home = await press('Home'), ends = end === past && end !== '' && (end !== home || c.id === 'arcC' || c.id === 'vsC') && !/NaN|undefined|Infinity/.test(end + home); if (!ends) no.push('ends: "' + home + '" / "' + end + '" / "' + past + '"');
      let down = '-'; if (c.two) { await press('ArrowRight'); for (let i = 0; i < 3; i++) await press('ArrowRight'); await page.evaluate(i => { const e = document.getElementById(i), r = e.getBoundingClientRect(); e.dispatchEvent(new PointerEvent('pointerdown', { clientX: r.left + r.width * .45, clientY: r.top + r.height * .45 })); }, c.id); const d0 = await text(c.out), d1 = await press('ArrowDown'); down = d1 !== d0 ? 'yes' : 'NO'; if (down === 'NO') no.push('down: "' + d1 + '"'); }
      // one tap, at a third of the width
      const at = await p.page.evaluate(i => { const e = document.getElementById(i); e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); return { x: r.left + r.width / 3, y: r.top + r.height / 2 }; }, c.id); await p.page.waitForTimeout(150);
      const t0 = await p.page.evaluate(i => document.getElementById(i).textContent, c.out); await kit.finger(p.page, at.x, at.y, 0, 0); const t1 = await p.page.evaluate(i => document.getElementById(i).textContent, c.out); const tap = t1 !== t0; if (!tap) no.push('tap: "' + t1 + '"');
      if (no.length) { bad++; say.push(name + ' ' + c.id + ': ' + no.join(' | ')); }
      console.log(name.padEnd(18) + c.id.padEnd(8) + (tab ? 'yes' : 'NO').padEnd(6) + (five ? 'yes' : 'NO').padEnd(10) + (left ? 'yes' : 'NO').padEnd(6) + (ends ? 'yes' : 'NO').padEnd(6) + down.padEnd(6) + (slow + ' ms').padEnd(9) + (tap ? 'yes' : 'NO').padEnd(5) + T[2].slice(0, 110));
    }
    if (s.errors.length || p.errors.length) { bad++; say.push(name + ' errors: ' + s.errors.concat(p.errors).join(' | ')); }
    await p.ctx.close(); await s.ctx.close();
  }
  await b.close(); if (say.length) console.log('\nNot as they should be:\n' + say.join('\n'));
  console.log('\n' + n + ' charts; ' + (bad ? bad + ' faults.' : 'all of them can be read with the keyboard and with a tap.')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
