// pack_index_test.js -- round 89 (15 Dec 2026): starter-pack/index.html, the fixed address of the newest starter pack, in
// Chromium (Playwright).  The page is served the way GitHub Pages serves the repository's folder, by a small local
// server, and the test asks three things: that opening the folder's address downloads the pack that starter-pack/
// holds, by itself, with nothing clicked; that the file downloaded is that pack, byte for byte; and that the page's link
// to the pack and its link to the Prime Loader are there for a browser that does not follow the refresh.
//     node verify/round89/pack_index_test.js        from the repository's root
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const DIR = path.join(ROOT, 'starter-pack');
const packs = fs.readdirSync(DIR).filter(f => /^HP_Prime_Statistics_Starter_Pack_v\d+\.zip$/.test(f));
let pass = 0, fail = 0;
function check(name, ok, extra) {
  if (ok) { pass++; console.log('PASS ' + name); } else { fail++; console.log('FAIL ' + name + (extra ? '  ' + extra : '')); }
}
(async () => {
  check('starter-pack/ holds one pack (' + packs.join(', ') + ')', packs.length === 1);
  const server = http.createServer((req, res) => {
    // /hp-prime-statistics/starter-pack/ as GitHub Pages has it: a folder's address serves its index.html
    let u = decodeURIComponent(req.url.split('?')[0]).replace(/^\/hp-prime-statistics\/starter-pack\//, '/');
    if (u === '/') u = '/index.html';
    const f = path.join(DIR, u);
    if (!f.startsWith(DIR) || !fs.existsSync(f)) { res.writeHead(404); res.end('not found'); return; }
    res.writeHead(200, { 'Content-Type': f.endsWith('.zip') ? 'application/zip' : 'text/html; charset=utf-8' });
    fs.createReadStream(f).pipe(res);
  });
  await new Promise(r => server.listen(8789, r));
  const browser = await chromium.launch();
  try {
    const ctx = await browser.newContext({ acceptDownloads: true });
    const page = await ctx.newPage();
    const dl = page.waitForEvent('download', { timeout: 20000 }).catch(() => null);
    await page.goto('http://127.0.0.1:8789/hp-prime-statistics/starter-pack/').catch(() => null);
    const d = await dl;
    check('the folder\'s address downloads a file by itself, with nothing clicked', !!d);
    if (d) {
      const name = d.suggestedFilename();
      check('the file is ' + packs[0], name === packs[0], name);
      const p = await d.path();
      const same = p && Buffer.compare(fs.readFileSync(p), fs.readFileSync(path.join(DIR, packs[0]))) === 0;
      check('it is the pack in starter-pack/, byte for byte', same);
    }
    const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
    const p2 = await (await browser.newContext({ javaScriptEnabled: false })).newPage();
    await p2.setContent(html.replace(/<meta http-equiv="refresh"[^>]*>/, ''));
    const links = await p2.$$eval('a', as => as.map(a => [a.textContent.trim(), a.getAttribute('href')]));
    check('without the refresh, the page links the pack by its name and the Prime Loader by its folder',
          links.some(([t, h]) => t === packs[0] && h === packs[0]) && links.some(([t, h]) => h === '../prime-loader/'), JSON.stringify(links));
    const text = await p2.textContent('body');
    check('the page says what will happen in a sentence, and where the steps are', /should start by itself/.test(text) && /READ_ME_FIRST\.txt/.test(text), text);
  } finally {
    await browser.close(); server.close();
  }
  console.log('\n' + pass + ' PASS, ' + fail + ' FAIL');
  process.exit(fail ? 1 : 0);
})();
