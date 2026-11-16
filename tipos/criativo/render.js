// node render.js <pasta-trabalho> <idioma> <worker> <total>   ex.: node render.js /tmp/hati/work pt 0 4
// O index.html e copiado para a pasta de trabalho; DUR vem de <idioma>/cenas.js; quadros em <idioma>/frames/.
const { chromium } = require('playwright'); const fs = require('fs');
const [dir, d, Wk, K] = [process.argv[2], process.argv[3], +process.argv[4], +process.argv[5]];
const ts = process.argv.slice(6).map(Number);     // tempos avulsos = modo previa (grava em <idioma>/prev)
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  await p.goto('file://' + dir + '/index.html?d=' + d); await p.waitForFunction(() => window.ready); await p.evaluate(() => window.ready);
  if (ts.length) {
    fs.mkdirSync(`${dir}/${d}/prev`, { recursive: true });
    for (const t of ts) { await p.evaluate(t => render(t), t); await p.screenshot({ path: `${dir}/${d}/prev/p_${t.toFixed(2).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 84 }); }
  } else {
    fs.mkdirSync(`${dir}/${d}/frames`, { recursive: true });
    const N = Math.ceil((await p.evaluate(() => window.DUR)) * 30);
    for (let i = Wk; i < N; i += K) { await p.evaluate(t => render(t), i / 30); await p.screenshot({ path: `${dir}/${d}/frames/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 93 }); }
    console.log('worker', Wk, 'ok, N =', N);
  }
  await b.close();
})();
