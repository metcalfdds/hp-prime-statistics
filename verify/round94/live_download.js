const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('https://statisticles.com/download?nc=' + Date.now(), { waitUntil: 'networkidle', timeout: 60000 });
  const info = await p.evaluate(() => ({
    ids: ['prime', 'one-at-a-time', 'hp50g', 'numworks', 'sudoku', 'ios'].map(i => [i, !!document.getElementById(i)]),
    games: Array.from(document.querySelectorAll('a')).filter(a => /Roulette|Blackjack|Keno|Sudoku|games\//i.test(a.href + ' ' + a.textContent)).map(a => [a.textContent.replace(/\s+/g, ' ').trim().slice(0, 50), a.href]),
    zips: Array.from(new Set(Array.from(document.querySelectorAll('a')).map(a => a.href).filter(h => /\.zip|starter-pack|prime-loader|data-loader/.test(h)))),
    mail: Array.from(new Set(Array.from(document.querySelectorAll('a[href^="mailto:"], a[href*="email-protection"]')).map(a => a.getAttribute('href').slice(0, 60)))) }));
  console.log(JSON.stringify(info, null, 1));
  await b.close();
})();
