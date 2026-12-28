const { chromium } = require('playwright');
// DUR = duração do áudio em segundos. O narrar.py imprime o valor a usar.
// Ex.: DUR=97.4 node render.js 0 2 &  DUR=97.4 node render.js 1 2
const DUR = +(process.env.DUR || 115.77);
const FPS = 30, N = Math.ceil(DUR * FPS), W = +process.argv[2], K = +process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  await p.goto('file://' + __dirname + '/index.html'); await p.evaluate(() => window.ready);
  for (let i = W; i < N; i += K) {
    await p.evaluate(t => render(t), i / FPS); await p.evaluate(() => Promise.all([...document.querySelectorAll('img.vid')].map(i => i.decode().catch(() => 0))));
    await p.screenshot({ path: `../frames/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
  }
  await b.close();
})();
