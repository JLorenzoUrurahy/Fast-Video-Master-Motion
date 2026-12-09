// GTA 6 virou feminista? — explainer com prints (27/11/2026). Tempos do midia/pt/words.json (voz 1).
window.DUR = 77.68;
const corta = (chave, ...seps) => { let r = [tx(chave)]; seps.forEach(sp => { const u = r.pop(), i = u.indexOf(sp); r.push(...(i < 0 ? [u] : [u.slice(0, i).trim(), u.slice(i).trim()])); }); return r; };
const sem = (chave, ini) => tx(chave).replace(ini, '').trim();
window.CENAS = [
  { t: 0, tipo: 'frase', fundo: 'p07.jpg', linhas: corta('gancho.1', ' VIROU'), destaque: 2, q: [0.16, 1.04] },
  { t: 2.5, tipo: 'contador', de: 0, ate: 13, dur: 1.9, rotulo: sem('espera.1', /^13\s*/), q: [2.7] },
  { t: 5.9, tipo: 'feed', imgs: ['p01.jpg', 'p05.jpg', 'p04b.jpg', 'p10.jpg', 'p03.jpg'], legenda: 'espera.2', q: [9.85], ql: 10.0 },
  { t: 11.5, tipo: 'print', img: 'p02.jpg', etiqueta: 'memes.1' },
  { t: 14.1, tipo: 'print', img: 'p06.jpg', etiqueta: 'memes.2', rot: 1.5 },
  { t: 17.3, tipo: 'print', img: 'p09.jpg', etiqueta: 'memes.1' },
  { t: 23.3, tipo: 'frase', fundo: 'p09.jpg', borra: 14, escuro: .8, linhas: corta('memes.3', ' MODO'), destaque: 2, q: [23.5, 24.3] },
  { t: 25.4, tipo: 'frase', linhas: corta('real.1', ' NO JOGO'), destaque: 2, q: [25.55, 26.7] },
  { t: 28.3, tipo: 'lista', chip: 'real.1', titulo: 'real.2', itens: [{ t: 'real.3', ic: 'ok' }, { t: 'real.4', ic: 'ok' }], q: [29.9, 31.0] },
  { t: 32.0, tipo: 'frase', fundo: 'p06.jpg', borra: 14, escuro: .84, linhas: corta('real.5', ' MONTAGEM'), destaque: 2, q: [32.13, 32.85] },
  { t: 33.7, tipo: 'mural', chip: 'rotulo.1', imgs: ['p07.jpg', 'p08.jpg', 'p16.jpg', 'p04b.jpg'], legenda: 'rotulo.2', ql: 35.24, q: [33.85, 34.5, 36.9, 37.6] },
  { t: 38.9, tipo: 'frase', chip: 'rotulo.3', linhas: corta('rotulo.4', ' E UM', ' QUE DEU'), destaque: 3, q: [39.12, 42.2, 42.67] },
  { t: 43.5, tipo: 'print', chip: 'cliche.1', imgs: ['p11.jpg', 'p12.jpg', 'p13.jpg', 'p14.jpg'], legenda: 'cliche.2', ql: 44.6, q: [43.5, 44.4, 45.15, 45.9] },
  { t: 46.6, tipo: 'print', chip: 'cliche.1', imgs: ['p15.jpg', 'p10.jpg'], legenda: 'cliche.3', ql: 46.8, q: [46.6, 47.9] },
  { t: 49.0, tipo: 'frase', linhas: corta('cliche.4', ' DEPENDE'), destaque: 2, q: [49.2, 50.64] },
  { t: 52.4, tipo: 'contador', de: 0, ate: 20, dur: 1.7, rotulo: sem('roman.1', /^20\s*/), selo: { txt: 'roman.2', cor: 'cor2', q: 55.95, y: 1250 }, q: [52.7] },
  { t: 57.2, tipo: 'chamada', nome: 'roman.3', fala: 'roman.4', q: [57.3, 58.3, 61.45] },
  { t: 62.45, tipo: 'mural', imgs: ['p03.jpg', 'p06.jpg', 'p02.jpg', 'p09.jpg', 'p07.jpg'], q: [62.6, 63.05, 63.5, 63.95, 64.4] },
  { t: 64.9, tipo: 'antes_depois', antes: { rot: 'rotulo.3', t: 'rotulo.4' }, depois: { rot: 'cliche.1', t: 'virada.1' }, q: [65.1, 67.48] },
  { t: 70.5, tipo: 'frase', linhas: corta('virada.2', ' PASSA', ' NA VOLTA'), destaque: 2, q: [70.68, 71.39, 72.04] },
  { t: 72.9, tipo: 'estrelas', fundo: 'p04b.jpg', borra: 10, escuro: .86, texto: 'fecho.1', estrelas: 'fecho.2', q: [73.1, 76.2], passo: 0.17 },
];
