// Tres dias, cinco sinais (22 a 24/11/2026). Tipo MAPA, com quatro clipes ilustrativos gerados no Higgsfield.
// Tempos tirados do words.json da narracao (voz 2, 97,04 s). Textos de tela vem do textos.js aprovado (tx('bloco.N')).
window.DUR = 97.04;
const ODE = [30.73, 46.48], BEN = [20.07, 32.12], KIE = [30.52, 50.45], DYM = [30.30, 50.78], ORM = [56.4, 26.6], RIA = [46.72, 24.69],
  JED = [39.19, 21.49], HOD = [42.95, 14.80], SAN = [44.2, 15.35], ISR = [35.0, 31.5], TEE = [51.4, 35.7], TAI = [121.0, 23.8];
window.CAM = [[0, 26, 40, 2.6], [2.4, 26, 40, 2.7], [3.5, 42, 35, 2.3], [7.3, 42, 35, 2.4],
  [8.6, 20.07, 31.2, 5.5], [17.4, 20.07, 31.2, 5.9], [18.7, 25.5, 39.6, 2.9], [22.8, 25.5, 39.6, 3.0],
  [24.0, 30.5, 50.2, 7], [34.7, 30.5, 50.2, 7.5], [36.0, 56.3, 26.4, 8], [53.4, 56.3, 26.4, 8.8],
  [54.7, 46.7, 24.2, 5], [60.3, 46.7, 24.2, 5.3], [61.3, 42.5, 20, 3.6], [63.4, 42.5, 20, 3.7],
  [64.6, 44, 32, 3.4], [75.1, 44, 32, 3.7], [76.5, 121, 23.8, 6.5], [84.3, 121, 23.8, 7],
  [85.6, 40, 30, 2.1], [93.7, 40, 30, 2.2], [94.7, 40, 35, 1.95], [97.2, 40, 35, 2.05]];
window.HL = [['ua', 0.1, 3.3, 'c'], ['ly', 1.0, 3.3, 'y'], ['ly', 8.6, 17.4, 'y'], ['ua', 18.4, 22.8, 'c'], ['ly', 18.4, 22.8, 'y'],
  ['ua', 24.0, 34.8, 'r'], ['ir', 36.0, 53.4, 'r'], ['sa', 54.7, 63.4, 'c'], ['ye', 60.5, 63.4, 'r'],
  ['il', 64.6, 75.1, 'c'], ['ir', 64.6, 75.1, 'r'], ['tw', 76.5, 84.3, 'c'], ['cn', 78.8, 84.3, 'y'],
  ['ua', 88.6, 93.7, 'c'], ['ly', 88.9, 93.7, 'y'], ['ir', 90.5, 93.7, 'r'], ['ye', 91.9, 93.7, 'r'], ['sa', 92.2, 93.7, 'c']];
// [s, e, lon1, lat1, lon2, lat2, cor, curva]
window.LINHAS = [[1.0, 3.3, ...ODE, ...BEN, 'r', .2], [18.9, 22.8, ...ODE, ...BEN, 'y', .2],
  [88.7, 93.7, ...ODE, ...BEN, 'c', .2], [90.5, 93.7, ...TEE, ...ORM, 'r', -.15], [92.0, 93.7, ...SAN, ...RIA, 'y', .15]];
// [s, e, pasta, quadros, y, largura, altura, velocidade]
window.CLIPES = [[10.3, 17.4, 'libia', 150, 490, 600, 450, .7], [37.0, 44.0, 'ormuz', 150, 490, 600, 450, .7],
  [56.4, 60.4, 'riad', 150, 490, 600, 450, 1], [78.8, 84.3, 'taiwan', 150, 490, 600, 450, .9]];
