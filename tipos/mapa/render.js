// Renderiza o mapa quadro a quadro em 1080x1920 (palco de 720x1280 com fator 1,5).
//   DUR=97.04 node render.js <worker> <total>          -> ../frames/f00000.jpg ...
//   node render.js previa 5 20.5 40                    -> ../prev/p_005.00.jpg ...
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1.5 });
  p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  await p.goto('file://' + __dirname + '/index.html'); await p.waitForFunction(() => window.ready); await p.evaluate(() => window.ready);
  if (process.argv[2] === 'previa') {
    fs.mkdirSync('../prev', { recursive: true });
    for (const t of process.argv.slice(3).map(Number)) { await p.evaluate(t => render(t), t); await p.screenshot({ path: `../prev/p_${t.toFixed(2).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 84 }); }
  } else {
    const DUR = +(process.env.DUR || await p.evaluate(() => window.DUR)), N = Math.ceil(DUR * 30), W = +process.argv[2], K = +process.argv[3];
    fs.mkdirSync('../frames', { recursive: true });
    for (let i = W; i < N; i += K) { await p.evaluate(t => render(t), i / 30); await p.screenshot({ path: `../frames/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 93 }); }
    console.log('worker', W, 'ok, N =', N);
  }
  await b.close();
})();
