// pages_walk.js -- the same walk through a lab web page as it was and as it is, compared step for step (round 102).
//   node verify/round102/pages_walk.js                      all 17 pages, 1280 px and 375 px wide: one line each
//   node verify/round102/pages_walk.js REL [WIDTH] [BEFORE] one page, in full; BEFORE is a commit (266ae8e by default,
//                                                           main before pull request #120)
// The walk does not know what a page is for.  It opens the page, puts every <select> through its options, then
// presses every visible <button> in page order, twice round.  After each step it records the visible text, a hash
// of each canvas, and the texts the canvases drew.  Math.random is seeded, so both versions draw the same numbers.
// The page as it is now is walked twice: a step that differs between those two walks is not repeatable (timing or
// the clock), and its pictures are not compared.  It reports
//   - console errors and exceptions, before and now;
//   - steps where the lines of visible text or the canvas texts differ (those are the changed words);
//   - steps where a canvas picture differs although no text of that step does;
//   - canvas texts that run past an edge or are squeezed, and element texts cut off in their boxes, and whether
//     that is so only now;
//   - how far the page is wider than its window.
// WHAT THIS DOES NOT SHOW: that a page is right.  It types nothing into a box and moves no slider; it shows that
// the two versions behave alike under the same presses.
const kit = require('./pages_kit.js'); const cp = require('child_process'); const path = require('path');
const MAX_STEPS = 140; const SEED = 7;

async function walk(browser, rel, which, width) {
  const s = await kit.open(browser, rel, { which, seed: SEED, width, height: width < 600 ? 800 : 900 }); const page = s.page; const steps = [];
  const take = async label => { const settled = await kit.settle(page, 300, 12000); const sn = await kit.snap(page); steps.push({ label, settled, ...sn }); };
  await take('opened');
  const selects = await page.locator('select').count();
  for (let i = 0; i < selects && steps.length < MAX_STEPS; i++) { const sel = page.locator('select').nth(i); if (!(await sel.isVisible())) continue;
    const opts = await sel.locator('option').evaluateAll(o => o.map(x => x.value)); const id = await sel.getAttribute('id');
    for (const v of opts) { try { await sel.selectOption(v, { timeout: 3000 }); await take('select ' + (id || i) + ' = ' + v); } catch (e) { steps.push({ label: 'select ' + (id || i) + ' = ' + v, failed: String(e.message).slice(0, 120) }); } }
    try { await sel.selectOption(opts[0], { timeout: 3000 }); await kit.settle(page, 200, 5000); await page.evaluate(() => { window.__drawn.length = 0; }); } catch (e) {} }
  for (let round = 1; round <= 2; round++) {
    const n = await page.locator('button').count();
    for (let i = 0; i < n && steps.length < MAX_STEPS; i++) { const b = page.locator('button').nth(i);
      let name = ''; try { name = ((await b.innerText({ timeout: 1000 })) || (await b.getAttribute('aria-label')) || (await b.getAttribute('id')) || '').trim().replace(/\s+/g, ' ').slice(0, 30); } catch (e) {}
      const label = 'round ' + round + ', button ' + i + ' "' + name + '"';
      try { if (!(await b.isVisible()) || !(await b.isEnabled())) { steps.push({ label, skipped: true }); continue; }
        await b.click({ timeout: 3000 }); await take(label); } catch (e) { steps.push({ label, failed: String(e.message).split('\n')[0].slice(0, 120) }); } } }
  const errors = s.errors.slice(); await s.ctx.close(); return { steps, errors };
}

