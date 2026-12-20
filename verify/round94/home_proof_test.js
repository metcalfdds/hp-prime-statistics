// home_proof_test.js PROOF.html LOADER.html OUTDIR -- Claude's checks of ChatGPT's home-page proof (19 Dec 2026).
// It opens the proof in headless Chromium and runs the sweep's acceptance list; nothing here is published anywhere.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [PROOF, LOADER, OUT] = process.argv.slice(2);
let pass = 0, fail = 0;
const check = (name, ok, detail) => { ok ? pass++ : fail++; console.log((ok ? 'PASS ' : 'FAIL ') + name + (ok || detail === undefined ? '' : '   ' + JSON.stringify(detail).slice(0, 700))); };
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
  const page = await ctx.newPage();
  const errs = [], reqs = [];
  page.on('pageerror', e => errs.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  page.on('request', r => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:')) reqs.push(r.url()); });
  await page.goto('file://' + PROOF);
  await page.waitForTimeout(500);
  check('T1  the proof opens with no script error and asks the network for nothing (fonts and pictures are inside it)', errs.length === 0 && reqs.length === 0, { errs, reqs: reqs.slice(0, 5) });

  // ---- the catalog against the Prime Loader's own
  const cat = await page.evaluate(() => JSON.parse(document.getElementById('catalog').textContent));
  const L = fs.readFileSync(LOADER, 'utf8'), CAT = JSON.parse(L.match(/^const CAT = (.*);$/m)[1]);
  const groups = CAT.groups.map(g => g.programs.slice().sort());
  const stats = cat.filter(r => r.samples && r.samples.length), other = cat.filter(r => !(r.samples && r.samples.length));
  const bySample = n => stats.filter(r => r.samples.includes(n)).map(r => r.name).sort();
  const sameGroups = groups.every((g, i) => JSON.stringify(g) === JSON.stringify(bySample(i + 1)));
  check('T2  the proof lists the Loader\'s ' + Object.keys(CAT.programs).length + ' programs (it has ' + stats.length + ' with a Sample, ' + other.length + ' without), and each of the nine Samples holds the programs that ' + CAT.loader + ' sends in it',
        stats.length === 64 && new Set(stats.map(r => r.name)).size === 64 && stats.every(r => r.name in CAT.programs) && groups.length === 9 && sameGroups,
        groups.map((g, i) => [i + 1, g.filter(n => !bySample(i + 1).includes(n)), bySample(i + 1).filter(n => !g.includes(n))]).filter(x => x[1].length || x[2].length));
  const vol = k => cat.filter(r => r.volume === k);
  console.log('     volumes in the proof\'s catalog: I ' + vol('1').length + ', II ' + vol('2').length + ', III ' + vol('3').length + ', IV ' + vol('4').length + '; entries without a Sample: ' + other.map(r => r.name).join(', '));

  // ---- the finder
  const search = async q => { await page.fill('#query', q); await page.click('#finder button[type=submit]'); await page.waitForTimeout(150);
    return { count: await page.textContent('#count'), cards: await page.$$eval('#matches .result', a => a.map(c => ({ name: c.querySelector('h3').textContent, topic: c.querySelector('p').textContent, sample: c.querySelector('small').textContent }))) }; };
  let r = await search('confidence intervals');
  check('T3  "confidence intervals" finds CICatcher first, in Volume I, Sample 2, with a sentence on what the student will see', r.cards.length >= 1 && r.cards[0].name === 'CICatcher' && r.cards[0].sample === 'Volume I · Sample 2' && /confidence intervals contain the true mean/.test(r.cards[0].topic), r);
  check('T3b the results show, with the heading focused, and the count is said in a status line', await page.isVisible('#programs') && await page.evaluate(() => document.activeElement.id) === 'results-title' && /matching “confidence intervals”/.test(r.count), r.count);
  r = await search('FishLab');   check('T4  FishLab: Volume I, Sample 1', r.cards[0] && r.cards[0].name === 'FishLab' && r.cards[0].sample === 'Volume I · Sample 1', r.cards.slice(0, 2));
  r = await search('ChiTable');  check('T4b ChiTable: Volume I, Sample 3', r.cards[0] && r.cards[0].name === 'ChiTable' && r.cards[0].sample === 'Volume I · Sample 3', r.cards.slice(0, 2));
  r = await search('TestChooser'); check('T4c TestChooser appears once and names Samples 1, 2, 3', r.cards.filter(c => c.name === 'TestChooser').length === 1 && r.cards[0].sample === 'Volume I · Samples 1, 2, 3', r.cards.slice(0, 2));
  r = await search('zzzzqq');    check('T5  an unknown word finds nothing and says what to try next', r.cards.length === 0 && /No programs found\. Try a textbook term/.test(r.count), r.count);
  await page.click('#clear');
  const counts = {};
  for (const v of ['1', '2', '3', '4']) { await page.selectOption('#volume', v); await page.waitForTimeout(100); counts[v] = await page.$$eval('#matches .result', a => a.map(c => [c.querySelector('h3').textContent, c.querySelector('small').textContent])); }
  const samp = (v, n) => (counts[v].find(c => c[0] === n) || [])[1];
  check('T6  Browse By Book: I ' + counts['1'].length + ', II ' + counts['2'].length + ', III ' + counts['3'].length + ', IV ' + counts['4'].length + ' (the sweep asks for 27, 12, 17 and 8 statistics programs); FDAES Sample 6, FinanceLab 7, EpiStats 9',
        counts['1'].length === 27 && counts['2'].length === 12 && counts['3'].length === 17 && counts['4'].filter(c => /Sample/.test(c[1])).length === 8 &&
        samp('3', 'FDAES') === 'Volume III · Sample 6' && samp('3', 'FinanceLab') === 'Volume III · Sample 7' && samp('4', 'EpiStats') === 'Volume IV · Sample 9', [samp('3', 'FDAES'), samp('3', 'FinanceLab'), samp('4', 'EpiStats'), counts['4'].length]);
  const alpha = counts['1'].map(c => c[0]);
  check('T6b Volume I\'s 27 entries are in alphabetical order', JSON.stringify(alpha) === JSON.stringify(alpha.slice().sort((a, b) => a.localeCompare(b))), alpha);

  // ---- the four book cards
  const books = await page.$$eval('.book', a => a.map(b => [b.querySelector('small').textContent, b.querySelector('h3').textContent, (b.querySelector('p em') || {}).textContent || '']));
  check('T7  four book cards in the order and with the names of BUS section 6', JSON.stringify(books.map(b => b.slice(0, 2))) === JSON.stringify([['Volume I', 'Statisticles'], ['Volume II', 'Research Methods Statisticles'], ['Volume III', 'Applied Statisticles'], ['Volume IV', 'Advanced Statisticles & Programming In PPL For The HP Prime']]) && /Forensic Science, Business, And Finance/.test(books[2][2]), books);
  await page.click('.book[data-volume="2"]'); await page.waitForTimeout(150);
  check('T7b a click on the Volume II card shows its 12 programs and does not leave the page', (await page.$$eval('#matches .result', a => a.length)) === 12 && page.url().startsWith('file:') && /in Volume II\./.test(await page.textContent('#count')), await page.textContent('#count'));

  // ---- the first activity
  await page.click('#try-first'); await page.waitForTimeout(150);
  const lesson = await page.textContent('#first-program');
  check('T8  Try My First Program opens the GaltonBoard activity on the page: a prediction first, Shift then 1, highlight and Run (no tap on the name), hold the funnel',
        await page.isVisible('#first-program') && /make a prediction/.test(lesson) && /Press Shift, then 1\. Highlight GaltonBoard and tap Run\. Hold down the funnel/.test(lesson.replace(/\s+/g, ' ')) && /GaltonBoard is in Sample 1/.test(lesson), lesson.slice(0, 300));
  await page.click('#hide-lesson');
  check('T8b Close hides it and gives the focus back to the button', !(await page.isVisible('#first-program')) && await page.evaluate(() => document.activeElement.id) === 'try-first');

  // ---- house style: every word of a title or heading begins with a capital
  const heads = await page.evaluate(() => [document.title].concat(Array.from(document.querySelectorAll('h1,h2,h3,h4,figcaption,nav a,label,.book small')).map(e => e.innerText.replace(/\s+/g, ' ').trim())));
  await page.fill('#query', 'anova'); await page.click('#finder button[type=submit]');
  const lower = heads.filter(h => h.split(/[\s]+/).some(w => /^[a-z]/.test(w.replace(/^[^A-Za-z0-9]+/, '')) && !/^(iOS)$/.test(w)));
  check('T9  house style: every word of the title, the ' + heads.length + ' headings, menu items, labels and captions begins with a capital letter', lower.length === 0, lower);
  const sums = await page.evaluate(() => Array.from(new Set(Array.from(document.querySelectorAll('summary')).map(e => e.innerText.replace(/\s+/g, ' ').trim()))));
  console.log('     the fold-out labels (summary), as they read: ' + JSON.stringify(sums) + ' -- one is in the house style and one is not');
  const nav390 = await (async () => { const p = await (await browser.newContext({ viewport: { width: 390, height: 844 } })).newPage(); await p.goto('file://' + PROOF); await p.waitForTimeout(300);
    return await p.$$eval('nav a', a => a.map(e => [e.innerText.trim(), e.getBoundingClientRect().width > 0])); })();
  console.log('     the menu at 390 px (item, shown): ' + JSON.stringify(nav390));
  const others = await page.evaluate(() => Array.from(document.querySelectorAll('button, a.try, .footerlinks a, .go, option, .text-button')).map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
  console.log('     buttons and links, as they read (not headings; for ChatGPT to judge): ' + JSON.stringify(Array.from(new Set(others))));

  // ---- widths
  for (const w of [320, 390, 560, 1280]) {
    const p = await (await browser.newContext({ viewport: { width: w, height: 800 } })).newPage();
    await p.goto('file://' + PROOF); await p.waitForTimeout(300);
    await p.fill('#query', 'probability'); await p.click('#finder button[type=submit]'); await p.waitForTimeout(200);
    const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
      cut: Array.from(document.querySelectorAll('a,button,h1,h2,h3,label,select,input')).filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.right > document.documentElement.clientWidth + 1 || r.left < -1); }).map(e => e.tagName + ':' + e.innerText.slice(0, 30)) }));
    check('T10 at ' + w + ' px the page does not scroll sideways and no button, link or heading runs off the screen (' + m.sw + ' of ' + m.cw + ')', m.sw <= m.cw && m.cut.length === 0, m);
    await p.evaluate(() => window.scrollTo(0, 0));
    if (w === 390 || w === 1280) { await p.screenshot({ path: path.join(OUT, 'proof_' + w + '_results.png') });
      const q = await (await browser.newContext({ viewport: { width: w, height: w === 390 ? 844 : 720 } })).newPage(); await q.goto('file://' + PROOF); await q.waitForTimeout(300);
      await q.screenshot({ path: path.join(OUT, 'proof_' + w + '_first_screen.png') }); await q.screenshot({ path: path.join(OUT, 'proof_' + w + '_full.png'), fullPage: true }); }
  }

  // ---- keyboard and axe
  const kp = await ctx.newPage(); await kp.goto('file://' + PROOF); await kp.waitForTimeout(300);
  const stops = []; let noMark = [];
  for (let i = 0; i < 40; i++) { await kp.keyboard.press('Tab');
    const s = await kp.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null; const c = getComputedStyle(e); const r = e.getBoundingClientRect();
      return { t: e.tagName + ':' + (e.innerText || e.id || '').replace(/\s+/g, ' ').slice(0, 28), mark: (c.outlineStyle !== 'none' && parseFloat(c.outlineWidth) > 0) || c.boxShadow !== 'none', on: r.width > 0 && r.height > 0 }; });
    if (!s) break; if (stops.length && s.t === stops[0].t) break; stops.push(s); }
  noMark = stops.filter(s => !s.mark || !s.on).map(s => s.t);
  check('T11 the Tab key: ' + stops.length + ' stops, the first is "Skip to content", and each shows a focus mark', stops.length >= 10 && /Skip to content/.test(stops[0].t) && noMark.length === 0, noMark);
  let axeSrc = null; try { axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8'); } catch (e) {}
  if (axeSrc) {
    for (const [state, prep] of [['as opened', async p => {}], ['with results and the activity open', async p => { await p.fill('#query', 'probability'); await p.click('#finder button[type=submit]'); await p.click('#try-first'); }]]) {
      const ap = await ctx.newPage(); await ap.goto('file://' + PROOF); await ap.waitForTimeout(300); await prep(ap); await ap.waitForTimeout(200);
      await ap.evaluate(axeSrc);
      const res = await ap.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } }));
      check('T12 axe, WCAG 2.1 A and AA, ' + state + ': ' + res.violations.length + ' kinds of violation (' + res.passes.length + ' rules passed)', res.violations.length === 0,
            res.violations.map(v => [v.id, v.impact, v.nodes.length, v.nodes.slice(0, 3).map(n => n.target.join(' ') + ' | ' + (n.any[0] ? n.any[0].message : '').slice(0, 120))]));
    }
  } else console.log('     axe-core not found: T12 not run');
  console.log('\n' + pass + ' PASS, ' + fail + ' FAIL');
  await browser.close();
})();
