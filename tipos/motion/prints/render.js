// node render.js <worker> <total>   — DUR vem do cenas.js
const { chromium } = require('playwright');
const FPS = 30, Wk = +process.argv[2], K = +process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + __dirname + '/index.html'); await p.evaluate(() => window.ready);
  const N = Math.ceil((await p.evaluate(() => window.DUR)) * FPS);
  for (let i = Wk; i < N; i += K) {
    await p.evaluate(t => render(t), i / FPS);
    await p.screenshot({ path: `${__dirname}/frames/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 93 });
  }
  await b.close(); console.log('worker', Wk, 'ok, N =', N);
})();