window.TINT = [[23.0, 34.8, 'rgba(255,70,90,.32)'], [84.5, 93.7, 'rgba(190,110,255,.30)']];
const G = n => [0, 0, Num(n)];   // so para lembrar o formato
const num = (s, e, n, p) => [s, e, Num(n), p[0], p[1], 'pop', 1];
window.ITENS = [
  // 1 gancho
  Ti(0.15, 3.2, tx('gancho.1').replace('ÁFRICA', '<span class="yy">ÁFRICA</span>'), 235),
  Pin(0.3, 3.3, ...ODE, 'Ucrânia', 'c'), Pin(1.3, 3.3, ...BEN, 'Líbia', 'y'),
  // 2 promessa
  T(4.4, 7.3, tx('promessa.1'), 190, 'y big'), T(5.6, 7.3, tx('promessa.2'), 275, ''),
  num(5.0, 7.3, 1, BEN), num(5.3, 7.3, 2, KIE), num(5.6, 7.3, 3, ORM), num(5.9, 7.3, 4, RIA), num(6.2, 7.3, 5, ISR),
  // 3 libia
  T(7.6, 17.4, tx('libia.1'), 170, 'y'), Pin(8.8, 10.4, ...BEN, 'Benghazi', 'y'),
  T(10.4, 17.4, tx('libia.2'), 768, ''), T(13.3, 17.4, tx('libia.3'), 838, 'y'),
  // 4 distancia
  T(17.9, 22.8, tx('distancia.1'), 190, 'c wrap'), Pin(18.8, 22.8, ...ODE, 'Ucrânia', 'c'), Pin(19.2, 22.8, ...BEN, 'Benghazi', 'y'),
  T(20.7, 22.8, tx('distancia.2'), 835, 'y'),
  // 5 kiev
  T(23.2, 34.8, tx('kiev.1'), 170, ''), Pin(24.3, 28.6, ...KIE, 'Kiev', 'c'), Pin(28.7, 34.8, ...DYM, 'Dymer', ''),
  T(26.3, 34.8, tx('kiev.2'), 765, 'big'), T(28.8, 34.8, tx('kiev.3'), 845, ''),
  // 6 ormuz
  T(35.2, 44.0, tx('ormuz.1'), 170, 'y'), Pin(36.1, 37.1, ...ORM, 'Ormuz', 'y'),
  T(37.1, 44.0, tx('ormuz.2'), 768, ''), T(42.2, 44.0, tx('ormuz.3'), 838, 'y'),
  // 7 trafego
  Pin(44.2, 53.4, ...ORM, 'Estreito de Ormuz', 'y'),
  Em(45.8, 53.4, '1f4c9', 360, 300, 120), T(45.9, 53.4, tx('trafego.1'), 420, 'big'),
  Em(49.4, 53.4, '1f6e2', 360, 745, 90), T(49.5, 53.4, tx('trafego.2'), 845, 'y big'),
  // 8 riad
  T(53.9, 63.4, tx('riad.1'), 170, 'c'), Pin(54.9, 56.5, ...RIA, 'Riad', 'c'),
  T(58.7, 60.4, tx('riad.2'), 790, 'big'),
  Pin(60.5, 63.4, ...RIA, 'Riad', 'c'), Pin(61.1, 63.4, ...JED, 'Jeddah', 'y'), Pin(61.4, 63.4, ...HOD, 'Hodeidah', ''),
  T(60.7, 63.4, tx('riad.3'), 820, 'y big'),
  // 9 israel
  T(63.9, 75.1, tx('israel.1'), 170, 'c'), Pin(64.8, 75.1, ...ISR, 'Israel', 'c'), Pin(65.1, 75.1, ...TEE, 'Irã', ''),
  T(67.2, 70.0, `${E('26a0', 30)} <span style="font-size:25px">${tx('israel.2')}</span>`, 810, 'y'),
  // 10 contesta
  T(70.2, 75.1, tx('contesta.1'), 765, 'big'), T(73.0, 75.1, tx('contesta.2'), 845, 'y'),
  // 11 taiwan
  T(76.4, 84.3, tx('taiwan.1'), 170, 'c'), Pin(76.7, 78.8, ...TAI, 'Taiwan', 'c'),
  T(78.9, 83.3, tx('taiwan.2'), 800, 'wrap'), T(83.4, 84.3, tx('taiwan.3'), 800, 'y big'),
  // 12 padrao
  Ti(84.7, 93.7, tx('padrao.1').replace('NO LUGAR', '<span class="yy">NO LUGAR</span>'), 215),
  Pin(88.7, 93.7, ...ODE, 'Ucrânia', 'c'), Pin(89.4, 93.7, ...BEN, 'Líbia', 'y'),
  Pin(90.5, 93.7, ...TEE, 'Irã', ''), Pin(91.2, 93.7, ...ORM, 'Ormuz', 'y'),
  Pin(92.0, 93.7, ...SAN, 'Iêmen', ''), Pin(92.6, 93.7, ...RIA, 'Riad', 'c'),
  // 13 fecho
  Ti(93.9, 97.2, tx('fecho.1'), 250),
  num(94.8, 97.2, 1, BEN), num(95.0, 97.2, 2, KIE), num(95.2, 97.2, 3, ORM), num(95.4, 97.2, 4, RIA), num(95.6, 97.2, 5, ISR),
];
