// pages_axe.js [WHICH] -- axe-core's automated accessibility rules on the 17 lab web pages (round 102).
//   node verify/round102/pages_axe.js            (needs Playwright and axe-core, as tools/pages_a11y_v1.js does)
// For each page, in the light and the dark colors, as opened and again with every fold (<details>) opened:
//   1. axe-core's rules for WCAG 2.0 and 2.1, levels A and AA.  Each rule broken is listed with the number of
//      elements, the first of them and axe's reason.  What axe cannot decide by itself is listed for a person.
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
      for (const state of ['as opened', 'every fold opened']) {
        if (state !== 'as opened') { const n = await s.page.evaluate(() => { const d = [...document.querySelectorAll('details:not([open])')]; d.forEach(x => { x.open = true; }); return d.length; }); if (!n) continue; await kit.settle(s.page, 300, 8000); }
        const r = await s.page.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations', 'incomplete'] }));
        runs++; if (!r.violations.length) clean++;
        console.log('   ' + scheme + ', ' + state + ': ' + (r.violations.length ? r.violations.length + ' RULES BROKEN' : 'no rule broken') + ' (' + r.passes.length + ' rules passed)');
        for (const v of r.violations) { tally[v.id] = (tally[v.id] || 0) + v.nodes.length; console.log('      ' + v.id + ' x' + v.nodes.length + ': ' + v.nodes.slice(0, 3).map(n => n.target.join(' ')).join(' | ') + '  -- ' + ((v.nodes[0].any[0] || v.nodes[0].all[0] || v.nodes[0].none[0] || {}).message || v.help).slice(0, 220)); }
        if (r.incomplete.length) console.log('      for a person to read: ' + r.incomplete.map(v => v.id + ' x' + v.nodes.length).join('; '));
      }
      if (scheme === 'light') { const hs = await s.page.evaluate(() => [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => h.getBoundingClientRect().height > 0).map(h => +h.tagName[1]));
        const ok = hs.every((l, i) => i === 0 ? l === 1 : l <= hs[i - 1] + 1); console.log('   headings: ' + (ok ? 'no level is skipped' : 'A LEVEL IS SKIPPED') + ' (' + hs.join('') + ')'); }
      await s.ctx.close(); } }
  console.log('\n' + clean + ' of ' + runs + ' runs broke no rule.' + (Object.keys(tally).length ? '  Elements by rule: ' + Object.keys(tally).map(k => k + ' ' + tally[k]).join(', ') : ''));
  await b.close(); process.exit(clean === runs ? 0 : 1);
})().catch(e => { console.error(e); process.exit(2); });
