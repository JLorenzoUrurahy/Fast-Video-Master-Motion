// COANT · Retrospectiva 2026 — voz 3, Vagner, 72,16 s. Tempos tirados do words.json.
// Os textos de tela vêm do textos.json aprovado (chave "bloco.N"). Fotos reais enviadas pelo João.
// Câmera: [tempo, escala, foco x, foco y]; o foco da imagem fica preso em (540, 800) na tela.
window.DUR = 78.0;
window.FUNDOS = [
  { t: 0.00, img: 'flamengo', escuro: .62, cam: [[0, 1.02, .5, .47], [13.0, 1.14, .5, .5]] },
  { t: 13.00, img: 'tv', cam: [[13.0, 1.95, .56, .5], [17.6, 2.08, .62, .5]] },
  { t: 17.60, img: 'frota', cam: [[17.6, 1.75, .42, .5], [24.7, 1.9, .56, .52]] },
  { t: 24.70, img: 'apreensao', cam: [[24.7, 2.2, .56, .5], [28.6, 2.3, .66, .5], [32.1, 2.38, .72, .5]], escuro: .18 },
  { t: 32.10, img: 'flamengo', cam: [[32.1, 1.2, .5, .62], [35.2, 1.28, .5, .64]] },
  { t: 35.20, img: 'curso', cam: [[35.2, 2.35, .34, .5], [39.0, 2.45, .62, .5]] },
  { t: 39.05, img: 'evento', cam: [[39.05, 1.25, .5, .52], [45.0, 1.38, .5, .5]] },
  { t: 44.95, img: 'equipe', cam: [[44.95, 1.75, .4, .42], [50.5, 1.88, .56, .42]] },
  { t: 50.45, img: 'cidade', cam: [[50.45, 1.8, .3, .6], [56.8, 1.9, .48, .6], [63.7, 1.98, .7, .6]] },
  { t: 63.70, img: 'flamengo', cam: [[63.7, 1.1, .5, .44], [67.5, 1.02, .5, .47]], escuro: .3 },
  { t: 67.45 },
];
window.PECAS = [
  { img: 'escudo', t0: 0.25, t1: 12.8, x: 540, y: 640, w: 620, ent: 'pop', pulsa: .006, frente: 1 },
  { img: 'recorte', t0: 20.0, t1: 24.5, x: 540, y: 760, w: 760, ent: 'sobe', rot: -2, cresce: .004, moldura: 1, frente: 1 },
  { img: 'escudo', t0: 67.6, x: 540, y: 560, w: 600, ent: 'pop', pulsa: .006, frente: 1 },
];
window.TELAS = [
  { tipo: 'tit', txt: 'abertura.2', t: 1.50, ate: 4.9, y: 1010, cor: 'ouro', centro: 1 },
  { tipo: 'chip', txt: 'criacao.1', t: 5.20, ate: 12.8, y: 150 },
  { tipo: 'tit', txt: 'criacao.2', t: 5.76, ate: 12.8, y: 1010, centro: 1 },
  { tipo: 'selo', txt: 'operacoes.1', t: 13.28, ate: 17.4, y: 300, cor: 'ouro', rot: -3 },
  { tipo: 'tit', txt: 'capacidades.1', t: 17.80, ate: 24.5, y: 170 },
  { tipo: 'chip', txt: 'pontes.2', t: 24.90, ate: 32.0, y: 150 },
  { tipo: 'tit', txt: 'pontes.1', t: 27.12, ate: 32.0, y: 208, cor: 'ouro' },
  { tipo: 'tit', txt: 'eventos.1', t: 32.30, ate: 35.1, y: 170 },
  { tipo: 'chip', txt: 'eventos.2', t: 35.40, ate: 38.9, y: 150 },
  { tipo: 'tit', txt: 'eventos.3', t: 36.00, ate: 38.9, y: 208, cor: 'ouro' },
  { tipo: 'tit', txt: 'pessoas.1', t: 43.70, ate: 44.85, y: 190, cor: 'ouro' },
  { tipo: 'tit', txt: 'missao.1', t: 48.80, ate: 50.35, y: 190, cor: 'ouro' },
  { tipo: 'tit', txt: 'agradecimento.1', t: 50.60, ate: 56.6, y: 190, cor: 'ouro' },
  { tipo: 'tit', txt: 'fecho.1', t: 69.20, ate: 78.0, y: 930, cor: 'ouro', centro: 1 },
  { tipo: 'tit', txt: 'fecho.2', t: 72.20, ate: 78.0, y: 1150, centro: 1 },
  { tipo: 'chip', txt: 'fecho.3', t: 73.40, ate: 78.0, y: 1420 },
];
