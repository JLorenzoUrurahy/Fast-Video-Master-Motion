// Print da pagina do artigo, em viewport de celular. O Chromium nao le HTTPS_PROXY sozinho.
const { chromium } = require('playwright');
(async () => {
  const proxy = process.env.HTTPS_PROXY || process.env.https_proxy;
  const b = await chromium.launch({ proxy: proxy ? { server: proxy } : undefined });
  const ctx = await b.newContext({ viewport: { width: 430, height: 880 }, deviceScaleFactor: 3,
    userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36', isMobile: true });
  const p = await ctx.newPage();
  const falhas = new Set();
  p.on('requestfailed', r => { try { falhas.add(new URL(r.url()).host); } catch (e) {} });
  try {
    await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 45000 });
  } catch (e) { console.log('goto:', e.message.split('\n')[0]); }
  await p.waitForTimeout(6000);
  const info = await p.evaluate(() => ({ titulo: document.title, alt: document.documentElement.scrollHeight,
    h1: (document.querySelector('h1') || {}).innerText || null, fonte: getComputedStyle(document.body).fontFamily, bg: getComputedStyle(document.body).backgroundColor }));
  console.log(JSON.stringify(info));
  await p.screenshot({ path: 'site-topo.png' });
  await p.screenshot({ path: 'site-longo.png', clip: { x: 0, y: 0, width: 430, height: Math.min(info.alt, 2600) }, fullPage: true });
  console.log('hosts que falharam:', [...falhas].join(', ') || 'nenhum');
  await b.close();
})();
