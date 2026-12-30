// loaders_from_folder.js -- (29 Dec 2026, round 147) the bundle's two pages, opened from the unzipped folder (file://) with no
// internet, doing their work.   node verify/round147/loaders_from_folder.js FOLDER REPOSITORY [PART]
//   PART is vc, cable or data; without it all three run, one after the other
//   1. Prime Loader, the Virtual Calculator: all the programs go into a stand-in for the calculator's folder, and each file
//      there is the bundle's own, byte for byte; then the Math Labs and Sudoku
//   2. Prime Loader, a real HP Prime: GaltonBoard goes to the pretend calculator of prime-loader/usb/tests (not a real one;
//      a whole Sample goes the same way, and prime-loader/tests sends each of them)
//   3. Data Loader: its example gives M1.hpmat
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const DIR = path.resolve(process.argv[2]), REPO = path.resolve(process.argv[3]), hp = path.join(DIR, 'HP Prime'), at = f => 'file:///' + path.join(hp, f).replace(/\\/g, '/');
const PART = process.argv[4], on = x => !PART || PART === x;
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
let pass = 0, fail = 0;
const check = (n, ok, d) => { ok ? pass++ : fail++; console.log(ok ? 'PASS' : 'FAIL', n, ok || d === undefined ? '' : JSON.stringify(d).slice(0, 900)); };
// a folder in memory with the few methods of a FileSystemDirectoryHandle that the page uses
const FOLDER = () => {
  const NF = () => { throw new DOMException('not found', 'NotFoundError'); };
  const file = name => ({ kind: 'file', name, data: new Uint8Array(0), async getFile() { return new File([this.data], name); }, async createWritable() { const parts = [], me = this; return { async write(x) { parts.push(x); }, async close() { me.data = new Uint8Array(await new Blob(parts).arrayBuffer()); }, async abort() {} }; }, async queryPermission() { return 'granted'; }, async requestPermission() { return 'granted'; }, async isSameEntry(o) { return o === this; } });
  const dir = name => ({ kind: 'directory', name, kids: new Map(),
    async getDirectoryHandle(n, o) { let k = this.kids.get(n); if (!k) { if (!(o && o.create)) NF(); this.kids.set(n, k = dir(n)); } return k; },
    async getFileHandle(n, o) { let k = this.kids.get(n); if (!k) { if (!(o && o.create)) NF(); this.kids.set(n, k = file(n)); } return k; },
    async removeEntry(n) { if (!this.kids.delete(n)) NF(); }, async *entries() { yield* [...this.kids]; }, async *values() { yield* [...this.kids.values()]; }, async *keys() { yield* [...this.kids.keys()]; }, [Symbol.asyncIterator]() { return this.entries(); },
    async queryPermission() { return 'granted'; }, async requestPermission() { return 'granted'; }, async isSameEntry(o) { return o === this; }, async resolve() { return null; } });
  const top = window.__top = dir('HP Prime'), calc = dir('Calculators'), prime = window.__prime0 = dir('Prime'); top.kids.set('Calculators', calc); calc.kids.set('Prime', prime);
  const put = IDBObjectStore.prototype.put; IDBObjectStore.prototype.put = function (v, k) { return put.call(this, v && v.kids ? { name: v.name } : v, k); };
  window.showDirectoryPicker = async () => { window.__picks = (window.__picks || 0) + 1; return top; };
};
(async () => {
  const b = await chromium.launch(), UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36';
  const open = async (f, init) => { const c = await b.newContext({ userAgent: UA, acceptDownloads: true }); await c.setOffline(true); const p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(String(e))); if (init) await p.addInitScript(init); await p.goto(at(f)); return p; };
  const inFolder = p => p.evaluate(async () => { const o = {}; for (const [n, f] of window.__prime0.kids) if (f.kind === 'file') o[n] = [...new Uint8Array(await crypto.subtle.digest('SHA-256', f.data))].map(x => x.toString(16).padStart(2, '0')).join(''); return o; });
  const same = (got, folder) => { const want = fs.readdirSync(path.join(hp, folder)); return want.filter(f => got[f] !== sha(fs.readFileSync(path.join(hp, folder, f)))); };

  let p, got;
  if (on('vc')) {
  p = await open('Prime Loader.html', FOLDER); await p.click('#load'); await p.waitForFunction(() => window.__prime0.kids.size >= 71 && !document.getElementById('load').disabled, null, { timeout: 60000 }).catch(() => {}); await p.waitForTimeout(1500);
  got = await inFolder(p); const n1 = Object.keys(got).filter(f => /\.hpprgm$/.test(f)).length;
  check('from the folder, "Load onto the Virtual Calculator" puts all 71 programs in, each the bundle\'s own file byte for byte', n1 === 71 && !same(got, 'Copy these into Prime').length && !p.errs.length, [n1, same(got, 'Copy these into Prime').slice(0, 3), p.errs]);
  await p.evaluate(() => { document.querySelectorAll('details').forEach(d => { d.open = true; }); for (const x of document.querySelectorAll('label')) if (/^\s*Add the 12 Math Labs|Sudoku/.test(x.textContent)) { const i = x.querySelector('input') || document.getElementById(x.htmlFor); if (i && !i.checked) i.click(); } });
  await p.click('#load'); await p.waitForFunction(() => window.__prime0.kids.size >= 84 && !document.getElementById('load').disabled, null, { timeout: 60000 }).catch(() => {}); await p.waitForTimeout(1500); got = await inFolder(p);
  check('then the 12 Math Labs and Sudoku, the bundle\'s own files too', !same(got, 'Math Labs (optional)').length && got['Sudoku_beta_ver03.hpprgm'] === sha(fs.readFileSync(path.join(hp, 'Just for fun (optional)', 'Sudoku_beta_ver03.hpprgm'))) && !p.errs.length, [Object.keys(got).length, same(got, 'Math Labs (optional)').slice(0, 3), p.errs]); await p.context().close(); }

  if (on('cable')) {
  p = await open('Prime Loader.html', { content: fs.readFileSync(path.join(REPO, 'prime-loader', 'usb', 'tests', 'mock_prime_v3c.js'), 'utf8') + '\n;MockPrime.install({});\n' });
  await p.check('#t_real'); await p.evaluate(() => { document.querySelectorAll('details').forEach(d => { d.open = true; }); document.getElementById('w_pick').click(); const i = document.getElementById('p_GaltonBoard'); if (!i.checked) i.click();
    const load = PrimeUSB.load; PrimeUSB.load = (l, pr, ui, x) => load(l, pr, ui, Object.assign({ lull: 0 }, x || {})); });
  await p.click('#usbsend'); await p.waitForFunction(() => !usbBusy && (!document.getElementById('usbdone').hidden || !document.getElementById('usbfail').hidden), null, { timeout: 120000 });
  const u = await p.evaluate(() => ({ done: !document.getElementById('usbdone').hidden, names: window.__prime.arrived.map(a => a.name) }));
  check('from the folder, "Send to the calculator" sends GaltonBoard to the pretend calculator, which keeps it', u.done && u.names.length === 1 && /^GaltonBoard/.test(u.names[0]) && !p.errs.length, [u, p.errs]); await p.context().close(); }

  if (on('data')) {
  p = await open('Data Loader.html'); await p.click('#example'); await p.waitForTimeout(700); const [d] = await Promise.all([p.waitForEvent('download', { timeout: 20000 }), p.click('button:has-text("Download M1.hpmat")')]);
  const m = fs.readFileSync(await d.path()); check('from the folder, the Data Loader makes M1.hpmat from its example (' + m.length + ' bytes), a matrix of ' + m.readUInt32LE(8) + ' rows and ' + m.readUInt32LE(12) + ' columns', d.suggestedFilename() === 'M1.hpmat' && m.length === 16 + 8 * m.readUInt32LE(8) * m.readUInt32LE(12) && !p.errs.length, [d.suggestedFilename(), p.errs]); }
  console.log('\n' + pass + ' PASS, ' + fail + ' FAIL'); await b.close(); process.exit(fail ? 1 : 0);
})();
