// pages_kit.js -- helpers for checking the 17 lab web pages in headless Chromium (round 106, 21 Dec 2026).
// Needs Node with Playwright, as the pages' own tests do (tools/pages_a11y_v1.js).
//
//   const kit = require('./pages_kit.js');
//   const b = await kit.launch();
//   const s = await kit.open(b, 'math-theory-claude/EuclidLab_Claude_web.html', { which: 'new', seed: 7 });
//   await kit.settle(s.page);                 // wait until the page stops changing
//   const snap = await kit.snap(s.page);      // { text, canvases: [{id, hash}], drawn, bad, overflow, sideways }
//   s.errors                                  // console errors and uncaught exceptions so far
//
// which: 'new' is the page in the working tree.  Anything else is a commit (kit.OLD is 266ae8e, main before pull
// request #120; 'e56cb61' is the pages as #120 left them): the pages of that commit are written once to a folder
// of the system's temporary directory with "git show", and opened from there.
// seed: Math.random and crypto.getRandomValues are replaced by a seeded generator, so that two versions of a page
// draw the same numbers and can be compared step for step.  The clock is not faked.
// Every colour a canvas is given is recorded in window.__colours (see pages_colours.js).
// Every text a canvas draws is recorded (fillText and strokeText) with the place it lands on the canvas: `drawn`
// lists them since the last snap, and `bad` lists those that run past a canvas edge or are squeezed by a maxWidth.
const { chromium } = require('playwright');
const fs = require('fs'); const os = require('os'); const path = require('path'); const crypto = require('crypto'); const cp = require('child_process');
const ROOT = path.join(__dirname, '..', '..');
const OLD = '266ae8e';
const FOLDERS = ['cipherlab', 'math-theory-claude'];
const KEPT = path.join(os.tmpdir(), 'statisticles_fonts');
const fileUrl = p => 'file:///' + p.replace(/\\/g, '/');

// the lab pages of the working tree, as repository paths
function pages() { const out = []; for (const d of FOLDERS) for (const f of fs.readdirSync(path.join(ROOT, d)).sort()) if (f.endsWith('_web.html') || (d === 'cipherlab' && f === 'index.html')) out.push(d + '/' + f); return out; }

