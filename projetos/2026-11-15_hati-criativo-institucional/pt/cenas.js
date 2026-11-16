// Os textos de tela vêm do textos.json aprovado (chave "bloco.N"); aqui ficam só tempos e imagens.
// Criativo institucional HATI — portugues (voz 3, Vagner, 47,76 s). Tempos tirados do words.json.
window.DUR = 50.2;
window.MARCA = { fundo: '#0a0908', texto: '#e6e3df', acento: '#8a3a3a', vivo: '#c0473f', ouro: '#b59a6a', logo: 'logo-claro' };
window.FOTOS = [
  { t: 0.00, img: 'hero', uso: 0.82, foco: [0.62, 0.5] },
  { t: 2.24, img: 'mobility', foco: [0.5, 0.6] },
  { t: 5.33, img: 'founder', foco: [0.45, 0.45] },
  { t: 7.60, img: 'mobility-cpd', foco: [0.45, 0.45] },
  { t: 10.32, img: 'ai-labs', foco: [0.55, 0.4] },
  { t: 13.20, img: 'mobility-fleet', foco: [0.6, 0.55] },
  { t: 16.48, img: 'team', foco: [0.5, 0.5] },
  { t: 20.11, img: 'security', foco: [0.5, 0.5] },
  { t: 21.12, img: 'defense', foco: [0.5, 0.5] },
  { t: 21.96, img: 'uas', foco: [0.5, 0.3] },
  { t: 22.80, img: 'intelligence', foco: [0.5, 0.45] },
  { t: 23.92, img: 'technology', foco: [0.5, 0.5] },
  { t: 25.08, img: 'concierge', foco: [0.5, 0.5] },
  { t: 26.16, mosaico: ['security', 'defense', 'uas', 'intelligence', 'technology', 'concierge'], focos: { uas: [0.5, 0.3] } },
  { t: 29.26, img: 'ai-labs', foco: [0.4, 0.55], z: [1.18, 1.08] },
  { t: 31.66, img: 'partners-nfl-rio', modo: 'largo', z: [1.0, 1.05], filtro: 'brightness(.86) saturate(.82) contrast(1.05)' },
  { t: 35.40, img: 'fleet-rio', foco: [0.5, 0.55], filtro: 'brightness(.66) saturate(.7) contrast(1.12)' },
  { t: 37.51, img: 'presence', foco: [0.5, 0.45] },
  { t: 38.32, mapa: 'mapa-mundo', larg: 2500, centro: [-58, 8], pontos: [[-43.2, -22.9, 'presenca.2', 38.32], [-115.1, 36.2, 'presenca.3', 38.52]] },
  { t: 41.30, fecho: true, img: 'cta' },
];
window.ROTULOS = [
  [10.32, 'o-que-faz.1'], [10.84, 'o-que-faz.2'], [11.84, 'o-que-faz.3'], [13.20, 'o-que-faz.4'], [14.64, 'o-que-faz.5'],
  [16.48, 'o-que-faz.6'],
  [20.11, 'capacidades.1'], [21.12, 'capacidades.2'], [21.96, 'capacidades.3'], [22.80, 'capacidades.4'], [23.92, 'capacidades.5'], [25.08, 'capacidades.6'],
  [26.16, 'capacidades.7'], [29.26, 'metodo.1'], [31.66, 'prova.1'], [37.51, 'presenca.1'],
];
window.LEG = { ate: 41.3, max: 64, quebras: [13, 30, 78], fortes: ['exposição', 'improviso', 'HATI', 'um', 'arquitetura', 'ação', 'maiores', 'renomados', 'internacionais'] };
window.FECHO = { t: 41.30, logo: 41.52, l1: [42.32, 'fecho.1'], l2: [43.96, 'fecho.2'], botao: [45.88, 'fecho.3'], url: [46.60, 'fecho.4'] };
