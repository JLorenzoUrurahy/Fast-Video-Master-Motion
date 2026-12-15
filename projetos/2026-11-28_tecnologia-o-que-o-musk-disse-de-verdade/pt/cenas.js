// A previsão de Elon Musk para os próximos 10 anos — post do João (voz 3, Vagner, 71,68 s). Imagens: os slides do post.
window.DUR = 72.6;
const A = (id, t, q1, pos, img, foco, ...x) => ({ t, tipo: 'ano', ano: id + '.1', texto: id + '.2', pos, total: 11, img, foco, ia: true, fundo: img, borra: 18, escuro: .86, q: [t + .05, q1, q1 + .15], ...Object.assign({}, ...x) });
const corta = (chave, sep) => { const t = tx(chave), i = t.indexOf(sep); return i < 0 ? [t] : [t.slice(0, i).trim(), t.slice(i).trim()]; };
window.CENAS = [
  { t: 0, tipo: 'frase', fundo: 'capa.jpg', escuro: .5, linhas: [...corta('capa.1', ' ELON'), ...corta('capa.2', ' 10')], destaque: 4, q: [0.15, 0.88, 1.6, 2.6] },
  A('a2026', 4.1, 5.92, 1, 'a2026.jpg', [.75, .4]),
  A('a2027', 8.62, 10.32, 2, 'a2027.jpg', [.7, .45], { de: 2026 }),
  A('a2028', 13.2, 14.84, 3, 'a2028.jpg', [.7, .45], { de: 2027 }),
  A('a2029', 19.22, 20.88, 4, 'a2029.jpg', [.65, .45], { de: 2028 }),
  A('a2030', 24.27, 25.76, 5, 'a2030.jpg', [.75, .45], { de: 2029 }),
  A('a2031', 29.62, 31.32, 6, 'a2031.jpg', [.7, .45], { de: 2030 }),
  A('a2032', 35.66, 37.36, 7, 'a2032.jpg', [.65, .45], { de: 2031 }),
  A('a2033', 39.7, 41.48, 8, 'a2033.jpg', [.7, .4], { de: 2032 }),
  A('a2034', 44.86, 46.64, 9, 'a2034.jpg', [.7, .5], { de: 2033, alt: 420 }),
  A('a2035', 52.26, 54.04, 10, 'a2035.jpg', [.6, .5], { de: 2034 }),
  A('a2036', 58.1, 60.32, 11, 'a2036.jpg', [.6, .55], { de: 2035, alt: 520 }),
];
