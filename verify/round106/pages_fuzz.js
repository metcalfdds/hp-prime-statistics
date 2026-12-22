// pages_fuzz.js -- nonsense, in random order (round 106, 21 Dec 2026).
// Usage: node verify/round106/pages_fuzz.js [new | commit] [runs per page and width, 3] [steps per run, 150] [part of a page's name]
//
// A reader types anything and presses things in any order.  This test does it by the thousand: it types numbers that
// are too big, negative, broken or written in another country's way, words, HTML, emoji and nothing at all; presses
// buttons; changes lists, sliders and ticks; opens and closes folds; walks the charts with the arrow keys; makes the
// window wider and narrower; and turns the dark colours on and off.  After every step it asks:
//   - did the page raise an error?
//   - does it show NaN, Infinity, undefined or [object ...] that was not in its text when it opened?
//   - did HTML that was typed come alive?
//   - was the page frozen for more than four seconds?
//   - does anything run off the right side of the window?
//   - is a chart that had a picture now empty, still empty a second later, and the page does not say why?
// The order comes from a seeded generator, so a finding can be repeated.  With a commit instead of "new" the same
// steps run on that commit's pages.  Exit code 1 if anything was found.
const kit = require('./pages_kit.js');
const [which = 'new', runs = '3', steps = '150', only = ''] = process.argv.slice(2);
const WHY = 'does not fit in a code|so there are no gaps to test';   // the page says why a chart is empty
const LIVE = '<img src=x onerror="window.__alive=1">';
const TYPED = ['', ' ', '0', '-1', '1', '2', '3', '7', '3.7', '.5', '5.', '1/3', '3,5', '-0', '+5', '007', '0x10', '1e3', '1e9', '1e400', '99999999999999999999999999', '1,000', '1 000', '1.000.000',
  '\uFF11\uFF12\uFF13', '\u0663\u0664', 'abc', 'NaN', 'Infinity', '-Infinity', 'null', 'undefined', '%', '$', '\\', '"', "'", '\u00e9', '\ud83d\ude00', LIVE, '<b>bold</b>', '&amp;', '100', '97', '128', '360', '1000', '4096', '12345', '100000', '1000000',
  '2000000', '10000000', '14.134725', '0.05', 'A'.repeat(600), 'the quick brown fox jumps over the lazy dog', 'THE QUICK BROWN FOX', 'zzzzzzzzzz', 'line one\nline two', '1,2,3,4', '3 1 4 1 5 9 2 6', '12, 18', '-5 to 5'];
const rng = seed => { let s = seed >>> 0; return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };

// what can be used now: numbered in the page, so that it can be found again
const controls = page => page.evaluate(() => {
  const out = []; let n = 0; for (const e of document.querySelectorAll('[data-fz]')) e.removeAttribute('data-fz');
  for (const e of document.querySelectorAll('button, input, select, textarea, summary, canvas[tabindex], [role=slider], a[href^="#"]')) {
    if (e.disabled || e.readOnly || !e.getClientRects().length || !e.checkVisibility({ visibilityProperty: true }) || (e.tagName === 'INPUT' && e.type === 'file')) continue;
    e.setAttribute('data-fz', ++n); const t = e.tagName.toLowerCase();
    out.push({ n, kind: t === 'input' ? (['checkbox', 'radio'].includes(e.type) ? 'tick' : e.type === 'range' ? 'range' : 'text') : t === 'textarea' ? 'text' : t === 'canvas' || e.getAttribute('role') === 'slider' ? 'chart' : t,
      name: (e.id ? '#' + e.id : (e.textContent || e.getAttribute('aria-label') || t).trim().slice(0, 30)), opts: t === 'select' ? [...e.options].map(o => o.value) : null }); }
  return out; });
