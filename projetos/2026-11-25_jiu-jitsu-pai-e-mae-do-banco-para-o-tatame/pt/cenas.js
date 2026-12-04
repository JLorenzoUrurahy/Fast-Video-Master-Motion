// Pai e mãe: do banco para o tatame. Tempos tirados do words.json (voz 2, 53,92 s).
// Versão tipográfica: os textos são os do textos.json aprovado, só quebrados em linhas para ficarem grandes.
// As cenas de foto entram quando o João mandar as fotos da família.
window.DUR = 54.6;
window.TEMA = { cor: '#E5322D' };
window.CENAS = [
  { t: 0,    tipo: 'frase', linhas: ['ELE NÃO', 'PRECISA DE', 'PLATEIA'], destaque: 3, q: [0.1, 0.9, 1.8] },
  { t: 3.1,  tipo: 'frase', linhas: ['Do que ele', 'precisa?'], destaque: 2, q: [3.3, 4.9] },
  { t: 7.9,  tipo: 'lista', ic: 'n', itens: [{ t: 'rotina.1' }, { t: 'rotina.2' }, { t: 'rotina.3' }], q: [8.16, 8.72, 10.8] },
  { t: 13.1, tipo: 'frase', linhas: ['A dois', 'metros', 'de você'], destaque: 2, q: [14.0, 14.3, 14.7] },
  { t: 18.6, tipo: 'frase', linhas: ['Assistir', 'não é', 'dividir'], destaque: 3, q: [19.6, 22.2, 22.9] },
  { t: 23.4, tipo: 'frase', linhas: ['Faixa branca,', 'do lado dele', 'PARCEIRO,', 'NÃO PLATEIA'], destaque: [3, 4], q: [24.86, 25.8, 29.7, 30.3] },
  { t: 31.2, tipo: 'frase', linhas: ['Ele te vê', 'começar', 'do zero'], destaque: 3, q: [31.3, 32.1, 32.5] },
  { t: 38.5, tipo: 'lista', ic: 'ponto', itens: [{ t: 'casa.1' }, { t: 'casa.2' }, { t: 'casa.3' }], q: [39.12, 39.68, 40.48] },
  { t: 41.4, tipo: 'frase', linhas: ['Ninguém', 'chega', 'pronto'], destaque: 3, q: [41.5, 41.9, 42.3] },
  { t: 46.5, tipo: 'frase', linhas: ['Pai, mãe:', 'tem aula', 'para você?'], destaque: [2, 3], q: [46.56, 50.24, 50.7] },
  { t: 52.3, tipo: 'frase', linhas: ['O que te', 'segura', 'no banco?'], destaque: 3, q: [52.4, 53.0, 53.3] },
];
