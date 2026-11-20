// Trump, Xi e Putin em Shenzhen — plano de cenas (voz 1, Lendário, 94,0 s). Tempos tirados do words.json.
// Os textos de tela vêm do textos.json aprovado (chave "bloco.N"); aqui ficam só tempos, imagens e posições.
// Câmera: [tempo, escala, foco x, foco y]; o foco da imagem fica preso em (540, 800) na tela.
window.DUR = 95.6;
window.ILUSTRA = 'Ilustração · IA';
window.FUNDOS = [
  { t: 0.00, img: 'p-lideres', ilustra: true, cam: [[0, 1.06, .5, .5], [12.4, 1.2, .5, .48]] },
  { t: 12.39, img: 'p-yalta', ilustra: true, cam: [[12.39, 1.22, .5, .2], [20.5, 1.3, .5, .21], [22.4, 1.16, .5, .6], [25.3, 1.22, .5, .6]] },
  { t: 25.20, img: 'p-mesa', ilustra: true, cam: [[25.2, 1.08, .5, .42], [34.3, 1.2, .5, .45]] },
  { t: 34.30 },
  { t: 42.07, img: 'p-mesa', ilustra: true, escuro: .66, cam: [[42.07, 1.3, .5, .6], [55.9, 1.42, .5, .62]] },
  { t: 55.91, img: 'p-nuclear', ilustra: true, escuro: .5, cam: [[55.91, 1.0, .5, .417], [68.1, 1.08, .5, .44]] },
  { t: 68.08, img: 'p-yalta', ilustra: true, escuro: .4, cam: [[68.08, 1.1, .5, .36], [75.9, 1.18, .5, .4]] },
  { t: 75.84, img: 'p-lideres', ilustra: true, cam: [[75.84, 1.2, .5, .47], [84.5, 1.08, .5, .5]] },
  { t: 84.48 },
];
window.PECAS = [
  // 3 · anfitriã China, Rússia de volta
  { img: 'band-china', t0: 27.36, t1: 34.1, x: 330, y: 800, w: 430, ent: 'pop', flutua: 6, frente: 1 },
  { img: 'band-russia', t0: 29.12, t1: 34.1, x: 765, y: 870, w: 430, ent: 'pop', flutua: 6, fase: 2, frente: 1 },
  // 4 · pauta
  { img: 'mapa-hud', t0: 34.3, t1: 41.9, x: 540, y: 470, w: 700, ent: 'pop', gira: 4, op: .62 },
  { img: 'radar-p', t0: 34.7, t1: 41.9, x: 900, y: 240, w: 210, ent: 'pop', gira: -24, op: .9 },
  { img: 'satelite', t0: 35.0, t1: 41.9, x: 210, y: 250, w: 300, ent: 'esq', flutua: 8, deriva: 6 },
  // 5 · declaração
  { img: 'papel', t0: 43.34, t1: 55.75, x: 540, y: 462, w: 1040, ent: 'pop', frente: 1 },
  // 6 · o que não saiu
  { img: 'lancador', t0: 61.6, t1: 67.95, x: 730, y: 1190, w: 620, ent: 'dir', frente: 1 },
  { img: 'radiacao', t0: 62.56, t1: 67.95, x: 190, y: 1160, w: 250, ent: 'pop', gira: 8, frente: 1 },
  // 8 · fecho
  { img: 'globo', t0: 84.48, x: 540, y: 1310, w: 1080, ent: 'sobe', op: .95 },
  { img: 'sol', t0: 86.5, x: 540, y: 1250, w: 620, ent: 'pop', pulsa: .03, mistura: 'screen', op: .75 },
  { img: 'triangulo', t0: 84.6, x: 540, y: 930, w: 600, ent: 'pop', pulsa: .012 },
  { img: 'band-china', t0: 85.0, x: 540, y: 640, w: 200, ent: 'pop', flutua: 4, frente: 1 },
  { img: 'band-eua', t0: 85.3, x: 250, y: 1110, w: 200, ent: 'pop', flutua: 4, fase: 1, frente: 1 },
  { img: 'band-russia', t0: 85.6, x: 830, y: 1110, w: 200, ent: 'pop', flutua: 4, fase: 2, frente: 1 },
];
window.TELAS = [
  // 1 · gancho
  { tipo: 'chip', txt: 'gancho.1', t: 0.15, ate: 12.25, y: 150 },
  { tipo: 'tit', txt: 'gancho.3', t: 1.20, ate: 12.25, y: 208, cor: 'amarelo' },
  { tipo: 'tags', txt: 'gancho.2', ts: [8.32, 8.96, 9.92], ate: 12.25, y: 1150 },
  // 2 · Yalta
  { tipo: 'chip', txt: 'yalta.1', t: 14.24, ate: 20.7, y: 150 },
  { tipo: 'tags', txt: 'yalta.2', ts: [17.04, 17.52, 18.16], ate: 20.7, y: 1200 },
  { tipo: 'tit', txt: 'yalta.3', t: 20.88, ate: 25.05, y: 190, cor: 'amarelo' },
  // 3 · o que mudou
  { tipo: 'tit', txt: 'o-que-mudou.1', t: 27.36, ate: 29.0, y: 190, cor: 'amarelo' },
  { tipo: 'tit', txt: 'o-que-mudou.2', t: 29.12, ate: 34.15, y: 190 },
  // 4 · pauta
  { tipo: 'item', txt: 'pauta.1', t: 35.60, ate: 41.95, y: 830 },
  { tipo: 'item', txt: 'pauta.2', t: 36.40, ate: 41.95, y: 952 },
  { tipo: 'item', txt: 'pauta.3', t: 37.84, ate: 41.95, y: 1074 },
  { tipo: 'selo', txt: 'pauta.4', t: 40.60, ate: 41.95, y: 1290, cor: 'amarelo', rot: -4 },
  // 5 · o que saiu
  { tipo: 'tit', txt: 'o-que-saiu.1', t: 43.52, ate: 55.8, y: 168 },
  { tipo: 'item', txt: 'o-que-saiu.2', t: 45.48, ate: 55.8, y: 590 },
  { tipo: 'item', txt: 'o-que-saiu.3', t: 46.96, ate: 55.8, y: 712 },
  { tipo: 'item', txt: 'o-que-saiu.4', t: 48.20, ate: 55.8, y: 834 },
  { tipo: 'item', txt: 'o-que-saiu.5', t: 51.60, ate: 55.8, y: 956 },
  // 6 · o que não saiu
  { tipo: 'tit', txt: 'o-que-nao-saiu.1', t: 56.16, ate: 67.95, y: 190, cor: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-saiu.2', t: 57.24, ate: 67.95, y: 470, ico: 'x', borda: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-saiu.3', t: 58.76, ate: 67.95, y: 592, ico: 'x', borda: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-saiu.4', t: 59.96, ate: 67.95, y: 714, ico: 'x', borda: 'vermelho' },
  { tipo: 'item', txt: 'o-que-nao-saiu.5', t: 61.60, ate: 67.95, y: 836, ico: 'x', borda: 'vermelho' },
  // 7 · nova Yalta?
  { tipo: 'tit', txt: 'nova-yalta.1', t: 68.30, ate: 75.7, y: 190, cor: 'amarelo' },
  { tipo: 'item', txt: 'nova-yalta.2', t: 69.72, ate: 75.7, y: 1050 },
  { tipo: 'item', txt: 'nova-yalta.3', t: 73.48, ate: 75.7, y: 1172 },
  // 8 · fecho
  { tipo: 'tags', txt: 'fecho.1', ts: [79.96, 80.48, 81.04], ate: 84.3, y: 1150 },
  { tipo: 'tit', txt: 'fecho.2', t: 84.64, y: 140 },
  { tipo: 'tit', txt: 'fecho.3', t: 86.56, y: 250, cor: 'amarelo' },
];
