// icons_check.js -- round 148 (29 Dec 2026): round 146's check with two changes.  It reads the page of the fixed address
// .../beta-bundle/ too (round 147 made it), so there are 26 pages; and the pages written by hand, which had the icon before
// the round began, are compared as they stand with main's pages of that day.  Every page of the site has the icon of the
// Statisticles, and a browser can load it.
//   node verify/round148/icons_check.js            (Playwright, as the pages' own tests need)
// The repository is served as GitHub Pages serves it, under /hp-prime-statistics/, and each page is opened in Chromium:
//   1. every icon line of the page names a picture that the server has (or that is written into the page), and the browser
//      draws it at the size the line gives;
//   2. every page has one 32-pixel tab icon and one 180-pixel icon for the Home Screen of an iPhone or iPad;
//   3. the page itself makes no error that the page of the last commit did not make;
//   4. the pages written by hand are main's, byte for byte: this round did not change them.
// The pages that only send the browser on (the fixed addresses) are read with scripts off, so that they stay open.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path'), cp = require('child_process');
const ROOT = path.join(__dirname, '..', '..'), BASE = process.argv[2] || '7f1f7edd';
const TYPES = { '.html': 'text/html; charset=utf-8', '.png': 'image/png', '.svg': 'image/svg+xml', '.ico': 'image/x-icon', '.js': 'text/javascript', '.css': 'text/css' };
const LABS = [...fs.readdirSync(path.join(ROOT, 'math-theory-claude')).filter(f => /_web\.html$/.test(f)).map(f => 'math-theory-claude/' + f),
              ...fs.readdirSync(path.join(ROOT, 'cipherlab')).filter(f => /\.html$/.test(f)).map(f => 'cipherlab/' + f)].sort();
const newest = (dir, re) => dir + '/' + fs.readdirSync(path.join(ROOT, dir)).find(f => re.test(f));
const HAND = ['index.html', ...LABS];
const SENDS = ['starter-pack/index.html', 'prime-loader/index.html', 'data-loader/index.html', 'beta-bundle/index.html'];
const PAGES = [...HAND, 'program-index/index.html', 'math-labs/index.html', newest('prime-loader', /^PrimeLoader_v.*\.html$/), newest('data-loader', /^DataLoader_v.*\.html$/), ...SENDS];
let pass = 0, fail = 0; const check = (n, ok, d) => { ok ? pass++ : fail++; console.log((ok ? 'PASS ' : 'FAIL ') + n + (ok ? '' : '  ' + JSON.stringify(d))); };
(async () => {
  const srv = http.createServer((q, r) => { let u = decodeURIComponent(q.url.split('?')[0]);
    if (!u.startsWith('/hp-prime-statistics/')) { r.statusCode = 404; return r.end(); }
    u = u.slice('/hp-prime-statistics/'.length); if (u === '' || u.endsWith('/')) u += 'index.html'; const f = path.join(ROOT, u);
    if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); }
    r.setHeader('content-type', TYPES[path.extname(f)] || 'application/octet-stream'); r.end(fs.readFileSync(f)); }).listen(8791);
  const b = await chromium.launch();
  const drawer = await (await b.newContext()).newPage(); await drawer.goto('http://localhost:8791/hp-prime-statistics/icons/favicon-32.png');
  check('the list of pages holds every page of the site (' + PAGES.length + ')', PAGES.length === 26 && LABS.length === 17, PAGES);
  for (const p of PAGES) {
    const sends = SENDS.includes(p); const ctx = await b.newContext({ javaScriptEnabled: !sends }); const page = await ctx.newPage(); const errs = [];
    page.on('pageerror', e => errs.push(String(e))); page.on('response', r => { if (r.status() >= 400 && /localhost/.test(r.url())) errs.push(r.status() + ' ' + r.url()); });
    let links;
    if (sends) { const html = fs.readFileSync(path.join(ROOT, p), 'utf8'); const base = 'http://localhost:8791/hp-prime-statistics/' + p;
      links = [...html.matchAll(/<link rel="(icon|apple-touch-icon)"([^>]*)>/g)].map(m => ({ rel: m[1], sizes: (m[2].match(/sizes="([^"]+)"/) || [])[1], href: new URL(m[2].match(/href="([^"]+)"/)[1], base).href })); }
    else { await page.goto('http://localhost:8791/hp-prime-statistics/' + p, { waitUntil: 'load' }); await page.waitForTimeout(250);
      links = await page.$$eval('link[rel=icon], link[rel=apple-touch-icon]', l => l.map(x => ({ rel: x.rel, sizes: x.getAttribute('sizes'), href: x.href }))); }
    const drawn = []; for (const l of links) drawn.push(await drawer.evaluate(h => new Promise(r => { const i = new Image(); i.onload = () => r(i.naturalWidth + 'x' + i.naturalHeight); i.onerror = () => r('not drawn'); i.src = h; }), l.href));
    const n32 = links.filter(l => l.rel === 'icon' && l.sizes === '32x32').length, n180 = links.filter(l => l.rel === 'apple-touch-icon' && l.sizes === '180x180').length;
    check(p + ': one tab icon, one Home Screen icon, and each of its ' + links.length + ' pictures is drawn at the size its line gives', n32 === 1 && n180 === 1 && links.every((l, i) => drawn[i] === l.sizes), links.map((l, i) => [l.rel, l.sizes, drawn[i], l.href.slice(0, 80)]));
    check('... and the page opens with no error', errs.length === 0, errs);
    if (HAND.includes(p)) { const old = cp.execFileSync('git', ['show', BASE + ':' + p], { cwd: ROOT, maxBuffer: 1 << 26 }).toString('utf8'); const now = fs.readFileSync(path.join(ROOT, p), 'utf8').replace(/\r\n/g, '\n');
      check('... and it is the page of ' + BASE + ', character for character', now === old); }
    await ctx.close();
  }
  await b.close(); srv.close(); console.log('\n' + pass + ' PASS, ' + fail + ' FAIL'); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
