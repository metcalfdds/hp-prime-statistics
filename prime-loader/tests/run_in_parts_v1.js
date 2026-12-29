// run_in_parts_v1.js -- runs the page's test (test_loader_v4d.js, or a later one laid out like it) as five processes at the
// same time, so that it ends in about half an hour and not in more than an hour (29 Dec 2026, round 146).
//   node tests/run_in_parts_v1.js tests/test_loader_v4d.js PrimeLoader_v4d.html PACK.zip
//
// Nearly all of the test's hour is waiting: before a Sample goes down the cable the page sends a delete for each older
// name and gives each 0.3 s, which is about three minutes a load, and the test makes about twenty such loads, one after
// another.  Each block of the cable's part opens a page of its own, so the blocks do not need one another.
//
// This script changes no check.  It cuts the test's text at the lines named in CUTS (each must stand there exactly once),
// and writes five copies.  Every copy has the head of the test (parts 1 to 12, which make what the later blocks use) and
// the blocks named in COPIES; every block is in exactly one copy.  The head's checks count in the first copy alone; in the
// other four they are preparation, but one that fails there still fails the run.  Each copy has a port of its own.  The
// output is put together in the order of the test, with one count at the end.  To see that no check was lost, compare
// that count with the test's own as one process: 203 for v4c and for v4d (verify/round145/test_loader_v4c_output.txt).
const fs = require('fs'), os = require('os'), path = require('path');
const { spawn } = require('child_process');
const [TEST, PAGE, PACK] = process.argv.slice(2).map(p => path.resolve(p));
if (!PACK) { console.error('node run_in_parts_v1.js TEST.js PAGE.html PACK.zip'); process.exit(2); }
const CUTS = [      // [the block's name, the line it begins with]
  ['sample 1', "  let u = await usbPage({});"],
  ['the rests', "  // the page as a student has it, with the rest after each program (the other cable tests here ask for no rest)"],
  ['ten Samples', "  // every group in turn onto one pretend G2"],
  ['the largest on a G1', "  // the largest group, onto a G1: 64-byte reports"],
  ['slips 1', "  // ---- the slips ----"],
  ['slips 2', "  // the cable pulled out in the middle of a program; the browser's write never comes back (17 Nov, on the G2)"],
  ['slips 3', "  // Stop, clicked while the first program is being checked: the load ends after that program, not in it"],
  ['full', "  // a calculator that fills up, as the author's G1 did on 18 Nov at 15:41 (all 30 sent; full after 15; the 16th kept empty)"],
  ['bonus', "  // ---- 14 (v2p). the bonus, Sudoku, under \"More choices\" ----"],
  ['end', "  check('no errors in the page', errors.length === 0, errors);"]];
const COPIES = [['head', 'sample 1'], ['ten Samples'], ['the rests', 'the largest on a G1', 'slips 1'], ['slips 2', 'slips 3'], ['full', 'bonus', 'end']];
const TAIL = "  console.log(`\\n${pass} PASS, ${fail} FAIL`);";

const src = fs.readFileSync(TEST, 'utf8').replace(/\r\n/g, '\n'), lines = src.split('\n');
const at = l => { const k = lines.map((x, i) => x === l ? i : -1).filter(i => i >= 0); if (k.length !== 1) { console.error('this line stands ' + k.length + ' times, not once: ' + l); process.exit(2); } return k[0]; };
const marks = CUTS.map(([n, l]) => [n, at(l)]), tail = at(TAIL);
marks.forEach((m, i) => { if (m[1] >= (i + 1 < marks.length ? marks[i + 1][1] : tail)) { console.error('the blocks are not in this order: ' + m[0]); process.exit(2); } });
const order = ['head'].concat(marks.map(m => m[0]));
if (JSON.stringify(COPIES.flat().sort()) !== JSON.stringify(order.slice().sort())) { console.error('a block is in no copy, or in two'); process.exit(2); }
const block = n => { const i = marks.findIndex(m => m[0] === n); return lines.slice(marks[i][1], i + 1 < marks.length ? marks[i + 1][1] : tail).join('\n'); };
const CHECK = "function check(name, ok, detail) {\n  if (ok) { pass++; console.log('PASS', name); } else { fail++; console.log('FAIL', name, detail || ''); }\n}";
if (src.split(CHECK).length !== 2) { console.error('the test\'s check() is not the one this script knows'); process.exit(2); }
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'pl-parts-'));
const run = COPIES.map((blocks, k) => new Promise(done => {
  const own = blocks.includes('head');
  // what the first cable block makes for the later ones, in a copy that does not have that block
  let made = blocks.includes('sample 1') ? '' : "  let u, st, got;\n  const ch12 = CATALOG.groups.find(g => g.id === 'g1').programs.slice().sort((a, b) => a.localeCompare(b));\n";
  if (blocks.includes('slips 2') && !blocks.includes('slips 1')) made += '  let tS;\n';
  const head = lines.slice(0, marks[0][1]).join('\n')
    .replace(CHECK, "let OWN = " + own + ";\nfunction check(name, ok, detail) {\n  if (!OWN && ok) return;\n  if (ok) { pass++; console.log('PASS', name); } else { fail++; console.log('FAIL', (OWN ? '' : '(in the preparation of another part) ') + name, detail || ''); }\n}");
  const text = (head + '\n' + made + '  OWN = true;\n' + blocks.filter(b => b !== 'head').map(b => "  console.log('@@" + b + "');\n" + block(b)).join('\n') + '\n' + lines.slice(tail).join('\n'))
    .split('8766').join(String(8766 + k)).split('__dirname').join(JSON.stringify(path.dirname(TEST)));
  const file = path.join(dir, 'part_' + (k + 1) + '.js'), t0 = Date.now(); let out = '';
  fs.writeFileSync(file, text);
  const p = spawn(process.execPath, [file, PAGE, PACK], { cwd: path.dirname(TEST) });
  p.stdout.on('data', d => { out += d; }); p.stderr.on('data', d => { out += d; });
  p.on('close', code => { console.error('part ' + (k + 1) + ' (' + blocks.join(', ') + '): exit ' + code + ', ' + Math.round((Date.now() - t0) / 1000) + ' s'); done({ code, out: out.replace(/\r\n/g, '\n') }); });
}));
Promise.all(run).then(res => {
  const by = {}; let pass = 0, fail = 0, ended = true;
  res.forEach((r, k) => {
    const m = r.out.match(/\n(\d+) PASS, (\d+) FAIL\n/);
    if (!m || r.code > 1) { ended = false; console.log('PART ' + (k + 1) + ' DID NOT END: exit ' + r.code + '\n' + r.out.slice(-1500)); return; }
    pass += +m[1]; fail += +m[2];
    const bits = r.out.slice(0, m.index).split(/^@@(.*)$/m);
    by.head = (by.head || '') + bits[0];
    for (let i = 1; i < bits.length; i += 2) by[bits[i]] = bits[i + 1].replace(/^\n/, '');
  });
  order.forEach(n => { const t = (by[n] || '').replace(/\n+$/, ''); if (t) console.log(t); });
  console.log('\n' + pass + ' PASS, ' + fail + ' FAIL' + (ended ? '' : ', and a part did not end'));
  process.exit(ended && !fail ? 0 : 1);
});
