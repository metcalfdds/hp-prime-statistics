// pages_tab.js -- a reader with a keyboard and no mouse (round 106, 21 Dec 2026)
// Usage: node verify/round106/pages_tab.js [new | commit] [part of a page's name]
//
// Every fold is opened, and then the Tab key is pressed from the top of the page until the keyboard leaves it.  Asked:
//   - is every button, box, list, slider and link that can be seen reached, each once, in the order of the page?
//   - can the place where the keyboard is be seen: is there a ring, and is the thing inside the window and not under the
//     bar that stays at the top?
//   - does Tab ever get stuck?  Does Shift+Tab lead back the same way?
// Exit code 1 if anything is missed, hidden or stuck.
const kit = require('./pages_kit.js'); const [which = 'new', only = ''] = process.argv.slice(2);
const list = page => page.evaluate(() => { let n = 0; const out = []; const radios = {}; for (const e of document.querySelectorAll('a[href], button, input, select, textarea, summary, [tabindex]')) { if (e.disabled || e.tabIndex < 0 || !e.getClientRects().length || getComputedStyle(e).visibility !== 'visible') continue; if (e.type === 'radio') { if (radios[e.name] && !e.checked) continue; radios[e.name] = 1; } e.setAttribute('data-tab', ++n); out.push([n, e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + ' "' + (e.textContent || e.getAttribute('aria-label') || e.value || '').trim().slice(0, 26) + '"']); } return out; });
const where = page => page.evaluate(() => { const e = document.activeElement; if (!e || e === document.body || e === document.documentElement) return null; const st = getComputedStyle(e), r = e.getBoundingClientRect(); const ring = (st.outlineStyle !== 'none' && parseFloat(st.outlineWidth) >= 1) || st.boxShadow !== 'none';
  const inside = r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth; let seen = false; for (const q of e.getClientRects()) { const y0 = Math.max(q.top, 0) + 1, y1 = Math.min(q.bottom, innerHeight) - 1, x0 = Math.max(q.left, 0) + 1, x1 = Math.min(q.right, innerWidth) - 1; for (const fx of [0.5, 0.1, 0.9]) for (const fy of [0.5, 0.1, 0.9]) { const h = document.elementFromPoint(x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy); if (h && (h === e || e.contains(h) || h.contains(e) && h.tagName === 'LABEL')) seen = true; } }
  return { n: +e.getAttribute('data-tab') || 0, what: e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + ' "' + (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 26) + '"', ring, inside, seen }; });
(async () => {
  const b = await kit.launch(); let bad = 0, total = 0; console.log((which === 'new' ? 'Pages in the working tree' : 'Pages of ' + which) + ', walked with the Tab key.');
  for (const rel of kit.pages()) { if (!rel.includes(only)) continue; for (const width of [1280, 375]) {
    const s = await kit.open(b, rel, { which, seed: 3, width, height: width < 600 ? 720 : 800 }); const page = s.page; await kit.settle(page); await page.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); await kit.settle(page, 250, 8000);
    const all = await list(page); const got = [], say = []; await page.evaluate(() => { scrollTo(0, 0); document.activeElement.blur(); });
    let stuck = 0, last = -1; for (let i = 0; i < all.length + 40; i++) { await page.keyboard.press('Tab'); const w = await where(page); if (!w) break; if (w.n === last) { if (++stuck > 2) { say.push('stuck at ' + w.what); break; } } else stuck = 0; if (got.some(g => g.n === w.n) && w.n) { if (w.n === got[0].n) break; } last = w.n; got.push(w); }
    const seenN = new Set(got.map(g => g.n)); const missed = all.filter(a => !seenN.has(a[0])); if (missed.length) say.push(missed.length + ' never reached: ' + missed.slice(0, 4).map(m => m[1]).join(', '));
    const order = got.map(g => g.n).filter(Boolean); const wrong = order.findIndex((n, i) => i && n < order[i - 1]); if (wrong > 0) say.push('out of order at ' + got[wrong].what);
    const noring = got.filter(g => !g.ring); if (noring.length) say.push(noring.length + ' without a ring: ' + noring.slice(0, 3).map(g => g.what).join(', '));
    const hid = got.filter(g => !g.inside || !g.seen); if (hid.length) say.push(hid.length + ' outside the window or covered: ' + hid.slice(0, 3).map(g => g.what).join(', '));
    const back = []; for (let i = 0; i < 12 && i < got.length; i++) { await page.keyboard.press('Shift+Tab'); const w = await where(page); if (w) back.push(w.n); } const want = order.slice(-13).reverse(); const k = want.indexOf(back[0]); if (k < 0 || back.some((n, i) => want[k + i] !== undefined && want[k + i] !== n)) say.push('Shift+Tab leads another way');
    if (s.errors.length) say.push('ERROR ' + s.errors[0].slice(0, 120)); if (say.length) bad++; total += got.length;
    console.log((rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + String(width).padStart(5) + '  ' + String(got.length).padStart(4) + ' stops of ' + all.length + (say.length ? '\n        ' + say.join('\n        ') : ', all in order and in sight')); await s.ctx.close(); } }
  await b.close(); console.log(total + ' stops; ' + (bad ? bad + ' walks with something to see to.' : 'every control is reached, in order and in sight.')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