async function one(rel, width, before) {
  const b = await kit.launch(); const O = await walk(b, rel, before, width); const N = await walk(b, rel, 'new', width); const N2 = await walk(b, rel, 'new', width); await b.close();
  const lines = t => new Set((t || '').split('\n').map(x => x.trim()).filter(Boolean));
  const R = { rel, width, steps: N.steps.length, errNow: N.errors, errBefore: O.errors, failed: [], unsettled: [], mismatch: [], notRepeatable: [], textNow: {}, textBefore: {}, picture: [], bad: {}, badBefore: {}, cut: {}, cutBefore: {}, wideNow: 0, wideBefore: 0 };
  const add = (o, k, i) => { (o[k] = o[k] || []).push(i); };
  for (let i = 0; i < Math.max(N.steps.length, O.steps.length); i++) { const n = N.steps[i], o = O.steps[i], n2 = N2.steps[i];
    if (!n || !o || n.label !== o.label || !!n.text !== !!o.text) { R.mismatch.push(i + ': now ' + (n && n.label + (n.failed ? ' FAILED' : '')) + ' / before ' + (o && o.label + (o.failed ? ' FAILED' : ''))); continue; }
    if (n.failed) R.failed.push(n.label + ': ' + n.failed);
    if (n.text === undefined) continue;
    if (!n.settled) R.unsettled.push(n.label);
    const same2 = n2 && n2.text === n.text && n2.canvases && n2.canvases.every((c, k) => n.canvases[k] && n.canvases[k].hash === c.hash);
    if (!same2) R.notRepeatable.push(i + ' ' + n.label);
    const ln = lines(n.text), lo = lines(o.text); let textDiff = false;
    for (const x of ln) if (!lo.has(x)) { add(R.textNow, x, i); textDiff = true; }
    for (const x of lo) if (!ln.has(x)) { add(R.textBefore, x, i); textDiff = true; }
    const tn = new Set(n.drawn.filter(d => d.t !== undefined).map(d => d.c + ': ' + d.t)), to = new Set(o.drawn.filter(d => d.t !== undefined).map(d => d.c + ': ' + d.t));
    for (const x of tn) if (!to.has(x)) { add(R.textNow, '[canvas] ' + x, i); textDiff = true; }
    for (const x of to) if (!tn.has(x)) { add(R.textBefore, '[canvas] ' + x, i); textDiff = true; }
    const pic = n.canvases.filter((c, k) => !o.canvases[k] || o.canvases[k].hash !== c.hash).map(c => c.id);
    if (pic.length && !textDiff && same2) R.picture.push(i + ' ' + n.label + ': ' + pic.join(', '));
    const ob = new Set(o.bad.map(x => x.canvas + '|' + x.text));
    for (const x of n.bad) { const k = x.canvas + ' "' + x.text + '": ' + x.why; add(R.bad, k, i); if (ob.has(x.canvas + '|' + x.text)) R.badBefore[k] = true; }
    const oc = new Set(o.overflow.map(x => x.el));
    for (const x of n.overflow) { const k = x.el + ' "' + x.text.slice(0, 50) + '" (' + x.scrollWidth + ' px of text in ' + x.clientWidth + ')'; add(R.cut, k, i); if (oc.has(x.el)) R.cutBefore[k] = true; }
    R.wideNow = Math.max(R.wideNow, n.sideways); R.wideBefore = Math.max(R.wideBefore, o.sideways);
  }
  return R;
}

function show(R) {
  const steps = a => '   [steps ' + (a.length > 6 ? a.slice(0, 6).join(',') + ',...' : a.join(',')) + ']';
  const sec = (title, arr) => console.log(title + ': ' + (arr.length ? '\n  ' + arr.join('\n  ') : 'none'));
  console.log('== ' + R.rel + ', ' + R.width + ' px wide, ' + R.steps + ' steps');
  sec('console errors now', R.errNow); sec('console errors before', R.errBefore); sec('steps that failed', R.failed); sec('steps that never settled', R.unsettled);
  sec('steps that do not line up', R.mismatch); sec('steps not repeatable (two walks of the page as it is now differ)', R.notRepeatable);
  sec('text only now', Object.keys(R.textNow).map(k => k + steps(R.textNow[k]))); sec('text only before', Object.keys(R.textBefore).map(k => k + steps(R.textBefore[k])));
  sec('a canvas picture differs though no text of the step does', R.picture);
  sec('canvas text cut off or squeezed', Object.keys(R.bad).map(k => k + (R.badBefore[k] ? '   (before too)' : '   (ONLY NOW)')));
  sec('element text cut off in its box', Object.keys(R.cut).map(k => k + (R.cutBefore[k] ? '   (before too)' : '   (ONLY NOW)')));
  console.log('wider than the window: ' + R.wideNow + ' px now, ' + R.wideBefore + ' px before');
}

