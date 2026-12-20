// reads the built Loader in jsdom (no real browser is available here) and prints the two paragraphs that v3n changes
const { JSDOM, VirtualConsole } = require('jsdom');
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const vc = new VirtualConsole(); const errs = [];
vc.on('jsdomError', e => errs.push(String(e.message || e).slice(0, 200)));
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'https://example.invalid/prime-loader/PrimeLoader_v3n.html' });
setTimeout(() => {
  const d = dom.window.document;
  const out = {
    renamed: dom.window.eval('JSON.stringify(CAT.renamed)'),
    older: dom.window.eval('JSON.stringify(CAT.programs.DrugSampLab.older)'),
    loader: dom.window.eval('CAT.loader'),
    manualolder: d.getElementById('manualolder').textContent.replace(/\s+/g, ' '),
    kit: [...d.querySelectorAll('#kitroute p.why')].map(p => p.textContent.replace(/\s+/g, ' ')).find(t => t.includes('If the catalog lists an older copy')),
    errors: errs.slice(0, 5),
  };
  console.log(JSON.stringify(out, null, 1));
  process.exit(0);
}, 3000);
