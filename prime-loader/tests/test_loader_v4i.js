// test_loader_v4i.js -- drives PrimeLoader_v4i.html in Chromium against a mock Virtual Calculator folder, and its
// cable route (shown only at ?usb=1) against a pretend calculator that does what two real ones did on 17 Nov 2026.
// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4i.js PrimeLoader_v4i.html PACK.zip
// v3p (20 Dec 2026, round 99): Norm3, TTestLab and TTestLabG beta ver02; four deletes for ChiTable and Norm3; the
// counts of round 99 (verify/round99/make_test_v3p.py)
// v3q (21 Dec 2026, round 100): EpiStats beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03; 220 names; the counts
// of round 100 (verify/round100/make_test_v3q.py)
// v3r (21 Dec 2026, round 101): six Math Labs with new versions, whose screens say "probability" and "proportion"
// (verify/round101/make_test_v3r.py)
// v3s (22 Dec 2026, round 128): starter pack v48, every program and Math Lab in a new version; ten Samples, Volume III in
// two; CentralLimit's older copies of both kinds; the counts of round 128 (verify/round128/make_test_v3s.py)
// v3t (23 Dec 2026, round 130): starter pack v49, the programs and Math Labs of rounds 127 and 129, and the counts of
// that day (verify/round130/make_test_v3t.py)
// v3u (23 Dec 2026, round 134): starter pack v50, the programs and Math Labs of round 133, each with a new version, and
// the counts of that day (verify/round134/make_test_v3u.py)
// v3v (23 Dec 2026, round 136): starter pack v51, the 27 programs of round 135, each with a new version, the counts of
// that day, and 260,000 characters as the size from which a program goes alone (verify/round136/make_test_v3v.py)
// v3w (23 Dec 2026, round 138): starter pack v52, the five programs of round 138, each with a new version, and the
// counts of that day (verify/round138/make_test_v3w.py)
// v3x (23 Dec 2026, round 139): starter pack v53, which holds one more program, PhotoGramLab beta ver02, in Volume
// III and in Sample 5: 65 programs, and the counts of that day (verify/round139/make_test_v3x.py)
// v3y (25 Dec 2026, round 141): starter pack v54, all 65 programs with a new version (the same warning on every first
// screen), and the counts of that day (verify/round141/make_test_v3y.py)
// v3z (28 Dec 2026, round 142): starter pack v55, with Norm3 beta ver08, EpiStats beta ver11 and AnovaLab beta ver12,
// and the counts of that day (verify/round142/make_test_v3z.py)
// v4a (28 Dec 2026, round 143): starter pack v56, which holds seven more programs: BetaDistLab in Volume IV and in
// Sample 9; BloodLab, EyewitnessLab and MatchLab in Volume III and in Sample 5; DamagesLab, DisparityLab and JuryLab
// in Volume III and in Sample 6: 72 programs, and the counts of that day (verify/round143/make_test_v4a.py)
// v4b (28 Dec 2026, night, round 144): starter pack v57, without DisparityLab, which went back to the candidates:
// 71 programs, Volume III with 23, Sample 6 with nine, and the counts of that day (verify/round144/make_test_v4b.py)
// v4i (31 Dec 2026, round 153): starter pack v61, with CICatcher beta ver10, and the counts of that day
// (verify/round153/make_round153.py)
// v4h (31 Dec 2026, round 152): v4g's checks on v4h, whose Back and Home buttons are bigger and brighter; the programs and
// the counts are v4g's (verify/round152/make_round152.py)
// v4g (30 Dec 2026, round 151): v4f's checks on v4g, whose page has a disclaimer at its foot; the programs and the counts
// are v4f's (verify/round151/make_round151.py)
// v4f (30 Dec 2026, round 150): starter pack v60, with a new version of every program and of eleven Math Labs, the page's
// own words with a comma before the last "and" or "or" of a list, and the counts of that day (verify/round150/make_v4f.py)
// v4e (29 Dec 2026, round 148): starter pack v59, with a new version of every program and Math Lab, and the counts of that day
// (verify/round148/make_v4e.py)
// v4d (29 Dec 2026, round 146): starter pack v58, with Norm3 beta ver09, and the counts of that day
// (verify/round146/make_v4d.py)
// v4c (29 Dec 2026, round 145): v4b's checks on v4c, whose programs are the same, and three for the icon: it is inside the
// page, a browser draws it at 32 pixels, and the file that the line for an iPhone or iPad names is there
// v3o (20 Dec 2026, round 98): the Math Lab FirstDigitLab_Claude, which was BenfordLab_Claude: CAT.renamed, the sentences
// of the steps done by hand, and part 15, its old copy moved into the backup and taken off by the cable
// (verify/round98/make_test_v3o.py)
// v3n (20 Dec 2026, round 97): CAT.renamed, and DrugSampLab's old names in Firefox's unpacking step and the Kit's
// paragraph on older copies (Codex's review of #113; verify/round97/make_test_v3n.py)
// v3m (20 Dec 2026, round 96): DataLoad beta ver02; the counts of round 96 (verify/round96/make_test_v3m.py)
// v3l (20 Dec 2026, round 95): ExhibitLab is DrugSampLab beta ver02, whose older names end with its old names; the
// counts of round 95; and check 5d, its old names' files into the backup (verify/round95/make_test_v3l.py)
// v3k (19 Dec 2026, round 93): the words of pull request #107 and the counts of round 93 (verify/round93/make_test_v3k.py)
//
// v3i (15 Dec 2026, round 88): test_loader_v3h.js with the page's new name, and CentralLimit an ordinary program
// (beta ver05): the pack holds 64 program files and no app, so the Virtual Calculator takes 64 files, Sample 2's zip
// holds 8, every Sample goes wholly by the cable, and nothing is "not sent this way" but data; CentralLimit's older
// copies, the app's folders, are moved into the backup by the Virtual Calculator's load (the catalog's olderfiles),
// and the cable sends no delete for them (oldercable), so the page's note on taking the old app off by hand shows for
// a real HP Prime whenever CentralLimit is chosen, by the cable and by the Kit; the cable's counts: 64 programs,
// 6,657,004 characters, 211,423 reports of a G1 and 13,050 of a G2, under 208 names.  Every other check is v3h's.
// verify/round88/make_v3i.py made this file.
// v3h (14 Dec 2026, round 87): test_loader_v3g.js with the page's new name, the Samples of the book's four volumes in
// place of the old draft's chapters (nine Samples: Volume I in three, each with TestChooser; Volume II; Volume III,
// FDAES by itself, FinanceLab by itself; Volume IV, EpiStats by itself), the volume in the tag beside a program, the
// zips named HP_Prime_Sample_N.zip, and the cable's counts with TestChooser beta ver02: 6,514,888 characters, 206,910
// reports of a G1 and 12,772 of a G2, under 207 names.  Sample 1 is 13 programs, and the page names the programs of a
// choice in its next steps only up to 8 and in what happened only up to 12, so the check of Sample 1's send reads the
// sentences that the page writes for 13, and the two programs ticked further on keep the named forms tested.  The
// largest Sample, Volume III's, holds no app, so the page's sentence about the app is read after Sample 2, in the loop
// that sends every Sample, and the largest Sample's report is asked to say nothing of an app.  Every other check is
// v3g's.  verify/round87/make_v3h.py made this file.
// v3g (14 Dec 2026, round 86): test_loader_v3f.js with the page's new name, and CentralLimit's newest older name,
// beta ver03, in the example of an older copy that Firefox's steps give.  The cable's counts do not change, because
// CentralLimit, the app, does not travel by the cable.  verify/round86/make_v3g.py made this file.
// v3f (14 Dec 2026, round 85): test_loader_v3e.js with the page's new name, and CentralLimit's newest older name,
// beta ver02, in the example of an older copy that Firefox's steps give.  The cable's counts do not change, because
// CentralLimit, the app, does not travel by the cable.  verify/round85/make_v3f.py made this file.
// v3e (13 Dec 2026, round 81): test_loader_v3d.js with the page's new name and the counts that the 48 new versions change:
// the 63 programs that travel by cable are 6,513,278 characters, 206,859 reports of a G1 and 12,769 of a G2, under 206
// names; and the example of an older copy in Firefox's steps is the newest of a program's older names, as the page gives it
// (AnovaLab_beta_ver01.hpprgm beside the new AnovaLab_beta_ver02.hpprgm), where v3d's test expected the plain name, which was
// the only older name that AnovaLab and CentralLimit had.  Every other check is v3d's.  verify/round81/make_v3e.py made this file.
// v3d (9 Dec 2026, round 79): test_loader_v3c.js with the page's new name and the counts that FinanceLab beta ver11 changes:
// the 63 programs that travel by cable are 6,476,427 characters, 205,692 reports of a G1 and 12,698 of a G2, under 159
// names.  Every other check is v3c's.  verify/round79/make_v3d.py made this file.
// v3c (9 Dec 2026, round 76): test_loader_v3b.js with the page's new name and the page's new sentences: to run a program the
// reader moves the highlight with the up and down arrow keys and taps Run, and the line that began "Occasionally a program
// will start on the Check screen" now gives the reason (a tap on a program's name opens its text).  Every other check is
// v3b's.  verify/round76/make_round76.py made this file.
// v3b (9 Dec 2026, round 73): test_loader_v3a.js with the page's new name, and TTestLabG's tag "Ch. 9, 11, 15",
// because v3b puts TTestLabG in Chapter 15 too, so that Sample 5 carries it.  Every other check is v3a's.
// verify/round73/make_v3b.py made this file.
// v3a (8 Dec 2026, round 72): test_loader_v2z.js with the page's new name and starter pack v35, which holds 64
// programs, 63 of which travel by cable, in 12 Samples: the six games in the Samples for their chapters, Samples 9 to
// 12 for the book's Sections II, III and IV, and a program of more than 250,000 characters in a Sample by itself
// (EpiStats, FDAES and FinanceLab).  The counts, the group titles, the tags beside the programs and the check of the
// program that goes alone are new; every other check is v2z's.  The 63 programs that travel by cable are 6,475,260
// characters, 205,655 reports of a G1 and 12,696 of a G2, and they can stand on a calculator under 158 names (README, v3a).
// verify/round72/make_v3a.py made this file.
// v2z (1 Dec 2026, round 41): test_loader_v2y.js with the page's new name and starter pack v34, whose FitCheck is beta
// ver03, with three older names (the plain name, _beta_ver01 and _beta_ver02).  Every check is v2y's; the cable's
// counted numbers are new: the 35 programs that travel by cable are 4,586,208 characters, 145,646 reports of a G1 and 8,986 of a
// G2, and they can stand on a calculator under 79 names (README, v2z).  verify/round41/make_v2z.py made this file.
// v2y (30 Nov 2026, round 39): test_loader_v2x.js with the page's new name and starter pack v33, whose BayesTree,
// BurrLab, FitCheck and TrendTest are beta ver02, each with two older names (the plain name and _beta_ver01).  Every
// check is v2x's; the cable's counted numbers are new: the 35 programs that travel by cable are 4,562,653 characters,
// 144,898 reports of a G1 and 8,940 of a G2, and they can stand on a calculator under 78 names (README, v2y).
// verify/round39/make_v2y.py made this file.
// v2x (29 Nov 2026, round 31): test_loader_v2w.js with the page's new name and the Samples as the book's chapters make
// them.  Sample 1 gains FitCheck; Sample 2 gains FitCheck and the app; Sample 3 gains TTestLab, and is 11 programs by
// cable and the app; Sample 4 is ChiTable, FitCheck, PowerViz, RankLab, ResampLab, TestChooser, TTestLab and TTestLabG;
// Sample 5 gains StudRange and loses DataLoad; the advanced programs other than EpiStats are the 13 of the book's
// Appendix A, six in Advanced 2 and seven in Advanced 3.  Two checks are new: each Sample for chapters against the
// catalog's chapters, and the tags of the list to tick.  The limit for a Sample is 1,500,000 characters (Roger, 16:26:
// "Then lets use a hard limit of 1.5 million for safety").  verify/round31/make_v2x.py made this file.
// v2w (29 Nov 2026, round 30): test_loader_v2v.js with the page's new name and starter pack v32, which holds five
// programs more (OCLab, BayesLab, RegressLab, SampleLab and DescribeLab), so the Population is 36: 35 programs that
// travel by cable and the app, 38 files on the Virtual Calculator (39 with the bonus), and the advanced programs other
// than EpiStats are fifteen, seven in Advanced 2 and eight in Advanced 3.  Every check is v2v's with those counts.
// The cable's counted numbers are new: the 35 programs that travel by cable are 4,554,915 characters, 144,652 reports of
// a G1 and 8,925 of a G2, and they can stand on a calculator under 74 names (README, v2w).
// verify/round30/make_v2w.py made this file.
// v2v (29 Nov 2026, round 29): test_loader_v2u.js with the page's new name and starter pack v31, whose AgreeLab,
// BiNorm3D, DNAMixLR and PowerViz are beta ver02: the first programs with a version before them, and so with two
// older names, the plain name and _beta_ver01.  Every check is v2u's, but that what the cable takes off before a
// Sample goes on is now read from the catalog's older names (ROOM: every name a program that travels by cable can
// have on a calculator, 64 where it was 60), and one check is new (5c): a program's older copies under both of its
// older names (PowerViz_beta_ver01.hpprgm, as starter pack v30 put it on a calculator, and PowerViz.hpprgm) are moved
// into the backup.  The cable's counted numbers are new: the 30 programs that travel by cable are 4,116,890
// characters, 130,738 reports of a G1 and 8,066 of a G2 (README, v2v).  verify/round29/make_v2v.py made this file.
// v2u (28 Nov 2026, round 23): THE LABEL.  test_loader_v2t.js with the labeled names: a program's file in the pack, its
// name down the cable and its name wherever the page sends a student to the Program Catalog end in _beta_verNN (CN(n)
// and F(n) below), and the page's own lists keep the book's names.  With the version in the name a new version no
// longer replaces the old one by itself, so the checks of the OLDER COPIES are new: the mock folder's old ChiTable and
// old app, which v2t's page replaced, now have other names than the new files, and the page moves them into the
// backup; on the pretend calculator the older copy of a program sent is taken off, and so are the other programs of
// the book under both of their names, and nothing of the student's own.  The cable's counted numbers are new, because
// each name is 11 characters longer and each program has seven lines more in its header: the 30 programs that travel
// by cable are 4,112,451 characters, 130,597 reports of a G1 and 8,058 of a G2 (README, v2u).  Starter pack v30.
// verify/round23/make_loader_test_r23.py made this file from v2t's.
// v2t (28 Nov 2026, round 22): test_loader_v2s.js with the page's new name, its new sentence in the help ("loading never
// deletes a program"), and one check more: wherever the page tells the student to click the Virtual Calculator's button,
// it names the button as the button reads.  Starter pack v29 as before, so the cable's counted numbers are v2s's.
// v2s (28 Nov 2026, round 21): test_loader_v2r.js with the page's new name and starter pack v29.  Every check is v2r's;
// the counted numbers of the cable are new, because TTestLab beta 1n is 13,016 characters longer than beta 1m and
// TTestLabG beta 1k 12,688 longer than beta 1j: the 30 programs that travel by cable are 4,091,012 characters,
// 129,905 reports of a G1 and 8,012 of a G2 (README, v2s).
// v2r (27 Nov 2026, round 20): test_loader_v2q.js with the page's new name and starter pack v28.  Every check is v2q's;
// the counted numbers of the cable are new, because DataLoad beta 1i is 6,561 characters longer than beta 1h: the 30
// programs that travel by cable are 4,065,308 characters, 129,089 reports of a G1 and 7,962 of a G2 (README, v2r).
// v2q (26 Nov 2026, evening): test_loader_v2p.js with the page's new name, starter pack v27, and the bonus's box in
// its new words (the book's Draft 106 has no Appendix G).  Every check is v2p's.
//
// v2p (26 Nov 2026): test_loader_v2o.js with the page's new name and the new name of "More choices", and part 14, the
// bonus: Sudoku, from starter pack v26's "Bonus (optional)", is in the catalog as a bonus and not among the 31, in no
// Sample; under More choices it has a box of its own; ticked, it is named in the summary and goes onto the Virtual
// Calculator with the Population (39 files) or alone (1 file), byte for byte as the pack holds it, and down the cable
// with a Sample, its source as the pack's and as extras/sudoku/'s; the log's "Chosen:" line names it; and a later
// Sample that does not tick it leaves it on the calculator.
//
// v2h (18 Nov 2026, 17:45): the cable rests the calculator after each program (these tests ask for no rest, to be
// quick, but for the one that checks the page as it is); Advanced 1 is EpiStats alone; unplug first; a restart with
// a paper clip asked for first; EpiStats's two names; the programs called Statisticles.
// v2g gives a real HP Prime GROUPS of chapters in place of "All the programs" and "One chapter" (Roger, 18 Nov,
// 16:16: "for a physical G1 or G2 choose 1) Ch 1-3 ... 8) Advanced 3"), because neither calculator held all 30; the
// cable takes the book's other programs off before it sends a group; and the Virtual Calculator loads all the
// programs with nothing to choose.  Parts 3 to 10 and 13 were rewritten for that.
// v2f shows the cable to every student (after the G2 and G1 logs of 18 Nov): without ?usb=1, in Chrome or Edge, a
// real HP Prime gets the two ways; in a browser without WebHID, the Kit and the sentence naming Chrome and Edge.
// Part 9 (the Kit's way) therefore runs in a page without WebHID, as Firefox and Safari show it; part 13 has the
// cable.  The sentence under the title is Roger's book wording, "and we have tested it" included.
//
// v2e is v2d with one sentence more, for a student's slip: a real HP Prime in a browser that cannot reach it on its
// cable (Firefox, Safari) is told that Chrome or Edge can send the programs down the cable.  Five checks for it,
// at the end: shown there, by the browser's own name; not shown where the cable works, nor where the cable is not
// offered, nor for the Virtual Calculator.
//
// v2d is v2c with the two ways named as Roger named them next, "1) The Statisticles way" and "2) The official HP
// way: the Connectivity Kit", and his sentence under the step's title ("We believe our method should work. ... But just
// in case ..."), WITHOUT its "and we have tested it", which he took back ten minutes later ("the testing claim is not
// valid yet"): the same checks with those words, and one more, that nothing the page shows says "we have tested it"
// while its own note says that this way is still being tested.
// v2c is v2b with the step that offers both ways named as Roger named it, "Two ways to load Statisticles onto a
// physical Prime G1 or G2 calculator" (Statisticles, in italics, being the book's name for its programs), and the
// two called the first way and the second way: the same checks, with those words, and three more for the title, the
// sentence under it and the two names.
// v2b is v2a with the cable route written again (usb/prime_usb_v3d.js, usb/tests/mock_prime_v3c.js): parts 1 to 12
// are v2a's test, with the page's new names; part 13 is new.  NOTHING HERE TOUCHES A CALCULATOR.
// v2a is a new page (two questions and one button), so this is a new test, on the scaffolding of test_loader_v1v.js:
// the browser's folder picker is replaced by one that returns a folder in the browser's private file system (OPFS),
// seeded to look like Documents\HP Prime on a PC that has run the Virtual Calculator (Calculators\Prime with HP's
// apps, settings, an old book program, an old copy of the app, a program of the student's own and a matrix; Temp with
// the lock file), and every file the page writes is compared byte for byte with the starter pack it was built from.
//
// What v2a must do, and each is checked here:
//   - the page asks which calculator and which programs, and has one button;
//   - ALL THE PROGRAMS are added: what was on the calculator stays, a file of the same name is replaced, and the old
//     one is in a dated backup byte for byte;
//   - ONE CHAPTER leaves the calculator with that chapter's programs and TestChooser: the book's other programs are in
//     the backup, and a program of the student's own is NOT moved (v1 moved it);
//   - programs ticked one by one, and a data file on its own, are added, with DataLoad for the data;
//   - choosing "One chapter" without choosing a chapter moves nothing;
//   - A REAL HP PRIME gets the same choice as one zip and the Connectivity Kit's steps, and no Load button;
//   - a calculator that is open is not written to; the wrong folder, a cancelled picker, a bad data file, a phone,
//     a Mac and an old browser each get their sentence (v1v's checks, kept);
//   - Firefox's route: one zip of the choice, to unpack;
//   - the cable does not show without ?usb=1, nor in a browser that cannot reach a USB device; with it, it is way
//     1) for a real HP Prime and the Connectivity Kit's steps, whole, are way 2); each program is sent,
//     read back and compared with the pack's own source, character for character; the first one that does not come
//     back the same stops the load; and each slip a student can make (no calculator picked, the Kit left open, the
//     cable pulled out, Stop, a second click) gets its sentence and leaves the page ready to try again.
// (The Chromium on this machine stops with SIGTRAP when a folder handle is read back from IndexedDB, so the handle's
// NAME goes into IndexedDB in its place: v1t's note, in the code below.)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http'), os = require('os');
const { execFileSync } = require('child_process');

