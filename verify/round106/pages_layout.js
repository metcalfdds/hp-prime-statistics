// pages_layout.js [BEFORE] [boxes] -- the title of every lab web page at every window width, and the whole layout on a
// desktop, before and now (round 102).  BEFORE is a commit: e56cb61 by default, the pages as pull request #120 left them.
//   node verify/round106/pages_layout.js
// PART 1, the title.  Each page is opened before and now, and the window is taken from 240 to 720 px wide a pixel
// at a time, then to seven desktop widths.  At each width it reads the title's font size, its box, the right end
// of its text, and whether a word of it is split over two lines.  It reports, for each page,
//   - the widths at which the title's text ran past the window's edge before, and at which it does now;
//   - the widths at which a word of the title is split now;
//   - the width below which the title is now smaller than before, and how small it gets;
//   - whether at every width from there up the title's size and box are exactly what they were;
//   - the same for the page as it is now in a browser whose scroll bar takes room, as in a narrowed desktop window.
// PART 2, only when asked for with the word "boxes": the whole page on a desktop.  It was made for the title's mend
// alone (phone_fix.py), before which nothing else had changed.  At 768, 1024, 1280 and 1920 px every element's box (left, top, width,
// height) is compared before and now.  The page as it is now is opened twice: an element whose box differs between
// those two (it shows a time taken, say) is set aside.  A page whose words changed may differ below the changed
// sentence; the elements that differ are counted and the first of them named.
// WHAT THIS DOES NOT SHOW: other fonts.
const kit = require('./pages_kit.js');
// the same but for less than a pixel (the browser rounds 100vw and 100cqw at different places)
const nums = x => (JSON.stringify(x).match(/-?\d+(\.\d+)?/g) || []).map(Number); const near = (a, b) => { const p = nums(a), q = nums(b); return p.length === q.length && p.every((v, i) => Math.abs(v - q[i]) < 1); };
const NARROW = []; for (let w = 240; w <= 720; w++) NARROW.push(w);
const WIDE = [768, 800, 1024, 1280, 1366, 1600, 1920];
const title = () => { const h = document.querySelector('h1'); const st = getComputedStyle(h); const hr = h.getBoundingClientRect();
  const all = document.createRange(); all.selectNodeContents(h); let right = 0; for (const q of all.getClientRects()) right = Math.max(right, q.right);
  let split = ''; const walker = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) { const re = /[^\s-]+-?/g /* a line may end after a hyphen */; let m; while ((m = re.exec(n.nodeValue))) { const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
    const tops = new Set([...r.getClientRects()].filter(q => q.width > 0).map(q => Math.round(q.top))); if (tops.size > 1) split = m[0]; } }
  return { font: Math.round(parseFloat(st.fontSize) * 100) / 100, box: [hr.left, hr.top, hr.width, hr.height].map(x => Math.round(x * 10) / 10).join(','), over: Math.round((right - document.documentElement.clientWidth) * 10) / 10, split }; };