const look = page => page.evaluate(() => {
  const words = {}; for (const m of document.body.innerText.matchAll(/NaN|Infinity|undefined|\[object [A-Za-z]+\]/g)) words[m[0]] = (words[m[0]] || 0) + 1;
  const empty = []; window.__small = window.__small || Object.assign(document.createElement('canvas'), { width: 24, height: 24 }); const g = window.__small.getContext('2d', { willReadFrequently: true });
  document.querySelectorAll('canvas').forEach((c, i) => { if (c === window.__small || !c.getClientRects().length || !c.width || !c.height) return; g.clearRect(0, 0, 24, 24); g.drawImage(c, 0, 0, 24, 24); const d = new Uint32Array(g.getImageData(0, 0, 24, 24).data.buffer); if (d.every(v => v === d[0])) empty.push(c.id || 'canvas ' + i); });
  return { words, empty, wide: document.documentElement.scrollWidth - document.documentElement.clientWidth, alive: window.__alive === 1, size: document.body.innerText.length }; });

async function run(b, rel, width, seed) {
  const s = await kit.open(b, rel, { which, seed, width, height: 900 }); const page = s.page; page.setDefaultTimeout(3000); const r = rng(seed * 7919 + width); const pick = a => a[Math.floor(r() * a.length)];
  const found = [], done = []; let last = 0, slowest = 0, w = width; await kit.settle(page, 250, 6000); const first = await look(page); const drawn = new Set(); const note = (what) => { const key = what.replace(/\d[\d.,]*/g, '#'); if (!found.some(f => f.key === key)) found.push({ key, what, after: done.slice(-6).join(' | ') }); };
  for (let i = 0; i < +steps; i++) {
    const list = await controls(page); const x = r(); let did = '';
    const t0 = Date.now();
    try {
      if (x < 0.05) { w = pick(width < 600 ? [320, 360, 375, 414, 430] : [700, 820, 1024, 1280, 1600]); await page.setViewportSize({ width: w, height: 900 }); did = 'window ' + w; }
      else if (x < 0.07) { const cs = pick(['light', 'dark']); await page.emulateMedia({ colorScheme: cs }); did = cs + ' colours'; }
      else if (x < 0.10) { const k = pick(['Tab', 'Escape', 'Enter', 'Space', 'ArrowLeft', 'ArrowDown', 'Home', 'End']); await page.keyboard.press(k); did = 'key ' + k; }
      else {
        const texts = list.filter(e => e.kind === 'text'); const el = texts.length && r() < 0.42 ? pick(texts) : pick(list); if (!el) continue; const q = page.locator('[data-fz="' + el.n + '"]').first();
        if (el.kind === 'text') { const v = pick(TYPED); await q.fill(v).catch(async () => { await q.evaluate((e, v) => { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }, v.replace(/\n/g, ' ')); }); const how = r(); if (how < 0.5) await q.press('Enter').catch(() => {}); else if (how < 0.8) await q.evaluate(e => { e.dispatchEvent(new Event('change', { bubbles: true })); e.blur(); }).catch(() => {}); did = el.name + ' := ' + JSON.stringify(v.slice(0, 28)); }
        else if (el.kind === 'select') { const v = pick(el.opts); await q.selectOption(v).catch(() => {}); did = el.name + ' = ' + v; }
        else if (el.kind === 'range') { await q.evaluate((e, p) => { const a = +(e.min || 0), z = +(e.max || 100); e.value = a + (z - a) * p; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); }, r()); did = el.name + ' slid'; }
        else if (el.kind === 'chart') { await q.evaluate(e => e.focus()); for (let k = 0; k < 1 + Math.floor(r() * 4); k++) await page.keyboard.press(pick(['ArrowRight', 'ArrowLeft', 'ArrowUp', 'ArrowDown', 'Home', 'End', 'PageUp', 'PageDown'])); did = el.name + ' walked'; }
        else { await q.evaluate(e => e.click()).catch(() => {}); did = 'press ' + el.name; }
      }
    } catch (e) { note('the step itself failed: ' + did + ' ' + String(e.message).split('\n')[0].slice(0, 120)); }
    done.push(did); if (r() < 0.25) await page.waitForTimeout(Math.floor(r() * 180));
    let z = await look(page).catch(e => { note('the page stopped answering: ' + String(e.message).split('\n')[0].slice(0, 100)); return null; }); if (!z) break; const took = Date.now() - t0; if (took > slowest) slowest = took;
    if (took > 4000) note('frozen for ' + (took / 1000).toFixed(1) + ' s after ' + did);
    while (last < s.errors.length) note(s.errors[last++]);
    for (const k of Object.keys(z.words)) if (z.words[k] > (first.words[k] || 0)) { const where = await page.evaluate(k => { const t = document.body.innerText; const i = t.lastIndexOf(k); return t.slice(Math.max(0, i - 60), i + 40).replace(/\s+/g, ' '); }, k); if (!done.slice(-40).some(d => d.includes(JSON.stringify(k)) || d.includes(k + '"'))) note('shows ' + k + ': ...' + where + '...'); }
    if (z.alive) { note('typed HTML came alive'); await page.evaluate(() => { window.__alive = 0; }); }
    if (z.wide > 1) { await page.waitForTimeout(250); z = await look(page); if (z.wide > 1) { const who = await page.evaluate(() => { const W = document.documentElement.clientWidth; let best = null; for (const e of document.querySelectorAll('body *')) { const q = e.getBoundingClientRect(); if (q.width && q.right > W + 1 && (!best || q.right > best.r)) best = { r: q.right, t: e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.split(' ')[0] : '') + ' "' + (e.textContent || '').trim().slice(0, 40) + '"' }; } return best && best.t; }); note('runs ' + z.wide + ' px off a ' + w + ' px window: ' + who); } }
    const gone = z.empty.filter(c => drawn.has(c)); if (gone.length) { await page.waitForTimeout(1100); const y = await look(page); const blank = await page.evaluate(why => new RegExp(why).test(document.body.innerText) ? [] : [...document.querySelectorAll('canvas')].filter(c => { if (!c.width || !c.height) return true; const d = new Uint32Array(c.getContext('2d').getImageData(0, 0, c.width, c.height).data.buffer); return d.every(v => v === d[0]); }).map(c => c.id), WHY); for (const c of gone.filter(c => y.empty.includes(c) && blank.includes(c))) { note('chart ' + c + ' is empty after ' + did); drawn.delete(c); } }
    for (const c of await page.evaluate(() => [...document.querySelectorAll('canvas')].filter(c => c !== window.__small && c.getClientRects().length).map((c, i) => c.id || 'canvas ' + i))) if (!z.empty.includes(c)) drawn.add(c);
  }
  await s.ctx.close(); return { found, slowest, n: done.length };
}