const PAGE = path.resolve(process.argv[2]), PACK = path.resolve(process.argv[3]);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pl-'));
execFileSync('unzip', ['-q', PACK, '-d', tmp]);
const packFile = rel => fs.readFileSync(path.join(tmp, 'Copy these into Prime', rel));
const sample = fs.readFileSync(path.join(tmp, 'Sample data (optional)', 'M1.hpmat'));

let pass = 0, fail = 0;
function check(name, ok, detail) {
  if (ok) { pass++; console.log('PASS', name); } else { fail++; console.log('FAIL', name, detail || ''); }
}

(async () => {
  const srv = http.createServer((q, r) => { r.setHeader('content-type', 'text/html; charset=utf-8'); r.end(fs.readFileSync(PAGE)); }).listen(8766);
  const browser = await chromium.launch();
  const WIN = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0';
  const ctx = await browser.newContext({ acceptDownloads: true, userAgent: WIN });
  // a real matrix file: the 16-byte header, then 8 bytes a cell
  const hpmat = (rows, cols, fill) => { const b = Buffer.alloc(16 + 8 * rows * cols, fill || 0); b[0] = 1; b[1] = 0; b[2] = 0x14; b[3] = 0x80; b.writeUInt32LE(2, 4); b.writeUInt32LE(rows, 8); b.writeUInt32LE(cols, 12); return b; };
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  // (v2a: both scripts go on the context, not the page, so that the second and third pages the test opens have them.)
  // v1t: the Chromium on this machine (Chrome for Testing 153.0.8010.12, Playwright 1.63) stops with SIGTRAP when a
  // folder handle is READ BACK from IndexedDB; tests/idb_handle_probe_v1.js shows it with a page that holds nothing of
  // ours.  The page remembers its folder that way, so here the handle's NAME goes into IndexedDB in its place and the
  // folder is opened again by that name when it is read: the page's remembering still goes through IndexedDB and still
  // has to outlast a reload.  (The mock's HP Prime folder lies at the top of the browser's private file system.)
  await ctx.addInitScript(() => {
    const oput = IDBObjectStore.prototype.put, oget = IDBObjectStore.prototype.get;
    IDBObjectStore.prototype.put = function (v, k) {
      if (typeof FileSystemHandle !== 'undefined' && v instanceof FileSystemHandle) return oput.call(this, { __handleName: v.name }, k);
      return oput.call(this, v, k);
    };
    IDBObjectStore.prototype.get = function (k) {
      const real = oget.call(this, k), fake = { onsuccess: null, onerror: null, result: undefined };
      real.onsuccess = async () => {
        let r = real.result;
        if (r && r.__handleName) {
          try { r = await (await navigator.storage.getDirectory()).getDirectoryHandle(r.__handleName); } catch (e) { r = undefined; }
        }
        fake.result = r;
        if (fake.onsuccess) fake.onsuccess();
      };
      real.onerror = () => { if (fake.onerror) fake.onerror(); };
      return fake;
    };
  });
  await ctx.addInitScript(() => {
    window.__picks = 0;
    window.__pickPath = ['HP Prime'];
    window.showDirectoryPicker = async () => {
      window.__picks++;
      let d = await navigator.storage.getDirectory();
      for (const p of window.__pickPath) d = await d.getDirectoryHandle(p);
      return d;
    };
  });
  await page.goto('http://localhost:8766/');

  // ---- the mock folder ----
  await page.evaluate(async () => {
    const root = await navigator.storage.getDirectory();
    for await (const [n] of root.entries()) await root.removeEntry(n, { recursive: true });
    const put = async (p, bytes) => {
      const parts = p.split('/'); let d = root;
      for (let i = 0; i < parts.length - 1; i++) d = await d.getDirectoryHandle(parts[i], { create: true });
      const w = await (await d.getFileHandle(parts[parts.length - 1], { create: true })).createWritable();
      await w.write(new Uint8Array(bytes)); await w.close();
    };
    const C = 'HP Prime/Calculators/Prime/';
    await put(C + '&Statistics 1Var.hpappdir/Statistics 1Var.hpapp', [1, 2, 3]);
    await put(C + '&Function.hpappdir/Function.hpapp', [4, 5]);
    await put(C + 'calc.hpsettings', [9, 9, 9]);
    await put(C + 'L1.hplist', [7]);
    await put(C + 'M1.hpmat', [42, 42, 42, 42]);
    await put(C + 'OldHomework.hpprgm', [11, 12, 13]);
    await put(C + 'ChiTable.hpprgm', [21, 22]);
    await put(C + 'CentralLimit.hpappdir/CentralLimit.hpapp', [31]);
    await put(C + 'CentralLimit.hpappdir/CentralLimit.hpappprgm', [32, 33]);
    await put('HP Prime/Skins/skin.txt', [1]);
    await put('HP Prime/Temp/HPEmuInstance.lock', [49, 50]);
  });

  // v2a: every file of the mock folder as its length and SHA-256 (and its bytes when it is a few bytes long).  The
  // tree holds the whole pack several times over once the backups fill, and v1v's way, every byte of every file sent
  // back to Node after each load, took most of the test's twelve minutes.
  const readTree = async () => page.evaluate(async () => {
    const out = {};
    async function walk(d, pre) {
      for await (const [n, h] of d.entries()) {
        if (h.kind === 'directory') { await walk(h, pre + n + '/'); continue; }
        const b = new Uint8Array(await (await h.getFile()).arrayBuffer());
        const dg = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', b))).map(x => x.toString(16).padStart(2, '0')).join('');
        out[pre + n] = b.length <= 64 ? { n: b.length, h: dg, a: Array.from(b) } : { n: b.length, h: dg };
      }
    }
    await walk(await navigator.storage.getDirectory(), '');
    return out;
  });
  const sha = buf => require('crypto').createHash('sha256').update(buf).digest('hex');
  const same = (e, buf) => !!e && e.n === buf.length && e.h === sha(buf);
  const small = e => (e && e.a ? JSON.stringify(e.a) : null);
  const C = 'HP Prime/Calculators/Prime/';

  // ---- the page itself ----
  const names = await page.evaluate(() => Object.keys(CAT.programs).sort((a, b) => a.localeCompare(b)));
  // v2u: a program's name on the calculator (the catalog's `calc`) and its file or folder there
  const CAT0 = await page.evaluate(() => CAT);
  const CN = n => (CAT0.programs[n] || CAT0.bonus[n]).calc, F = n => (CAT0.programs[n] || CAT0.bonus[n]).file;
  const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';
  // v3n: a renamed program's old names, newest first, as files (Firefox's unpacking) and as the Program Catalog shows them (the Kit)
  const RENAMEDFILES = ' DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and SeizureLab.hpprgm are older copies of it too. FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude.hpprgm is an older copy of it too.';
  const RENAMEDNAMES = ' DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01, ExhibitLab and SeizureLab are older copies of it too. FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude is an older copy of it too.';
  const LAST = n => CAT0.programs[n].older[CAT0.programs[n].older.length - 1];
  const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07', 'CentralLimit_beta_ver08', 'CentralLimit_beta_ver09', 'CentralLimit_beta_ver10', 'CentralLimit_beta_ver11', 'CentralLimit_beta_ver12'];      // v3s: its older copies that were programs
  const LASTAPP = CAT0.programs.CentralLimit.olderfiles.filter(x => x.endsWith('.hpappdir')).pop();       // v3s: the newest that was an app, a folder
  const RENAMED = { DrugSampLab: ['SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01'], FirstDigitLab_Claude: ['BenfordLab_Claude'] };   // v3l: its old names, oldest first; v3o: and a Math Lab's     // v3e: the newest of a program's older names, which the page gives as its example
  const WHYOLD = 'because two copies of one program can get in each other\'s way on a calculator';
  const LABELNOTE = 'Each name ends in a version label (_beta_ver01 is the first version), so that you can always see which version of a program you have, and the book simply leaves the label off.';
  const EFFECT_VC = 'They are added: programs already on the calculator stay. The one exception is an older copy of a program being loaded (' + OLDERDEF + '), which is moved into a backup folder, ' + WHYOLD + '.';
  check('v2u, the label: every program and the bonus has a name for the calculator, <Name>_beta_verNN, which is its file\'s name in the pack; its older names begin with the plain name; and the page\'s own names are the book\'s',
        names.every(n => new RegExp('^' + n + '_beta_ver\\d\\d$').test(CN(n)) && F(n) === CN(n) + '.hpprgm' && CAT0.programs[n].older[0] === n &&
                         CAT0.programs[n].older.length === Number(CN(n).slice(-2)) + (RENAMED[n] || []).length &&
                         (RENAMED[n] || []).every((x, i) => CAT0.programs[n].older[Number(CN(n).slice(-2)) + i] === x) &&
                         CAT0.programs[n].files.every(f => f.split('/')[0] === F(n))) &&
        Object.keys(CAT0.bonus).every(n => new RegExp('^' + n + '_beta_ver\\d\\d$').test(CN(n)) && F(n) === CN(n) + '.hpprgm' && CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v4i' &&
        JSON.stringify(CAT0.renamed) === JSON.stringify(RENAMED) && Object.keys(RENAMED).every(k => JSON.stringify((CAT0.programs[k] || CAT0.labs[k]).older.slice(-RENAMED[k].length)) === JSON.stringify(RENAMED[k])),
        JSON.stringify(names.map(n => [CN(n), CAT0.programs[n].older])).slice(0, 300));
  check('v3i: CentralLimit is a program, (v4f) beta ver13; its older copies are the app\'s five folders, the plain name and beta ver01 to beta ver04, which the cable is sent no delete for, and (v3s) the program files beta ver05 to beta ver12, which it is; every other program\'s older copies are its older names as program files, each of which the cable may take off',
        F('CentralLimit') === 'CentralLimit_beta_ver13.hpprgm' && JSON.stringify(CAT0.programs.CentralLimit.olderfiles) === JSON.stringify(['CentralLimit', 'CentralLimit_beta_ver01', 'CentralLimit_beta_ver02', 'CentralLimit_beta_ver03', 'CentralLimit_beta_ver04'].map(x => x + '.hpappdir').concat(CLPROG.map(x => x + '.hpprgm'))) &&
        JSON.stringify(CAT0.programs.CentralLimit.oldercable) === JSON.stringify(CLPROG) && names.filter(n => n !== 'CentralLimit').every(n => JSON.stringify(CAT0.programs[n].olderfiles) === JSON.stringify(CAT0.programs[n].older.map(x => x + '.hpprgm')) &&
        JSON.stringify(CAT0.programs[n].oldercable) === JSON.stringify(CAT0.programs[n].older)), JSON.stringify(CAT0.programs.CentralLimit));
  const steps = async p => p.$$eval('.step:not([hidden]) > h2', e => e.map(x => x.textContent.trim()));
  check('the page is two questions and one button: which calculator, which programs, Load',
        JSON.stringify(await steps(page)) === JSON.stringify(['1Which calculator?', '2Which programs?', '3Load', 'Something not working?']), JSON.stringify(await steps(page)));
  check('it opens on the Virtual Calculator and all ' + names.length + ' programs, with Load ready', names.length === 71 && await page.isChecked('#t_vc') && await page.isChecked('#w_all') &&
        !(await page.isDisabled('#load')) && (await page.textContent('#summary')) === 'All 71 of the book\'s programs (the Population).' && /All 71 Statisticles in one go/.test(await page.textContent('.choice:has(#w_all)')));
  check('it says what Load will do to what is there: added, and what is there stays', (await page.textContent('#effect')) === EFFECT_VC);
  check('the Virtual Calculator is offered neither a chapter nor a group', !(await page.isVisible('#chapter')) && !(await page.isVisible('#group')) && !(await page.isVisible('#w_chapter')) && !(await page.isVisible('#w_group')));
  check('single programs and data are folded away: the 71 tick boxes exist and are not shown', !(await page.isVisible('#proglist')) && !(await page.isVisible('#rossi')) &&
        await page.locator('#proglist .prog input').count() === 71 && /More choices: pick programs one by one, add data, add the Math Labs or a bonus game/.test(await page.textContent('#more > summary')));
  check('on Windows there is no notice at the top', !(await page.isVisible('#platform')));
  const dlHref = await page.locator('a', { hasText: 'Data Loader' }).first().getAttribute('href');
  check('the Data Loader link is the Data Loader page on GitHub Pages',
        /^https:\/\/metcalfdds\.github\.io\/hp-prime-statistics\/data-loader\/DataLoader_v\d+[a-z]?\.html$/.test(dlHref), dlHref);
  {                                                                                            // v4c: the icon
    const ic = await page.evaluate(async () => { const l = document.querySelector('link[rel=icon]'), a = document.querySelector('link[rel=apple-touch-icon]'); const im = new Image(); const ok = await new Promise(r => { im.onload = () => r(true); im.onerror = () => r(false); im.src = l.href; });
      return { n: document.querySelectorAll('link[rel=icon]').length, inside: l.href.startsWith('data:image/png;base64,'), ok, w: im.naturalWidth, h: im.naturalHeight, b64: l.href.split(',')[1], apple: a && a.getAttribute('href') }; });
    check('the page has one tab icon, written into the page itself, and it is icons/favicon-32.png', ic.n === 1 && ic.inside && Buffer.from(ic.b64, 'base64').equals(fs.readFileSync(path.join(path.dirname(PAGE), '..', 'icons', 'favicon-32.png'))), ic.apple);
    check('... a browser draws it, 32 pixels by 32', ic.ok && ic.w === 32 && ic.h === 32, [ic.ok, ic.w, ic.h].join());
    check('... and the line for an iPhone or iPad names a file that is there', ic.apple === '../icons/apple-touch-icon.png' && fs.existsSync(path.join(path.dirname(PAGE), ic.apple)), ic.apple);
  }
  const idx = fs.readFileSync(path.join(path.dirname(PAGE), 'index.html'), 'utf8');
  check('index.html beside the page sends the browser on to it',
        idx.includes('url=' + path.basename(PAGE) + '"') && idx.includes('href="' + path.basename(PAGE) + '"'));
  check('Edge/Chrome route shown; the Firefox route, the real-calculator route, and the running and done panels hidden',
        await page.isVisible('#step3auto') && !(await page.isVisible('#mode-manual')) && !(await page.isVisible('#step3manual')) &&
        !(await page.isVisible('#step3real')) && !(await page.isVisible('#running')) && !(await page.isVisible('#done')));
  check('seven help topics, the first for a student without the Virtual Calculator, which step 1 links to', await page.locator('.help details').count() === 7 &&
        /don't have the Virtual Calculator yet/.test(await page.textContent('.help details:first-of-type summary')) &&
        (await page.getAttribute('.choice:has(#t_vc) a', 'href')) === '#need');
  check('the cable route is in the page, on in a browser with WebHID (Chromium here), and not shown while the Virtual Calculator is chosen', await page.evaluate(() => typeof PrimeUSB === 'object' && typeof PrimeUSB.load === 'function' && usbOn) && !(await page.isVisible('#cable')));
  const onCalc = t => Object.keys(t).filter(k => k.startsWith(C) && k.endsWith('.hpprgm')).map(k => k.slice(C.length)).sort();
  const folders = t => Array.from(new Set(Object.keys(t).filter(k => k.startsWith('HP Prime/Loader backups/')).map(k => k.split('/')[2]))).sort();
  const inBackup = (t, f) => Object.keys(t).filter(k => k.startsWith('HP Prime/Loader backups/' + f + '/')).map(k => k.slice(('HP Prime/Loader backups/' + f + '/').length)).sort();
  const hpOwn = t => small(t[C + '&Statistics 1Var.hpappdir/Statistics 1Var.hpapp']) === '[1,2,3]' && small(t[C + '&Function.hpappdir/Function.hpapp']) === '[4,5]' &&
                     small(t[C + 'calc.hpsettings']) === '[9,9,9]' && small(t[C + 'L1.hplist']) === '[7]';
  const packed = fs.readdirSync(path.join(tmp, 'Copy these into Prime'));
  const packPrg = packed.filter(n => n.endsWith('.hpprgm')).sort();
  const APP = [];      // v3i: the pack holds no app now (CentralLimit is a program); the checks below that add the app's files add none
  const loaded = async () => { await page.waitForFunction(() => /every file read back and checked/.test(document.getElementById('status').textContent)); await page.waitForSelector('#done:not([hidden])'); return readTree(); };

  // ---- 1. all the programs, with the calculator running: refused, nothing changed ----
  const before = await readTree();
  await page.click('#load');
  await page.waitForSelector('#running:not([hidden])');
  check('running calculator: the warning shows, the done panel does not', await page.isVisible('#running') && !(await page.isVisible('#done')));
  check('running calculator: nothing written', JSON.stringify(await readTree()) === JSON.stringify(before));

  // ---- 2. lock gone, Try again: all 71 are ADDED, and what was there stays ----
  await page.evaluate(async () => { const r = await navigator.storage.getDirectory(); const t = await (await r.getDirectoryHandle('HP Prime')).getDirectoryHandle('Temp'); await t.removeEntry('HPEmuInstance.lock'); });
  await page.click('#again');
  let t = await loaded();
  check('after loading, the running warning is gone', !(await page.isVisible('#running')) && await page.isVisible('#done'));
  check('all the programs: the pack\'s 71 program files, byte for byte, CentralLimit\'s among them (v3i: a program, no longer an app)', packPrg.length === 71 && packPrg.every(n => same(t[C + n], packFile(n))) &&
        !packed.some(n => n.endsWith('.hpappdir')) && JSON.stringify(packPrg) === JSON.stringify(names.map(F).sort()));
  check('all the programs: the student\'s own program is still there, untouched, and so is the matrix', small(t[C + 'OldHomework.hpprgm']) === '[11,12,13]' && small(t[C + 'M1.hpmat']) === '[42,42,42,42]' &&
        JSON.stringify(onCalc(t)) === JSON.stringify(packPrg.concat(['OldHomework.hpprgm']).sort()));
  const f1 = folders(t);
  check('one backup folder, named by date and time', f1.length === 1 && /^\d{4}-\d\d-\d\d \d{4}$/.test(f1[0]), f1);
  check('the backup holds exactly the older copies, byte for byte: the old ChiTable and the old app, which a Loader before this one named without a label, and neither is on the calculator any more',
        !(C + 'ChiTable.hpprgm' in t) && !Object.keys(t).some(k => k.startsWith(C + 'CentralLimit.hpappdir/')) &&
        JSON.stringify(inBackup(t, f1[0])) === JSON.stringify(['CentralLimit.hpappdir/CentralLimit.hpapp', 'CentralLimit.hpappdir/CentralLimit.hpappprgm', 'ChiTable.hpprgm']) &&
        small(t['HP Prime/Loader backups/' + f1[0] + '/ChiTable.hpprgm']) === '[21,22]' && small(t['HP Prime/Loader backups/' + f1[0] + '/CentralLimit.hpappdir/CentralLimit.hpappprgm']) === '[32,33]', inBackup(t, f1[0]));
  check('HP\'s apps, settings and lists left alone', hpOwn(t));
  check('nothing written outside Prime and the backup', Object.keys(t).every(k => k in before || k.startsWith(C) || k.startsWith('HP Prime/Loader backups/')));
  let nx = await page.textContent('#nextsteps'), rep = await page.textContent('#report');
  const allChecked = await page.evaluate(() => CAT.all_checked);
  check('next steps: the Program Catalog and what the label at the end of each name is; (v3i) nothing about starting an app, since CentralLimit is a program in the catalog with the others',
        nx.includes('Your programs are all listed there. ' + LABELNOTE) && !/is an app|press Apps/.test(nx), nx);
  check(allChecked ? 'checked pack: highlight and Run, no tap on a name, Check only as a fallback' : 'unchecked pack: the Check step',
        allChecked ? (/Move the highlight to the one you want with the up and down arrow keys, then tap Run at the bottom right, and that is all there is to it\. Do not tap the program's name, because a tap opens the program's text instead of running the program; if that happens, press Esc, then tap Run\./.test(nx) && /If one ever says Syntax Error/.test(nx) && !/The first time you run each one/.test(nx))
                   : /The first time you run each one/.test(nx), nx);
  check('the report: 71 files, the programs already there left but for the two older copies (v3i: the old app\'s folder is CentralLimit\'s older copy), which are named, in the backup and not deleted', /^71 files went onto the calculator, and each was read back and checked\./.test(rep) &&
        /The programs that were already on the calculator were left where they are, except the older copies of what was just loaded \((CentralLimit\.hpappdir, ChiTable\.hpprgm|ChiTable\.hpprgm, CentralLimit\.hpappdir)\), which were moved into the backup, because two copies of one program can get in each other's way on a calculator\./.test(rep) &&
        /The older copies are in Documents\\HP Prime\\Loader backups\\/.test(rep) && /not deleted/.test(rep), rep);
  check('the picker was used once', await page.evaluate(() => window.__picks) === 1);

  // ---- 3. reload: nothing to choose for the Virtual Calculator; all the programs again, and the folder is remembered ----
  await page.reload();
  const ALLCALC = packPrg.concat(['OldHomework.hpprgm']).sort();
  const strip = names => page.evaluate(async names => {            // a student who took programs off the calculator
    const r = await navigator.storage.getDirectory();
    const d = await (await (await r.getDirectoryHandle('HP Prime')).getDirectoryHandle('Calculators')).getDirectoryHandle('Prime');
    for (const n of names) await d.removeEntry(n, { recursive: true });
  }, names);
  check('the Virtual Calculator loads all the programs with nothing to choose (Roger: "just make the choice of Virtual Calculator automatically load all"): step 2 shows "The Population: all 71 Statisticles" alone, no chapter and no group, with single programs and data under "More choices"',
        await page.isChecked('#w_all') && await page.isVisible('#w_all') && !(await page.isVisible('#w_chapter')) && !(await page.isVisible('#chapter')) && !(await page.isVisible('#w_group')) && !(await page.isVisible('#group')) &&
        (await page.locator('[aria-labelledby="s2"] > .choice:visible').count()) === 1 && /More choices: pick programs one by one, add data, add the Math Labs or a bonus game/.test(await page.textContent('#more > summary')) &&
        (await page.textContent('#effect')) === EFFECT_VC, await page.textContent('#effect'));
  await page.click('#load');
  t = await loaded();
  check('after a reload the folder is remembered (no second pick)', await page.evaluate(() => window.__picks) === 0);
  const f2 = folders(t).filter(f => !f1.includes(f));
  check('all the programs a second time: the 71 are there byte for byte with the student\'s own, and a second backup folder holds the 71 files that were replaced',
        JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC) && packPrg.concat(APP).every(n => same(t[C + n], packFile(n))) && small(t[C + 'OldHomework.hpprgm']) === '[11,12,13]' && f2.length === 1 &&
        JSON.stringify(inBackup(t, f2[0])) === JSON.stringify(packPrg.concat(APP).sort()) && hpOwn(t) && small(t[C + 'M1.hpmat']) === '[42,42,42,42]', f2);

  // ---- 4. all the programs, with the sample data ----
  await page.reload();
  await page.locator('#more > summary').click();
  await page.check('#rossi');
  let sum = await page.textContent('#summary');
  check('all the programs with the sample data: the summary names the data', sum === 'All 71 of the book\'s programs (the Population), and the data M1.', sum);
  await page.click('#load');
  t = await loaded();
  const f3 = folders(t).filter(f => !f1.includes(f) && !f2.includes(f));
  check('the sample data is M1 byte for byte, and the old M1 is in the third backup with the 71 files replaced', same(t[C + 'M1.hpmat'], sample) && f3.length === 1 &&
        JSON.stringify(inBackup(t, f3[0])) === JSON.stringify(packPrg.concat(APP).concat(['M1.hpmat']).sort()) && small(t['HP Prime/Loader backups/' + f3[0] + '/M1.hpmat']) === '[42,42,42,42]', f3.length && inBackup(t, f3[0]));
  nx = await page.textContent('#nextsteps');
  check('next steps: (v3i) nothing about an app; the data and DataLoad, by its name in the Program Catalog', !/is an app|press Apps/.test(nx) && /Statistics 1Var/.test(nx) && nx.includes('then run ' + CN('DataLoad') + ' to put the columns into its lists.'), nx);

  // ---- 4b. a click on another choice while a load is under way does not switch Load back on ----
  await page.reload();
  await strip([F('ChiTable'), F('Norm3')]);
  await page.locator('#more > summary').click();
  await page.evaluate(() => { window.__slow = LoaderCore.install; LoaderCore.install = async (c, f) => { await new Promise(r => setTimeout(r, 700)); return window.__slow(c, f); }; });
  await page.click('#load');
  await page.waitForFunction(() => /Loading \d+ files/.test(document.getElementById('status').textContent));
  await page.check('#w_pick');
  const midway = await page.isDisabled('#load');
  await page.evaluate(() => document.getElementById('load').click());
  t = await loaded();
  await page.check('#w_all');
  check('while a load is under way, choosing something else leaves Load off, and a second click starts nothing: what was chosen at the click (all the programs) is what is loaded, so the two that had been taken off are back',
        midway === true && JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC) && same(t[C + F('ChiTable')], packFile(F('ChiTable'))) && same(t[C + F('Norm3')], packFile(F('Norm3'))) &&
        !(await page.isDisabled('#load')), JSON.stringify(onCalc(t)));

  // ---- 5. programs ticked one by one are added ----
  await page.reload();
  await strip([F('ChiTable'), F('Norm3')]);
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  check('"Only the programs I tick": the list of 71 shows, each with what it does and its volume; nothing ticked, so Load is off',
        await page.isVisible('#proglist') && await page.locator('#proglist .prog .what').count() === 71 && (await page.textContent('label.prog:has(#p_TTestLabG) .ch')) === 'Volume I' &&
        (await page.textContent('label.prog:has(#p_TestChooser) .ch')) === 'Volume I, every part' && await page.isDisabled('#load') && /Nothing ticked yet/.test(await page.textContent('#summary')));
  await page.check('#p_Norm3'); await page.check('#p_ChiTable');
  check('two ticks: the summary names them', (await page.textContent('#summary')) === '2 programs ticked: ChiTable, Norm3.', await page.textContent('#summary'));
  const nb = folders(t).length;
  await page.click('#load');
  t = await loaded();
  check('ticked programs are added (two the student had taken off): the others and the student\'s own all stay; nothing was replaced, so no backup was made',
        JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC) && same(t[C + F('ChiTable')], packFile(F('ChiTable'))) &&
        same(t[C + F('Norm3')], packFile(F('Norm3'))) && APP.every(n => same(t[C + n], packFile(n))) && folders(t).length === nb && /Nothing needed moving/.test(await page.textContent('#report')), onCalc(t));

  // ---- 5b (v2u). an older copy of a program ticked by itself is moved into the backup; an older copy of a program
  // that is NOT being loaded stays where it is ----
  await page.reload();
  const seed = (name, bytes) => page.evaluate(async a => {
    const r = await navigator.storage.getDirectory();
    const d = await (await (await r.getDirectoryHandle('HP Prime')).getDirectoryHandle('Calculators')).getDirectoryHandle('Prime');
    const w = await (await d.getFileHandle(a[0], { create: true })).createWritable();
    await w.write(new Uint8Array(a[1])); await w.close();
  }, [name, bytes]);
  await seed('Norm3.hpprgm', [77, 78]);                 // Norm3 as a Loader before this one named it
  await seed('NormExplorer.hpprgm', [79]);              // and an older copy of a program that will not be ticked
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.check('#p_Norm3');
  const nb5 = folders(t);
  await page.click('#load');
  t = await loaded();
  {
    const f5 = folders(t).filter(f => !nb5.includes(f)), rep5 = await page.textContent('#report'), nx5 = await page.textContent('#nextsteps');
    check('v2u, an older copy of a program ticked by itself (Norm3.hpprgm beside ' + F('Norm3') + '): the older copy is in a new backup folder byte for byte, with the file that was replaced, and is no longer on the calculator; the new one is the pack\'s',
          f5.length === 1 && JSON.stringify(inBackup(t, f5[0])) === JSON.stringify(['Norm3.hpprgm', F('Norm3')].sort()) && small(t['HP Prime/Loader backups/' + f5[0] + '/Norm3.hpprgm']) === '[77,78]' &&
          !(C + 'Norm3.hpprgm' in t) && same(t[C + F('Norm3')], packFile(F('Norm3'))), f5.length && inBackup(t, f5[0]));
    check('... an older copy of a program that was NOT loaded (NormExplorer.hpprgm) stays where it is, and so does the student\'s own program',
          small(t[C + 'NormExplorer.hpprgm']) === '[79]' && small(t[C + 'OldHomework.hpprgm']) === '[11,12,13]' && JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC.concat(['NormExplorer.hpprgm']).sort()), onCalc(t));
    check('... the report says which file was the older copy, why it was moved, and where both files are',
          rep5.includes('The programs that were already on the calculator were left where they are, except an older copy of what was just loaded (Norm3.hpprgm), which was moved into the backup, ' + WHYOLD + '.') &&
          /The files that were replaced, and the older copy, are in Documents\\HP Prime\\Loader backups\\/.test(rep5) && /not deleted/.test(rep5), rep5);
    check('... and the next steps name the program as the Program Catalog shows it, ' + CN('Norm3') + ', and say what the label is', nx5.includes('Yours are: ' + CN('Norm3') + '. ' + LABELNOTE), nx5);
  }
  await strip(['NormExplorer.hpprgm']);

  // ---- 5c (v2v). a program with a version before it: its older copy under its earlier label (PowerViz_beta_ver01, as
  // starter pack v30 and Loader v2u put it on a calculator) and one under its plain name both go into the backup ----
  await page.reload();
  await seed('PowerViz_beta_ver01.hpprgm', [81, 82]);
  await seed('PowerViz.hpprgm', [83]);
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.check('#p_PowerViz');
  const nb5c = folders(t);
  await page.click('#load');
  t = await loaded();
  {
    const f5c = folders(t).filter(f => !nb5c.includes(f)), rep5c = await page.textContent('#report');
    check('v2v, a program with a version before it (' + CN('PowerViz') + ', whose older names are PowerViz and PowerViz_beta_ver01 to _ver08): an older copy under the first and one under the second are in a new backup folder byte for byte, ' +
          'with the file that was replaced, and neither is on the calculator; the new one is the pack\'s',
          CN('PowerViz') === 'PowerViz_beta_ver09' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05', 'PowerViz_beta_ver06', 'PowerViz_beta_ver07', 'PowerViz_beta_ver08']) &&
          f5c.length === 1 && JSON.stringify(inBackup(t, f5c[0])) === JSON.stringify(['PowerViz.hpprgm', 'PowerViz_beta_ver01.hpprgm', F('PowerViz')].sort()) &&
          small(t['HP Prime/Loader backups/' + f5c[0] + '/PowerViz_beta_ver01.hpprgm']) === '[81,82]' && small(t['HP Prime/Loader backups/' + f5c[0] + '/PowerViz.hpprgm']) === '[83]' &&
          !(C + 'PowerViz_beta_ver01.hpprgm' in t) && !(C + 'PowerViz.hpprgm' in t) && same(t[C + F('PowerViz')], packFile(F('PowerViz'))) &&
          JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC), f5c.length && inBackup(t, f5c[0]));
    check('... and the report says, in the plural, which files were the older copies and why they were moved',
          /except the older copies of what was just loaded \((PowerViz\.hpprgm, PowerViz_beta_ver01\.hpprgm|PowerViz_beta_ver01\.hpprgm, PowerViz\.hpprgm)\), which were moved into the backup, /.test(rep5c) &&
          rep5c.includes('which were moved into the backup, ' + WHYOLD + '.') && /The files that were replaced, and the older copies, are in Documents\\HP Prime\\Loader backups\\/.test(rep5c), rep5c);
  }

  // ---- 5d (v3l). a program that had another name: DrugSampLab's older copies under its old names, ExhibitLab_beta_ver01
  // (as pack v43 and Loader v3k put it on a calculator), ExhibitLab and SeizureLab, all go into the backup ----
  await page.reload();
  await seed('ExhibitLab_beta_ver01.hpprgm', [91, 92]);
  await seed('ExhibitLab.hpprgm', [93]);
  await seed('SeizureLab.hpprgm', [94]);
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.check('#p_DrugSampLab');
  const nb5d = folders(t);
  await page.click('#load');
  t = await loaded();
  {
    const f5d = folders(t).filter(f => !nb5d.includes(f)), rep5d = await page.textContent('#report');
    const OLD5D = ['ExhibitLab.hpprgm', 'ExhibitLab_beta_ver01.hpprgm', 'SeizureLab.hpprgm'], B5D = 'HP Prime/Loader backups/' + f5d[0] + '/';
    check('v3l, a program that had another name (' + CN('DrugSampLab') + ', which was ExhibitLab_beta_ver01, ExhibitLab and SeizureLab): the three older copies are in a new backup folder byte for byte, ' +
          'with the file that was replaced, and none is on the calculator; the new one is the pack\'s',
          CN('DrugSampLab') === 'DrugSampLab_beta_ver08' &&
          JSON.stringify(CAT0.programs.DrugSampLab.older) === JSON.stringify(['DrugSampLab', 'DrugSampLab_beta_ver01', 'DrugSampLab_beta_ver02', 'DrugSampLab_beta_ver03', 'DrugSampLab_beta_ver04', 'DrugSampLab_beta_ver05', 'DrugSampLab_beta_ver06', 'DrugSampLab_beta_ver07', 'SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']) &&
          f5d.length === 1 && JSON.stringify(inBackup(t, f5d[0])) === JSON.stringify(OLD5D.concat([F('DrugSampLab')]).sort()) &&
          small(t[B5D + 'ExhibitLab_beta_ver01.hpprgm']) === '[91,92]' && small(t[B5D + 'ExhibitLab.hpprgm']) === '[93]' && small(t[B5D + 'SeizureLab.hpprgm']) === '[94]' &&
          OLD5D.every(x => !(C + x in t)) && same(t[C + F('DrugSampLab')], packFile(F('DrugSampLab'))) &&
          JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC), f5d.length && inBackup(t, f5d[0]));
    check('... and the report names the three older copies and says why they were moved',
          OLD5D.every(x => rep5d.includes(x)) && rep5d.includes('which were moved into the backup, ' + WHYOLD + '.'), rep5d);
  }

  // ---- 6. a data file on its own: it is added, with DataLoad ----
  await page.reload();
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  const own3 = hpmat(4, 2, 7);
  await page.setInputFiles('#ownfile', { name: 'M3 (2).hpmat', mimeType: 'application/octet-stream', buffer: own3 });
  await page.waitForFunction(() => /M3\.hpmat/.test(document.querySelector('#ownlist').textContent), null, { timeout: 5000 }).catch(() => {});
  check('"M3 (2).hpmat", a browser\'s name for a second download, is taken as M3', /Your data: M3\.hpmat\./.test(await page.textContent('#ownlist')));
  check('a data file alone: DataLoad is ticked and held for it, Load is on, and the summary says why', await page.isChecked('#p_DataLoad') && await page.isDisabled('#p_DataLoad') && !(await page.isDisabled('#load')) &&
        (await page.textContent('#summary')) === 'No program chosen, and the data M3. DataLoad is added because the data need it.', await page.textContent('#summary'));
  await page.click('#load');
  t = await loaded();
  check('own data written as M3, with DataLoad, byte for byte; every program that was there stays', same(t[C + 'M3.hpmat'], own3) && same(t[C + F('DataLoad')], packFile(F('DataLoad'))) &&
        JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC), onCalc(t));

  // ---- 6b. nothing ticked, and the sample data alone ----
  await page.reload();
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.check('#rossi');
  check('nothing ticked and the sample data added: Load is on, and the page says the programs there stay', !(await page.isDisabled('#load')) && (await page.textContent('#effect')) === EFFECT_VC &&
        /^No program chosen, and the data M1\. DataLoad is added/.test(await page.textContent('#summary')), await page.textContent('#summary'));
  await page.click('#load');
  t = await loaded();
  check('... and every program is still there, with the sample data', JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC) && same(t[C + 'M1.hpmat'], sample), onCalc(t));

  // ---- 7. a data file is opened before it is taken ----
  await page.reload();
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.setInputFiles('#ownfile', { name: 'mydata.hpmat', mimeType: 'application/octet-stream', buffer: hpmat(1, 1) });
  await page.waitForFunction(() => /Not added/.test(document.querySelector('#ownlist').textContent), null, { timeout: 5000 }).catch(() => {});
  check('a badly named data file is refused with a reason', /M0\.hpmat to M9\.hpmat/.test(await page.textContent('#ownlist')));
  const refusedFor = async (name, buf, re) => {
    await page.setInputFiles('#ownfile', { name: name, mimeType: 'application/octet-stream', buffer: buf });
    await page.waitForFunction(n => document.querySelector('#ownlist').textContent.includes(n), name, { timeout: 5000 }).catch(() => {});
    const txt = await page.textContent('#ownlist');
    return re.test(txt) && !/Your data/.test(txt) ? true : txt;
  };
  let rf = await refusedFor('M4.hpmat', Buffer.from([1, 0, 20, 128]), /M4\.hpmat: it is too short to be a calculator matrix file/);
  check('a 4-byte file named M4.hpmat is refused: too short', rf === true, rf);
  rf = await refusedFor('M1.hpmat', Buffer.from('week,arrest,fin,age,prio\n20,1,0,27,3\n17,1,0,18,8\n'), /does not begin the way a calculator matrix file does/);
  check('a CSV file renamed M1.hpmat is refused: not a matrix file', rf === true, rf);
  rf = await refusedFor('M2.hpmat', hpmat(5, 2).subarray(0, 60), /its size does not match the rows and columns it names/);
  check('a matrix file cut short is refused', rf === true, rf);
  check('... and after three refusals nothing is chosen and Load is off', /Nothing ticked yet/.test(await page.textContent('#summary')) && await page.isDisabled('#load'));
  await page.check('#rossi');
  const own1 = hpmat(3, 1, 5);
  await page.setInputFiles('#ownfile', { name: 'M1.hpmat', mimeType: 'application/octet-stream', buffer: own1 });
  await page.waitForFunction(() => /Your data: M1\.hpmat/.test(document.querySelector('#ownlist').textContent), null, { timeout: 5000 }).catch(() => {});
  check('own M1 beside the sample data: the page says which one is used', /Your own M1\.hpmat is used; the sample data set would go into the same matrix, so it is left out/.test(await page.textContent('#summary')), await page.textContent('#summary'));
  await page.click('#load');
  t = await loaded();
  check('... and M1 on the calculator is the student\'s own file, not the sample', same(t[C + 'M1.hpmat'], own1));

  // ---- 8. the wrong folder, and a cancelled picker ----
  await page.reload();
  await page.evaluate(() => { window.__pickPath = ['HP Prime', 'Calculators']; });
  await page.click('#repick');
  await page.waitForFunction(() => /HP Prime itself/.test(document.getElementById('status').textContent));
  check('picking Calculators explains which folder to pick', true);
  await page.evaluate(() => { window.__pickPath = ['HP Prime', 'Skins']; });
  await page.click('#repick');
  await page.waitForFunction(() => /no calculator in it/.test(document.getElementById('status').textContent));
  check('picking an unrelated folder explains which folder to pick', true);
  await page.evaluate(() => { window.__pickPath = []; });       // the root above HP Prime, as if Documents
  await page.click('#repick');
  t = await loaded();
  check('picking Documents finds HP Prime inside it: all the programs are loaded', same(t[C + F('AnovaLab')], packFile(F('AnovaLab'))) &&
        JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC), onCalc(t));
  await page.evaluate(() => { window.showDirectoryPicker = async () => { throw new DOMException('cancelled', 'AbortError'); }; });
  await page.click('#repick');
  await page.waitForFunction(() => /No folder was chosen/.test(document.getElementById('status').textContent));
  check('cancelling the picker says nothing was loaded', true);

  // ---- 9. a real HP Prime, in a browser without WebHID: a group of chapters, as a zip for the Connectivity Kit ----
  // From here this page is a browser without WebHID (Firefox, Safari), where the Kit's way is the main line; Chrome and
  // Edge get the cable (part 13).
  await page.addInitScript(() => { Object.defineProperty(navigator, 'hid', { value: undefined, configurable: true }); });
  await page.reload();
  await page.check('#t_real');
  const GROUPS = await page.evaluate(() => CAT.groups), PROGS = await page.evaluate(() => CAT.programs);
  const filesOf = g => g.programs.map(n => PROGS[n].file).sort();
  const T9 = ['Volume I (data, probability, and distributions)', 'Volume I (sampling, estimates, and tests for means)', 'Volume I (counts, relationships, and groups)',
              'Volume II (research methods)', 'Volume III (evidence and likelihood ratios)', 'Volume III (data, error rates, and risk)', 'Volume III (FDAES by itself)', 'Volume III (FinanceLab by itself)',
              'Volume IV (advanced statistics)', 'Volume IV (EpiStats by itself)'];
  check('a real HP Prime: step 2 offers ten Samples and neither "All the programs" nor "One chapter" (neither calculator held all 30 on 18 Nov): (v3h) Volume I in three, in the order of a typical course, each with TestChooser; Volume II; Volume III in two (v3s), FDAES by itself and FinanceLab by itself; Volume IV and EpiStats by itself; every program is in a Sample',
        !(await page.isVisible('#w_all')) && !(await page.isVisible('#w_chapter')) && await page.isChecked('#w_group') && await page.isVisible('#group') &&
        JSON.stringify(GROUPS.map(g => g.title)) === JSON.stringify(T9) && JSON.stringify(GROUPS.map(g => g.id)) === JSON.stringify(T9.map((t, i) => 'g' + (i + 1))) &&
        JSON.stringify(await page.$$eval('#group option', o => o.map(x => x.value))) === JSON.stringify([''].concat(GROUPS.map(g => g.id))) &&
        names.every(n => GROUPS.some(g => g.programs.includes(n))) && GROUPS.every(g => g.programs.length >= (['g7', 'g8', 'g10'].includes(g.id) ? 1 : 3) && g.programs.every(n => names.includes(n))) &&
        GROUPS[6].programs.join() === 'FDAES' && GROUPS[7].programs.join() === 'FinanceLab' && GROUPS[9].programs.join() === 'EpiStats' &&
        GROUPS[4].programs.join() === 'BloodLab,DNAMixLR,EyewitnessLab,GlassLab,IDLab,LineupLab,LRLab,MatchLab,NetLab,PhotoGramLab,ProfileLab,TippettLab' && GROUPS[5].programs.join() === 'BenfordLab,DamagesLab,DrugSampLab,ErrorRate,JuryLab,MetaLab,RiskLab,SurvLab,TTestLab' &&
        GROUPS.slice(0, 3).every(g => g.programs.includes('TestChooser')) && GROUPS.every((g, i) => GROUPS.every((h, j) => i === j || !g.programs.some(n => n !== 'TestChooser' && h.programs.includes(n)))),
        JSON.stringify(GROUPS.map(g => [g.title, g.programs.length])));
  // v3h (round 87): the volumes are the catalog's, and each Sample is made from them
  const VOL = await page.evaluate(() => CAT.volumes), CHS = await page.evaluate(() => CAT.chapters);
  const volOf = n => VOL.find(v => v.programs.includes(n)).num;
  check('v3h: the catalog has the book\'s four volumes, which hold every program once (27, 12, 23 and 9) and no chapter; Samples 1 to 3 hold Volume I between them, each program once and TestChooser in each; every later Sample holds programs of one volume, the one its title names, and together they hold the later volumes; no Sample of more than one program holds a program of more than 250,000 characters',
        VOL.length === 4 && JSON.stringify(VOL.map(v => [v.num, v.programs.length])) === JSON.stringify([['I', 27], ['II', 12], ['III', 23], ['IV', 9]]) && CHS.length === 0 &&
        JSON.stringify(VOL.flatMap(v => v.programs).sort()) === JSON.stringify(names.slice().sort()) &&
        JSON.stringify(GROUPS.slice(0, 3).flatMap(g => g.programs.filter(n => n !== 'TestChooser')).concat(['TestChooser']).sort()) === JSON.stringify(VOL[0].programs.slice().sort()) &&
        GROUPS.slice(3).every(g => g.programs.every(n => volOf(n) === g.title.match(/^Volume ([IV]+) /)[1])) &&
        JSON.stringify(GROUPS.slice(3).flatMap(g => g.programs).sort()) === JSON.stringify(VOL.slice(1).flatMap(v => v.programs).sort()),
        JSON.stringify(GROUPS.map(g => g.programs)));
  const tagOf = n => page.$eval('label.prog:has(#p_' + n + ')', l => (l.querySelector('.ch') || { textContent: '' }).textContent);
  const TAGS = { FitCheck: 'Volume I', TTestLab: 'Volume III', TTestLabG: 'Volume I', DataLoad: 'Volume I', StudRange: 'Volume IV', RankLab: 'Volume I', CentralLimit: 'Volume I',
                 SampleLab: 'Volume I', EpiStats: 'Volume IV', AgreeLab: 'Volume II', BurrLab: 'Volume IV', TestChooser: 'Volume I, every part', ConfoundLab: 'Volume II', BiNorm3D: 'Volume IV',
                 TankLab: 'Volume I', MontyLab: 'Volume I', DiceLab: 'Volume I', CorrLab: 'Volume I', LRLab: 'Volume III', FDAES: 'Volume III', CheckLab: 'Volume II', FinanceLab: 'Volume III' };
  const tagsNow = {}; for (const n of Object.keys(TAGS)) tagsNow[n] = await tagOf(n);
  const tagsAll = {}; for (const n of names) tagsAll[n] = await tagOf(n);
  check('v3h: the tag beside a program in the list to tick names its volume (TTestLab: Volume III; ConfoundLab: Volume II; BiNorm3D: Volume IV; TTestLabG: Volume I), and TestChooser\'s says that it goes with every Sample of Volume I; every program has its volume\'s tag',
        JSON.stringify(tagsNow) === JSON.stringify(TAGS) && names.every(n => tagsAll[n] === (n === 'TestChooser' ? 'Volume I, every part' : 'Volume ' + volOf(n))), JSON.stringify(tagsNow));
  check('... with no group chosen yet the page asks for one, and there is nothing to download', (await page.textContent('#summary')) === 'Choose a part of the course in the list above.' && await page.isDisabled('#download3') && (await page.textContent('#effect')) === '',
        await page.textContent('#summary'));
  await page.selectOption('#group', 'g2');
  check('a real HP Prime: step 3 is the Connectivity Kit\'s steps, and there is no Load button to click',
        JSON.stringify(await steps(page)) === JSON.stringify(['1Which calculator?', '2Which programs?', '3Put them on your HP Prime with HP\'s Connectivity Kit', 'Something not working?']) &&
        !(await page.isVisible('#load')) && await page.isVisible('#download3') && await page.locator('#kitroute ol.steps > li').count() === 6, JSON.stringify(await steps(page)));
  check('... the summary names the group and its programs', (await page.textContent('#summary')) === 'Volume I (sampling, estimates, and tests for means): CentralLimit, CICatcher, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLabG.', await page.textContent('#summary'));
  check('... by the Kit the page takes nothing off a calculator, so it tells the student to make room by hand, and why', (await page.textContent('#effect')) ===
        'All the Statisticles programs do not fit in a calculator\'s memory at one time, so before these go on, take off the Statisticles programs you are not using now: in the calculator\'s Program Catalog, move the highlight to a name with the up and down arrow keys, then tap More, then Delete. You can leave any programs of your own right where they are. If the catalog lists an older copy of a program you are loading (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.', await page.textContent('#effect'));
  check('... the steps: download, unpack, start the Kit and plug in, drag onto the calculator\'s name, close the Kit, run', /Extract All/.test(await page.textContent('#step3real')) &&
        /drop it on the calculator's name/.test(await page.textContent('#step3real')) && /not into the Content box/.test(await page.textContent('#step3real')) && /Close the Connectivity Kit/.test(await page.textContent('#step3real')));
  const OLDAPP = 'CentralLimit was an app until it became a program. If your calculator still has the app (press Apps, and look for CentralLimit among the apps there), take the app off yourself, because the page can take only programs off a calculator: move the highlight to CentralLimit with the arrow keys, and press the Del key. If a short menu of Reset and Delete opens, which it does when CentralLimit was the last app you opened, choose Delete, and then tap OK when the calculator asks "Are you sure you want to delete this app?" The new CentralLimit is a program, so it is in the Program Catalog with the others.';
  check('... (v3i) for a Sample that holds CentralLimit, the note on an older CentralLimit app shows, with the steps that take it off by hand (Apps, the highlight, the Del key, Delete if a menu opens, OK); there is no note on dragging an app\'s folder or on starting an app',
        await page.isVisible('#realoldapp') && (await page.textContent('#realoldapp')) === OLDAPP && !(await page.isVisible('#realdata')) && !(await page.$('#realapp')) && !(await page.$('#realapp2')) &&
        !/hpappdir/.test(await page.textContent('#step3real')), await page.textContent('#realoldapp'));
  check('... Bonjour is one click away, folded', !(await page.isVisible('#kitroute .panel.warn')) && /The Kit does not show my calculator/.test(await page.textContent('#kitroute details > summary')));
  await page.locator('#kitroute details > summary').click();
  check('... and opens to how to check it', await page.isVisible('#kitroute details .panel.warn') && /Bonjour Service/.test(await page.textContent('#kitroute details')) && /Running/.test(await page.textContent('#kitroute details')));
  check('in a browser without WebHID the cable does not show for a real HP Prime: the Kit\'s steps are the page\'s main line, open, with no fold to click, under the Kit\'s own title',
        !(await page.isVisible('#cable')) && !(await page.isVisible('#kitsum')) && await page.evaluate(() => document.getElementById('kitfold').open) && (await page.textContent('#s3rtitle')) === 'Put them on your HP Prime with HP\'s Connectivity Kit');
  let [dl] = await Promise.all([page.waitForEvent('download'), page.click('#download3')]);
  check('Sample 2 downloads as HP_Prime_Sample_2.zip, the name the step shows', dl.suggestedFilename() === 'HP_Prime_Sample_2.zip' && (await page.textContent('#zipname3')) === 'HP_Prime_Sample_2.zip', dl.suggestedFilename());
  const zp = path.join(tmp, 'dl.zip'); await dl.saveAs(zp);
  const out = path.join(tmp, 'dl'); execFileSync('unzip', ['-q', zp, '-d', out]);
  const g7 = GROUPS.find(g => g.id === 'g2');
  let g7Same = true;
  for (const n of filesOf(g7)) {
    if (n.endsWith('.hpappdir')) { for (const f of fs.readdirSync(path.join(tmp, 'Copy these into Prime', n))) g7Same = g7Same && fs.readFileSync(path.join(out, n, f)).equals(packFile(n + '/' + f)); }
    else g7Same = g7Same && fs.readFileSync(path.join(out, n)).equals(packFile(n));
  }
  check('its zip: the Sample\'s eight programs, CentralLimit\'s among them, byte for byte, and nothing else', g7Same && g7.programs.length === 8 && g7.programs.includes('CentralLimit') && JSON.stringify(fs.readdirSync(out).sort()) === JSON.stringify(filesOf(g7)), fs.readdirSync(out));
  check('the status says what to do next', /Downloaded HP_Prime_Sample_2\.zip \(8 files\)\. Now go on to the next step/.test(await page.textContent('#dlstatus3')), await page.textContent('#dlstatus3'));
  await page.selectOption('#group', 'g3');
  const g10 = GROUPS.find(g => g.id === 'g3');
  check('a real HP Prime, a Sample without CentralLimit: its programs are named, and the note on an old CentralLimit app goes',
        (await page.textContent('#realprogs')) === ['AnovaLab', 'ChiTable', 'CorrLab', 'DiceLab', 'FitCheck', 'RankLab', 'ScatterLab', 'TestChooser'].map(CN).join(', ') && !(await page.isVisible('#realoldapp')), await page.textContent('#realprogs'));
  check('v2u, the Kit\'s steps: the last one says what the label at the end of each name is, and the paragraph under the steps says how to take an older copy of a program off by hand, and why',
        (await page.textContent('#kitroute ol.steps > li:last-child')).includes('Your programs are listed: ' + (await page.textContent('#realprogs')) + '. ' + LABELNOTE + ' Move the highlight to one with the up and down arrow keys, then tap Run. Do not tap the program\'s name, because a tap opens the program\'s text instead of running the program; if that happens, press Esc, then tap Run.') &&
        (await page.textContent('#kitroute')).includes('If the catalog lists an older copy of a program you just loaded (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.' + RENAMEDNAMES),
        await page.textContent('#kitroute ol.steps > li:last-child'));
  [dl] = await Promise.all([page.waitForEvent('download'), page.click('#download3')]);
  const zc = path.join(tmp, 'g3.zip'); await dl.saveAs(zc);
  const oc = path.join(tmp, 'g3'); execFileSync('unzip', ['-q', zc, '-d', oc]);
  check('Sample 3 downloads as HP_Prime_Sample_3.zip, holding its eight programs byte for byte (DiceLab among them)', dl.suggestedFilename() === 'HP_Prime_Sample_3.zip' && g10.programs.length === 8 && g10.programs.includes('DiceLab') &&
        JSON.stringify(fs.readdirSync(oc).sort()) === JSON.stringify(filesOf(g10)) && filesOf(g10).every(n => fs.readFileSync(path.join(oc, n)).equals(packFile(n))), fs.readdirSync(oc));
  await page.selectOption('#group', 'g3');
  await page.locator('#more > summary').click();
  await page.check('#rossi');
  check('... with data: the data note shows, names the file, and says it has not been tried on a real calculator; DataLoad joins a group that has not got it', await page.isVisible('#realdata') && (await page.textContent('#realdatanames')) === 'M1.hpmat' && /not yet tried on a real calculator/.test(await page.textContent('#realdata')) &&
        !GROUPS.find(g => g.id === 'g3').programs.includes('DataLoad') && (await page.textContent('#realprogs')).split(', ').includes(CN('DataLoad')) && (await page.textContent('#realdata')).includes('then run ' + CN('DataLoad') + ' to put its columns into the lists.') && /DataLoad is added because the data need it\./.test(await page.textContent('#summary')));
  await page.check('#t_vc');
  check('back to the Virtual Calculator: Load returns, the Kit steps and the groups go, and all the programs are chosen again, with the data', await page.isVisible('#load') && !(await page.isVisible('#step3real')) && await page.isChecked('#w_all') &&
        !(await page.isVisible('#group')) && (await page.textContent('#summary')) === 'All 71 of the book\'s programs (the Population), and the data M1.', await page.textContent('#summary'));
  check('the help has the Kit for the Virtual Calculator too, pointing at step 1', /Choose A real HP Prime in step 1/.test(await page.textContent('.help details:last-of-type')));
  check('the help says what became of a program that is gone: on a real HP Prime the book\'s other programs are taken off to make room and come back with their Sample; on the Virtual Calculator nothing is deleted',
        /On a real HP Prime: to make room, Send to the calculator takes the Statisticles programs that are not in the part of the course you chose off the calculator before it sends that part/.test(await page.textContent('.help')) &&
        /On the Virtual Calculator: loading never deletes a program\. One that it replaced, or an older copy that it moved out, is in Documents\\HP Prime\\Loader backups/.test(await page.textContent('.help')) &&
        (await page.textContent('.help')).includes('An older copy of a program that was sent (' + OLDERDEF + ') is taken off too, because the new copy takes its place.') && !/One chapter/.test(await page.evaluate(() => document.querySelector('main').innerText)));
  { const src = fs.readFileSync(PAGE, 'utf8');
    check('v2u, the help: a student who typed a name in Home is told that the Home name is not the catalog\'s name, with one program under both names',
          src.includes('<code class="excat">') && (await page.textContent('.help')).includes('so that ' + CN('TTestLabG') + ' in the catalog is ' + CAT0.programs.TTestLabG.home + ' in Home.') && CAT0.programs.TTestLabG.home === 'TTESTLABG' &&
          !/exactly as listed/.test(await page.textContent('.help')), (await page.textContent('.help')).match(/If you typed[^.]*\.[^.]*\./));
    check('v2t: wherever the page tells the student to click the Virtual Calculator\'s button, it names the button as the button reads, Load onto the Virtual Calculator (5 places, and no bare "click Load")',
          (src.match(/[Cc]lick (<b>)?Load onto the Virtual Calculator/g) || []).length === 5 && !/[Cc]lick (<b>)?Load(?! onto)/.test(src) && />Load onto the Virtual Calculator<\/button>/.test(src),
          (src.match(/[Cc]lick (<b>)?Load\b.{0,30}/g) || [])); }

  // ---- 9b. from the Data Loader (?data=1): the page opens ready for a data file ----
  const dpg = await ctx.newPage();
  await dpg.goto('http://localhost:8766/?data=1');
  check('from the Data Loader: a notice says what to click, no program is chosen, the data button is in sight, the list of 71 is not, and Load is off',
        await dpg.isVisible('#fromdl') && /Add a data file you were given/.test(await dpg.textContent('#fromdl')) && await dpg.isChecked('#w_pick') && await dpg.isVisible('label[for="ownfile"]') &&
        !(await dpg.isVisible('#proglist')) && (await dpg.textContent('#summary')) === 'No data file added yet.' && await dpg.isDisabled('#load'), await dpg.textContent('#summary'));
  const own2 = hpmat(2, 2, 3);
  await dpg.setInputFiles('#ownfile', { name: 'M2.hpmat', mimeType: 'application/octet-stream', buffer: own2 });
  await dpg.waitForFunction(() => /Your data: M2\.hpmat/.test(document.querySelector('#ownlist').textContent), null, { timeout: 5000 }).catch(() => {});
  check('... a file added: Load comes on, and the page says the data and DataLoad are all that go', !(await dpg.isDisabled('#load')) &&
        (await dpg.textContent('#summary')) === 'No program chosen, and the data M2. DataLoad is added because the data need it.' && (await dpg.textContent('#effect')) === EFFECT_VC, await dpg.textContent('#summary'));
  const tb = await readTree();
  await dpg.click('#load');
  await dpg.waitForSelector('#done:not([hidden])');
  t = await readTree();
  check('... loaded: M2 and DataLoad byte for byte, and every program that was there is still there', same(t[C + 'M2.hpmat'], own2) && same(t[C + F('DataLoad')], packFile(F('DataLoad'))) &&
        JSON.stringify(onCalc(t)) === JSON.stringify(onCalc(tb)), onCalc(t));
  await dpg.click('#w_pick');
  check('... and a click on "Only the programs I tick" brings out the list', await dpg.isVisible('#proglist'));
  check('without ?data=1 the notice is not shown', !(await page.isVisible('#fromdl')));
  const ipg = await ctx.newPage();
  await ipg.goto('file://' + path.join(path.dirname(PAGE), 'index.html') + '?data=1');
  await ipg.waitForFunction(() => !!document.getElementById('fromdl'), null, { timeout: 15000 }).catch(() => {});
  check('index.html carries ?data=1 on to the page, so the Data Loader\'s link to the folder\'s address opens it ready for the file',
        /PrimeLoader_v4i\.html\?data=1$/.test(ipg.url()) && await ipg.isVisible('#fromdl'), ipg.url());
  check('... and a browser with scripts off is still sent on, by the line in noscript', /<noscript><meta http-equiv="refresh" content="0; url=PrimeLoader_v4i\.html"><\/noscript>/.test(idx));

  // ---- 10. Firefox: no folder API, Firefox's user-agent ----
  const fctx = await browser.newContext({ acceptDownloads: true,
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0' });
  const p2 = await fctx.newPage();
  const errs2 = []; p2.on('pageerror', e => errs2.push(String(e)));
  await p2.addInitScript(() => { delete window.showDirectoryPicker; });
  await p2.goto('http://localhost:8766/');
  check('Firefox: its own route shows, the Edge route is hidden',
        await p2.isVisible('#mode-manual') && await p2.isVisible('#step3manual') && !(await p2.isVisible('#step3auto')));
  check('Firefox: named, with the reason in plain words', (await p2.textContent('#brname')) === 'Firefox' &&
        /never lets a web page put files into a folder/.test(await p2.textContent('#mode-manual')));
  check('Firefox: three numbered steps, and the third begins with closing the calculator', JSON.stringify(await p2.$$eval('.step:not([hidden]) .stepnum', e => e.map(x => x.textContent))) === '["1","2","3"]' &&
        /Close the Virtual Calculator/.test(await p2.textContent('#step3manual ol.steps > li:first-child')));
  check('Firefox: all the programs are ready to download, and the page says what is on the calculator stays', !(await p2.isDisabled('#download2')) && (await p2.textContent('#zipname')) === 'HP_Prime_all_programs.zip' &&
        (await p2.textContent('#effect')) === 'Programs already on your calculator stay there. An older copy of a program you are loading (' + OLDERDEF + ') stays there too, and the steps below tell you how to take the older copy out, ' + WHYOLD + '.');
  check('v2u, Firefox\'s steps: the programs are named as the Program Catalog shows them, the label is explained, and the step that unpacks says how to take an older copy out of the folder, with one program under both file names',
        (await p2.textContent('#manualprogs')) === names.filter(n => CAT0.programs[n].home).map(CN).join(', ') && (await p2.textContent('#step3manual ol.steps > li:last-child')).includes(LABELNOTE) &&
        (await p2.textContent('#manualolder')) === 'If you loaded these programs before, the Prime folder may still hold an older copy of one of them, which is ' + OLDERDEF + ': ' + LAST('AnovaLab') + '.hpprgm beside the new ' + F('AnovaLab') +
        ', for example, or the folder ' + LASTAPP + ' beside the new ' + F('CentralLimit') + ' (CentralLimit was an app, which is a folder, until it became a program).' + RENAMEDFILES + ' Delete each older copy from the Prime folder (click the older copy once, and then press the Delete key), ' + WHYOLD + '.' && await p2.isVisible('#manualolder') &&
        LAST('AnovaLab') === 'AnovaLab_beta_ver13' && LASTAPP === 'CentralLimit_beta_ver04.hpappdir' && LAST('CentralLimit') === 'CentralLimit_beta_ver12' && F('CentralLimit') === 'CentralLimit_beta_ver13.hpprgm',
        await p2.textContent('#manualolder'));
  check('Firefox: nothing to choose for the Virtual Calculator: no chapter and no group', await p2.isChecked('#w_all') && !(await p2.isVisible('#chapter')) && !(await p2.isVisible('#group')));
  const [fdl] = await Promise.all([p2.waitForEvent('download'), p2.click('#download2')]);
  check('Firefox: the download is HP_Prime_all_programs.zip', fdl.suggestedFilename() === 'HP_Prime_all_programs.zip', fdl.suggestedFilename());
  const fz = path.join(tmp, 'ff.zip'); await fdl.saveAs(fz);
  const fo = path.join(tmp, 'ff'); execFileSync('unzip', ['-q', fz, '-d', fo]);
  let allSame = true;
  for (const n of packed) {
    if (n.endsWith('.hpappdir')) { for (const f of fs.readdirSync(path.join(tmp, 'Copy these into Prime', n))) allSame = allSame && fs.readFileSync(path.join(fo, n, f)).equals(packFile(n + '/' + f)); }
    else allSame = allSame && fs.readFileSync(path.join(fo, n)).equals(packFile(n));
  }
  check('Firefox: the zip of everything holds all 71 programs at its top level, byte for byte', allSame && fs.readdirSync(fo).length === packed.length && packed.length === 71, fs.readdirSync(fo).length);
  check('Firefox: the status says what to do next', /Downloaded HP_Prime_all_programs\.zip \(71 files\)\. Now go on to the next step/.test(await p2.textContent('#dlstatus2')), await p2.textContent('#dlstatus2'));
  check('Firefox: (v3i) there is no note on starting an app, since CentralLimit is a program', !(await p2.$('#manualapp')) && !/press Apps/.test(await p2.textContent('#step3manual')), await p2.textContent('#step3manual'));
  await p2.locator('#more > summary').click();
  await p2.check('#rossi');
  check('Firefox: the data note shows when data is picked, and names DataLoad as the Program Catalog shows it', await p2.isVisible('#manualdata') &&
        (await p2.textContent('#manualdata')).includes('then run ' + CN('DataLoad') + ' to put the columns into its lists.'), await p2.textContent('#manualdata'));
  await p2.check('#w_pick');
  check('Firefox: with nothing but data chosen the zip is HP_Prime_data.zip', (await p2.textContent('#zipname')) === 'HP_Prime_data.zip');
  await p2.check('#t_real');
  check('Firefox, a real HP Prime: the Kit\'s steps show, and the note about Firefox and folders goes', await p2.isVisible('#step3real') && !(await p2.isVisible('#mode-manual')) && !(await p2.isVisible('#step3manual')));
  await p2.check('#w_group');
  check('Firefox, a real HP Prime: the groups show there too', await p2.isVisible('#group') && !(await p2.isVisible('#w_all')));
  check('Firefox on Windows: no notice at the top', !(await p2.isVisible('#platform')));
  check('Firefox: no errors in the page', errs2.length === 0, errs2);

  // ---- 11. a phone, a Mac, an old browser ----
  const phone = await (await browser.newContext({ userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36' })).newPage();
  await phone.addInitScript(() => { delete window.showDirectoryPicker; });
  await phone.goto('http://localhost:8766/');
  check('a phone: the notice says the page needs the computer, and gives the address', await phone.isVisible('#platform') &&
        /needs your computer/.test(await phone.textContent('#platformh')) && /phone or a tablet/.test(await phone.textContent('#platformp')) &&
        /http:\/\/localhost:8766\//.test(await phone.textContent('#platformp')), await phone.textContent('#platformp'));
  check('a phone: "that\'s fine, a few more clicks" is not shown', !(await phone.isVisible('#mode-manual')));
  const mac = await (await browser.newContext({ userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15' })).newPage();
  await mac.addInitScript(() => { delete window.showDirectoryPicker; });
  await mac.goto('http://localhost:8766/');
  check('a Mac: the notice says the steps were written for Windows, and points at "A real HP Prime" for the Kit', await mac.isVisible('#platform') && /written for Windows/.test(await mac.textContent('#platformh')) &&
        /Connectivity Kit/.test(await mac.textContent('#platformp')) && /A real HP Prime/.test(await mac.textContent('#platformp')), await mac.textContent('#platformp'));
  const old = await (await browser.newContext({ userAgent: WIN })).newPage();
  await old.addInitScript(() => { delete window.DecompressionStream; });
  await old.goto('http://localhost:8766/');
  await old.check('#t_real');
  check('a browser that cannot unpack: the notice says so, and Load and Download stay off', await old.isVisible('#platform') && /too old for this page/.test(await old.textContent('#platformh')) &&
        await old.isDisabled('#download3') && await old.evaluate(() => document.getElementById('load').disabled));

  // ---- 12. a narrow window, and the page as a file ----
  await page.setViewportSize({ width: 380, height: 800 });
  check('at a phone\'s width nothing runs off the side', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  await page.setViewportSize({ width: 1280, height: 720 });
  const p3 = await ctx.newPage();
  const errs3 = []; p3.on('pageerror', e => errs3.push(String(e)));
  await p3.goto('file://' + PAGE);
  check('opens as a local file without errors', errs3.length === 0 && (await p3.textContent('#summary')) === 'All 71 of the book\'s programs (the Population).', errs3);

  // ---- 13. the cable, at the page's test address, against a pretend calculator ----
  // (usb/tests/mock_prime_v3c.js: by default it does what the author's G2 and G1 did on 17 Nov 2026.  Not a calculator.)
  const MOCK = fs.readFileSync(path.join(__dirname, '..', 'usb', 'tests', 'mock_prime_v3c.js'), 'utf8');
  const PROGRAMS = path.join(__dirname, '..', '..', 'programs');
  const canon = s => s.replace(/\r\n?/g, '\n').replace(/\s+$/, '');
  const repoSource = n => { const f = fs.readdirSync(PROGRAMS).find(x => x.startsWith(n + '_')); return canon(fs.readFileSync(path.join(PROGRAMS, f), 'utf8')); };
  const CATALOG = await page.evaluate(() => CAT);
  // a program's source exactly as its file in the pack holds it
  const packSource = n => { const p = CATALOG.programs[n], f = packFile(p.files[0]); return f.subarray(p.src[0], p.src[1]).toString('utf16le').replace(/\0+$/, ''); };
  // v2v: every name that a program travelling by cable can have on a calculator, today's and the older ones, which is
  // what the cable takes off before a Sample of c programs goes on, less the c names being sent (64 since round 29)
  const ROOM = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src).reduce((t, n) => t + 1 + CATALOG.programs[n].oldercable.length, 0);      // v3i: oldercable
  const usbPage = async (mopts, query, hid) => {
    const c = await browser.newContext({ userAgent: WIN, acceptDownloads: true });
    const p = await c.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    if (hid !== false) await p.addInitScript({ content: MOCK + '\n;MockPrime.install(' + JSON.stringify(mopts || {}) + ');\n' });
    else await p.addInitScript(() => { Object.defineProperty(navigator, 'hid', { value: undefined, configurable: true }); });
    await p.goto('http://localhost:8766/' + (query === undefined ? '?usb=1' : query));
    // the page rests the calculator after each program (prime_usb_v3d.js, lullFor: 2 s and more); these tests ask for
    // none, to be quick, but for the one that passes rest: true and so drives the page as a student has it
    if (!(mopts && mopts.rest)) await p.evaluate(() => { if (typeof PrimeUSB !== 'object') return; const load = PrimeUSB.load; PrimeUSB.load = (l, pr, ui, o) => load(l, pr, ui, Object.assign({ lull: 0 }, o || {})); });
    return { p, errs };
  };
  // the load is over when Send can be clicked again and one of the two panels shows, or the status is a final word
  const usbEnd = (p, ms) => p.waitForFunction(() => !usbBusy && (!document.getElementById('usbdone').hidden || !document.getElementById('usbfail').hidden), null, { timeout: ms || 300000 });
  const state = p => p.evaluate(() => ({ status: document.getElementById('usbstatus').textContent, cls: document.getElementById('usbstatus').className,
    list: [...document.querySelectorAll('#usblist li')].map(x => x.className + ':' + x.children[1].textContent), done: !document.getElementById('usbdone').hidden, fail: !document.getElementById('usbfail').hidden,
    failh: document.getElementById('usbfailh').textContent, failp: document.getElementById('usbfailp').textContent, todo: [...document.querySelectorAll('#usbfaildo li')].map(x => x.textContent),
    report: [...document.querySelectorAll('#usbreport li')].map(x => x.textContent), next: [...document.querySelectorAll('#usbnext li')].map(x => x.textContent),
    bar: document.getElementById('usbbar').getAttribute('aria-valuenow'), barHidden: document.getElementById('usbbar').hidden, log: document.getElementById('usblog').textContent,
    sendOff: document.getElementById('usbsend').disabled, stopHidden: document.getElementById('usbstop').hidden, kitOpen: document.getElementById('kitfold').open, unload: window.onbeforeunload === null }));
  const prime = p => p.evaluate(() => { const m = window.__prime; return { programs: m.programs, arrived: m.arrived.map(a => ({ name: a.name, layout: a.layout, framing: a.framing, reports: a.reports, kept: a.kept, quiet: a.quiet })),
    fds: m.fds, outOfTurn: m.outOfTurn, nacks: m.nacks, statuses: m.statuses, asked: m.asked || 0, opens: m.opens || 0, closes: m.closes || 0, reportsIn: m.reportsIn, waits: m.waits.map(w => w.ms), last: m.lastLength, err: m.error || null, standing: !!m.standing, v2open: m.v2open }; });

  let u = await usbPage({});
  check('cable: the test address opens on "A real HP Prime", since that is what it is for', await u.p.isChecked('#t_real') && await u.p.isVisible('#cable'));
  await u.p.check('#t_vc');
  check('cable: nothing of it shows while the Virtual Calculator is chosen', !(await u.p.isVisible('#cable')) && !(await u.p.isVisible('#step3real')) && await u.p.isVisible('#load'));
  await u.p.check('#t_real');
  check('two ways: where both show, step 3 is called what Roger called it, "Two ways to load Statisticles onto a physical Prime G1 or G2 calculator", with Statisticles in italics as the book writes it',
        (await u.p.textContent('#s3rtitle')) === 'Two ways to load Statisticles onto a physical Prime G1 or G2 calculator' && await u.p.isVisible('#s3rtitle') &&
        (await u.p.textContent('#s3rtitle i')) === 'Statisticles' && await u.p.evaluate(() => getComputedStyle(document.querySelector('#s3rtitle i')).fontStyle === 'italic'));
  check('two ways: under the title, Roger\'s sentence as the book has it: we believe our method should work, and we have tested it, and are continually testing it; easier than the Kit, no mDNS (Bonjour) issue; 2) just in case; tell us on GitHub, with the Issues address as a link',
        await u.p.isVisible('#twoways') && (await u.p.textContent('#twoways')) === 'We believe our method should work, and we have tested it, and are continually testing it. It is easier to use than the Connectivity Kit, and it avoids the Kit\'s mDNS (Bonjour) issue. ' +
        'But just in case you have trouble with the Statisticles way, we also present 2), the official HP way. (And if something does go wrong, please be sure to let us know on our GitHub page, github.com/metcalfdds/hp-prime-statistics/issues.) Data files go only by 2).' &&
        (await u.p.textContent('#twoways i')) === 'Statisticles' && (await u.p.getAttribute('#twoways a', 'href')) === 'https://github.com/metcalfdds/hp-prime-statistics/issues');
  check('two ways: each has the name he gave it, "1) The Statisticles way: straight down the USB cable" and "2) The official HP way: the Connectivity Kit", in that order down the page under the sentence',
        await u.p.isVisible('#way1') && (await u.p.textContent('#way1')) === '1) The Statisticles way: straight down the USB cable' && (await u.p.textContent('#way1 i')) === 'Statisticles' &&
        (await u.p.textContent('#kitsum')) === '2) The official HP way: the Connectivity Kit' &&
        await u.p.evaluate(() => { const a = document.getElementById('twoways'), b = document.getElementById('way1'), c = document.getElementById('kitsum'); return a.getBoundingClientRect().top < b.getBoundingClientRect().top && b.getBoundingClientRect().top < c.getBoundingClientRect().top; }));
  check('two ways: right under 1) a line says what was tried and what it showed (a G2 in Chrome, a G1 in Edge, 18 November 2026; every download verified; a program or two then had to be checked before it would start, and the page says how), and nothing the page shows still says it is being tested',
        await u.p.isVisible('#cabletested') && (await u.p.textContent('#cabletested')) === 'Tried on the author\'s HP Prime G2 (in Chrome) and G1 (in Edge) on 18 November 2026: every download verified. When your programs are on, the page says how to run one.' &&
        !/being tested|this is that test|test address/i.test(await u.p.evaluate(() => document.documentElement.outerHTML.replace(/<(script|style)[^>]*>[^]*?<\/\1>/g, m => m.replace(/\/\*[^]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '')))));
  check('two ways: nowhere in what the page shows or can come to show (its comments aside, which keep the history) is either still called "the other way", "the first way" or "the second way"', !/other way|first way|second way/i.test(await u.p.evaluate(() => document.documentElement.outerHTML.replace(/<(script|style)[^>]*>[^]*?<\/\1>/g, m => m.replace(/\/\*[^]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '')))) &&
        /The first way: straight down the USB cable/.test(await u.p.evaluate(() => document.documentElement.outerHTML)));   // the second half shows the first is not empty: the words are still in the page's history comment, and only there
  check('cable: for a real HP Prime it is way 1): four steps and one button, which waits for a group to be chosen',
        await u.p.isVisible('#cable') && await u.p.locator('#cable ol.steps > li').count() === 4 &&
        await u.p.isVisible('#usbsend') && await u.p.isDisabled('#usbsend') && !(await u.p.isVisible('#usbstop')) && !(await u.p.isVisible('#load')));
  check('cable: the first step asks for a restart, if the student can (Roger, 18 Nov: "if possible, they should do a paperclip reset first before anything else"): the paper clip and the hole on the back, that programs and data stay, and what to do with no paper clip',
        /^If you can, restart the calculator first\. With a straightened paper clip, press lightly on the Reset button in the small hole on its back\./.test((await u.p.textContent('#cable ol.steps > li:first-child')).trim()) &&
        /on our own calculators, the programs that were there before the restart were all still there afterward\. If you don't have a paper clip handy, you can switch the calculator off and on instead: Shift, then On, and then On again\./.test(await u.p.textContent('#restart')) && await u.p.isVisible('#restart'));
  check('cable: its steps say to plug in and switch on at the Home screen, to close the Kit, and what the browser\'s small window is',
        /switch it on/.test(await u.p.textContent('#cable ol.steps')) && /Home screen/.test(await u.p.textContent('#cable ol.steps')) && /Connectivity Kit is open, close it/.test(await u.p.textContent('#cable ol.steps')) &&
        /^The first time, the browser opens a small window/.test(await u.p.textContent('#usbfirst')) && /Click its name, then click Connect/.test(await u.p.textContent('#usbfirst')));
  check('cable: the Connectivity Kit\'s steps are kept whole as way 2), folded under "2) The official HP way: the Connectivity Kit"',
        await u.p.isVisible('#kitsum') && (await u.p.textContent('#kitsum')) === '2) The official HP way: the Connectivity Kit' && !(await u.p.evaluate(() => document.getElementById('kitfold').open)) && !(await u.p.isVisible('#download3')) &&
        await u.p.locator('#kitroute ol.steps > li').count() === 6 && /Bonjour/.test(await u.p.textContent('#kitroute')) && /Drag each program file/.test(await u.p.textContent('#kitroute')));
  await u.p.click('#kitsum');
  check('... one click opens them: the download button and the six steps', await u.p.isVisible('#download3') && await u.p.isVisible('#kitroute ol.steps'));
  await u.p.click('#kitsum');
  check('cable: with no group chosen yet, the page asks for one and Send is off', (await u.p.textContent('#summary')) === 'Choose a part of the course in the list above.' && await u.p.isDisabled('#usbsend') && (await u.p.textContent('#usbstatus')) === '', await u.p.textContent('#usbstatus'));
  await u.p.selectOption('#group', 'g2');
  check('cable: (v3i) Sample 2 holds CentralLimit, a program now, so all eight go the Statisticles way and there is nothing to say before sending; the note on an old CentralLimit app shows, and the Kit\'s steps stay folded',
        (await u.p.textContent('#usbstatus')) === '' && !(await u.p.isDisabled('#usbsend')) && await u.p.isVisible('#cableoldapp') && (await u.p.textContent('#cableoldapp')) === OLDAPP &&
        !(await u.p.evaluate(() => document.getElementById('kitfold').open)), await u.p.textContent('#usbstatus'));
  await u.p.selectOption('#group', 'g1');
  const ch12 = CATALOG.groups.find(g => g.id === 'g1').programs.slice().sort((a, b) => a.localeCompare(b));
  check('cable: Sample 1 (' + ch12.join(', ') + '): nothing to say before sending, and no note on an old app', (await u.p.textContent('#usbstatus')) === '' && ch12.every(n => CATALOG.programs[n].src) && !(await u.p.isVisible('#cableoldapp')), await u.p.textContent('#usbstatus'));
  await u.p.click('#usbsend');
  await usbEnd(u.p);
  let st = await state(u.p), got = await prime(u.p);
  check('cable, Sample 1 to a G2: "Done. Your Statisticles programs are on the calculator.", the bar full, each program ticked, Send ready again and Stop gone',
        st.done && !st.fail && st.cls === 'status ok' && st.status === ch12.length + ' programs on the calculator, each download verified.' && st.bar === '100' &&
        (await u.p.textContent('#usbdone h3')) === 'Done. Your Statisticles programs are on the calculator.' && (await u.p.textContent('#usbdone h3 i')) === 'Statisticles' &&
        st.list.join() === ch12.map(n => 'ok:' + CN(n)).join() && !st.sendOff && st.stopHidden && st.unload, JSON.stringify([st.status, st.list, st.bar, st.sendOff]));
  check('... what the calculator holds is each program\'s source exactly as the pack\'s file holds it, character for character; and that is programs/ but for the blank space at its end',
        ch12.every(n => got.programs[CN(n)] === packSource(n)) && ch12.every(n => canon(got.programs[CN(n)]) === repoSource(n)) && Object.keys(got.programs).length === ch12.length,
        ch12.map(n => [n, (got.programs[CN(n)] || '').length, packSource(n).length]).join(' '));
  check('... sent the way both calculators kept: "FD 01 00 00 00 01 03" once in the old framing, then every program not compressed in the newer framing, 1,024-byte reports, none sent twice',
        got.fds.length === 1 && got.fds[0].kind === 'long' && got.fds[0].framing === 'old' && got.arrived.length === ch12.length && got.arrived.every(a => a.layout === 'v1' && a.framing === 'new' && a.kept) &&
        got.last === 1024 && got.outOfTurn === 0 && got.nacks === 0 && !got.err && got.opens === 1 && got.closes === 1, JSON.stringify([got.fds, got.arrived.length, got.last, got.outOfTurn, got.err, got.opens, got.closes]));
  check('... the page says what to do next (unplug the cable first, because a calculator on its cable runs slowly: Roger\'s G1, 18 Nov; Shift, Program; highlight, Run; no tap on a name, because a tap opens the program\'s text) and what happened (verified, character for character; the other Statisticles programs taken off to make room, the student\'s own left); (v3h) Sample 1 is ' + ch12.length + ' programs, and the page names the programs there only for a choice of 8 or fewer in the next steps and 12 or fewer in what happened, as it always has, so for 13 it says that they are all listed in the catalog and gives their number',
        st.next.length === 5 && st.next[0] === 'Unplug the cable from the calculator, because a calculator runs slowly while it is plugged into a computer.' &&
        /Shift, then Program/.test(st.next[1]) && st.next[1].includes((ch12.length <= 8 ? 'Yours are: ' + ch12.map(CN).join(', ') + '.' : 'Your programs are all listed there.') + ' ' + LABELNOTE) && /tap Run/.test(st.next[2]) &&
        st.next[3] === 'Look in the catalog for an older copy of a program that was just sent (' + OLDERDEF + '). The page asked the calculator to take the older copies off, and if one is still listed, take it off yourself (move the highlight to its name with the up and down arrow keys, tap More, then Delete), ' + WHYOLD + '.' && st.next[4] === 'Do not tap a program\'s name to choose it, because a tap opens the program\'s text, with Check at the bottom right, instead of running the program. If that happens, press Esc, and then tap Run: the program is highlighted now, and it runs. That tap is why a program sometimes seemed to start on the Check screen. If Run ever does nothing, move the highlight to the program, tap Edit, tap Check (it says "No errors in the program"), tap OK, press Esc, and tap Run; once is enough.' &&
        st.report[0].startsWith(ch12.length + ' programs went down the cable' + (ch12.length <= 12 ? ': ' + ch12.map(CN).join(', ') : '') + '. ') && /Each download was then verified: the copy on the calculator is the same, character for character\./.test(st.report[0]) && /^To make room, the Statisticles programs that are not in your choice were taken off first \(those that were there\), and programs of your own were left where they are\. To load another part of the course, choose it in step 2 and click Send again\.$/.test(st.report[1]) &&
        st.report[2] === 'The page also asked the calculator to take off any older copy of a program that it sent (' + OLDERDEF + '), ' + WHYOLD + '.' && /^It took \d+(\.\d)? seconds\.$/.test(st.report[3]),
        JSON.stringify([st.next, st.report]));
  check('... the details name the page, the browser, the calculator and the choice; say who answered and what each program did; end in a RESULT line; and hold neither the serial number nor more than twelve bytes of any message',
        /^HP Prime Loader, v4i, straight down the cable\. /.test(st.log) && /\nBrowser: Mozilla/.test(st.log) && /\nDevice: HP Prime G2 \(USB 03F0:2441\), "HP Prime"; reports of 1024 bytes in and 1024 out, by the calculator\.\n/.test(st.log) &&
        new RegExp('\\nChosen: Volume I \\(data, probability, and distributions\\); ' + ch12.length + ' programs, [\\d,]+ characters: ' + ch12.map(CN).join(', ') + '\\.\\n').test(st.log) && /It answered: firmware build 15751, "V2\.060\.650", version 01\./.test(st.log) &&
        ch12.every(n => new RegExp('\\n +\\d+\\.\\d\\d  ' + CN(n) + ': [\\d,]+ characters\\.\\n').test(st.log)) && (st.log.match(/Read back the same: /g) || []).length === ch12.length &&
        new RegExp('RESULT: all ' + ch12.length + ' programs on the calculator, each read back the same\\. [\\d,]+ reports carried the programs there and back; \\d+\\.\\d s in all\\.').test(st.log) && !/SECRET|SERIAL/.test(st.log) &&
        Math.max(...(st.log.match(/begins ((?:[0-9A-F]{2} ?)+)/g) || []).map(x => x.trim().split(' ').length - 1)) === 12, st.log.slice(0, 900));
  {
    // v2u: what the page takes off before a Sample goes on, read name by name from the details
    const line = st.log.split('\n').find(l => /Making room: /.test(l)) || '', room = line.replace(/^.*\): /, '').replace(/\.$/, '').split(', ');
    const cable = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src), others = cable.filter(n => !ch12.includes(n));
    const OLD = n => CATALOG.programs[n].oldercable;      // v2v: a program's older names; v3i: those that were programs
    check('v2u, the cable, what is taken off before Sample 1 goes on (' + room.length + ' names): each other program of the book under its name of today and each of its older names ' +
          '(v2v: PowerViz under PowerViz_beta_ver09, PowerViz and PowerViz_beta_ver01 to _ver08), the older copies of each program being sent, never the name being sent, never the bonus or anything else; (v3i) CentralLimit under its name of today, and under none of its older names that were apps, (v3s) but under the three that were programs',
          new RegExp('Making room: taking off the book\'s programs that are not in this choice, if they are there \\(' + (ROOM - ch12.length) + '\\): ').test(st.log) && room.length === ROOM - ch12.length && cable.length === 71 && room.includes(CN('CentralLimit')) && CATALOG.programs.CentralLimit.older.length === 13 && CATALOG.programs.CentralLimit.older.every(o => room.includes(o) === CLPROG.includes(o)) &&
          others.every(n => room.includes(CN(n)) && OLD(n).every(o => room.includes(o))) && ch12.every(n => OLD(n).every(o => room.includes(o)) && !room.includes(CN(n))) &&
          others.includes('PowerViz') && ['PowerViz_beta_ver09', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05', 'PowerViz_beta_ver06', 'PowerViz_beta_ver07', 'PowerViz_beta_ver08'].every(x => room.includes(x)) &&
          room.every(x => cable.some(n => x === CN(n) || OLD(n).includes(x))) && new Set(room).size === room.length, line.slice(0, 400));
  }
  await u.p.click('#usbdetails > summary');
  const [dlLog] = await Promise.all([u.p.waitForEvent('download'), u.p.click('#usbsave')]);
  const saved = fs.readFileSync(await dlLog.path(), 'utf8');
  check('... Save the details gives a text file named with the date, holding those lines and no serial number', /^PrimeLoader_cable_\d{4}-\d\d-\d\d_\d{4}\.txt$/.test(dlLog.suggestedFilename()) &&
        saved.replace(/\r\n/g, '\n') === st.log && !/SECRET|SERIAL/.test(saved) && /^Saved PrimeLoader_cable_.*\.txt in your Downloads folder\.$/.test(await u.p.textContent('#usbsaved')), dlLog.suggestedFilename());
  // a second group on the same page, without unplugging: the calculator speaks 03 already, and the first group makes way
  // (v2u: and two older copies, one of the program about to be sent and one of a program of another Sample)
  await u.p.evaluate(() => { window.__prime.programs.MyOwn = 'EXPORT MyOwn()\nBEGIN\nEND;'; window.__prime.programs.EpiStats = 'OLD EPISTATS'; window.__prime.programs.Norm3 = 'OLD NORM3'; });
  await u.p.selectOption('#group', 'g10');
  const ch5 = CATALOG.groups.find(g => g.id === 'g10').programs.slice().sort((a, b) => a.localeCompare(b));
  const after = await state(u.p);
  check('cable: choosing another group afterwards takes away what the page said of the finished load ("Done", the ticks, the bar), which was about other programs; the details stay',
        !after.done && !after.fail && after.list.length === 0 && after.barHidden && after.status === '' && /RESULT: all/.test(after.log), JSON.stringify([after.done, after.list, after.status]));
  check('... and the page says, before anything is sent, that the book\'s other programs are taken off first and the student\'s own stay', (await u.p.textContent('#effect')) ===
        'To make room, the Statisticles programs that are not in your choice are taken off the calculator first, and then these go on, because all the Statisticles programs do not fit in a calculator\'s memory at one time. Any programs of your own are left right where they are. An older copy of a program in your choice (' + OLDERDEF + ') is taken off as well, ' + WHYOLD + '.' &&
        (await u.p.locator('#effect i').allTextContents()).join() === 'Statisticles,Statisticles', await u.p.textContent('#effect'));
  await u.p.click('#usbsend');
  await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  check('cable: a second group without unplugging (Sample 10: ' + ch5.join(', ') + '): the browser\'s small window is not shown again, the calculator is not told "FD" again, the list starts afresh; the first group\'s programs are taken off to make room, and a program of the student\'s own stays',
        st.done && st.list.join() === ch5.map(n => 'ok:' + CN(n)).join() && got.fds.length === 1 && ch5.every(n => got.programs[CN(n)] === packSource(n)) && ch12.every(n => !(CN(n) in got.programs) && !(n in got.programs)) && !('EpiStats' in got.programs) && !('Norm3' in got.programs) &&
        got.programs.MyOwn === 'EXPORT MyOwn()\nBEGIN\nEND;' && Object.keys(got.programs).length === ch5.length + 1 && got.opens === 2 && got.closes === 2 && got.asked === 1 &&
        !/Told that this page speaks/.test(st.log) && /version 03\. Its reports/.test(st.log) && new RegExp('Making room: taking off the book\'s programs that are not in this choice, if they are there \\(' + (ROOM - ch5.length) + '\\): ').test(st.log) &&
        /  Done: \d+ deletes sent\./.test(st.log), JSON.stringify([st.list, got.fds.length, Object.keys(got.programs), st.report]));
  check('cable: Sample 10 is EpiStats by itself (sent to the author\'s G1 with two programs behind it, it would not run and the calculator reset; sent alone it ran: Roger, 18 Nov); (v3a; 260,000 since v3v, 250,000 before) every program of more than 260,000 characters is in a Sample by itself (EpiStats, FDAES and FinanceLab) and every Sample of more than one program holds none; (v3h) the rest of Volumes II and IV is one Sample each, of 12 and 8 programs (v4a: BetaDistLab joined Volume IV\'s), and (v3s) the rest of Volume III is two, of 12 (v3x: PhotoGramLab joined the first; v4a: BloodLab, EyewitnessLab and MatchLab too) and 9 (v4a: DamagesLab, DisparityLab and JuryLab joined the second; v4b: DisparityLab left it again); and the page explains the list of two names EpiStats shows when it is run',
        ch5.join() === 'EpiStats' && CATALOG.groups.filter(g => g.programs.includes('EpiStats')).length === 1 &&
        JSON.stringify(['g4', 'g5', 'g6', 'g9'].map(i => CATALOG.groups.find(g => g.id === i).programs.length)) === JSON.stringify([12, 12, 9, 8]) &&
        CATALOG.alone_at === 260000 && JSON.stringify(Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src && packSource(n).length > CATALOG.alone_at).sort()) === JSON.stringify(['EpiStats', 'FDAES', 'FinanceLab']) &&
        CATALOG.groups.every(g => g.programs.length === 1 || g.programs.every(n => !CATALOG.programs[n].src || packSource(n).length <= CATALOG.alone_at)) &&
        st.status === '1 program on the calculator, each download verified.' && st.next.length === 6 && /^Unplug the cable/.test(st.next[0]) && st.next[3] === 'EpiStats shows a list of two names when you run it, and the one to choose is the first, EpiStats.' && /^Look in the catalog for an older copy of a program that was just sent/.test(st.next[4]) && /^Do not tap a program's name to choose it, because a tap opens the program's text/.test(st.next[5]) &&
        /^EXPORT EpiStats\(\)/m.test(packSource('EpiStats')) && (packSource('EpiStats').match(/^EXPORT [A-Za-z0-9_]+\s*\(/mg) || []).length === 2,
        JSON.stringify([ch5, st.status, st.next, (packSource('EpiStats').match(/^EXPORT [A-Za-z0-9_]+\s*\(/mg) || [])]));
  check('cable: no errors in the page', u.errs.length === 0, u.errs);

  // the page as a student has it, with the rest after each program (the other cable tests here ask for no rest)
  u = await usbPage({ rest: true });
  await u.p.check('#t_real');
  await u.p.selectOption('#group', 'g1');
  await u.p.evaluate(() => { window.__says = []; const say = window.usbSay; window.usbSay = function (t, k) { window.__says.push(t); return say(t, k); }; });
  let tRest = Date.now();
  await u.p.click('#usbsend');
  await usbEnd(u.p);
  tRest = Date.now() - tRest;
  st = await state(u.p); got = await prime(u.p);
  {
    const says = await u.p.evaluate(() => window.__says), want = ch12.map(n => 2000 + Math.ceil(500 * packSource(n).replace(/\r\n?/g, '\n').length / 100000));
    const rests = says.filter(t => /^Giving the calculator/.test(t)), left = st.log.split('\n').filter(l => /was left alone for/.test(l));
    check('cable, the page as a student has it: after each program but the last the calculator is left alone, once the download is verified, for 2 s and 0.5 s more for each 100,000 characters on a G2 (' + want.slice(0, -1).map(x => (x / 1000).toFixed(2)).join(', ') +
          ' s for ' + ch12.slice(0, -1).join(', ') + '), the page says so while it waits, and the details say what each program was given (' + (tRest / 1000).toFixed(0) + ' s in all against the mock)',
          st.done && st.list.join() === ch12.map(n => 'ok:' + CN(n)).join() && ch12.every(n => got.programs[CN(n)] === packSource(n)) &&
          got.arrived.length === ch12.length && got.arrived.slice(0, -1).every((a, k) => a.quiet >= want[k] && a.quiet < want[k] + 4000) && got.arrived[ch12.length - 1].quiet === undefined &&
          rests.length === ch12.length - 1 && rests.every((t, k) => new RegExp('^Giving the calculator [23] seconds to get ' + CN(ch12[k]) + ' ready \\(' + (k + 1) + ' of ' + ch12.length + '\\) \\.\\.\\.$').test(t)) &&
          left.length === ch12.length - 1 && left.every((l, k) => new RegExp('\\(' + CN(ch12[k]) + ' was left alone for [23]\\.\\d\\d s after it was verified, \\d+\\.\\d\\d s after it arrived, before the next program began\\)').test(l)) &&
          tRest >= want.slice(0, -1).reduce((a, b) => a + b, 0),
          JSON.stringify([got.arrived.map(a => a.quiet), want, rests, left, tRest]));
    check('cable: no errors in the page', u.errs.length === 0, u.errs);
  }

  // every group in turn onto one pretend G2
  u = await usbPage({});
  await u.p.check('#t_real');
  await u.p.evaluate(() => { window.__prime.programs.MyOwn = 'EXPORT MyOwn()\nBEGIN\nEND;'; });
  let groupsOk = true; const groupNotes = []; const notSent = [];      // v3i: any Sample after which something was not sent this way
  for (const g of CATALOG.groups) {
    await u.p.selectOption('#group', g.id);
    await u.p.click('#usbsend');
    await usbEnd(u.p, 300000);
    const s = await state(u.p), m = await prime(u.p), want = g.programs.filter(n => CATALOG.programs[n].src).sort((a, b) => a.localeCompare(b));
    const ok = s.done && !s.fail && s.list.join() === want.map(n => 'ok:' + CN(n)).join() && want.every(n => m.programs[CN(n)] === packSource(n)) &&
               JSON.stringify(Object.keys(m.programs).sort()) === JSON.stringify(want.map(CN).concat(['MyOwn']).sort()) && m.outOfTurn === 0 && !m.err;
    groupsOk = groupsOk && ok; groupNotes.push(g.title + ': ' + (ok ? 'ok' : s.status + '|' + s.failh + '|' + Object.keys(m.programs).length));
    if (s.report.some(l => /^Not sent this way/.test(l)) || s.kitOpen) notSent.push(g.title);
  }
  check('cable, the ten groups one after another onto one G2: after each, the calculator holds that group\'s programs, each the pack\'s source character for character, with the student\'s own program, and none of the book\'s others',
        groupsOk && CATALOG.groups.length === 10, groupNotes.join('; '));
  check('... (v3i) every program of every Sample went by the cable, CentralLimit\'s Sample too: after none of them does the page say that something was not sent this way, or open the Kit\'s steps',
        notSent.length === 0, JSON.stringify(notSent));
  check('cable: no errors in the page', u.errs.length === 0, u.errs);

  // the largest group, onto a G1: 64-byte reports
  u = await usbPage({ product: 0x1541 });
  await u.p.check('#t_real');
  const big = CATALOG.groups.slice().sort((a, b) => b.chars - a.chars)[0], bigNames = big.programs.filter(n => CATALOG.programs[n].src).sort((a, b) => a.localeCompare(b));
  await u.p.selectOption('#group', big.id);
  let tAll = Date.now();
  await u.p.click('#usbsend');
  await usbEnd(u.p, 300000);
  tAll = Date.now() - tAll;
  st = await state(u.p); got = await prime(u.p);
  const reportsOf = (list, first, each) => list.reduce((s, n) => s + 1 + Math.ceil((10 + 2 * CN(n).length + 2 * packSource(n).length - first) / each), 0);      // v2u: the name that travels carries the label
  const sentBig = got.arrived.reduce((s, a) => s + a.reports, 0), bigWant = reportsOf(bigNames, 55, 63);
  check('cable, the largest group (' + big.title + ', ' + bigNames.length + ' programs by cable) to a G1 (' + (tAll / 1000).toFixed(0) + ' s against the mock): each arrives the pack\'s source character for character, in ' + sentBig.toLocaleString('en-US') +
        ' reports of 64 bytes, none sent twice; the mock, which stands at 240 reports\' worth of an answer, never stood long',
        st.done && big.id === 'g1' && bigNames.length === 13 && st.list.join() === bigNames.map(n => 'ok:' + CN(n)).join() && bigNames.every(n => got.programs[CN(n)] === packSource(n)) && sentBig === bigWant && sentBig > 30000 && got.last === 64 &&
        got.outOfTurn === 0 && got.waits.every(w => w < 250) && !got.err, JSON.stringify([st.status, st.failh, sentBig, bigWant, got.outOfTurn, Math.max(0, ...got.waits), got.err]));
  const namesCable = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src).sort((a, b) => a.localeCompare(b));
  const charsCable = namesCable.reduce((s, n) => s + packSource(n).length, 0);
  check('... counted, because the page\'s notes say it: the 71 programs that travel by cable are 7,993,994 characters, which would be 253,878 reports of a G1 and 15,670 of a G2, and they can stand on a calculator under 729 names in all, today\'s and the older ones (v2v); none has a CR in it; and no group is over 1,500,000 characters, the hard limit of v2x (Roger, 29 Nov 2026: "Then lets use a hard limit of 1.5 million for safety"; both calculators gave out near 2,000,000)',
        charsCable === 7993994 && reportsOf(namesCable, 55, 63) === 253878 && reportsOf(namesCable, 1015, 1023) === 15670 && ROOM === 729 && namesCable.length === 71 && namesCable.every(n => !/\r/.test(packSource(n))) &&
        CATALOG.groups.every(g => g.chars === g.programs.reduce((s, n) => s + (CATALOG.programs[n].src ? packSource(n).length : 0), 0) && g.chars <= CATALOG.limit) && CATALOG.limit === 1500000, [charsCable, reportsOf(namesCable, 55, 63), reportsOf(namesCable, 1015, 1023), CATALOG.groups.map(g => g.chars)].join(' '));
  check('... (v3h) the largest Sample holds no app, so the page says nothing of one and leaves the Kit\'s steps folded; the details name the G1 and its reports of 64 bytes', !st.report.some(l => /^Not sent this way/.test(l)) && !st.kitOpen && /Device: HP Prime G1 \(USB 03F0:1541\)/.test(st.log) &&
        /reports of 64 bytes in and 64 out/.test(st.log), JSON.stringify(st.report));
  check('... and the details stay readable: the page shows at most 1,500 lines of them', st.log.split('\n').length <= 1510, st.log.split('\n').length);
  check('cable: no errors in the page', u.errs.length === 0, u.errs);

  // ---- the slips ----
  u = await usbPage({ none: true });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p);
  check('slip: the browser\'s window closed with no calculator picked (or its list empty): "No calculator was chosen", what to look at (switched on, the cable, a cable that only charges), and Send ready again',
        st.fail && !st.done && st.failh === 'No calculator was chosen' && /so nothing was sent to the calculator\.$/.test(st.failp) && /switched on/.test(st.todo[0]) && /only charge/.test(st.todo[1]) && /then click Connect/.test(st.todo[2]) && !st.sendOff && st.barHidden && st.list.length === 0,
        JSON.stringify([st.failh, st.todo]));
  u = await usbPage({ busy: true });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p);
  check('slip: the Connectivity Kit left open, so the calculator cannot be opened: the page says to close the Kit and click again', st.fail && /could not open it/.test(st.failh) && /Close HP's Connectivity Kit/.test(st.todo[0]) && !st.sendOff, JSON.stringify([st.failh, st.todo]));
  u = await usbPage({ deadAfter: 0 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  let tS = Date.now();
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  check('slip: a calculator that does not answer (switched off at the wrong moment, or not at Home): said after 3 s, "Nothing was sent", press Home, pull the cable and push it in again; the Kit\'s steps open; one report went, the question',
        st.fail && st.failh === 'The calculator did not answer' && st.failp === 'The page asked the calculator who it is and waited, and no answer came back, so nothing was sent to it.' && /Home/.test(st.todo[0]) && /Pull its cable out/.test(st.todo[1]) && st.kitOpen && got.reportsIn === 1 && got.arrived.length === 0 &&
        Date.now() - tS < 6000 && !st.sendOff && /NO ANSWER: no answer within 3\.0 s\./.test(st.log), JSON.stringify([st.failh, st.todo, got.reportsIn, Date.now() - tS]));
  u = await usbPage({ fdOld: null });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  check('slip, not the student\'s: a calculator that still says version 01 after the "FD" (other software than the two it was proved on): nothing is sent, nothing about the calculator is changed, and the page points to the Kit and asks for the details',
        st.fail && /answers differently from the two this way was proved on/.test(st.failh) && /nothing was sent to it/.test(st.failp) && /Connectivity Kit/.test(st.todo[0]) && /Save the details/.test(st.todo[1]) && st.kitOpen &&
        got.arrived.length === 0 && !got.v2open && st.list.every(l => /^wait:/.test(l)), JSON.stringify([st.failh, got.arrived.length, got.v2open, st.list]));
  u = await usbPage({ drop: [CN(ch12[1])] });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  check('a program the calculator acknowledges and does not keep (' + ch12[1] + '): the load stops there; the one before it is ticked, this one crossed, the ones after never sent; the page does not say Done; ' +
        'it says to delete it if it is in the list and to use the Kit for it and the rest',
        st.fail && !st.done && st.failh === 'The download of ' + CN(ch12[1]) + ' did not verify' && /then verified the download\. The calculator does not have that program\./.test(st.failp) && /does not count it as loaded/.test(st.failp) && /marked ✓ is on the calculator, whole/.test(st.failp) &&
        st.list[0] === 'ok:' + CN(ch12[0]) && st.list[1] === 'bad:' + CN(ch12[1]) && st.list.slice(2).every(l => /^wait:/.test(l)) && got.arrived.length === 2 && /tap More, then Delete/.test(st.todo[0]) &&
        new RegExp('^Then use the official HP way \\(2, just below\\), for ' + CN(ch12[1]) + ' and the programs after it\\.$').test(st.todo[1]) && st.kitOpen && !st.sendOff, JSON.stringify([st.failh, st.failp, st.list, st.todo]));
  u = await usbPage({ cutAt: 5000 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p);
  check('a program damaged on the way: "What is on the calculator is not what was sent", nothing ticked, and the details say where the two part', st.fail && /What is on the calculator is not what was sent\./.test(st.failp) && st.list[0] === 'bad:' + CN(ch12[0]) &&
        /NOT THE SAME: 5,000 characters came back against [\d,]+ sent; the first difference is at character 5,001\./.test(st.log) && !/marked ✓/.test(st.failp), JSON.stringify([st.failp, st.list]));
  // the cable pulled out in the middle of a program; the browser's write never comes back (17 Nov, on the G2)
  // (the reports that have come from the host by the middle of the second program: the six of the opening, the first
  // program's, the request for it back and the acknowledgement of the answer, and thirty of the second)
  const first12 = 1 + Math.ceil((10 + 2 * CN(ch12[0]).length + 2 * packSource(ch12[0]).length - 1015) / 1023);
  u = await usbPage({ dieAt: 6 + (ROOM - ch12.length) + first12 + 2 + 30, hang: true, tellAfter: 300 });      // who-are-you and the rest (6), the deletes, the first program, its request (2), and 30 reports of the second
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  tS = Date.now();
  await u.p.click('#usbsend'); await usbEnd(u.p, (ROOM - ch12.length) * 300 + 30000);
  st = await state(u.p); got = await prime(u.p);
  check('slip: the cable pulled out in the middle of the second program, and the browser\'s write to it never comes back: the page says so within seconds (' + ((Date.now() - tS) / 1000).toFixed(1) +
        ' s here, of which the ' + (ROOM - ch12.length) + ' deletes that go before the programs take ' + ((ROOM - ch12.length) * 0.3).toFixed(1) + '), counts the first program and no other, and is ready to send again',
        st.fail && st.failh === 'The calculator went off the cable' && /The program marked ✓ is on the calculator, whole\./.test(st.failp) && new RegExp(CN(ch12[1]) + ' and the programs after it are not\\.').test(st.failp) &&
        st.list[0] === 'ok:' + CN(ch12[0]) && st.list[1] === 'bad:' + CN(ch12[1]) && st.list.slice(2).every(l => /^wait:/.test(l)) && got.arrived.length === 1 && Date.now() - tS < (ROOM - ch12.length) * 300 + 4200 && !st.sendOff && st.stopHidden && st.unload && /Plug it in again/.test(st.todo[0]) &&
        /THE CALCULATOR WENT OFF THE CABLE/.test(st.log), JSON.stringify([st.failh, st.failp, st.list, Date.now() - tS]));
  check('... no errors in the page', u.errs.length === 0, u.errs);
  u = await usbPage({ dieAt: 60 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p, (ROOM - ch12.length) * 300 + 30000);
  st = await state(u.p);
  check('slip: the cable pulled out and the browser says so at once: the same words', st.fail && st.failh === 'The calculator went off the cable' && !st.sendOff && u.errs.length === 0, JSON.stringify([st.failh, u.errs]));
  // a calculator still on its cable that takes nothing more (the author's G2 on 18 Nov at 16:11, at its 14th program)
  u = await usbPage({ stallAt: 6 + (ROOM - ch12.length) + first12 + 2 + 30 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.evaluate(() => { const open = PrimeUSB.open; PrimeUSB.open = async d => { const p = await open(d); p.limit = 1500; return p; }; });      // a minute, on the page; 1.5 s here
  await u.p.click('#usbsend'); await usbEnd(u.p, (ROOM - ch12.length) * 300 + 30000);
  st = await state(u.p);
  check('slip: a calculator still on its cable that takes nothing more, as a nearly full G2 did: "The calculator stopped responding", not "went off the cable"; the first program is marked done; what to do: unplug, off and on, send again, and make room if it happens again',
        st.fail && st.failh === 'The calculator stopped responding' && /^It took nothing from the page for a minute, which a nearly full calculator does\. The program marked ✓ is on the calculator, whole\. /.test(st.failp) &&
        st.list[0] === 'ok:' + CN(ch12[0]) && st.list[1] === 'bad:' + CN(ch12[1]) && /Unplug the cable\. If the calculator does not respond to its keys, switch it off and on again\./.test(st.todo[0]) &&
        /^Plug it in again, and click Send to the calculator again\.$/.test(st.todo[1]) && /^If it happens again, make room: in the calculator's Program Catalog, take off programs you are not using \(move the highlight to a name with the up and down arrow keys, tap More, then Delete\)\.$/.test(st.todo[2]) && /THE CALCULATOR STOPPED RESPONDING: the calculator did not take a report within/.test(st.log) &&
        !/WENT OFF THE CABLE/.test(st.log) && !st.sendOff && st.stopHidden, JSON.stringify([st.failh, st.failp, st.todo, st.list]));
  // Stop, clicked while the first program is being checked: the load ends after that program, not in it
  u = await usbPage({ lagMs: 900 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend');
  await u.p.waitForFunction(() => /^Verifying the download of /.test(document.getElementById('usbstatus').textContent), null, { timeout: (ROOM - ch12.length) * 300 + 60000 });
  const mid = await state(u.p);
  await u.p.click('#usbsend', { force: true, timeout: 2000 }).catch(() => {});     // a second click on Send while it runs
  await u.p.click('#usbstop');
  const saveMid = await u.p.isDisabled('#usbsave');
  const stopping = await u.p.textContent('#usbstop');
  await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  check('while a load runs, Save the details can be clicked (Roger, 18 Nov, with a send that stood: "The \'Save the details\' button doesn\'t work")', saveMid === false, saveMid);
  check('while a load runs: Send is off and Stop is there; leaving the page would be asked about, because the calculator is in the middle of a program',
        mid.sendOff && !mid.stopHidden && !mid.unload && !mid.done && !mid.fail && /^check:/.test(mid.list[0]), JSON.stringify([mid.sendOff, mid.stopHidden, mid.unload, mid.list]));
  check('slip: Stop, and a second click on Send, while the first program is being checked: the button says it stops after this program; that program is finished and ticked, the next is never begun; ' +
        'the browser was asked for the calculator once only',
        stopping === 'Stopping after this program ...' && st.fail && st.failh === 'Stopped' && st.list[0] === 'ok:' + CN(ch12[0]) && st.list.slice(1).every(l => /^wait:/.test(l)) && got.arrived.length === 1 &&
        got.programs[CN(ch12[0])] === packSource(ch12[0]) && got.asked === 1 && /were not sent/.test(st.failp) && /click Send to the calculator again/.test(st.todo[0]) && !st.sendOff && st.unload,
        JSON.stringify([stopping, st.failh, st.list, got.arrived.length, got.asked]));
  // the calculator's clock speaks while the first program is on its way (the G2 on 17 Nov)
  u = await usbPage({ tickOnReport: 1 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  check('the calculator\'s clock says "send again" just as each program\'s second report goes: every program still arrives the same, at the cost of one report sent twice each; the details show the "SEND AGAIN" lines',
        st.done && got.outOfTurn === ch12.length && got.nacks === ch12.length && ch12.every(n => got.programs[CN(n)] === packSource(n)) && (st.log.match(/"SEND AGAIN": report 02/g) || []).length === ch12.length &&
        /1 time a report was sent again/.test(st.log), JSON.stringify([st.done, got.outOfTurn, got.nacks]));
  // v2u: programs ticked one by one, by the cable: the older copy of each program sent is taken off, and nothing else
  u = await usbPage({});
  await u.p.check('#t_real');
  await u.p.click('#more > summary'); await u.p.check('#w_pick'); await u.p.check('#p_Norm3'); await u.p.check('#p_ChiTable');
  await u.p.evaluate(() => { const m = window.__prime.programs; m.MyOwn = 'EXPORT MyOwn()\nBEGIN\nEND;'; m.Norm3 = 'OLD NORM3'; m.BayesTree = 'OLD BAYESTREE'; });
  check('v2u, programs ticked one by one for a real HP Prime where the cable works: the page says that what is there stays, but for an older copy of a program that goes down the cable',
        (await u.p.textContent('#effect')) === 'Programs already on your calculator stay there. All the Statisticles programs do not fit in a calculator\'s memory at one time, so tick only a few. ' +
        'The one exception is an older copy of a program that goes down the cable (' + OLDERDEF + '), which is taken off, ' + WHYOLD + '.', await u.p.textContent('#effect'));
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  {
    const line = st.log.split('\n').find(l => /Making room: /.test(l)) || '';
    check('... sent: the two programs are on the calculator under their labeled names, the older copy of one of them (Norm3) is gone, an older copy of a program that was not ticked (BayesTree) and the student\'s own program are still there; ' +
          'a delete was sent for each older name of the two (twenty deletes, because ChiTable has nine older names and Norm3 eleven); and the page says what stayed and what it asked the calculator to take off',
          st.done && st.list.join() === ['ChiTable', 'Norm3'].map(n => 'ok:' + CN(n)).join() && got.programs[CN('Norm3')] === packSource('Norm3') && got.programs[CN('ChiTable')] === packSource('ChiTable') &&
          !('Norm3' in got.programs) && got.programs.BayesTree === 'OLD BAYESTREE' && got.programs.MyOwn === 'EXPORT MyOwn()\nBEGIN\nEND;' && Object.keys(got.programs).length === 4 &&
          line.endsWith('if they are there (20): ' + ['ChiTable', 'Norm3'].reduce((a, n) => a.concat(CATALOG.programs[n].older), []).join(', ') + '.') && /\(20\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, ChiTable_beta_ver05, ChiTable_beta_ver06, ChiTable_beta_ver07, ChiTable_beta_ver08, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04, Norm3_beta_ver05, Norm3_beta_ver06, Norm3_beta_ver07, Norm3_beta_ver08, Norm3_beta_ver09, Norm3_beta_ver10\.$/.test(line) && st.report[1] === 'The programs that were already on the calculator were left where they are. One with the same name as a program sent was replaced by it.' &&
          st.report[2] === 'The page also asked the calculator to take off any older copy of a program that it sent (' + OLDERDEF + '), ' + WHYOLD + '.' &&
          st.next[1].includes('Yours are: ' + CN('ChiTable') + ', ' + CN('Norm3') + '. ' + LABELNOTE) && st.report[0].startsWith('2 programs went down the cable: ' + CN('ChiTable') + ', ' + CN('Norm3') + '. '),
          JSON.stringify([st.list, Object.keys(got.programs), line, st.report, st.next[1]]));
    check('... no errors in the page', u.errs.length === 0, u.errs);
  }
  // nothing chosen yet
  u = await usbPage({});
  await u.p.check('#t_real');
  check('slip: a real HP Prime with no group picked: Send is off, and the page says to choose a group', await u.p.isDisabled('#usbsend') && (await u.p.textContent('#summary')) === 'Choose a part of the course in the list above.' && (await u.p.textContent('#usbstatus')) === '');
  // nothing in the choice that the cable carries
  u = await usbPage({});
  await u.p.check('#t_real');
  await u.p.click('#more > summary'); await u.p.check('#w_pick'); await u.p.check('#p_CentralLimit');
  check('(v3i) only CentralLimit ticked, a program now: Send is on, the page has nothing to say before sending, the note on an old CentralLimit app shows, and the Kit\'s steps stay folded',
        !(await u.p.isDisabled('#usbsend')) && (await u.p.textContent('#usbstatus')) === '' && await u.p.isVisible('#cableoldapp') &&
        !(await u.p.evaluate(() => document.getElementById('kitfold').open)), await u.p.textContent('#usbstatus'));
  await u.p.check('#p_DataLoad'); await u.p.check('#rossi');
  check('... with DataLoad ticked too and the sample data: Send is on for the two programs, and the data is named as going by the Kit',
        !(await u.p.isDisabled('#usbsend')) && /^Ready to send 2 programs\. M1 \(data\) does not travel the Statisticles way: it goes by the official HP way, 2\) below\.$/.test(await u.p.textContent('#usbstatus')), await u.p.textContent('#usbstatus'));
  await u.p.setViewportSize({ width: 380, height: 800 });
  check('cable: at a phone\'s width nothing runs off the side', await u.p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  // a calculator that fills up, as the author's G1 did on 18 Nov at 15:41 (all 30 sent; full after 15; the 16th kept empty)
  u = await usbPage({ product: 0x1541, room: 250000 });
  await u.p.check('#t_real'); await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend');
  await usbEnd(u.p, 300000);
  { const st = await state(u.p), got = await u.p.evaluate(() => ({ h: document.getElementById('usbfailh').textContent, p: document.getElementById('usbfailp').textContent, d: document.getElementById('usbfaildo').textContent, kit: document.getElementById('kitfold').open }));
    check('a calculator with no room left (here for the third program, ' + ch12[2] + '): "The calculator is full", the two before it marked done, it marked bad, and what to do: delete its empty entry, make room, send again',
          st.fail && got.h === 'The calculator is full' && st.list.filter(x => /^ok:/.test(x)).length === 2 && st.list.indexOf('bad:' + CN(ch12[2])) === 2 &&
          new RegExp('It took ' + CN(ch12[2]) + ' in and kept only its name').test(got.p) && /The 2 programs marked ✓ are on the calculator, whole\./.test(got.p) &&
          new RegExp('Move the highlight to ' + CN(ch12[2]) + ' with the up and down arrow keys \\(it shows 0 KB\\), tap More, then Delete\\.').test(got.d) && /Make room: take off programs you are not using now, the same way \(move the highlight to the name, tap More, then Delete\)\./.test(got.d) &&
          /Then click Send to the calculator again\./.test(got.d) && new RegExp('NOT KEPT: the calculator took all of ' + CN(ch12[2])).test(st.log), JSON.stringify([got, st.list])); }

  // the plain address, as every student opens it (v2f: the cable for every student)
  u = await usbPage({}, '');
  check('the plain address opens on the Virtual Calculator, as always', await u.p.isChecked('#t_vc') && await u.p.isVisible('#load') && !(await u.p.isVisible('#cable')));
  await u.p.check('#t_real');
  check('the plain address in Chrome or Edge, for a real HP Prime: the two ways, under their title, with the cable\'s button and the Kit folded below as 2)', await u.p.isVisible('#cable') && await u.p.evaluate(() => PrimeUSB.supported() && usbOn && !usbAsked) &&
        await u.p.isVisible('#usbsend') && await u.p.isVisible('#kitsum') && await u.p.isVisible('#twoways') && !(await u.p.isVisible('#nocable')) && !(await u.p.evaluate(() => document.getElementById('kitfold').open)) &&
        (await u.p.textContent('#s3rtitle')) === 'Two ways to load Statisticles onto a physical Prime G1 or G2 calculator');
  await u.p.selectOption('#group', 'g1');
  await u.p.click('#usbsend');
  await usbEnd(u.p);
  { const st = await state(u.p);
    check('... and Send puts a group on a pretend G2 from the plain address, each download verified', st.done && !st.fail && st.list.length === ch12.length && st.list.every(x => /^ok:/.test(x)), JSON.stringify(st).slice(0, 400)); }
  u = await usbPage({}, '?usb=1', false);
  await u.p.check('#t_real');
  check('at the test address in a browser that cannot reach a USB device (Firefox, Safari): no cable, no dead button, no "two ways"; the Kit\'s steps are the main line as before, and no error',
        !(await u.p.isVisible('#cable')) && await u.p.evaluate(() => !PrimeUSB.supported() && usbAsked && !usbOn) && await u.p.isVisible('#download3') && !(await u.p.isVisible('#kitsum')) && !(await u.p.isVisible('#twoways')) &&
        (await u.p.textContent('#s3rtitle')) === 'Put them on your HP Prime with HP\'s Connectivity Kit' && u.errs.length === 0, u.errs);

  const NOCABLE = ' cannot reach a calculator on its USB cable, so this page shows the official HP way, the Connectivity Kit, below. In Google Chrome or Microsoft Edge it can also send the programs straight down the cable, the Statisticles way.';
  check('a student\'s slip, a real HP Prime in a browser that cannot reach it on its cable: one sentence says so and names Chrome and Edge, above the Kit\'s steps, which are whole and work',
        await u.p.isVisible('#nocable') && (await u.p.textContent('#nocable')) === 'This browser' + NOCABLE && (await u.p.textContent('#nocable i')) === 'Statisticles' &&
        await u.p.evaluate(() => { const a = document.getElementById('nocable').getBoundingClientRect().top, b = document.getElementById('download3').getBoundingClientRect().top; return a < b; }) &&
        await u.p.isVisible('#download3') && u.errs.length === 0, u.errs);
  await u.p.check('#t_vc');
  check('... and it is not shown for the Virtual Calculator, which needs no cable', !(await u.p.isVisible('#nocable')));
  {
    const c = await browser.newContext({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0', acceptDownloads: true });
    const fp = await c.newPage(), ferrs = [];
    fp.on('pageerror', e => ferrs.push(String(e)));
    await fp.addInitScript(() => { delete window.showDirectoryPicker; Object.defineProperty(navigator, 'hid', { value: undefined, configurable: true }); });
    await fp.goto('http://localhost:8766/?usb=1');
    await fp.check('#t_real');
    check('... in Firefox the sentence names Firefox', await fp.isVisible('#nocable') && (await fp.textContent('#nocable')) === 'Firefox' + NOCABLE && ferrs.length === 0, ferrs);
    await c.close();
  }
  u = await usbPage({}, '?usb=1');
  await u.p.check('#t_real');
  check('... and it is not shown where the cable works (Chrome or Edge): there the two ways show', !(await u.p.isVisible('#nocable')) && await u.p.isVisible('#cable') && await u.p.isVisible('#twoways'));
  u = await usbPage({}, '', false);
  await u.p.check('#t_real');
  check('... and at the plain address, in a browser that cannot reach a USB device, the sentence shows too, above the Kit\'s steps',
        await u.p.isVisible('#nocable') && !(await u.p.isVisible('#cable')) && await u.p.isVisible('#download3') && u.errs.length === 0, u.errs);

  // ---- 14 (v2p). the bonus, Sudoku, under "More choices" ----
  {
    const B = CATALOG.bonus && CATALOG.bonus.Sudoku;
    const bonusFile = fs.readFileSync(path.join(tmp, 'Bonus (optional)', B.file));      // v2u: Sudoku_beta_verNN.hpprgm
    const bsrc = B ? bonusFile.subarray(B.src[0], B.src[1]).toString('utf16le').replace(/\0+$/, '') : '';
    const EX = path.join(__dirname, '..', '..', 'extras', 'sudoku');
    const exSrc = canon(fs.readFileSync(path.join(EX, fs.readdirSync(EX).find(x => /^Sudoku_beta_ver\d\d\.txt$/.test(x))), 'utf8'));
    check('bonus: the catalog has Sudoku as a bonus, checked, its source in the pack the same as extras/sudoku/\'s but for the blank space at its end; it is not one of the 71 and in no Sample',
          !!B && CATALOG.bonus_checked.Sudoku === true && B.files.length === 1 && B.files[0] === B.file && /^Sudoku_beta_ver\d\d\.hpprgm$/.test(B.file) && B.calc + '.hpprgm' === B.file && B.older[0] === 'Sudoku' && canon(bsrc) === exSrc && !('Sudoku' in CATALOG.programs) &&
          Object.keys(CATALOG.programs).length === 71 && !CATALOG.groups.some(g => g.programs.includes('Sudoku')), JSON.stringify(B && [B.version, B.src, B.bytes]));
    const bp = await ctx.newPage(), berrs = [];
    bp.on('pageerror', e => berrs.push(String(e)));
    await bp.goto('http://localhost:8766/');
    await bp.evaluate(async () => {           // the calculator is closed for this part: no lock
      const t = await (await (await navigator.storage.getDirectory()).getDirectoryHandle('HP Prime')).getDirectoryHandle('Temp');
      try { await t.removeEntry('HPEmuInstance.lock'); } catch (e) { }
    });
    await bp.click('#more > summary');
    check('bonus: under "More choices", one box of its own, not ticked, with its words; the list to tick still has 71 programs, and the Population is still the 71',
          await bp.locator('#bonuslist input[type=checkbox]').count() === 1 && !(await bp.isChecked('#b_Sudoku')) &&
          /^Add the bonus game Sudoku, just for fun: a Sudoku puzzle game that keeps a record of the games you finish\.\s?Sudoku is an extra, not one of the book\'s programs, so it goes onto the calculator only when this box is ticked, together with whatever else you choose, and this page never takes it off a calculator\.$/.test((await bp.textContent('#bonuslist')).replace(/\s+/g, ' ').trim()) &&
          await bp.locator('#proglist .prog input').count() === 71 && (await bp.textContent('#summary')) === 'All 71 of the book\'s programs (the Population).', (await bp.textContent('#bonuslist')).replace(/\s+/g, ' '));
    await bp.check('#b_Sudoku');
    check('bonus: ticked beside the Population, the summary names it after the 71', (await bp.textContent('#summary')) === 'All 71 of the book\'s programs (the Population), and Sudoku, the bonus game.', await bp.textContent('#summary'));
    const had = (await readTree())[C + B.file];
    await bp.click('#load');
    await bp.waitForFunction(() => /every file read back and checked/.test(document.getElementById('status').textContent) || !document.getElementById('running').hidden);
    await bp.waitForSelector('#done:not([hidden])', { timeout: 60000 });
    let bt = await readTree(), brep = await bp.textContent('#report');
    check('bonus, Virtual Calculator, the Population and Sudoku: (v3i) 72 files went on, the 71 programs, CentralLimit\'s among them, and Sudoku, Sudoku.hpprgm byte for byte as the pack\'s bonus file, and the 71 program files too',
          had === undefined && same(bt[C + B.file], bonusFile) && /^72 files went onto the calculator, and each was read back and checked\./.test(brep) && packPrg.length === 71 &&
          packPrg.every(n => same(bt[C + n], packFile(n))), brep);
    // Sudoku alone: "Only the programs I tick", none ticked, and the bonus's box
    await bp.reload();
    await bp.click('#more > summary');
    await bp.check('#w_pick');
    await bp.check('#b_Sudoku');
    check('bonus alone: the summary says only that, and Load is on', (await bp.textContent('#summary')) === 'Sudoku, the bonus game.' && !(await bp.isDisabled('#load')), await bp.textContent('#summary'));
    await bp.click('#load');
    await bp.waitForSelector('#done:not([hidden])', { timeout: 60000 });
    bt = await readTree(); brep = await bp.textContent('#report');
    check('bonus alone: 1 file went on, Sudoku.hpprgm, byte for byte (the box and the label are two blocks, so their words meet without a space in textContent)', /^1 file went onto the calculator, and it was read back and checked\.|^1 file went onto the calculator/.test(brep) &&
          same(bt[C + B.file], bonusFile), brep);
    check('bonus: no errors on its page', berrs.length === 0, berrs);
    await bp.close();
    // the cable: Sample 1 and Sudoku, then Sample 2 without it
    const ub = await usbPage({});
    await ub.p.check('#t_real');
    await ub.p.selectOption('#group', 'g1');
    await ub.p.click('#more > summary');
    await ub.p.check('#b_Sudoku');
    await ub.p.evaluate(() => { window.__prime.programs.Sudoku = 'OLD SUDOKU'; });      // v2u: an older copy of the bonus, which goes when the bonus is sent
    const c1 = CATALOG.groups.find(g => g.id === 'g1').programs.slice().sort((a, b) => a.localeCompare(b));
    check('bonus, cable: the summary names Sample 1 and the bonus', (await ub.p.textContent('#summary')) === 'Volume I (data, probability, and distributions): ' + c1.join(', ') + ', and Sudoku, the bonus game.', await ub.p.textContent('#summary'));
    await ub.p.click('#usbsend');
    await usbEnd(ub.p);
    let bst = await state(ub.p), bgot = await prime(ub.p);
    check('bonus, cable: every program and Sudoku on the calculator, each download verified; Sudoku\'s source is the pack\'s, character for character, and extras/sudoku/\'s but for the blank space at its end',
          bst.done && !bst.fail && bst.status === (c1.length + 1) + ' programs on the calculator, each download verified.' && bgot.programs[B.calc] === bsrc && canon(bgot.programs[B.calc]) === exSrc && !('Sudoku' in bgot.programs) &&
          c1.every(n => bgot.programs[CN(n)] === packSource(n)) && Object.keys(bgot.programs).length === c1.length + 1, JSON.stringify([bst.status, Object.keys(bgot.programs)]));
    check('bonus, cable: the log\'s "Chosen:" line names the bonus', new RegExp('\\nChosen: Volume I \\(data, probability, and distributions\\), and the bonus Sudoku; ' + (c1.length + 1) + ' programs, ').test(bst.log), bst.log.split('\n').find(l => /^Chosen/.test(l)));
    await ub.p.check('#b_Sudoku', { force: true });
    await ub.p.uncheck('#b_Sudoku');
    await ub.p.evaluate(() => { window.__prime.programs.Sudoku = 'OLD SUDOKU'; });      // v2u: and one that stays, because the bonus is not sent this time
    await ub.p.selectOption('#group', 'g2');
    await ub.p.click('#usbsend');
    await usbEnd(ub.p);
    bst = await state(ub.p); bgot = await prime(ub.p);
    const c4 = CATALOG.groups.find(g => g.id === 'g2').programs;
    check('bonus, cable: a later Sample without it leaves Sudoku on the calculator, under its labeled name and under an older name too (the page never takes the bonus off unless it is sending the bonus), while the Statisticles not in that Sample are taken off',
          bst.done && bgot.programs[B.calc] === bsrc && bgot.programs.Sudoku === 'OLD SUDOKU' && c4.filter(n => CATALOG.programs[n].src).every(n => bgot.programs[CN(n)] === packSource(n)) && c4.includes('CentralLimit') &&
          Object.keys(bgot.programs).filter(n => n !== B.calc && n !== 'Sudoku').every(n => c4.map(CN).includes(n)), JSON.stringify(Object.keys(bgot.programs)));
    check('bonus, cable: no errors on its page', ub.errs.length === 0, ub.errs);
  }

  // ---- 15 (v3o). a Math Lab that had another name: FirstDigitLab_Claude was BenfordLab_Claude, whose old copy goes
  // into the backup when the Math Labs go onto the Virtual Calculator, and off a real calculator by the cable ----
  {
    const ltmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pl-labs-'));
    execFileSync('unzip', ['-q', path.join(__dirname, '..', '..', 'math-theory-claude', 'MathLabs_hpprgm.zip'), '-d', ltmp]);
    const labFile = n => fs.readFileSync(path.join(ltmp, n + '.hpprgm'));
    const L = CATALOG.labs || {}, FD = L.FirstDigitLab_Claude, labNames = Object.keys(L).sort((a, b) => a.localeCompare(b));
    const labSrc = n => labFile(n).subarray(L[n].src[0], L[n].src[1]).toString('utf16le').replace(/\0+$/, '');
    check('v3o, the Math Labs: twelve, FirstDigitLab_Claude 1.07 among them, checked, and BenfordLab_Claude not; its older name is BenfordLab_Claude, as a file and for the cable, ' +
          'and CAT.renamed has it; no other lab has an older name; each lab\'s size is its file\'s in math-theory-claude/MathLabs_hpprgm.zip',
          labNames.length === 12 && !!FD && !('BenfordLab_Claude' in L) && FD.version === '1.07' && FD.file === 'FirstDigitLab_Claude.hpprgm' && CATALOG.labs_checked.FirstDigitLab_Claude === true &&
          JSON.stringify(FD.older) === '["BenfordLab_Claude"]' && JSON.stringify(FD.olderfiles) === '["BenfordLab_Claude.hpprgm"]' && JSON.stringify(FD.oldercable) === '["BenfordLab_Claude"]' &&
          JSON.stringify(CATALOG.renamed.FirstDigitLab_Claude) === '["BenfordLab_Claude"]' &&
          labNames.filter(n => n !== 'FirstDigitLab_Claude').every(n => L[n].older.length === 0 && L[n].olderfiles.length === 0 && L[n].oldercable.length === 0) &&
          labNames.every(n => L[n].bytes === labFile(n).length), JSON.stringify(FD));
    const R150 = { CollatzLab_Claude: '1.03', EuclidLab_Claude: '1.05', FirstDigitLab_Claude: '1.07', GoldbachLab_Claude: '1.05', LogicLab_Claude: '1.07',
                   PerfectNumberLab_Claude: '1.06', PiDigitsLab_Claude: '1.06', PrimeRaceLab_Claude: '1.06', PrimeSpiralLab_Claude: '1.07',
                   PvsNPLab_Claude: '1.04', RiemannLab_Claude: '1.04', TwinPrimeLab_Claude: '1.07' };
    check('v3r, the Math Labs carry their versions, (v4f) those of round 150, and all twelve are checked: ' + Object.keys(R150).map(n => n + ' ' + R150[n]).join(', '),
          Object.keys(R150).sort().join() === labNames.slice().sort().join() && labNames.every(n => L[n].version === R150[n] && CATALOG.labs_checked[n] === true),
          JSON.stringify(labNames.map(n => [n, L[n].version, CATALOG.labs_checked[n]])));
    // the Virtual Calculator: the Math Labs alone, with an old BenfordLab_Claude.hpprgm in the calculator's folder
    const lp = await ctx.newPage(), lerrs = [];
    lp.on('pageerror', e => lerrs.push(String(e)));
    await lp.goto('http://localhost:8766/');
    await lp.evaluate(async () => {           // the calculator is closed for this part: no lock
      const t = await (await (await navigator.storage.getDirectory()).getDirectoryHandle('HP Prime')).getDirectoryHandle('Temp');
      try { await t.removeEntry('HPEmuInstance.lock'); } catch (e) { }
    });
    await seed('BenfordLab_Claude.hpprgm', [95, 96]);
    await lp.click('#more > summary');
    await lp.check('#w_pick');
    await lp.check('#mathlabs');
    const nb15 = folders(await readTree());
    await lp.click('#load');
    await lp.waitForSelector('#done:not([hidden])', { timeout: 60000 });
    const lt = await readTree(), lrep = await lp.textContent('#report');
    const f15 = folders(lt).filter(f => !nb15.includes(f)), B15 = 'HP Prime/Loader backups/' + f15[0] + '/';
    check('v3o, the Math Labs alone on the Virtual Calculator, with an old BenfordLab_Claude.hpprgm there: the twelve go on, each byte for byte as the Math Labs zip has it, ' +
          'and the old copy is in a new backup folder, alone and byte for byte, and no longer on the calculator',
          labNames.every(n => same(lt[C + n + '.hpprgm'], labFile(n))) && f15.length === 1 && JSON.stringify(inBackup(lt, f15[0])) === '["BenfordLab_Claude.hpprgm"]' &&
          small(lt[B15 + 'BenfordLab_Claude.hpprgm']) === '[95,96]' && !(C + 'BenfordLab_Claude.hpprgm' in lt), JSON.stringify([f15, f15.length && inBackup(lt, f15[0])]));
    check('... and the report names the old copy and says why it was moved', lrep.includes('BenfordLab_Claude.hpprgm') && lrep.includes(WHYOLD), lrep);
    await lp.close();
    // the cable: the Math Labs alone, with an old BenfordLab_Claude on the calculator
    const ul = await usbPage({});
    await ul.p.check('#t_real');
    await ul.p.click('#more > summary');
    await ul.p.check('#w_pick');
    await ul.p.check('#mathlabs');
    await ul.p.evaluate(() => { window.__prime.programs.BenfordLab_Claude = 'OLD BENFORD'; });
    await ul.p.click('#usbsend');
    await usbEnd(ul.p);
    const lst = await state(ul.p), lgot = await prime(ul.p);
    check('v3o, the Math Labs alone by the cable, with an old BenfordLab_Claude on the calculator: the twelve go on, each download verified and each source the Math Labs zip\'s, ' +
          'character for character, and BenfordLab_Claude is taken off',
          lst.done && !lst.fail && labNames.every(n => lgot.programs[n] === labSrc(n)) && !('BenfordLab_Claude' in lgot.programs), JSON.stringify([lst.status, Object.keys(lgot.programs)]));
    check('v3o, the Math Labs: no errors on their pages', lerrs.length === 0 && ul.errs.length === 0, lerrs.concat(ul.errs));
  }

  check('no errors in the page', errors.length === 0, errors);
  console.log(`\n${pass} PASS, ${fail} FAIL`);
  await browser.close(); srv.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
