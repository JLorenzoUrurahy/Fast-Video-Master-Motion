// Trump, Xi e Putin em Shenzhen, versão 2 (tom de Instagram) — voz 1, Lendário, 92,33 s. Tempos do words.json.
// Os textos de tela vêm do textos.json aprovado (chave "bloco.N"); aqui ficam só tempos, imagens e posições.
// Câmera: [tempo, escala, foco x, foco y]; o foco da imagem fica preso em (540, 800) na tela.
window.DUR = 93.9;
window.ILUSTRA = 'Ilustração · IA';
window.FUNDOS = [
  { t: 0.00, img: 'p-mesa', escuro: .74, cam: [[0, 1.25, .5, .5], [13.4, 1.36, .5, .52]] },
  { t: 13.36, img: 'p-yalta', ilustra: true, cam: [[13.36, 1.22, .5, .2], [20.4, 1.3, .5, .21], [22.3, 1.16, .5, .6], [24.9, 1.22, .5, .6]] },
  { t: 24.88, img: 'p-lideres', ilustra: true, cam: [[24.88, 1.06, .5, .5], [34.3, 1.18, .5, .48]] },
  { t: 34.32, img: 'p-nuclear', ilustra: true, escuro: .42, cam: [[34.32, 1.0, .5, .417], [42.8, 1.1, .5, .36]] },
  { t: 42.81, img: 'p-mesa', ilustra: true, escuro: .66, cam: [[42.81, 1.3, .5, .6], [60.1, 1.42, .5, .62]] },
  { t: 60.14, img: 'p-nuclear', ilustra: true, escuro: .5, cam: [[60.14, 1.05, .5, .44], [68.9, 1.12, .5, .46]] },
  { t: 68.89, img: 'p-yalta', ilustra: true, escuro: .4, cam: [[68.89, 1.1, .5, .36], [76.5, 1.16, .5, .4]] },
  { t: 76.45, img: 'p-lideres', ilustra: true, cam: [[76.45, 1.2, .5, .47], [83.2, 1.08, .5, .5]] },
  { t: 83.13 },
];
window.PECAS = [
  // 1 · gancho: a montagem (2026) e a foto de Yalta (1945)
  { img: 'm-2026', t0: 0.05, t1: 13.2, x: 540, y: 520, w: 900, ent: 'pop', rot: -1.5, cresce: .002, moldura: 1, frente: 1 },
  { img: 'm-1945', t0: 4.72, t1: 13.2, x: 540, y: 1085, w: 840, ent: 'sobe', rot: 1.5, cresce: .002, moldura: 1, frente: 1 },
  // 4 · a teoria
  { img: 'fumaca', t0: 34.4, t1: 42.7, x: 820, y: 330, w: 640, ent: 'dir', deriva: -10, op: .55 },
  { img: 'radar', t0: 34.8, t1: 42.7, x: 190, y: 300, w: 300, ent: 'pop', gira: 30, op: .8 },
  // 5 · o que rolou
  { img: 'papel', t0: 50.45, t1: 60.0, x: 540, y: 462, w: 1040, ent: 'pop', frente: 1 },
  // 6 · o que não rolou
  { img: 'lancador', t0: 66.81, t1: 68.8, x: 730, y: 1190, w: 620, ent: 'dir', frente: 1 },
  // 8 · fecho
  { img: 'globo', t0: 83.13, x: 540, y: 1310, w: 1080, ent: 'sobe', op: .95 },
  { img: 'sol', t0: 85.1, x: 540, y: 1250, w: 620, ent: 'pop', pulsa: .03, mistura: 'screen', op: .7 },
  { img: 'triangulo', t0: 83.3, x: 540, y: 930, w: 600, ent: 'pop', pulsa: .012 },
  { img: 'band-china', t0: 83.7, x: 540, y: 640, w: 200, ent: 'pop', flutua: 4, frente: 1 },
  { img: 'band-eua', t0: 84.0, x: 250, y: 1110, w: 200, ent: 'pop', flutua: 4, fase: 1, frente: 1 },
  { img: 'band-russia', t0: 84.3, x: 830, y: 1110, w: 200, ent: 'pop', flutua: 4, fase: 2, frente: 1 },
];
window.TELAS = [
  // 1 · gancho (na montagem a ordem da esquerda para a direita é Xi, Putin, Trump)
  { tipo: 'etq', txt: 'gancho.1', t: 0.30, ate: 13.2, x: 158, y: 366, tam: 46 },
  { tipo: 'etq', txt: 'gancho.2', t: 0.45, ate: 13.2, x: 540, y: 772, tam: 38, fundo: '#E0392F', cor: 'branco', bate: 9.70 },
  { tipo: 'tags', txt: 'gancho.3', ts: [1.36, 2.00, 2.96], xs: [840, 240, 540], ate: 13.2, y: 676 },
  { tipo: 'etq', txt: 'yalta.1', t: 5.68, ate: 13.2, x: 238, y: 893, tam: 36 },
  // 2 · Yalta
  { tipo: 'chip', txt: 'yalta.1', t: 13.56, ate: 20.6, y: 150 },
  { tipo: 'tags', txt: 'yalta.2', ts: [15.50, 15.84, 16.64], ate: 20.6, y: 1200 },
  { tipo: 'tit', txt: 'yalta.3', t: 20.80, ate: 24.75, y: 190, cor: 'amarelo' },
  // 3 · a reunião
  { tipo: 'chip', txt: 'reuniao.1', t: 25.20, ate: 34.2, y: 150 },
  { tipo: 'tit', txt: 'reuniao.2', t: 32.24, ate: 34.2, y: 208, cor: 'amarelo' },
  // 4 · a teoria
  { tipo: 'selo', txt: 'teoria.1', t: 35.76, ate: 42.7, y: 560, cor: 'amarelo', rot: -6 },
  { tipo: 'selo', txt: 'teoria.2', t: 38.40, ate: 42.7, y: 790, cor: 'vermelho', rot: 4 },
  { tipo: 'tit', txt: 'teoria.3', t: 40.22, ate: 42.7, y: 960, centro: 1 },
  // 5 · o que rolou
  { tipo: 'selo', txt: 'o-que-rolou.1', t: 44.01, ate: 50.3, y: 270, cor: 'amarelo', rot: -3 },
  { tipo: 'tags', txt: 'o-que-rolou.2', ts: [46.89, 47.61, 48.09], xs: [165, 395, 760], ate: 50.3, y: 470 },
  { tipo: 'tit', txt: 'o-que-rolou.3', t: 50.69, ate: 60.0, y: 168 },
  { tipo: 'item', txt: 'o-que-rolou.4', t: 52.49, ate: 60.0, y: 590 },
  { tipo: 'item', txt: 'o-que-rolou.5', t: 53.49, ate: 60.0, y: 712 },
  { tipo: 'item', txt: 'o-que-rolou.6', t: 54.57, ate: 60.0, y: 834 },
  { tipo: 'item', txt: 'o-que-rolou.7', t: 57.85, ate: 60.0, y: 956 },
  // 6 · o que não rolou
  { tipo: 'tit', txt: 'o-que-nao-rolou.1', t: 60.17, ate: 68.8, y: 190, cor: 'amarelo' },
  { tipo: 'item', txt: 'o-que-nao-rolou.2', t: 62.21, ate: 68.8, y: 470, ico: 'x', borda: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-rolou.3', t: 63.85, ate: 68.8, y: 592, ico: 'x', borda: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-rolou.4', t: 65.25, ate: 68.8, y: 714, ico: 'x', borda: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-rolou.5', t: 66.81, ate: 68.8, y: 836, ico: 'x', borda: 'vermelho' },
  // 7 · veredito
  { tipo: 'item', txt: 'veredito.1', t: 70.93, ate: 76.35, y: 1050 },
  { tipo: 'item', txt: 'veredito.2', t: 73.47, ate: 76.35, y: 1172 },
  { tipo: 'tit', txt: 'veredito.3', t: 76.89, ate: 83.0, y: 190, cor: 'amarelo' },
  // 8 · fecho
  { tipo: 'tit', txt: 'fecho.1', t: 83.29, y: 140 },
  { tipo: 'tit', txt: 'fecho.2', t: 85.05, y: 250, cor: 'amarelo' },
  { tipo: 'selo', txt: 'fecho.3', t: 89.10, y: 1350, cor: 'amarelo', rot: -3 },
];
