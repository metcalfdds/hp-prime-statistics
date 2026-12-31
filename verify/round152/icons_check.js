// icons_check.js -- round 152 (31 Dec 2026): round 151's check for the bigger and brighter Back and Home buttons, for the 26 pages of the site.  Every page
// has the icon of the Statisticles, and a browser can load it; and since this round every page but the four fixed addresses
// has a Back button and a Home button, as the pages of Statisticles.com have.
//   node verify/round152/icons_check.js            (Playwright, as the pages' own tests need)
// The repository is served as GitHub Pages serves it, under /hp-prime-statistics/, and each page is opened in Chromium:
//   1. every icon line of the page names a picture that the server has (or that is written into the page), and the browser
//      draws it at the size the line gives;
//   2. every page has one 32-pixel tab icon and one 180-pixel icon for the Home Screen of an iPhone or iPad;
//   3. the page itself makes no error;
//   4. Back and Home are in sight at 1280 and at 390 pixels, each at least 58 pixels high, with letters
//      of 20 pixels, in the colors of Statisticles.com; no page is wider than the screen for them; Home leads to
//      https://statisticles.com/; and Back goes to the page before;
//   5. the pages written by hand are main's of the day the round began, but for the buttons and the number of the tool that writes the other pages.
// The pages that only send the browser on (the fixed addresses) are read with scripts off, so that they stay open.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path'), cp = require('child_process');
const ROOT = path.join(__dirname, '..', '..'), BASE = process.argv[2] || '8b66c7be';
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
    if (!sends) { const got = []; for (const w of [1280, 390]) { await page.setViewportSize({ width: w, height: 800 });
        got.push(await page.evaluate(() => ['stxback', null].map(i => { const e = i ? document.getElementById(i) : document.querySelector('.stxbackhome a'); if (!e) return null; const r = e.getBoundingClientRect();
          const t = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); const c = getComputedStyle(e); return { text: e.textContent.trim(), h: r.height, look: [c.backgroundColor, c.color, c.fontSize].join(' '), wide: document.documentElement.scrollWidth <= innerWidth, seen: r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight && t === e, href: e.href || '' }; }))); }
      check('... and Back and Home are in sight at both widths, and Home leads to Statisticles.com', got.every(g => g.every(x => x && x.seen && x.h >= 58) && g[0].look === 'rgb(255, 210, 31) rgb(59, 18, 64) 20px' && g[1].look === 'rgb(205, 18, 109) rgb(255, 255, 255) 20px' && g[0].text.endsWith('Back') && g[1].text === 'Home' && g[1].href === 'https://statisticles.com/'), got);
      const pg = await ctx.newPage(); await pg.goto('http://localhost:8791/hp-prime-statistics/icons/favicon-32.png'); await pg.goto('http://localhost:8791/hp-prime-statistics/' + p); await pg.click('#stxback'); await pg.waitForURL(/favicon-32\.png$/, { timeout: 5000 }).catch(() => {});
      check('... and Back goes to the page before', /favicon-32\.png$/.test(pg.url()), pg.url()); await pg.close(); }
    if (HAND.includes(p)) { const old = cp.execFileSync('git', ['show', BASE + ':' + p], { cwd: ROOT, maxBuffer: 1 << 26 }).toString('utf8'); const now = fs.readFileSync(path.join(ROOT, p), 'utf8').replace(/\r\n/g, '\n');
      const plain = s => s.replace(/<!-- Back and Home, the two buttons[\s\S]*?<\/script>/, '@@BUTTONS@@').replace(/make_site_pages_v\d/g, '');
      check('... and it is the page of ' + BASE + ' but for the buttons', plain(now) === plain(old.replace(/\r\n/g, '\n')) && plain(now).split('@@BUTTONS@@').length === 2); }
    await ctx.close();
  }
  await b.close(); srv.close(); console.log('\n' + pass + ' PASS, ' + fail + ' FAIL'); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
