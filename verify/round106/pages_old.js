// pages_old.js -- what does a reader with an older browser see?  (round 106, 21 Dec 2026)
// Usage: node verify/round106/pages_old.js [new | commit] [part of a page's name]
//
// The pages write their colours as pairs, light-dark(#ffffff, #0e141b).  Browsers know these since the spring of 2024
// (Chrome 123, Safari 17.5, Firefox 120); an iPad that stays at iOS 16, a computer with Windows 7, and a school
// Chromebook past its last update do not, and to them such a colour is no colour at all.
// Here each page is opened twice: as it is, and as an older browser reads it, with light-dark(), color-mix(), :has()
// and the unit cqw spelled so that this browser does not know them either.  It is a stand-in for the real thing: it
// shows what is lost with these four, and nothing else about an older browser.  Asked in light and in dark colours:
//   - how many of the letters on the page cannot be seen, being the colour of what is behind them (below 1.5 to 1)?
//     (Letters that are given no colour at all, the names of LogicLab's 256 squares, are for screen readers only.)
//   - how many pixels of the whole page differ from the page in a new browser?  (Cells shaded with color-mix() may.)
//   - after the reader changes from light to dark while the page is open, is it as if it had been dark from the start?
//   - is there any error?
// Exit code 1 if letters are lost, an error is raised, or a page differs in more than 2% of its pixels.
const kit = require('./pages_kit.js'); const fs = require('fs'); const os = require('os'); const path = require('path');
const [which = 'new', only = ''] = process.argv.slice(2); const DIR = fs.mkdtempSync(path.join(os.tmpdir(), 'older_'));
const older = t => t.replace(/light-dark(\\?\()/g, 'x-light-dark$1').replace(/color-mix\(/g, 'x-color-mix(').replace(/:has\(/g, ':x-has(').replace(/(\d)cqw\b/g, '$1xqw');
const shot = async page => { await page.evaluate(() => { scrollTo(0, 0); if (document.activeElement) document.activeElement.blur(); }); return page.screenshot({ fullPage: true, animations: 'disabled', caret: 'hide' }); };
// letters that cannot be seen; only text on plain backgrounds is judged
const unseen = page => page.evaluate(() => {
  const g = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const rgba = c => { g.clearRect(0, 0, 1, 1); g.fillStyle = '#000'; g.fillStyle = c; g.fillRect(0, 0, 1, 1); const d = g.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1); const lum = c => { const f = c.slice(0, 3).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]; };
  const base = matchMedia('(prefers-color-scheme: dark)').matches ? [18, 18, 18, 1] : [255, 255, 255, 1]; let all = 0, lost = 0; const ex = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const t = w.currentNode.data.trim(), e = w.currentNode.parentElement; if (!t || !e.getClientRects().length || ['SCRIPT', 'STYLE', 'OPTION'].includes(e.tagName)) continue; const st = getComputedStyle(e); if (st.visibility !== 'visible') continue;
    const chain = []; let ok = true; for (let p = e; p; p = p.parentElement) { const q = getComputedStyle(p); if (q.backgroundImage !== 'none') ok = false; const c = rgba(q.backgroundColor); if (c[3]) { chain.push(c); if (c[3] === 1) break; } } if (!ok) continue;
    if (!rgba(st.color)[3]) continue; let b = base; for (const c of chain.reverse()) b = over(c, b); const f = over(rgba(st.color), b); const [x, y] = [lum(f), lum(b)].sort((m, n) => n - m); all += t.length; if ((x + 0.05) / (y + 0.05) < 1.5) { lost += t.length; if (ex.length < 3 && t.length > 3) ex.push(t.slice(0, 34)); } }
  return { all, lost, ex }; });
(async () => {
  const b = await kit.launch(); const cmp = await (await b.newContext()).newPage(); let bad = 0;
  const differ = async (p, q) => cmp.evaluate(async ([p, q]) => { const im = async s => { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode(); return i; }; const [x, y] = [await im(p), await im(q)]; const W = Math.max(x.width, y.width), H = Math.max(x.height, y.height); let n = 0; const top = 4000;
    for (let o = 0; o < H; o += top) { const h = Math.min(top, H - o); const px = i => { const c = document.createElement('canvas'); c.width = W; c.height = h; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(i, 0, -o); return new Uint32Array(g.getImageData(0, 0, W, h).data.buffer); }; const [u, v] = [px(x), px(y)]; for (let i = 0; i < u.length; i++) if (u[i] !== v[i]) n++; } return { part: 100 * n / (W * H), same: x.height === y.height }; }, [p.toString('base64'), q.toString('base64')]);
  console.log((which === 'new' ? 'Pages in the working tree' : 'Pages of ' + which) + ', as an older browser reads them, in light and dark colours.');
  for (const rel of kit.pages()) { if (!rel.includes(only)) continue;
    const src = kit.pagePath(rel, which), out = path.join(DIR, rel.replace(/\//g, '_')); fs.writeFileSync(out, older(fs.readFileSync(src, 'utf8'))); const line = [], shots = {}; let odd = false;
    for (const cs of ['light', 'dark']) {
      const s = await kit.open(b, rel, { which, seed: 5, colorScheme: cs }); await kit.settle(s.page); const now = await shot(s.page); await s.ctx.close();
      const o = await kit.open(b, rel, { which, seed: 5, colorScheme: cs, file: out }); await kit.settle(o.page); const old = await shot(o.page); const u = await unseen(o.page); shots[cs] = old; const d = await differ(now, old);
      if (cs === 'light') { await o.page.emulateMedia({ colorScheme: 'dark' }); await o.page.waitForTimeout(400); await kit.settle(o.page); shots.turned = await shot(o.page); }
      if (u.lost || d.part > 2 || o.errors.length) odd = true;
      line.push(cs + ': ' + (u.lost ? u.lost + ' of ' + u.all + ' letters cannot be seen (' + u.ex.map(x => '"' + x + '"').join(', ') + ')' : 'every letter can be seen') + ', ' + (d.part ? d.part.toFixed(2) + '% of the pixels differ' : 'not a pixel differs') + (o.errors.length ? ', ERROR ' + o.errors[0].slice(0, 120) : '')); await o.ctx.close(); }
    const t = await differ(shots.turned, shots.dark); if (t.part > 0.5) odd = true; line.push('turned dark while open: ' + (t.part ? t.part.toFixed(2) + '% differ' : 'the same')); if (odd) bad++;
    console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + line.join('\n' + ' '.repeat(20))); }
  await b.close(); fs.rmSync(DIR, { recursive: true, force: true }); console.log(bad ? bad + ' pages cannot be used as they should be.' : 'Every page looks in an older browser as it does in a new one.'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
