// On-screen texts come from the approved textos.json (key "block.N"); only timings and images live here.
// HATI institutional creative — English (voice: Brian, 48.72 s). Times taken from words.json.
window.DUR = 51.1;
window.MARCA = { fundo: '#0a0908', texto: '#e6e3df', acento: '#8a3a3a', vivo: '#c0473f', ouro: '#b59a6a', logo: 'logo-claro' };
window.FOTOS = [
  { t: 0.00, img: 'hero', uso: 0.82, foco: [0.62, 0.5] },
  { t: 2.24, img: 'mobility', foco: [0.5, 0.6] },
  { t: 6.17, img: 'founder', foco: [0.45, 0.45] },
  { t: 8.24, img: 'mobility-cpd', foco: [0.45, 0.45] },
  { t: 10.72, img: 'ai-labs', foco: [0.55, 0.4] },
  { t: 14.16, img: 'mobility-fleet', foco: [0.6, 0.55] },
  { t: 17.72, img: 'team', foco: [0.5, 0.5] },
  { t: 20.96, img: 'security', foco: [0.5, 0.5] },
  { t: 22.24, img: 'defense', foco: [0.5, 0.5] },
  { t: 23.00, img: 'uas', foco: [0.5, 0.3] },
  { t: 24.00, img: 'intelligence', foco: [0.5, 0.45] },
  { t: 25.52, img: 'technology', foco: [0.5, 0.5] },
  { t: 26.36, img: 'concierge', foco: [0.5, 0.5] },
  { t: 27.68, mosaico: ['security', 'defense', 'uas', 'intelligence', 'technology', 'concierge'], focos: { uas: [0.5, 0.3] } },
  { t: 30.61, img: 'ai-labs', foco: [0.4, 0.55], z: [1.18, 1.08] },
  { t: 32.64, img: 'partners-nfl-rio', modo: 'largo', z: [1.0, 1.05], filtro: 'brightness(.86) saturate(.82) contrast(1.05)' },
  { t: 36.24, img: 'fleet-rio', foco: [0.5, 0.55], filtro: 'brightness(.66) saturate(.7) contrast(1.12)' },
  { t: 38.15, img: 'presence', foco: [0.5, 0.45] },
  { t: 39.00, mapa: 'mapa-mundo', larg: 2500, centro: [-58, 8], pontos: [[-43.2, -22.9, 'presenca.2', 39.0], [-115.1, 36.2, 'presenca.3', 39.12]] },
  { t: 41.90, fecho: true, img: 'cta' },
];
window.ROTULOS = [
  [10.72, 'o-que-faz.1'], [11.20, 'o-que-faz.2'], [12.56, 'o-que-faz.3'], [14.16, 'o-que-faz.4'], [15.72, 'o-que-faz.5'],
  [17.72, 'o-que-faz.6'],
  [20.96, 'capacidades.1'], [22.24, 'capacidades.2'], [23.00, 'capacidades.3'], [24.00, 'capacidades.4'], [25.52, 'capacidades.5'], [26.36, 'capacidades.6'],
  [27.68, 'capacidades.7'], [30.61, 'metodo.1'], [32.64, 'prova.1'], [38.15, 'presenca.1'],
];
window.LEG = { ate: 41.9, max: 64, quebras: [15, 30, 78], fortes: ['exposure', 'improvisation', 'HATI', 'one', 'architecture', 'action', 'largest', 'renowned', 'international'] };
window.FECHO = { t: 41.90, logo: 42.08, l1: [42.88, 'fecho.1'], l2: [44.48, 'fecho.2'], botao: [46.88, 'fecho.3'], url: [47.60, 'fecho.4'], fs: 52 };
