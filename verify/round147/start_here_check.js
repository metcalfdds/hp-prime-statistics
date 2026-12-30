// start_here_check.js -- (29 Dec 2026, round 147) the bundle's page of directions, opened from the unzipped folder with
// no internet.   node verify/round147/start_here_check.js FOLDER [PICTURES]
//   1. it opens without an error and asks the internet for nothing; every link to a file leads to a file of the bundle
//   2. axe-core's rules for WCAG 2.0 and 2.1, A and AA, in the light and the dark colors; headings; the keyboard's mark
//   3. from 320 to 1460 pixels wide, every 12: nothing runs off the side, and no last line holds one word alone
//   4. Statisticles is in italics wherever it stands in the text
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const DIR = path.resolve(process.argv[2]), PICS = process.argv[3], url = 'file:///' + path.join(DIR, 'START_HERE.html').replace(/\\/g, '/');
let pass = 0, fail = 0;
const check = (n, ok, d) => { ok ? pass++ : fail++; console.log(ok ? 'PASS' : 'FAIL', n, ok || d === undefined ? '' : JSON.stringify(d).slice(0, 900)); };
const openAll = () => document.querySelectorAll('details').forEach(d => { d.open = true; });
// the blocks whose last line holds one word alone, though the block has more than one line
const orphans = () => { const out = [];
  for (const b of document.querySelectorAll('p,li,dd,dt,td,th,h1,h2,h3,summary,nav a')) {
    if (!b.offsetParent) continue;
    const w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT), segs = [[]]; let n;
    const own = x => { for (let e = x.parentNode; e !== b; e = e.parentNode) if (/^(P|LI|DD|DT|TD|TH|UL|OL|A)$/.test(e.tagName) && (e.tagName !== 'A' || e.className === 'go')) return false; return true; };
    const all = document.createTreeWalker(b, NodeFilter.SHOW_ALL);
    while ((n = all.nextNode())) { if (n.nodeName === 'BR') segs.push([]); else if (n.nodeType === 3 && own(n)) segs[segs.length - 1].push(n); }
    for (const seg of segs) { const lines = [];
      for (const t of seg) for (const m of t.data.matchAll(/[^\s]+/g)) { const r = document.createRange(); r.setStart(t, m.index); r.setEnd(t, m.index + m[0].length);
        for (const q of r.getClientRects()) { if (!/[A-Za-z0-9]/.test(m[0])) continue; const L = lines.find(l => Math.abs(l.y - (q.top + q.bottom) / 2) < 9); if (L) L.w.add(t.data + m.index); else lines.push({ y: (q.top + q.bottom) / 2, w: new Set([t.data + m.index]), s: m[0] }); } }
      lines.sort((a, c) => a.y - c.y); if (lines.length > 1 && lines[lines.length - 1].w.size === 1) out.push(b.tagName + ': ' + b.textContent.trim().replace(/\s+/g, ' ').slice(0, 50) + ' ... ' + lines[lines.length - 1].s); } }
  return out; };
(async () => {
  const b = await chromium.launch(), axe = require.resolve('axe-core/axe.min.js');
  for (const scheme of ['light', 'dark']) {
    const c = await b.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: scheme }); await c.setOffline(true);
    const p = await c.newPage(), errs = [], asked = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('request', r => { if (!/^(file|data):/.test(r.url())) asked.push(r.url()); });
    await p.goto(url); check(scheme + ': opens from the folder with no error and no request to the internet', !errs.length && !asked.length, [errs, asked]);
    await p.evaluate(openAll); await p.addScriptTag({ path: axe });
    const r = await p.evaluate(() => axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } }));
    check(scheme + ': no violation of axe\'s WCAG A and AA rules (' + r.passes.length + ' rules passed)', !r.violations.length, r.violations.map(v => v.id + ': ' + v.nodes[0].target));
    if (r.incomplete.length) console.log('     for a person to read: ' + r.incomplete.map(v => v.id + ' x' + v.nodes.length).join(', '));
    if (scheme === 'light') {
      const h = await p.evaluate(() => [...document.querySelectorAll('h1,h2,h3')].map(x => +x.tagName[1])); check('no heading level is skipped (' + h.length + ' headings)', h.every((l, i) => i ? l <= h[i - 1] + 1 : l === 1), h);
      const links = await p.evaluate(() => [...document.querySelectorAll('a')].map(a => a.getAttribute('href')));
      const files = links.filter(l => !/^(https?:|mailto:|#)/.test(l)), miss = files.filter(l => !fs.existsSync(path.join(DIR, decodeURIComponent(l))));
      check('every link to a file leads to a file of the bundle (' + files.length + ' links)', files.length > 5 && !miss.length, miss);
      const jumps = links.filter(l => l[0] === '#'); check('every jump within the page has its place (' + jumps.length + ')', await p.evaluate(j => j.every(x => document.querySelector(x)), jumps));
      console.log('     links to the web: ' + [...new Set(links.filter(l => /^https?:/.test(l)))].join(' '));
      const plain = await p.evaluate(() => { const o = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (/\bStatisticles?\b/.test(n.data) && !n.parentNode.closest('i')) o.push(n.data.trim().slice(0, 60)); return o; });
      check('Statisticles is in italics wherever it stands', !plain.length, plain);
      let bad = 0, stops = await p.evaluate(() => document.querySelectorAll('a,summary').length);
      for (let i = 0; i < stops; i++) { await p.keyboard.press('Tab'); if (!await p.evaluate(() => { const e = document.activeElement, s = getComputedStyle(e); return e !== document.body && s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0; })) bad++; }
      check('every stop of the Tab key shows a mark (' + stops + ' stops)', !bad, bad);
    }
    await c.close();
  }
  const c = await b.newContext({ viewport: { width: 1280, height: 900 } }), p = await c.newPage(); await p.goto(url); await p.evaluate(openAll);
  const found = {}, wide = []; let n = 0;
  for (let w = 320; w <= 1460; w += 12) { await p.setViewportSize({ width: w, height: 900 }); await p.waitForTimeout(60); n++;
    for (const o of await p.evaluate(orphans)) (found[o] = found[o] || []).push(w); if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) wide.push(w); }
  check('nothing runs off the side at ' + n + ' widths from 320 to 1460', !wide.length, wide);
  check('no last line holds one word alone at ' + n + ' widths from 320 to 1460', !Object.keys(found).length, Object.entries(found).map(([k, v]) => k + ' @' + v.slice(0, 4)));
  if (PICS) for (const [k, w, h] of [['phone', 390, 844], ['ipad', 820, 1180], ['ipad_side', 1180, 820], ['desktop', 1440, 900]]) { const q = await (await b.newContext({ viewport: { width: w, height: h } })).newPage(); await q.goto(url); await q.waitForTimeout(300); await q.screenshot({ path: path.join(PICS, 'start_' + k + '.png'), fullPage: true }); }
  console.log('\n' + pass + ' PASS, ' + fail + ' FAIL'); await b.close(); process.exit(fail ? 1 : 0);
})();
