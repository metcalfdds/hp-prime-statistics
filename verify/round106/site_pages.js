// site_pages.js -- the other pages of the site: the front page, the Math Labs, the program index, the starter pack and the two
// loaders (round 106, 21 Dec 2026).   node verify/round106/site_pages.js
//   1. On a phone (320 to 430 px): does anything stick out of the window at the right?  Every fold is opened first.
//   2. axe-core's rules for WCAG 2.0 and 2.1, A and AA, in light and in dark colours, as opened and with the folds open;
//      doubtful contrasts are worked out as in pages_axe.js.
//   3. When the server of the web font never answers, how long until the page shows itself?
//   4. Is any error raised?
// Exit code 1 if something is cut off, breaks a rule or raises an error.  A page that waits for its font is only named.
const kit = require('./pages_kit.js'); const path = require('path'); const fs = require('fs'); const axePath = require.resolve('axe-core/axe.min.js');
const newest = (dir, re) => fs.readdirSync(path.join(kit.ROOT, dir)).filter(f => re.test(f)).sort((a, b) => a.length - b.length || (a < b ? -1 : 1)).pop();
const PAGES = ['index.html', 'math-labs/index.html', 'program-index/index.html', 'starter-pack/index.html', 'data-loader/' + newest('data-loader', /^DataLoader_v\d+\.html$/), 'prime-loader/' + newest('prime-loader', /^PrimeLoader_v3[a-z]\.html$/)];
(async () => { const b = await kit.launch(); let bad = 0;
  for (const rel of PAGES) { const say = [], url = 'file:///' + path.join(kit.ROOT, rel).replace(/\\/g, '/'); const err = [];
    const open = async o => { const ctx = await b.newContext(o); await kit.keepFonts(ctx); const p = await ctx.newPage(); p.on('pageerror', e => err.push(String(e.message).slice(0, 120))); p.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 120)); }); await p.goto(url); await p.waitForTimeout(500); return p; };
    const folds = p => p.evaluate(async () => { for (const d of document.querySelectorAll('details')) if (!d.querySelector('iframe')) d.open = true; await new Promise(r => setTimeout(r, 300)); });
    for (const width of [320, 360, 375, 390, 414, 430]) { const p = await open({ viewport: { width, height: 800 } }); await folds(p); const r = await p.evaluate(() => { const W = document.documentElement.clientWidth; const w = [...document.querySelectorAll('body *')].filter(e => e.getClientRects().length && e.getBoundingClientRect().right > W + 1 && !(() => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) if (getComputedStyle(a).overflowX !== 'visible') return true; return false; })()); return [document.documentElement.scrollWidth - W, w.length ? w[0].tagName.toLowerCase() + ' "' + w[0].textContent.trim().slice(0, 40) + '"' : '']; }); if (r[0] > 1 || r[1]) say.push('at ' + width + ' px: ' + r[0] + ' px too wide, ' + r[1]); await p.context().close(); }
    let rules = 0; for (const colorScheme of ['light', 'dark']) { const p = await open({ viewport: { width: 1280, height: 900 }, colorScheme }); await p.addScriptTag({ path: axePath });
      for (const state of ['as opened', 'folds open']) { if (state === 'folds open') await folds(p); const r = await p.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations', 'incomplete'], iframes: false }));
        const own = await kit.sums(p, r.incomplete.filter(v => v.id === 'color-contrast').flatMap(v => v.nodes.map(n => n.target[n.target.length - 1]))); rules = Math.max(rules, r.passes.length);
        for (const v of r.violations) say.push(colorScheme + ', ' + state + ': ' + v.id + ' x' + v.nodes.length + ' ' + v.nodes.slice(0, 2).map(n => n.target.join(' ')).join(' | ') + ' -- ' + ((v.nodes[0].any[0] || v.nodes[0].all[0] || v.nodes[0].none[0] || {}).message || v.help).slice(0, 160));
        for (const x of own.filter(x => x[0] !== '?')) say.push(colorScheme + ', ' + state + ': contrast ' + x[0] + ' ' + x[1] + ' ' + x[2]); } await p.context().close(); }
    const ctx = await b.newContext({ viewport: { width: 1280, height: 800 } }); await ctx.route(/fonts\.googleapis\.com/, () => {}); const p = await ctx.newPage(); p.goto(url, { waitUntil: 'commit' }).catch(() => {}); const t0 = Date.now(); let shown = null; while (Date.now() - t0 < 6000 && shown === null) { await new Promise(r => setTimeout(r, 250)); shown = await Promise.race([p.evaluate(() => { const e = performance.getEntriesByType('paint')[0]; return e ? Math.round(e.startTime) : null; }).catch(() => null), new Promise(r => setTimeout(() => r(null), 800))]); } await ctx.close();
    if (err.length) say.push('ERROR ' + [...new Set(err)].join(' ; ')); if (say.length) bad++;
    console.log(rel.padEnd(38) + (say.length ? '' : 'fits a phone, breaks no rule (' + rules + ' passed), ') + 'shown ' + (shown === null ? 'NOT WITHIN 6 s' : 'after ' + (shown / 1000).toFixed(1) + ' s') + ' when the font does not come' + say.map(x => '\n     ' + x).join('')); }
  await b.close(); console.log(bad ? bad + ' pages with something to see to.' : 'Nothing to see to.'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
