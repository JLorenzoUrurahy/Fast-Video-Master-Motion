// Presença — explainer com as fotos e o vídeo do João (voz 2, Beto, 55,04 s). Tempos do midia/pt/words.json.
// Imagens: img/*.jpg são as 6 fotos enviadas; posicao, procura, predio e treino são trechos do vídeo do treino.
window.DUR = 55.6;
const corta = (chave, sep) => { const t = tx(chave), i = t.indexOf(sep); return i < 0 ? [t] : [t.slice(0, i).trim(), t.slice(i).trim()]; };
window.CENAS = [
  // gancho: "Seu filho acerta a posição. Antes de comemorar, ele procura você com o olhar... e você está no celular."
  { t: 0, tipo: 'foto', grad: 'leve', seq: 'posicao', quadros: 63, fps: 30, mov: [1.25, 1.35, .47, .42], revela: 'corte' },
  { t: 2.0, tipo: 'foto', grad: 'leve', seq: 'procura', quadros: 103, fps: 30, mov: [1.55, 1.72, .47, .36], revela: 'corte' },
  { t: 5.35, tipo: 'foto', grad: 'leve', img: 'olhar.jpg', mov: [1.45, 1.6, .47, .4], revela: 'corte' },
  // "É um segundo. Para você, é só um segundo. Para ele, é a resposta."
  { t: 8.15, tipo: 'frase', fundo: 'olhar.jpg', borra: 16, escuro: .8, linhas: [...corta('segundo.1', ' é só'), ...corta('segundo.2', ' é a')], destaque: [3, 4], q: [8.24, 9.2, 10.64, 11.52] },
  // "Ele não vai lembrar de cada posição... Ele vai lembrar de quem estava olhando quando ele acertou."
  { t: 12.6, tipo: 'foto', grad: 'leve', img: 'luta.jpg', mov: [1.0, 1.1, .4, .42], revela: 'ripas' },
  { t: 15.75, tipo: 'foto', grad: 'leve', img: 'vitoria.jpg', mov: [1.12, 1.24, .42, .5], revela: 'corte' },
  // "Presença não é estar no mesmo prédio. Não é levar, esperar e buscar."
  { t: 18.75, tipo: 'foto', grad: 'leve', seq: 'predio', quadros: 141, fps: 30, legenda: 'presenca.1', q: [18.85], mov: [1.15, 1.22, .5, .4], revela: 'ripas' },
  // "Presença é estar disponível na hora exata em que ele procura."
  { t: 23.35, tipo: 'frase', fundo: 'empe.jpg', borra: 16, escuro: .8, linhas: [...corta('presenca.2', ' estar'), ...corta('presenca.3', ' em que')], destaque: 2, q: [23.41, 24.08, 24.92, 25.72] },
  // "Eu falo isso porque eu já perdi esse olhar. E quem já perdeu sabe o peso que tem."
  { t: 26.85, tipo: 'foto', grad: 'leve', img: 'empe.jpg', mov: [1.0, 1.08, .5, .42], revela: 'ripas' },
  { t: 29.2, tipo: 'foto', grad: 'leve', img: 'empe.jpg', mov: [1.6, 1.72, .46, .3], revela: 'corte' },
  // "Hoje, no treino dele, meu celular fica guardado. Não porque eu sou exemplo de nada."
  { t: 31.5, tipo: 'foto', grad: 'leve', seq: 'treino', quadros: 141, fps: 30, mov: [1.1, 1.16, .5, .42], revela: 'ripas' },
  // "Porque eu aprendi que disciplina ele aprende com o professor. Segurança, ele aprende comigo, sabendo que eu estou ali."
  { t: 36.15, tipo: 'foto', grad: 'leve', img: 'graduacao.jpg', legenda: 'celular.1', q: [36.96], mov: [1.0, 1.08, .5, .4], revela: 'corte' },
  { t: 39.25, tipo: 'foto', grad: 'leve', img: 'familia.jpg', legenda: 'celular.2', q: [39.3], mov: [1.7, 1.82, .56, .5], revela: 'corte' },
  // "Um dia ele não vai mais procurar meu olhar no tatame. Até lá, eu quero estar olhando de volta."
  { t: 42.6, tipo: 'foto', grad: 'leve', img: 'olhar.jpg', mov: [1.0, 1.1, .47, .45], revela: 'ripas' },
  // cta: "Aqui eu falo de família, disciplina e jiu-jitsu. Se isso te pegou, me segue. E manda para um pai ou uma mãe que precisa ouvir."
  { t: 45.4, tipo: 'foto', grad: 'leve', img: 'familia.jpg', legenda: 'cta.1', q: [48.64], mov: [1.4, 1.0, .52, .55], revela: 'corte' },
  { t: 51.0, tipo: 'frase', fundo: 'familia.jpg', borra: 14, escuro: .78, linhas: ['cta.2'], destaque: 1, q: [51.95] },
];