async function all(before) {
  const jobs = []; for (const rel of kit.pages()) for (const width of [1280, 375]) jobs.push({ rel, width });
  const out = new Array(jobs.length); let next = 0;
  const worker = async () => { while (next < jobs.length) { const k = next++; const j = jobs[k];
    out[k] = await new Promise(res => cp.execFile(process.execPath, [__filename, j.rel, String(j.width), before, '--json'], { maxBuffer: 1 << 26 }, (e, so, se) => { try { res(JSON.parse(so)); } catch (x) { res({ rel: j.rel, width: j.width, crashed: String(e || se || x).slice(0, 200) }); } })); } };
  await Promise.all(Array.from({ length: 6 }, worker));
  console.log('Each lab page walked as it is now and as it was at ' + before + ', seed ' + SEED + '. Columns: steps; console errors now/before; steps failed; steps not');
  console.log('repeatable; steps where a picture differs with no text changed; canvas texts cut off only now/in all; element texts cut off only');
  console.log('now/in all; lines of text that differ; px wider than the window now/before.\n');
  console.log('page'.padEnd(36) + 'width steps  errors  failed  unrep.  picture  canvas-cut  box-cut  text-lines  too-wide');
  let dirty = 0;
  for (const R of out) { const name = R.rel.replace('math-theory-claude/', '').replace('cipherlab/', '').replace('_Claude_web.html', '').replace('index.html', 'CipherLab5 (index)');
    if (R.crashed) { dirty++; console.log(name.padEnd(36) + String(R.width).padStart(5) + '  CRASHED ' + R.crashed); continue; }
    const badNow = Object.keys(R.bad).filter(k => !R.badBefore[k]).length, cutNow = Object.keys(R.cut).filter(k => !R.cutBefore[k]).length;
    if (R.errNow.length || R.failed.length || R.mismatch.length || R.picture.length || badNow || cutNow || R.wideNow > R.wideBefore) dirty++;
    console.log(name.padEnd(36) + String(R.width).padStart(5) + String(R.steps).padStart(6) + ('  ' + R.errNow.length + '/' + R.errBefore.length).padEnd(9) + String(R.failed.length + R.mismatch.length).padStart(5) + String(R.notRepeatable.length).padStart(8) + String(R.picture.length).padStart(9)
      + ('     ' + badNow + '/' + Object.keys(R.bad).length).padEnd(13) + ('  ' + cutNow + '/' + Object.keys(R.cut).length).padEnd(9) + String(Object.keys(R.textNow).length).padStart(8) + ('      ' + R.wideNow + '/' + R.wideBefore)); }
  console.log('\n' + (out.length - dirty) + ' of ' + out.length + ' walks: no error, no step out of line, no picture that differs without a changed word, nothing cut off that was not before.');
  process.exit(dirty ? 1 : 0);
}

(async () => {
  const a = process.argv.slice(2).filter(x => x !== '--json'); const json = process.argv.includes('--json');
  if (!a.length || !a[0].endsWith('.html')) return all(a[0] || kit.OLD);
  const R = await one(a[0], +(a[1] || 1280), a[2] || kit.OLD);
  if (json) console.log(JSON.stringify(R)); else show(R);
})().catch(e => { console.error('pages_walk failed:', e); process.exit(2); });
