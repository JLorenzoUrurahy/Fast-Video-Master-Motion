const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + __dirname + '/index.html'); await p.evaluate(() => window.ready);
  const ts = process.argv.slice(2).map(Number);
  for (const t of ts) { await p.evaluate(t => render(t), t); await p.screenshot({ path: `../prev_${t}.jpg`, type: 'jpeg', quality: 80 }); }
  await b.close();
})();