// the folder that holds the pages of a commit
function folderOf(which) {
  if (which === 'new') return ROOT;
  const rev = cp.execFileSync('git', ['rev-parse', '--short=12', which], { cwd: ROOT }).toString().trim();
  const dir = path.join(os.tmpdir(), 'statisticles_pages_' + rev);
  if (!fs.existsSync(path.join(dir, 'done'))) {
    for (const rel of cp.execFileSync('git', ['ls-tree', '-r', '--name-only', rev, ...FOLDERS], { cwd: ROOT }).toString().split('\n')) {
      if (!rel.endsWith('.html')) continue;
      const out = path.join(dir, rel.replace(/\//g, path.sep)); fs.mkdirSync(path.dirname(out), { recursive: true });
      fs.writeFileSync(out, cp.execFileSync('git', ['show', rev + ':' + rel], { cwd: ROOT, maxBuffer: 1 << 26 })); }
    fs.writeFileSync(path.join(dir, 'done'), rev);
  }
  return dir;
}
const pagePath = (rel, which) => path.join(folderOf(which || 'new'), rel.replace(/\//g, path.sep));

const init = seed => `(() => {
  let s = ${seed} >>> 0;
  const rnd = () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  Math.random = rnd;
  if (window.crypto && crypto.getRandomValues) crypto.getRandomValues = a => { const b = new Uint8Array(a.buffer, a.byteOffset, a.byteLength); for (let i = 0; i < b.length; i++) b[i] = Math.floor(rnd() * 256); return a; };
  window.__drawn = [];
  const P = CanvasRenderingContext2D.prototype;
  const name = c => c.id || (c.className ? '.' + c.className : '') || '(canvas ' + [...document.querySelectorAll('canvas')].indexOf(c) + ')';
  const big = (ctx, x, y, w, h) => { const m = ctx.getTransform(); const c = ctx.canvas; return Math.abs(w * m.a) * Math.abs(h * m.d) >= 0.9 * c.width * c.height; };
  for (const fn of ['clearRect', 'fillRect']) { const o = P[fn]; P[fn] = function (x, y, w, h) { try { if (big(this, x, y, w, h)) window.__drawn.push({ frame: name(this.canvas) }); } catch (e) {} return o.apply(this, arguments); }; }
  window.__colours = {};                          // every colour given to a canvas -> the canvases it was given to
  const noteColour = (v, c) => { if (typeof v === 'string') { const a = window.__colours[v] = window.__colours[v] || []; const n = c ? name(c) : '(gradient)'; if (!a.includes(n)) a.push(n); } };
  for (const p of ['fillStyle', 'strokeStyle', 'shadowColor']) { const d = Object.getOwnPropertyDescriptor(P, p); Object.defineProperty(P, p, { configurable: true, get() { return d.get.call(this); }, set(v) { noteColour(v, this.canvas); d.set.call(this, v); } }); }
  { const o = CanvasGradient.prototype.addColorStop; CanvasGradient.prototype.addColorStop = function (at, v) { noteColour(v, null); return o.apply(this, arguments); }; }
  for (const fn of ['fillText', 'strokeText']) { const o = P[fn]; P[fn] = function (text, x, y, maxWidth) {
    try {
      const m = this.getTransform(); const t = String(text); const w = this.measureText(t).width;
      const used = (maxWidth !== undefined && maxWidth < w) ? maxWidth : w;
      const al = this.textAlign; let x0 = x; if (al === 'center') x0 = x - used / 2; else if (al === 'right' || al === 'end') x0 = x - used;
      const px = [[x0, y], [x0 + used, y]].map(q => [m.a * q[0] + m.c * q[1] + m.e, m.b * q[0] + m.d * q[1] + m.f]);
      window.__drawn.push({ c: name(this.canvas), cw: this.canvas.width, ch: this.canvas.height, t: t, font: this.font, align: al,
        w: +w.toFixed(1), maxWidth: maxWidth === undefined ? null : maxWidth,
        x0: +Math.min(px[0][0], px[1][0]).toFixed(1), x1: +Math.max(px[0][0], px[1][0]).toFixed(1),
        y0: +Math.min(px[0][1], px[1][1]).toFixed(1), y1: +Math.max(px[0][1], px[1][1]).toFixed(1), turned: m.b !== 0 || m.c !== 0 });
    } catch (e) {}
    return o.apply(this, arguments); }; }
})()`;

// The web font, kept: each of its files is asked for once and written to the system's temporary directory; from then on
// the tests get it from there, whatever the network does.  wait: milliseconds to hold a font file back.
async function keepFonts(ctx, wait = 0) {
  await ctx.route(/^https:\/\/fonts\.(googleapis|gstatic)\.com\//, async r => {
    const u = r.request().url(); const f = path.join(KEPT, crypto.createHash('sha1').update(u).digest('hex'));
    for (let k = 0; !fs.existsSync(f + '.json'); k++) {
      if (k === 4) return r.abort().catch(() => {});
      try { const a = await r.fetch({ timeout: 15000 }); if (!a.ok()) continue; const part = '.' + process.pid + Math.random().toString(36).slice(2); fs.mkdirSync(KEPT, { recursive: true });
        fs.writeFileSync(f + part, await a.body()); fs.renameSync(f + part, f + '.bin'); fs.writeFileSync(f + part, JSON.stringify({ url: u, type: a.headers()['content-type'] })); fs.renameSync(f + part, f + '.json'); } catch (e) {} }
    if (wait && u.includes('gstatic')) await new Promise(z => setTimeout(z, wait));
    await r.fulfill({ status: 200, contentType: JSON.parse(fs.readFileSync(f + '.json', 'utf8')).type, headers: { 'access-control-allow-origin': '*' }, body: fs.readFileSync(f + '.bin') }).catch(() => {}); });
}

// Playwright hides the scroll bars; launch({ scrollbars: true }) leaves them, as a desktop window has them.
async function launch(o = {}) { return chromium.launch(o.scrollbars ? { ignoreDefaultArgs: ['--hide-scrollbars'] } : {}); }

// Open a lab page.  opts: which ('new' or a commit), seed (1), width and height (1280 x 900), colorScheme,
// file (a copy to open in place of the page), blockFonts (true: refuse the Google font, as for a reader who is offline), hash (a URL fragment), touch (true: a
// phone's touch screen; see finger()).
async function open(browser, rel, opts = {}) {
  const ctx = await browser.newContext(Object.assign({ viewport: { width: opts.width || 1280, height: opts.height || 900 }, colorScheme: opts.colorScheme || 'light' }, opts.touch ? { hasTouch: true, isMobile: true, deviceScaleFactor: 2 } : {}));
  await ctx.addInitScript(init(opts.seed === undefined ? 1 : opts.seed));
  const page = await ctx.newPage(); const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text().slice(0, 300)); });
  page.on('pageerror', e => errors.push('exception: ' + String(e.message || e).slice(0, 300)));
  page.on('dialog', d => { errors.push('dialog (' + d.type() + '): ' + d.message().slice(0, 200)); d.dismiss().catch(() => {}); });
  const file = opts.file || pagePath(rel, opts.which || 'new');
  if (!fs.existsSync(file)) throw new Error('no such page: ' + rel + ' (' + (opts.which || 'new') + ')');
  if (!opts.blockFonts) await keepFonts(ctx);
  if (opts.blockFonts) await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.goto(fileUrl(file) + (opts.hash ? '#' + opts.hash : ''));
  // wait for the fonts: what a canvas drew before this moment was measured in the fallback font
  const fonts = await page.evaluate(() => Promise.race([document.fonts.ready.then(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight)), new Promise(r => setTimeout(() => r(['(fonts not ready after 8 s)']), 8000))]));
  return { page, ctx, errors, fonts };
}

