const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  await p.goto('file://' + __dirname + '/index.html'); await p.evaluate(() => window.ready);
  for (const t of process.argv.slice(2).map(Number)) {
    await p.evaluate(t => render(t), t);
    await p.screenshot({ path: `${__dirname}/prev/p_${String(t.toFixed(2)).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 82 });
  }
  await b.close();
})();