(async () => {
  const b = await kit.launch(); const jobs = []; let total = 0, bad = 0;
  for (const rel of kit.pages()) if (rel.includes(only)) for (const width of [1280, 375]) for (let k = 1; k <= +runs; k++) jobs.push({ rel, width, seed: k });
  const res = []; const work = async () => { while (jobs.length) { const j = jobs.shift(); const o = await run(b, j.rel, j.width, j.seed).catch(e => ({ found: [{ what: 'the test itself failed: ' + String(e.message).split('\n')[0] }], slowest: 0, n: 0 })); res.push(Object.assign(j, o)); } };
  await Promise.all([work(), work(), work(), work()]); await b.close();
  console.log((which === 'new' ? 'Pages in the working tree' : 'Pages of ' + which) + ': nonsense in random order, ' + steps + ' steps a run.');
  for (const rel of kit.pages()) for (const width of [1280, 375]) { const q = res.filter(r => r.rel === rel && r.width === width).sort((a, b) => a.seed - b.seed); if (!q.length) continue; const n = q.reduce((a, r) => a + r.n, 0); total += n; const f = q.flatMap(r => r.found.map(x => Object.assign({ seed: r.seed }, x))); bad += f.length;
    console.log((rel.split('/')[1].replace('_Claude_web.html', '').replace('index.html', 'CipherLab5 (index)')).padEnd(20) + String(width).padStart(5) + '  ' + n + ' steps, longest wait ' + (Math.max(...q.map(r => r.slowest)) / 1000).toFixed(1) + ' s' + (f.length ? '' : ', nothing found'));
    for (const x of f) console.log('    FOUND (run ' + x.seed + '): ' + x.what + (x.after ? '\n        last steps: ' + x.after : '')); }
  console.log(total + ' steps; ' + (bad ? bad + ' findings.' : 'nothing found.')); process.exit(bad ? 1 : 0);
})();
