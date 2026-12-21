// title_width.js [WHICH] -- how wide is the longest word of each lab page's title? (round 102)
//   node verify/round102/title_width.js e56cb61
// A word cannot break, so on a phone the title's longest word must fit the window.  For each page this measures
// that word in the title's own font and weight, at 100 px, with the web font (Libre Franklin) and again with the
// font refused, so that the page falls back.  k is the width for each pixel of font size: the word needs k x 34 px
// at the smallest size the title had, and a window 320 px wide leaves it 288 px.  phone_fix.py uses these values.
const kit = require('./pages_kit.js');
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch();
  console.log('the pages ' + (which === 'new' ? 'as they are now' : 'at ' + which) + ', in a window 320 px wide\n');
  console.log('page'.padEnd(34) + 'longest word of the title'.padEnd(28) + 'k (web font)  k (fallback)  title font  room   the word needs');
  for (const rel of kit.pages()) { const row = {};
    for (const blockFonts of [false, true]) {
      const s = await kit.open(b, rel, { which, seed: 7, width: 320, height: 800, blockFonts }); await kit.settle(s.page, 200, 5000);
      const r = await s.page.evaluate(() => { const h = document.querySelector('h1'); const st = getComputedStyle(h);
        const sp = document.createElement('span'); sp.style.cssText = 'position:absolute;visibility:hidden;white-space:nowrap;font-family:' + st.fontFamily + ';font-weight:' + st.fontWeight + ';font-size:100px;letter-spacing:' + st.letterSpacing; document.body.appendChild(sp);
        let best = '', bw = 0; for (const w of h.textContent.trim().split(/\s+/)) { sp.textContent = w; const x = sp.getBoundingClientRect().width; if (x > bw) { bw = x; best = w; } }
        sp.textContent = best; const now = (() => { sp.style.fontSize = st.fontSize; return sp.getBoundingClientRect().width; })(); sp.remove();
        return { word: best, k: bw / 100, font: st.fontSize, room: h.getBoundingClientRect().width, needs: now }; });
      if (!blockFonts) Object.assign(row, r, { kWeb: r.k }); else row.kFallback = r.k;
      await s.ctx.close(); }
    console.log(rel.replace('math-theory-claude/', '').replace('cipherlab/', '').padEnd(34) + ('"' + row.word + '"').padEnd(28) + row.kWeb.toFixed(3).padStart(8) + row.kFallback.toFixed(3).padStart(14) + ('  ' + parseFloat(row.font).toFixed(1) + ' px').padStart(14) + ('  ' + row.room.toFixed(0)).padStart(6) + ('  ' + row.needs.toFixed(0) + ' px' + (row.needs > row.room + 0.5 ? '  TOO WIDE' : '')));
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
