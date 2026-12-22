// pages_pressed.js [WHICH] -- does a button that is switched on look different from its neighbours that are off?
//
//   node verify/round106/pages_pressed.js            the pages in the working tree
//   node verify/round106/pages_pressed.js e56cb61    the pages of a commit
//
// A chosen button carries aria-pressed="true" (or, on the CipherLab pages, the class "on"), which a screen reader
// speaks; a reader who looks must be able to see it too.  Every button of a group is pressed in turn, and the look of
// the one that is on (its fill, letters, border, outline, shadow and weight) is compared with one that is off.
const kit = require('./pages_kit.js');
(async () => {
  const which = process.argv[2] || 'new'; const b = await kit.launch(); let bad = 0, groups = 0;
  console.log('Pages ' + (which === 'new' ? 'in the working tree' : 'of ' + which) + ', light and dark colours.');
  for (const rel of kit.pages()) for (const colorScheme of ['light', 'dark']) {
    const name = (rel.endsWith('index.html') ? 'CipherLab5 (index)' : rel.split('/')[1].replace('_Claude_web.html', '')).padEnd(20) + colorScheme.padEnd(7);
    const s = await kit.open(b, rel, { which, seed: 7, colorScheme }); await kit.settle(s.page);
    const r = await s.page.evaluate(() => {
      const look = e => { const c = getComputedStyle(e); return [c.backgroundColor, c.color, c.borderColor, c.borderWidth, c.outlineStyle === 'none' ? '' : c.outlineStyle + c.outlineWidth + c.outlineColor, c.boxShadow, c.fontWeight, c.textDecorationLine].join(' / '); };
      const isOn = e => e.getAttribute('aria-pressed') === 'true' || e.classList.contains('on'); const out = [];
      const groups = new Map(); for (const e of document.querySelectorAll('button')) { const p = e.parentElement; if (!groups.has(p)) groups.set(p, []); groups.get(p).push(e); }
      for (const [p, all] of groups) { const on = all.filter(isOn), off = all.filter(e => !isOn(e) && (e.hasAttribute('aria-pressed') || on.some(o => o.className.replace(/\bon\b/, '').trim() === e.className.trim())));
        for (const o of on) { const f = off.find(e => e.className.trim() === o.className.replace(/\bon\b/, '').trim()); if (!f) continue; out.push({ on: o.textContent.trim().slice(0, 30), off: f.textContent.trim().slice(0, 30), same: look(o) === look(f), look: look(o) }); } }
      return out; });
    groups += r.length; const same = r.filter(x => x.same); bad += same.length;
    if (same.length) for (const x of same) console.log(name + 'NO DIFFERENCE: "' + x.on + '" is on and looks like "' + x.off + '" (' + x.look.slice(0, 90) + ')');
    else if (r.length) console.log(name + r.length + ' chosen buttons, each looks different from its neighbours');
    // a switch that stands alone: compare it with itself after a press
    const solo = await s.page.evaluate(() => [...document.querySelectorAll('button[aria-pressed]')].filter(e => ![...e.parentElement.querySelectorAll('button[aria-pressed]')].some(x => x !== e)).map(e => e.id).filter(Boolean));
    for (const id of solo) { const q = () => s.page.evaluate(i => { const e = document.getElementById(i), c = getComputedStyle(e); return { p: e.getAttribute('aria-pressed'), t: e.textContent.trim(), l: [c.backgroundColor, c.color, c.borderColor, c.outlineStyle === 'none' ? '' : c.outlineStyle + c.outlineColor, c.boxShadow].join(' / ') }; }, id);
      const a = await q(); await s.page.evaluate(i => document.getElementById(i).click(), id); await kit.settle(s.page, 200, 15000); const z = await q(); groups++;
      if (a.p === z.p) continue; if (a.l === z.l && a.t === z.t) { bad++; console.log(name + 'NO DIFFERENCE: the switch "' + a.t + '" looks the same on and off'); } }
    await s.ctx.close();
  }
  await b.close(); console.log('\n' + groups + ' chosen buttons and switches looked at; ' + (bad ? bad + ' that look the same on and off.' : 'every one looks different when it is on.')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
