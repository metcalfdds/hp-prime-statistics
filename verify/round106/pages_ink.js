// pages_ink.js [WHICH] -- are the words drawn on the charts dark enough (or, on a dark ground, light enough) to read?
//
//   node verify/round106/pages_ink.js            the pages in the working tree
//   node verify/round106/pages_ink.js e56cb61    the pages of a commit
//
// axe-core does not look inside a canvas.  Here, each time a page writes a text on a canvas, the colour that lies under
// the text at that moment is read at nine points, and the contrast of the text with the middle one of the nine is worked
// out as WCAG does.  Text needs 4.5 to 1, large text (24 px, or bold from 18.66 px) 3 to 1.  Each page is opened in its
// light and its dark colours, and every button and list is used once.
const kit = require('./pages_kit.js');
const probe = () => { window.__ink = {}; const P = CanvasRenderingContext2D.prototype, o = P.fillText; let busy = false;
  const lum = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const rgb = s => { const c = document.createElement('canvas'); c.width = c.height = 1; const g = c.getContext('2d'); g.fillStyle = s; g.fillRect(0, 0, 1, 1); return [...g.getImageData(0, 0, 1, 1).data]; };
  const ground = e => { for (; e; e = e.parentElement) { const b = getComputedStyle(e).backgroundColor; if (b !== 'rgba(0, 0, 0, 0)') return rgb(b); } return [255, 255, 255, 255]; };
  P.fillText = function (text, x, y) { if (!busy && String(text).trim()) { busy = true; try {
    const m = this.getTransform(), w = this.measureText(text).width, size = parseFloat((this.font.match(/([\d.]+)px/) || [0, 10])[1]), bold = /\b(bold|[6-9]00)\b/.test(this.font), al = this.textAlign;
    const x0 = al === 'center' ? x - w / 2 : (al === 'right' || al === 'end') ? x - w : x, base = this.textBaseline, y0 = base === 'middle' ? y - size * .35 : base === 'top' ? y + size * .1 : y - size * .7, pts = [];
    for (const u of [.08, .5, .92]) for (const v of [.1, .5, .9]) { const q = [x0 + w * u, y0 + size * .7 * v], px = Math.round(m.a * q[0] + m.c * q[1] + m.e), py = Math.round(m.b * q[0] + m.d * q[1] + m.f); if (px < 0 || py < 0 || px >= this.canvas.width || py >= this.canvas.height) continue; const d = this.getImageData(px, py, 1, 1).data; pts.push(d[3] < 128 ? ground(this.canvas) : [...d]); }
    if (pts.length) { pts.sort((a, b) => lum(a) - lum(b)); const bg = pts[pts.length >> 1], fg = rgb(this.fillStyle), a = lum(fg), b = lum(bg), r = (Math.max(a, b) + .05) / (Math.min(a, b) + .05), scale = Math.hypot(m.a, m.b) / (window.devicePixelRatio || 1), large = size * scale >= 24 || (bold && size * scale >= 18.66);
      const k = (this.canvas.id || '(canvas)') + ' ' + fg.slice(0, 3) + ' on ' + bg.slice(0, 3), need = large ? 3 : 4.5; if (r < need) { const e = window.__ink[k] = window.__ink[k] || { r: +r.toFixed(2), n: 0, t: [] }; e.n++; if (e.t.length < 3 && !e.t.includes(String(text))) e.t.push(String(text)); } else window.__inkOk = (window.__inkOk || 0) + 1; }
  } catch (e) {} busy = false; } return o.apply(this, arguments); }; };
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let bad = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ': words on charts with too little contrast (the contrast, how often, where, the colours, some of the words).');
  for (const rel of kit.pages()) for (const colorScheme of ['light', 'dark']) {
    const s = await kit.open(b, rel, { which, seed: 7, colorScheme }); await s.page.addInitScript(probe); await s.page.reload(); await s.page.evaluate(() => document.fonts.ready); await kit.settle(s.page);
    await s.page.evaluate(async () => { const wait = ms => new Promise(r => setTimeout(r, ms));
      for (const e of [...document.querySelectorAll('button')]) if (e.isConnected && !e.disabled) { e.click(); await wait(25); } window.dispatchEvent(new Event('resize')); });
    await kit.settle(s.page, 300, 15000); const r = await s.page.evaluate(() => ({ ink: window.__ink, ok: window.__inkOk || 0 })); const k = Object.keys(r.ink); bad += k.length;
    const name = (rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + colorScheme.padEnd(7);
    if (!k.length) console.log(name + 'all ' + r.ok + ' words dark or light enough'); else for (const q of k.sort((x, y) => r.ink[x].r - r.ink[y].r)) console.log(name + String(r.ink[q].r).padStart(5) + ' x' + r.ink[q].n + '  ' + q + '   "' + r.ink[q].t.join('", "') + '"');
    await s.ctx.close();
  }
  await b.close(); console.log('\n' + (bad ? bad + ' kinds of chart words are too faint.' : 'Every word on every chart has enough contrast.')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