const boxes = () => [...document.querySelectorAll('body *')].map(e => { const r = e.getBoundingClientRect(); return e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + '|' + [r.left, r.top, r.width, r.height].map(x => Math.round(x * 10) / 10).join(','); });
const ranges = a => { if (!a.length) return 'none'; const out = []; let s = a[0], p = a[0]; for (const w of a.slice(1).concat([NaN])) { if (w !== p + 1) { out.push(s === p ? '' + s : s + '-' + p); s = w; } p = w; } return out.join(', ') + ' px'; };
(async () => {
  const args = process.argv.slice(2), withBoxes = args.includes('boxes'), before = args.find(x => x !== 'boxes') || 'e56cb61'; const b = await kit.launch(), bs = await kit.launch({ scrollbars: true }); let bad = 0;
  console.log('PART 1. The title at window widths 240 to 720 px (every pixel) and ' + WIDE.join(', ') + ' px; before = ' + before + '.\n');
  const part2 = [];
  for (const rel of kit.pages()) {
    const O = await kit.open(b, rel, { which: before, seed: 7, width: 720, height: 900 }); const N = await kit.open(b, rel, { which: 'new', seed: 7, width: 720, height: 900 });
    await kit.settle(O.page, 200, 5000); await kit.settle(N.page, 200, 5000);
    const cutBefore = [], cutNow = [], splitNow = [], splitBefore = [], smaller = [], differ = []; let least = null;
    for (const w of NARROW.concat(WIDE)) { await O.page.setViewportSize({ width: w, height: 900 }); await N.page.setViewportSize({ width: w, height: 900 });
      const o = await O.page.evaluate(title), n = await N.page.evaluate(title);
      if (o.over > 1) cutBefore.push(w); if (n.over > 1) cutNow.push(w); if (n.split) splitNow.push(w); if (o.split) splitBefore.push(w);
      if (n.font < o.font - 0.005) { smaller.push(w); if (!least || n.font < least.font) least = { font: n.font, w }; }
      else if (!near(n.font, o.font) || !near(n.box, o.box)) differ.push(w); }
    const top = smaller.length ? Math.max(...smaller) : 0; const gaps = smaller.length && smaller.length !== top - Math.min(...smaller) + 1;
    if (cutNow.length || splitNow.length || differ.length || gaps) bad++;
    console.log(rel);
    console.log('   cut off at the window edge before: ' + ranges(cutBefore) + ';  now: ' + ranges(cutNow));
    console.log('   a word of the title split over two lines before: ' + ranges(splitBefore) + ';  now: ' + ranges(splitNow));
    console.log('   ' + (smaller.length ? 'smaller than before in windows of ' + ranges(smaller) + (gaps ? ' (WITH GAPS)' : '') + '; smallest ' + least.font + ' px at ' + least.w + ' px' : 'the same size as before at every width'));
    console.log('   at every other width the size and the box are what they were: ' + (differ.length ? 'NO, not at ' + ranges(differ) : 'yes'));
    { const Z = await kit.open(bs, rel, { which: 'new', seed: 7, width: 720, height: 700 }); await kit.settle(Z.page, 200, 5000); const cut = [], split = []; let bar = 0;
      for (const w of NARROW) { await Z.page.setViewportSize({ width: w, height: 700 }); const z = await Z.page.evaluate(title); bar = await Z.page.evaluate(() => innerWidth - document.documentElement.clientWidth); if (z.over > 1) cut.push(w); if (z.split) split.push(w); }
      if (cut.length || split.length) bad++; console.log('   with a scroll bar ' + bar + ' px wide: cut off now ' + ranges(cut) + ', a word split now ' + ranges(split)); await Z.ctx.close(); }
    if (!withBoxes) { await O.ctx.close(); await N.ctx.close(); continue; }
    const N2 = await kit.open(b, rel, { which: 'new', seed: 7, width: 720, height: 900 }); await kit.settle(N2.page, 200, 5000);
    for (const w of [768, 1024, 1280, 1920]) { for (const s of [O, N, N2]) { await s.page.setViewportSize({ width: w, height: 900 }); await kit.settle(s.page, 200, 4000); }
      const o = await O.page.evaluate(boxes), n = await N.page.evaluate(boxes), n2 = await N2.page.evaluate(boxes); let d = 0, loose = 0, first = '';
      if (o.length !== n.length || n.length !== n2.length) { d = -1; first = o.length + ' elements before, ' + n.length + ' and ' + n2.length + ' now'; }
      else for (let i = 0; i < o.length; i++) { if (n[i] !== n2[i]) loose++; else if (o[i] !== n[i]) { d++; if (!first) first = 'before ' + o[i] + ', now ' + n[i]; } }
      part2.push({ rel, w, n: n.length, d, loose, first }); }
    await O.ctx.close(); await N.ctx.close(); await N2.ctx.close();
  }
  let moved = 0; if (withBoxes) console.log('\nPART 2. Every element\'s box on a desktop, before and now.\n');
  for (const rel of withBoxes ? kit.pages() : []) { const rows = part2.filter(x => x.rel === rel); const same = rows.every(x => x.d === 0); const loose = Math.max(...rows.map(x => x.loose || 0)); if (!same) moved++;
    console.log(rel.padEnd(52) + (same ? 'the same at 768, 1024, 1280 and 1920 px (' + rows[0].n + ' elements' + (loose ? '; ' + loose + ' set aside, whose box is not the same on two openings of the page as it is now' : '') + ')' : ''));
    if (!same) for (const x of rows) console.log('     ' + String(x.w).padStart(4) + ' px: ' + (x.d === 0 ? 'the same' : (x.d < 0 ? 'NOT COMPARABLE: ' : x.d + ' of ' + x.n + ' elements differ; the first: ') + x.first)); }
  if (withBoxes) console.log('\n' + moved + ' of ' + kit.pages().length + ' pages have an element whose box on a desktop is not what it was.');
  console.log('\n' + (bad ? bad + ' pages have a title that is cut off, split or changed where it should not be.' : 'No title is cut off or split at any width, and none changed where it had room.'));
  await b.close(); await bs.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
