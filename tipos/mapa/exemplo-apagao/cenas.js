// Cenas do video de teste (apagao de 17/11). O audio daquele teste era de outro criador: serve so de exemplo de formato, nunca publicar.
window.DUR = 115.77;
window.CAM = [[0,-5,28,1],[12,-5,28,1.06],[14.2,12,50,3.2],[16.5,10,50,3.4],[18.0,138,37,4.2],[22.6,138,37,4.4],[23.4,82,42,1.6],[27.2,82,42,1.7],[28.5,-5,28,1],[37,-5,28,1.07],[38.8,-5,28,1.07],[39.8,-98,40,2.6],[45.2,-98,40,2.75],[46.2,-5,28,1],[64,-5,28,1.1],[65,-55,-14,2.5],[71.6,-55,-14,2.65],[72.6,-5,28,1],[117,-5,28,1.15]];
window.HL = [['eu',14.4,17.2,'c'],['uk',15.6,17.2,'c'],['jp',16.6,22.6,'c'],['ua',23.4,27.3,'r'],['jp',24.7,27.3,'y'],['us',39.2,45.3,'r'],['br',64.3,71.7,'c']];
window.TINT = [[37, 64, 'rgba(255,70,90,.55)'], [95.7, 102, 'rgba(255,70,90,.45)'], [87.3, 95.7, 'rgba(120,255,170,.25)'], [102, 117, 'rgba(190,110,255,.5)']];
window.ITENS = [
  T(0.1, 11.8, '17 NOV • “APAGÃO MUNDIAL”', 170),
  Em(2.9, 7.1, '1f4a1', 150, 440), Em(3.9, 7.1, '1f96b', 290, 410), Em(5.1, 7.1, '1f4b5', 430, 440), Em(6.0, 7.1, '1fa99', 570, 410),
  Em(7.9, 9.9, '2753', 360, 450, 150),
  Em(10.0, 11.9, '1f4b8', 360, 440, 140), T(10.1, 11.9, 'Você vai <span class="rr">perder dinheiro</span>', 640),
  T(12.1, 14.0, '✅ Primeiro: o que é <span class="gg">verdade</span>', 450, 'g big'),
  Em(14.5, 17.2, '1f1ea-1f1fa', 14, 48, 72, 1), Em(15.7, 17.2, '1f1ec-1f1e7', -6, 57, 60, 1),
  Em(17.6, 22.6, '1f1ef-1f1f5', 137, 41, 80, 1),
  T(18.6, 22.6, `${E('1f4a7', 34)} ${E('1f96b', 34)} Água e comida: <span class="yy">3 dias</span>`, 700, 'c'),
  T(21.0, 22.6, 'no máximo <span class="yy">1 semana</span>', 780, 'y'),
  Em(23.5, 27.3, '2694', 33, 50, 80, 1), Em(24.8, 27.3, '1f4a5', 138, 37, 80, 1), Em(26.1, 27.3, '1f32a', 170, 470, 90),
  T(27.3, 32.5, `${E('1f6e1', 36)} Prudência <span class="gg">básica</span>`, 700, 'g big'),
  Em(28.6, 32.5, '1f3e0', 360, 430, 130),
  Ti(32.9, 35.4, 'Ninguém falou em <span class="rr">apagão mundial</span>', 230),
  Ti(35.5, 36.9, 'Nenhum deu <span class="rr">data</span>', 230),
  T(37.0, 38.8, '❌ Agora, a <span class="rr">mentira</span>', 450, 'big'),
  T(39.1, 45.3, `${E('1f5d3', 34)} 17 de novembro`, 200, 'y'),
  Em(41.5, 45.3, '1f4fb', 250, 520, 90), Em(42.5, 45.3, '1f4fa', 470, 520, 90),
  T(41.0, 45.3, 'Teste de alerta • <span class="yy">1 minuto</span>', 700),
  [45.4, 58.3, `<div class="post"><div class="h">${E('1f576', 46)}<div>Um sujeito<small data-s="47.3">fonte: “dark web” (anônima)</small></div></div>
     <div class="b" data-s="46.3">Dia 17: apagão mundial, bancos e internet caem. <span class="yy">Compre ouro e prata.</span></div>
     <div class="w" data-s="55.9">⚠ sem fonte, sem documento, sem órgão oficial</div></div>`, 360, 380, 'pop'],
  T(49.4, 54.7, `${E('1f311', 34)} “3 dias de escuridão” • <span class="yy">desde 2014</span>`, 700, 'y'),
  T(56.2, 58.3, `${E('1f501', 34)} Sites de clique <span class="yy">repetem</span>`, 700),
  Em(58.5, 63.9, '1f916', 290, 430, 140), Em(60.7, 63.9, '1f5d3', 450, 430, 120),
  T(60.6, 63.9, 'Data nova <span class="rr">todo mês</span>', 650),
  Em(64.4, 71.7, '1f1e7-1f1f7', -50, 1, 80, 1),
  T(65.7, 71.7, `${E('1f1e7-1f1f7', 34)} Defesa civil: <span class="yy">nenhum alerta</span>`, 700, 'c'),
  T(67.6, 71.7, `${E('26a0', 34)} Junho: <span class="rr">hacker</span> invadiu o sistema`, 790),
  Ti(71.9, 80.5, 'Quem <span class="yy">ganha</span> com isso?', 230),
  Em(73.2, 80.5, '1fa99', 180, 450, 110), Em(74.3, 80.5, '1f392', 360, 450, 110), Em(76.2, 80.5, '1f441', 540, 450, 110),
  T(78.0, 80.5, `${E('25b6', 30)} medo → clique → ${E('1f4b0', 34)}`, 640, 'y'),
  Ti(80.6, 87.2, 'Quem <span class="rr">perde</span>?', 230),
  Em(82.1, 87.2, '1f468-200d-1f469-200d-1f467', 270, 450, 120), Em(83.9, 87.2, '1f6d2', 450, 450, 120),
  T(84.3, 87.2, '6 meses de comida por causa de <span class="rr">um post</span>', 660, 'wrap'),
  [87.3, 95.6, `<div class="list"><h3>✅ Tenha o <span class="gg">básico</span></h3>
     ${row(88.7, '1f4a7', 'Água')}${row(89.1, '1f96b', 'Comida p/ 1 semana')}${row(90.6, '1f4b5', 'Dinheiro vivo')}${row(91.7, '1f526', 'Lanterna')}${row(92.5, '1f48a', 'Remédio dos filhos')}</div>`, 360, 450, 'pop'],
  T(94.0, 95.6, '= <span class="gg">prudência</span>', 770, 'g big'),
  [95.7, 101.9, `<div class="list r"><h3>❌ Não faça</h3>
     ${row(95.7, '274c', 'Vender o que tem')}${row(96.8, '274c', 'Se endividar')}${row(97.7, '274c', 'Viver com medo')}</div>`, 360, 420, 'pop'],
  T(100.5, 101.9, '= <span class="rr">imprudência</span>', 700, 'big'),
  Em(102.0, 116, '271d', 360, 310, 130),
  [103.9, 116, `<div class="title" style="font-size:44px">“Daquele dia e daquela hora <span class="yy">ninguém sabe</span>”<div style="font-size:24px;font-weight:800;color:#c9cfdb;margin-top:10px;text-shadow:none">Mt 24,36</div></div>`, 360, 520, 'up'],
  T(107.2, 116, 'Quem te dá data está te <span class="yy">vendendo</span> algo', 720, 'y wrap'),
];
