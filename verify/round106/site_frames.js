// site_frames.js -- each Math Lab inside its frame on the Math Labs page (round 106, 21 Dec 2026).
// Usage: node verify/round106/site_frames.js
//
// math-labs/index.html shows the twelve Labs in frames that are closed at first ("Open the web version here").  Here the
// page is opened at a desk's width and at a phone's, each fold is opened in turn, and asked: is every chart drawn, does
// anything stick out, is there an error?  Two ways of loading are tried: the page as a web site gives it, where a new
// browser loads a frame only when it is opened; and the page as a file, where all twelve load at once while they are
// closed and have no size, as older browsers do on the web too.
const kit = require('./pages_kit.js'); const path = require('path'); const fs = require('fs'); const http = require('http');
const TYPES = { '.html': 'text/html; charset=utf-8', '.png': 'image/png', '.svg': 'image/svg+xml', '.js': 'text/javascript', '.css': 'text/css' };
(async () => {
  const site = http.createServer((q, r) => { const f = path.join(kit.ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(kit.ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
  await new Promise(r => site.listen(0, '127.0.0.1', r)); const b = await kit.launch(); let bad = 0;
  for (const [how, url] of [['as a web site', 'http://127.0.0.1:' + site.address().port + '/math-labs/index.html'], ['as a file', 'file:///' + path.join(kit.ROOT, 'math-labs', 'index.html').replace(/\\/g, '/')]]) for (const width of [1280, 360]) {
    const ctx = await b.newContext({ viewport: { width, height: 900 } }); await kit.keepFonts(ctx); const p = await ctx.newPage(); const err = [], say = []; p.on('pageerror', e => err.push(String(e.message).slice(0, 110) + ' in ' + ((String(e.stack).match(/at (\w+) \([^)]*\/(\w+)_Claude_web\.html/) || []).slice(1).reverse().join(', ') || '?'))); await p.goto(url); await p.waitForTimeout(2500);
    const early = p.frames().slice(1).filter(f => /Lab/.test(f.url())).length; const hs = await p.$$('details iframe'); let charts = 0;
    for (const h of hs) { await h.evaluate(f => { f.closest('details').open = true; f.scrollIntoView(); }); await p.waitForTimeout(1200); const fr = await h.contentFrame(); await fr.waitForLoadState();
      const r = await fr.evaluate(() => { const drawn = c => { if (!c.width || !c.height) return false; const d = new Uint32Array(c.getContext('2d').getImageData(0, 0, c.width, c.height).data.buffer); return d.some(v => v !== d[0]); }; const cs = [...document.querySelectorAll('canvas')].filter(c => c.checkVisibility()); return { t: document.title, n: cs.length, blank: cs.filter(c => !drawn(c)).map(c => c.id), over: document.documentElement.scrollWidth - document.documentElement.clientWidth }; });
      charts += r.n; if (r.blank.length) say.push(r.t + ': not drawn: ' + r.blank.join(', ')); if (r.over > 0) say.push(r.t + ': ' + r.over + ' px too wide'); if (!r.n) say.push(r.t + ': no chart at all'); await h.evaluate(f => { f.closest('details').open = false; }); }
    if (err.length) say.push('ERROR ' + [...new Set(err)].join(' ; ')); if (say.length) bad++;
    console.log((how + ', ' + width + ' px').padEnd(26) + hs.length + ' frames, ' + early + ' loaded while closed, ' + charts + ' charts: ' + (say.length ? '\n     ' + say.join('\n     ') : 'all drawn, nothing sticks out, no error')); await ctx.close(); }
  await b.close(); site.close(); console.log(bad ? 'Something to see to.' : 'Every Lab works in its frame.'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