// The page's state: its visible text, a hash of each canvas's picture, the canvas texts drawn since the last snap.
async function snap(page) {
  const r = await page.evaluate(() => {
    const drawn = window.__drawn.slice(); window.__drawn.length = 0;
    const cs = [...document.querySelectorAll('canvas')].map((c, i) => ({ id: c.id || '(canvas ' + i + ')', w: c.width, h: c.height, data: (() => { try { return c.toDataURL(); } catch (e) { return 'tainted'; } })() }));
    const over = [];
    for (const e of document.querySelectorAll('body *')) {
      if (!e.offsetWidth || e.tagName === 'CANVAS' || e.tagName === 'SVG') continue;
      const st = getComputedStyle(e);
      if (e.scrollWidth > e.clientWidth + 1 && st.overflowX !== 'visible' && st.overflowX !== 'auto' && st.overflowX !== 'scroll' && e.textContent.trim())
        over.push({ el: e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''), text: e.textContent.trim().slice(0, 80), scrollWidth: e.scrollWidth, clientWidth: e.clientWidth });
    }
    return { text: document.body.innerText, cs, drawn, over, sideways: document.documentElement.scrollWidth - window.innerWidth };
  });
  const canvases = r.cs.map(c => ({ id: c.id, w: c.w, h: c.h, hash: crypto.createHash('sha1').update(c.data).digest('hex').slice(0, 12) }));
  return { text: r.text, canvases, drawn: r.drawn, bad: badTexts(r.drawn), overflow: r.over, sideways: r.sideways };
}

