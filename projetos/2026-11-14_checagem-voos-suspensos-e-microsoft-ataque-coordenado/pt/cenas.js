// Plano do video "Voos suspensos, Microsoft com falhas: ataque coordenado?" (checagem, 14/11/2026).
// Todos os tempos sao absolutos, tirados do words.json da narracao (voz 2, Beto, 102,16 s).
// CAB = cabecalho: [tempo, rotulo, titulo]. CENAS = um bloco por cena; q = deixas (cues) da fala.
window.DUR = 103.6;

window.CAB = [
  [0.00, 'CHECAGEM', 'VOOS SUSPENSOS.'],
  [2.40, 'CHECAGEM', 'MICROSOFT COM FALHAS.'],
  [5.03, 'CHECAGEM', 'ATAQUE COORDENADO?'],
  [11.35, 'O QUE ESTÁ CONFIRMADO', 'OS FATOS'],
  [21.91, 'TEORIA 1 DE 5', 'ATAQUE COORDENADO OU TERRORISTA?'],
  [36.24, 'TEORIA 2 DE 5', 'UM AGENTE DE IA FORA DE CONTROLE?'],
  [47.52, 'TEORIA 3 DE 5', 'A METEOROLOGIA TAMBÉM CAIU?'],
  [60.71, 'TEORIA 4 DE 5', 'A IA DO CONTROLE AÉREO FOI RESPONSÁVEL?'],
  [75.83, 'TEORIA 5 DE 5', 'APOCALIPSE DIGITAL'],
  [91.12, 'CONCLUSÃO', 'ANTES DE COMPARTILHAR'],
];

window.CENAS = [
  { t: 0.00, tipo: 'abertura',
    q: { para: 1.12, chip1: 0.44, micro: 2.40, chip2: 3.84, liga: 5.03, interroga: 7.12, selo: 8.48, pulso: 9.66 } },
  { t: 11.35, tipo: 'fatos',
    q: { a: 11.44, seloA: 12.52, b: 13.89, seloB: 15.20, horas: 18.40, encerrada: 19.44 } },
  { t: 21.91, tipo: 'conexao',
    q: { linha: 22.04, tese1: 22.68, aviso: 26.96, selo1: 27.44, tese2: 30.27, selo2: 31.76, fontes: 32.63 } },
  { t: 36.24, tipo: 'agente',
    q: { pergunta: 37.12, descontrole: 39.52, congela: 40.71, selo: 41.04, resposta: 42.00, causa: 44.12 } },
  { t: 47.52, tipo: 'radar',
    q: { limpa: 50.99, selo: 52.32, ok: 53.20, radios: 55.34, antigas: 57.68 } },
  { t: 60.71, tipo: 'smart',
    q: { painel: 60.76, seta: 63.90, pergunta: 65.09, selo: 66.87, corta: 68.36, explica: 70.14 } },
  { t: 75.83, tipo: 'apocalipse',
    q: { msg1: 76.16, dia: 78.88, msg2: 80.30, msg3: 81.88, selo: 83.76, oficial: 86.16, verde: 88.80 } },
  { t: 91.12, tipo: 'fecho',
    q: { l1: 91.24, l2: 91.84, dif: 92.48, l3: 93.12, exige: 94.32, confirme: 97.44, rodape: 99.64 } },
];
