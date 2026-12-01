// Um ataque de drone por dia, aqui do lado (Colombia, 21 a 23/11/2026). Motion, modo explainer, com quatro clipes
// ilustrativos do Higgsfield. Tempos tirados do words.json (voz 3, 86,40 s). Textos de tela vem do textos.js aprovado.
window.DUR = 86.4;
const parte = (chave, sep) => { const t = tx(chave), i = t.indexOf(sep); return i < 0 ? [t] : [t.slice(0, i + (sep === ', ' ? 1 : 0)).trim(), t.slice(i + (sep === ', ' ? 2 : 1)).trim()]; };
window.CENAS = [
  { t: 0, tipo: 'foto', seq: 'drone', quadros: 153, fps: 30, ia: true, legenda: 'gancho.1', q: [0.2], mov: [1, 1.06, .5, .45], revela: 'corte' },
  { t: 2.92, tipo: 'frase', chip: 'promessa.2', linhas: parte('promessa.1', ', '), destaque: 1, q: [3.0, 5.68] },
  { t: 9.3, tipo: 'frase', chip: 'mito.1', linhas: parte('mito.2', ' É '), q: [10.1, 11.2] },
  { t: 16.5, tipo: 'foto', seq: 'cucuta', quadros: 223, fps: 30, ia: true, chip: 'cucuta.1', legenda: 'cucuta.2', q: [18.4], mov: [1, 1.05, .5, .4], revela: 'ripas' },
  { t: 23.95, tipo: 'lista', fundo: 'cucuta/f00223.jpg', ic: 'ponto', itens: [{ t: 'bebe.1' }, { t: 'bebe.2' }, { t: 'bebe.3' }], q: [24.1, 25.6, 28.48] },
  { t: 31.0, tipo: 'frase', linhas: parte('defesa.1', ' SISTEMA '), destaque: 2, q: [31.5, 34.7] },
  { t: 36.2, tipo: 'contador', de: 0, ate: 358, dur: 4.4, rotulo: tx('dado.1').replace(/^358\s*/, ''), sub: 'dado.2', fonte: 'dado.3', q: [36.4, 43.16] },
  { t: 46.9, tipo: 'lista', ic: 'ponto', itens: [{ t: 'quem.1' }, { t: 'quem.2' }, { t: 'quem.3' }], q: [47.08, 47.9, 48.8] },
  { t: 50.7, tipo: 'foto', seq: 'praca', quadros: 159, fps: 30, ia: true, chip: 'carro.1', legenda: 'carro.2', q: [52.2], mov: [1, 1.05, .5, .5], revela: 'ripas' },
  { t: 56.0, tipo: 'frase', fundo: 'praca/f00159.jpg', linhas: parte('carro.3', ', '), destaque: 2, q: [56.13, 58.11] },
  { t: 58.97, tipo: 'lista', itens: [{ t: 'contexto.1', ic: 'ponto' }, { t: 'contexto.2', ic: 'x' }, { t: 'contexto.3', ic: 'ponto' }], q: [59.2, 61.52, 63.76] },
  { t: 67.15, tipo: 'foto', seq: 'morro', quadros: 232, fps: 30, ia: true, chip: 'brasil.1', legenda: 'brasil.2', q: [70.2], mov: [1, 1.05, .5, .45], revela: 'ripas' },
  { t: 74.93, tipo: 'versus', a: { rot: 'mito.1', t: 'mito.2' }, b: { rot: 'verdade.1', t: 'verdade.2' }, risca: true, q: [75.1, 77.92] },
  { t: 81.78, tipo: 'frase', linhas: parte('fecho.1', ' ESTÁ '), destaque: 2, q: [81.95, 82.6] },
];