// Canvas texts that are cut off or squeezed.  Only the texts of each canvas's last full redraw are looked at.
function badTexts(drawn) {
  const last = {};
  for (const d of drawn) { if (d.frame !== undefined) last[d.frame] = []; else (last[d.c] = last[d.c] || []).push(d); }
  const bad = [];
  for (const c of Object.keys(last)) for (const d of last[c]) {
    const why = [];
    if (d.x0 < -0.5) why.push('starts ' + (-d.x0).toFixed(1) + ' px left of the canvas');
    if (d.x1 > d.cw + 0.5) why.push('runs ' + (d.x1 - d.cw).toFixed(1) + ' px past the right edge (canvas ' + d.cw + ' px wide)');
    if (d.y1 > d.ch + 0.5 || d.y0 < 0) why.push('baseline off the canvas (y ' + d.y0 + ', canvas ' + d.ch + ' px high)');
    if (d.maxWidth !== null && d.w > d.maxWidth + 0.5) why.push('squeezed: ' + d.w + ' px of text into ' + d.maxWidth);
    if (why.length) bad.push({ canvas: c, text: d.t, font: d.font, why: why.join('; ') });
  }
  return bad;
}

// Wait until the page's text and canvases stop changing (at most maxMs).  Returns false if it never settled.
async function settle(page, quietMs = 350, maxMs = 20000) {
  const key = () => page.evaluate(() => document.body.innerText.length + '|' + [...document.querySelectorAll('canvas')].map(c => { try { const d = c.toDataURL(); return d.length + ':' + d.slice(-64); } catch (e) { return 'x'; } }).join('|'));
  let prev = await key(); const t0 = Date.now();
  while (Date.now() - t0 < maxMs) { await page.waitForTimeout(quietMs); const k = await key(); if (k === prev) return true; prev = k; }
  return false;
}

// One finger laid on the screen at (x, y), moved by (dx, dy) in 20 steps and lifted: a real touch, which the browser
// may turn into scrolling.  The page must have been opened with touch: true.
async function finger(page, x, y, dx, dy) {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y, id: 1 }] });
  for (let i = 1; i <= 20; i++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + dx * i / 20, y: y + dy * i / 20, id: 1 }] }); await page.waitForTimeout(16); }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await page.waitForTimeout(450); await cdp.detach();
}

// Where axe cannot tell the contrast of some text, it is worked out here from the colours of the text and of what is behind
// it.  Gives those that fail: [contrast, selector, the text], or ['?', selector, why] where a picture is behind it.
async function sums(page, list) { return page.evaluate(list => { const g = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
          const rgba = c => { g.clearRect(0, 0, 1, 1); g.fillStyle = '#000'; g.fillStyle = c; g.fillRect(0, 0, 1, 1); const d = g.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; }; const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
          const lum = c => { const f = c.slice(0, 3).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]; }; const out = [];
          for (const q of list) { const e = document.querySelector(q); if (!e || !e.getClientRects().length || !e.textContent.trim()) continue; const st = getComputedStyle(e); const fg = rgba(st.color); if (!fg[3]) continue; const chain = []; let plain = true;
            for (let p = e; p; p = p.parentElement) { const k = getComputedStyle(p); if (k.backgroundImage !== 'none') { plain = false; break; } const c = rgba(k.backgroundColor); if (c[3]) { chain.push(c); if (c[3] === 1) break; } } if (!plain) { out.push(['?', q, 'a picture or gradient is behind it']); continue; }
            let bg = matchMedia('(prefers-color-scheme: dark)').matches ? [18, 18, 18, 1] : [255, 255, 255, 1]; for (const c of chain.reverse()) bg = over(c, bg); const [x, y] = [lum(over(fg, bg)), lum(bg)].sort((m, n) => n - m); const ratio = (x + 0.05) / (y + 0.05); const px = parseFloat(st.fontSize); const need = px >= 24 || (px >= 18.66 && +st.fontWeight >= 700) ? 3 : 4.5;
            if (ratio < need - 0.005) out.push([ratio.toFixed(2), q, '"' + e.textContent.trim().slice(0, 30) + '"']); } return out; }, list); }

module.exports = { sums, keepFonts, launch, open, snap, settle, badTexts, pages, pagePath, folderOf, finger, ROOT, OLD };
