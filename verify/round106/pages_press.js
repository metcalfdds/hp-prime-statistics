// pages_press.js [WHICH] [WIDTH...] -- is a press on a button ever lost because the page moved under it?
//
//   node verify/round106/pages_press.js            the pages in the working tree, 1280 and 375 pixels wide
//   node verify/round106/pages_press.js e56cb61    the pages of a commit
//
// A reader types a number and, without Enter, presses a button.  The press takes the reader out of the box, the page takes
// in the number at once, and if a line of words comes or goes the button slides away between the press and the
// release: then no click reaches it, and the reader presses again.  For every box and every button of the same part of
// the page, a wrong entry and a right one are typed in turn, and the button is pressed as a mouse does it: down, up.
const kit = require('./pages_kit.js');
(async () => {
  const a = process.argv.slice(2), widths = a.filter(x => /^\d{3,4}$/.test(x)).map(Number), which = a.find(x => !/^\d{3,4}$/.test(x)) || 'new';
  const b = await kit.launch(); let lost = 0, tried = 0; console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ': presses lost after typing.');
  for (const rel of kit.pages()) for (const width of widths.length ? widths : [1280, 375]) {
    const s = await kit.open(b, rel, { which, seed: 7, width, height: 900 }); const page = s.page; await kit.settle(page);
    await page.evaluate(() => { window.__hit = null; addEventListener('click', e => { const q = e.target.closest('button'); if (q && e.isTrusted) window.__hit = q; }, true); });
    const pairs = await page.evaluate(() => { const out = []; const boxes = [...document.querySelectorAll('input:not([type=range]):not([type=checkbox])')].filter(e => e.offsetWidth);
      boxes.forEach((e, i) => { e.dataset.box = i; const part = e.closest('section,header') || document.body; [...part.querySelectorAll('button')].filter(q => q.offsetWidth && !q.disabled).slice(0, 26).forEach(q => { if (!q.dataset.btn) q.dataset.btn = 'b' + document.querySelectorAll('[data-btn]').length; out.push({ box: i, btn: q.dataset.btn, start: e.value, name: (e.id || i) + ' -> ' + (q.textContent.trim() || q.id).slice(0, 18) }); }); }); return out; });
    const miss = {}; let n = 0;
    for (const p of pairs) for (const typed of ['x', '30']) {
      const box = page.locator('[data-box="' + p.box + '"]').first(), btn = page.locator('[data-btn="' + p.btn + '"]').first();
      try { if (!(await box.isVisible()) || !(await btn.isVisible())) continue;
        await box.fill(p.start || '30', { timeout: 1500 }); await box.press('Enter'); await page.waitForTimeout(15); await box.fill(typed, { timeout: 1500 }); await btn.scrollIntoViewIfNeeded({ timeout: 1500 }); await box.focus();
        const q = await btn.boundingBox(); if (!q || q.y < 0 || q.y + q.height > 900) continue; await page.evaluate(() => { window.__hit = null; }); n++;
        await page.mouse.move(q.x + q.width / 2, q.y + q.height / 2); await page.mouse.down(); await page.waitForTimeout(12); await page.mouse.up(); await page.evaluate(() => new Promise(r => setTimeout(() => requestAnimationFrame(r), 45))); // a page that has started some work finishes it first
        if (!(await page.evaluate(k => !!window.__hit && window.__hit.dataset.btn === k, p.btn))) { const w = await page.evaluate(k => !!document.querySelector('[data-btn="' + k + '"]'), p.btn); if (w) (miss[p.name.split(' -> ')[0]] = miss[p.name.split(' -> ')[0]] || []).push(p.name.split(' -> ')[1] + ' after "' + typed + '"'); }
      } catch (e) {} }
    tried += n; const k = Object.keys(miss), m = k.reduce((x, y) => x + miss[y].length, 0); lost += m;
    console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + String(width).padStart(5) + String(n).padStart(5) + ' presses, ' + (m ? m + ' LOST: ' + k.map(x => x + ' (' + miss[x].slice(0, 4).join(', ') + (miss[x].length > 4 ? ', ...' : '') + ')').join('; ') : 'none lost') + (s.errors.length ? '  ERRORS ' + s.errors[0] : ''));
    await s.ctx.close();
  }
  await b.close(); console.log('\n' + tried + ' presses; ' + (lost ? lost + ' were lost.' : 'every one reached its button.')); process.exit(lost ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
