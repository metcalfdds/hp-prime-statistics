// pages_fit.js [WHICH] -- does every label fit inside its button, box or cell?
//
//   node verify/round106/pages_fit.js            the pages in the working tree
//   node verify/round106/pages_fit.js e56cb61    the pages of a commit
//
// White letters that run past the edge of a blue button land on a white page and cannot be seen, and no scroll bar says so.
// For every element that has a colour or a border of its own and text of its own, the place the letters take is compared
// with the element's box, at 1280, 768 and 375 pixels, as the page opens and with every fold open.
const kit = require('./pages_kit.js');
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let bad = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ': labels that run out of their box by more than 1 pixel.');
  for (const rel of kit.pages()) for (const width of [1280, 768, 375]) {
    const s = await kit.open(b, rel, { which, seed: 7, width, height: 900 }); await kit.settle(s.page);
    await s.page.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); await kit.settle(s.page, 200, 8000);
    const r = await s.page.evaluate(() => { const out = [];
      for (const e of document.querySelectorAll('body *')) { if (!e.offsetWidth || ['CANVAS', 'SELECT', 'OPTION', 'INPUT', 'TEXTAREA', 'SVG', 'svg', 'text'].includes(e.tagName)) continue;
        const own = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!own.length) continue; const cs = getComputedStyle(e);
        if (/, 0\)$/.test(cs.color)) continue;                       // letters that are not meant to be seen (a square that only shows its colour)
        const framed = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.borderLeftWidth !== '0px'; if (!framed || cs.display === 'inline') continue;
        if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') continue;
        const q = e.getBoundingClientRect(); let lo = 1e9, hi = -1e9; for (const n of own) { const g = document.createRange(); g.selectNodeContents(n); for (const c of g.getClientRects()) if (c.width) { lo = Math.min(lo, c.left); hi = Math.max(hi, c.right); } }
        const over = Math.max(q.left - lo, hi - q.right); if (over > 1) out.push((e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.split(' ')[0] : '')) + ' "' + e.textContent.trim().replace(/\s+/g, ' ').slice(0, 40) + '" by ' + over.toFixed(1) + ' px'); }
      return out; });
    if (r.length) { bad += r.length; console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + String(width).padStart(5) + '  ' + r.length + ': ' + r.slice(0, 4).join('; ') + (r.length > 4 ? '; ...' : '')); }
    await s.ctx.close();
  }
  await b.close(); console.log(bad ? '\n' + bad + ' labels run out of their boxes.' : '\nEvery label fits, on all 17 pages at all three widths.'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
