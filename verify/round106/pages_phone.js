// pages_phone.js [WHICH ...] -- on a phone, which texts of each lab web page are cut off at the right edge? (round 102)
//   node verify/round106/pages_phone.js e56cb61 new      the pages as pull request #120 left them, then as they are now
// The pages set overflow-x: clip on the body, so a text wider than the window does not make the page scroll: its
// end is simply not shown.  For each page, at six window widths from 320 to 430 px, this lists every run of text
// whose right end lies past the window's right edge and that no box of its own holds (a wide table inside a box
// that scrolls is fine, and so is a strip that a box cuts off on purpose at every width).  It also lists canvases,
// tables, buttons and inputs that stick out.  Every <details> is opened first.
// WHAT THIS DOES NOT SHOW: that a page looks good on a phone.  It finds text that cannot be read at all.
const kit = require('./pages_kit.js');
const WIDTHS = [320, 360, 375, 390, 414, 430];
// math-labs/index.html shows the twelve Math Labs in a frame, which on a phone of 320, 360 or 375 px is this wide:
const FRAMES = [248, 288, 303]; const widths = rel => rel.startsWith('math-theory-claude') ? FRAMES.concat(WIDTHS) : WIDTHS;
async function run(b, which) {
  let bad = 0; const widest = {}; const pages = kit.pages();
  console.log('== the pages ' + (which === 'new' ? 'as they are now' : 'at ' + which));
  for (const rel of pages) for (const width of widths(rel)) {
    const s = await kit.open(b, rel, { which, seed: 7, width, height: 800 }); await kit.settle(s.page, 300, 8000);
    const out = await s.page.evaluate(() => {
      document.querySelectorAll('details').forEach(d => { d.open = true; });
      const vw = document.documentElement.clientWidth; const out = [];
      const held = e => { for (let p = e; p && p !== document.body; p = p.parentElement) { const o = getComputedStyle(p).overflowX; if (o !== 'visible') return true; } return false; };
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const seen = new Set();
      for (let n = walker.nextNode(); n; n = walker.nextNode()) {
        const e = n.parentElement; if (!n.nodeValue.trim() || !e || seen.has(e) || !e.getClientRects().length) continue;
        const range = document.createRange(); range.selectNodeContents(n); let right = 0; for (const q of range.getClientRects()) right = Math.max(right, q.right);
        if (right > vw + 1 && !held(e)) { seen.add(e); out.push(e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + '  ' + Math.round(right - vw) + ' px past the edge  "' + n.nodeValue.trim().replace(/\s+/g, ' ').slice(0, 60) + '"'); }
      }
      for (const e of document.querySelectorAll('canvas, input, select, button, table, img, svg')) { const q = e.getBoundingClientRect(); if (q.width && q.right > vw + 1 && !held(e.parentElement)) out.push(e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + '  ' + Math.round(q.right - vw) + ' px past the edge  (the element itself)'); }
      return out;
    });
    if (out.length) { bad++; widest[rel] = Math.max(widest[rel] || 0, width); console.log(rel + ' at ' + width + ' px:'); for (const o of out.slice(0, 10)) console.log('     ' + o); }
    await s.ctx.close();
  }
  console.log('\n' + bad + ' of ' + pages.reduce((n, rel) => n + widths(rel).length, 0) + ' page-width pairs have text cut off at the right edge.');
  for (const rel of pages) console.log('  ' + rel.padEnd(52) + (widest[rel] ? 'cut off in windows up to ' + widest[rel] + ' px wide' : 'nothing cut off from ' + widths(rel)[0] + ' to 430 px'));
  console.log(''); return bad;
}
(async () => {
  const which = process.argv.slice(2); if (!which.length) which.push('new');
  const b = await kit.launch(); let last = 0; for (const w of which) last = await run(b, w); await b.close();
  process.exit(last ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
