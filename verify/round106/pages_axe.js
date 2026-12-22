// pages_axe.js [WHICH] -- axe-core's automated accessibility rules on the 17 lab web pages (round 102).
//   node verify/round106/pages_axe.js            (needs Playwright and axe-core, as tools/pages_a11y_v1.js does)
// For each page, in the light and the dark colors: as opened; with every fold (<details>) opened; with something
// wrong typed in every box, so that every message shows; and after every button has been pressed once:
//   1. axe-core's rules for WCAG 2.0 and 2.1, levels A and AA.  Each rule broken is listed with the number of
//      elements, the first of them and axe's reason.  What axe cannot decide by itself is listed for a person.
//      Where axe cannot tell the contrast of some text (it says so even of black words on black), this script works
//      it out from the colours of the text and of what is behind it, and counts it as broken below 4.5 to 1 (3 to 1 for
//      large text).  Text that is given no colour at all, such as the names of LogicLab's 256 squares, is left out.
//   2. Headings: no level is skipped (a best practice, not a rule of WCAG).
// WHAT THIS DOES NOT SHOW: that a screen reader reads the page well, or that a canvas chart can be understood
// without seeing it.  A program finds roughly a third to a half of what WCAG asks for.
const kit = require('./pages_kit.js');
let axePath; try { axePath = require.resolve('axe-core/axe.min.js'); } catch (e) { console.error('axe-core is not installed: npm install axe-core'); process.exit(2); }
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let clean = 0, runs = 0; const tally = {};
  console.log('the pages ' + (which === 'new' ? 'as they are now' : 'at ' + which) + '\n');
  for (const rel of kit.pages()) { console.log('== ' + rel);
    for (const scheme of ['light', 'dark']) { const s = await kit.open(b, rel, { which, seed: 7, colorScheme: scheme }); await kit.settle(s.page, 300, 8000); await s.page.addScriptTag({ path: axePath });
      for (const state of ['as opened', 'every fold opened', 'with wrong entries', 'after every button']) {
        if (state === 'with wrong entries') {                   // something wrong in every box, so that every message shows
          const n = await s.page.evaluate(async () => { const e = [...document.querySelectorAll('input:not([type=range]):not([type=checkbox]),textarea')].filter(x => x.offsetWidth && !x.disabled);
            for (const x of e) { x.focus(); x.value = x.type === 'number' ? '-5' : '?'; for (const t of ['input', 'change']) x.dispatchEvent(new Event(t, { bubbles: true })); x.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); await new Promise(r => setTimeout(r, 30)); } return e.length; });
          if (!n) continue; await kit.settle(s.page, 300, 8000);
        } else if (state === 'after every button') {           // a fresh page, each button pressed once
          await s.page.reload(); await s.page.evaluate(() => document.fonts.ready); await kit.settle(s.page, 300, 8000); await s.page.addScriptTag({ path: axePath });
          await s.page.evaluate(async () => { for (const e of [...document.querySelectorAll('button')]) if (e.isConnected && !e.disabled && e.offsetWidth) { e.click(); await new Promise(r => setTimeout(r, 40)); } for (const d of document.querySelectorAll('details')) d.open = true; }); await kit.settle(s.page, 400, 30000);
        } else if (state !== 'as opened') { const n = await s.page.evaluate(() => { const d = [...document.querySelectorAll('details:not([open])')]; d.forEach(x => { x.open = true; }); return d.length; }); if (!n) continue; await kit.settle(s.page, 300, 8000); }
        const r = await s.page.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations', 'incomplete'] }));
        const unsure = r.incomplete.filter(v => v.id === 'color-contrast').flatMap(v => v.nodes.map(n => n.target[n.target.length - 1]));
        const own = await kit.sums(s.page, unsure);
        const faint = own.filter(x => x[0] !== '?'); if (faint.length) r.violations.push({ id: 'color-contrast', nodes: faint.map(x => ({ target: [x[1]], any: [{ message: 'worked out here: ' + x[0] + ' to 1, ' + x[2] }], all: [], none: [] })) });
        runs++; if (!r.violations.length) clean++;
        console.log('   ' + scheme + ', ' + state + ': ' + (r.violations.length ? r.violations.length + ' RULES BROKEN' : 'no rule broken') + ' (' + r.passes.length + ' rules passed)');
        for (const v of r.violations) { tally[v.id] = (tally[v.id] || 0) + v.nodes.length; console.log('      ' + v.id + ' x' + v.nodes.length + ': ' + v.nodes.slice(0, 3).map(n => n.target.join(' ')).join(' | ') + '  -- ' + ((v.nodes[0].any[0] || v.nodes[0].all[0] || v.nodes[0].none[0] || {}).message || v.help).slice(0, 220)); }
        const ask = r.incomplete.filter(v => v.id !== 'color-contrast').map(v => v.id + ' x' + v.nodes.length).concat(own.some(x => x[0] === '?') ? ['text on a picture x' + own.filter(x => x[0] === '?').length] : []);
        if (ask.length) console.log('      for a person to read: ' + ask.join('; '));
      }
      if (scheme === 'light') { const hs = await s.page.evaluate(() => [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => h.getBoundingClientRect().height > 0).map(h => +(h.getAttribute('aria-level') || h.tagName[1])));
        const ok = hs.every((l, i) => i === 0 ? l === 1 : l <= hs[i - 1] + 1); console.log('   headings: ' + (ok ? 'no level is skipped' : 'A LEVEL IS SKIPPED') + ' (' + hs.join('') + ')'); }
      await s.ctx.close(); } }
  console.log('\n' + clean + ' of ' + runs + ' runs broke no rule.' + (Object.keys(tally).length ? '  Elements by rule: ' + Object.keys(tally).map(k => k + ' ' + tally[k]).join(', ') : ''));
  await b.close(); process.exit(clean === runs ? 0 : 1);
})().catch(e => { console.error(e); process.exit(2); });
