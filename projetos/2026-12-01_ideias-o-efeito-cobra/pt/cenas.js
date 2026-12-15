// O efeito cobra — explainer com cenas ilustradas (voz 3, Vagner, 81,28 s). Tempos do midia/pt/words.json.
// Imagens e clipes gerados no Higgsfield (seedream_v5_pro e minimax_h3); todas as cenas com imagem levam a etiqueta de IA.
window.DUR = 82.3;
const corta = (chave, sep) => { const t = tx(chave), i = t.indexOf(sep); return i < 0 ? [t] : [t.slice(0, i).trim(), t.slice(i).trim()]; };
window.CENAS = [
  { t: 0, tipo: 'foto', seq: 'delhi', quadros: 183, fps: 30, ia: true, chip: 'gancho.1', legenda: 'gancho.2', q: [4.64], mov: [1.22, 1.3, .5, .74], revela: 'corte' },
  { t: 6.2, tipo: 'foto', img: 'recompensa.jpg', ia: true, chip: 'ideia.1', legenda: 'ideia.2', q: [9.31], mov: [1.2, 1.3, .45, .74], revela: 'ripas' },
  { t: 12.0, tipo: 'foto', img: 'recompensa.jpg', ia: true, mov: [1.5, 1.62, .7, .74], revela: 'corte', selo: { txt: 'funcionou.1', cor: 'ok', q: 12.3, y: 1150 } },
  { t: 16.3, tipo: 'foto', img: 'criar/f00001.jpg', ia: true, mov: [1.9, 2.05, .42, .8], revela: 'corte' },
  { t: 18.35, tipo: 'frase', fundo: 'criar.jpg', borra: 16, escuro: .82, linhas: corta('conta.1', ' VALE'), destaque: 2, q: [18.6, 19.28] },
  { t: 20.3, tipo: 'foto', seq: 'criar', quadros: 153, fps: 30, ia: true, legenda: 'conta.2', q: [20.5], mov: [1.3, 1.34, .5, .8], revela: 'ripas' },
  { t: 22.15, tipo: 'foto', seq: 'criar', quadros: 153, fps: 30, pula: 55, ia: true, legenda: 'negocio.1', q: [22.3], mov: [1.34, 1.38, .5, .8], revela: 'corte' },
  { t: 24.4, tipo: 'foto', img: 'recompensa.jpg', ia: true, mov: [1.3, 1.36, .4, .74], revela: 'corte', selo: { txt: 'negocio.2', cor: 'cor2', q: 24.6, y: 1150 } },
  { t: 26.4, tipo: 'foto', img: 'criar.jpg', ia: true, legenda: 'soltaram.1', q: [28.76], mov: [1.5, 1.62, .42, .8], revela: 'corte' },
  { t: 30.3, tipo: 'foto', seq: 'soltaram', quadros: 167, fps: 30, ia: true, legenda: 'soltaram.2', q: [30.45], mov: [1.28, 1.3, .5, .82], revela: 'ripas' },
  { t: 31.7, tipo: 'foto', seq: 'soltaram', quadros: 167, fps: 30, pula: 42, ia: true, chip: 'resultado.1', legenda: 'resultado.2', q: [33.84], mov: [1.3, 1.36, .5, .82], revela: 'corte' },
  { t: 35.9, tipo: 'frase', fundo: 'delhi.jpg', borra: 14, escuro: .8, linhas: ['nome.1', 'nome.2'], destaque: 2, q: [36.08, 38.32] },
  { t: 39.4, tipo: 'frase', fundo: 'regua.jpg', escuro: .74, chip: 'regra.1', linhas: [...corta('regra.2', ' O QUE'), 'regra.3'], destaque: 3, q: [41.36, 42.35, 43.76] },
  { t: 45.9, tipo: 'lista', fundo: 'regua.jpg', borra: 14, escuro: .84, ic: 'ponto', itens: [{ t: 'exemplos.1' }, { t: 'exemplos.2' }, { t: 'exemplos.3' }], q: [46.0, 48.75, 51.36] },
  { t: 53.6, tipo: 'frase', linhas: ['incentivo.1', ...corta('incentivo.2', ' QUE ESQUECEU')], destaque: 3, q: [53.84, 56.08, 57.04] },
  { t: 58.3, tipo: 'foto', img: 'hospital.jpg', ia: true, legenda: 'hospital.1', q: [58.6], mov: [1.1, 1.18, .5, .6], revela: 'ripas' },
  { t: 61.2, tipo: 'foto', img: 'hospital.jpg', ia: true, legenda: 'hospital.2', q: [61.38], mov: [1.6, 1.75, .5, .86], revela: 'corte' },
  { t: 65.0, tipo: 'frase', fundo: 'hospital.jpg', borra: 14, escuro: .84, linhas: corta('hospital.3', ' RECOMPENSA'), destaque: 2, q: [65.07, 66.24] },
  { t: 67.2, tipo: 'foto', img: 'regras.jpg', ia: true, legenda: 'regras.1', q: [70.56], mov: [1.15, 1.3, .6, .76], revela: 'ripas' },
  { t: 74.6, tipo: 'frase', fundo: 'regras.jpg', borra: 14, escuro: .84, linhas: corta('regras.2', ' ESSA'), destaque: 2, q: [74.88, 76.0] },
  { t: 77.5, tipo: 'foto', seq: 'escritorio', quadros: 153, fps: 30, ia: true, chip: 'fecho.1', legenda: 'fecho.2', q: [78.83], mov: [1.1, 1.16, .5, .6], revela: 'ripas' },
];
