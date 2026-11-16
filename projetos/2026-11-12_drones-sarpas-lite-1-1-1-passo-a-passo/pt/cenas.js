// Plano de cenas do video SARPAS Lite 1.1.1 (versao completa, 8 etapas) — amarrado aos
// tempos da narracao (v2/words.json). Caixas em coordenadas do print INTEIRO: [x0, y0, x1, y1].
// tipo 'print': a camera segue kf = [tempo, caixa | null]. null = print inteiro.
window.DUR = 135.7;

window.PRINTS = {  // metadados dos prints anotados (detecta.py)
  '01': { w: 900, h: 1207, topo: 86, base: 967 },
  '02': { w: 900, h: 1437, topo: 86, base: 1132 },
  '03': { w: 900, h: 1530, topo: 86, base: 1225 },
  '04': { w: 900, h: 1513, topo: 86, base: 1209 },
  '05': { w: 900, h: 1498, topo: 86, base: 1194 },
  '07': { w: 900, h: 1492, topo: 86, base: 1187 },
  '08': { w: 900, h: 1584, topo: 92, base: 1280 },
  '09': { w: 900, h: 1008, topo: 86, base: 833 },
  '10': { w: 900, h: 1135, topo: 86, base: 895 },
  '11': { w: 900, h: 1185, topo: 86, base: 945 },
  '12': { w: 900, h: 1008, topo: 86, base: 769 },
  '15': { w: 900, h: 872, topo: 86, base: 762 },
};

window.CENAS = [
  // --- gancho: o botao e a prova ---
  { t: 0.00, tipo: 'print', img: '01', rot: 'NOVIDADE', tit: 'VOO PELO CELULAR', passo: 0,
    kf: [[0.00, null], [1.25, [33, 822, 868, 932]]] },
  { t: 2.90, tipo: 'print', img: '11', rot: 'NOVIDADE', tit: 'VOO PELO CELULAR', passo: 0,
    kf: [[2.90, [39, 109, 861, 549]]] },
  { t: 4.44, tipo: 'versao', rot: 'O APLICATIVO DO DECEA', tit: 'NOVA VERSÃO', passo: 0 },
  { t: 6.52, tipo: 'etapas', rot: 'DO MAPA AO PROTOCOLO', tit: '8 ETAPAS', passo: 0 },
  // --- mapa ---
  { t: 10.80, tipo: 'print', img: '01', rot: 'ANTES DAS ETAPAS', tit: 'MAPA', passo: 0,
    kf: [[10.80, null], [11.96, [79, 429, 828, 538]], [15.97, [33, 822, 868, 932]]] },
  // --- etapa 1 ---
  { t: 18.06, tipo: 'print', img: '02', rot: 'ETAPA 1 DE 8', tit: 'DADOS', passo: 1,
    kf: [[18.06, null], [19.92, [69, 105, 861, 234]], [21.40, [65, 245, 861, 503]],
         [23.68, [39, 520, 861, 673]], [25.87, [39, 707, 861, 1125]]] },
  // --- etapa 2 ---
  { t: 30.54, tipo: 'print', img: '03', rot: 'ETAPA 2 DE 8', tit: 'LOCAL', passo: 2,
    kf: [[30.54, null], [32.56, [39, 470, 861, 632]], [35.76, [39, 754, 861, 945]], [39.60, [39, 1063, 861, 1195]]] },
  // --- etapa 3 ---
  { t: 42.70, tipo: 'print', img: '04', rot: 'ETAPA 3 DE 8', tit: 'REFERÊNCIA', passo: 3,
    kf: [[42.70, null], [44.88, [39, 337, 861, 511]], [49.63, [39, 568, 861, 833]], [52.16, [39, 892, 861, 1199]]] },
  // --- etapa 4 ---
  { t: 54.60, tipo: 'print', img: '05', rot: 'ETAPA 4 DE 8', tit: 'ALTURA', passo: 4,
    kf: [[54.60, null], [56.64, [39, 109, 861, 284]], [58.27, [39, 447, 861, 725]]] },
  { t: 64.26, tipo: 'art38', rot: 'ICA 100-40', tit: 'ARTIGO 38', passo: 4 },
  // --- etapa 5 ---
  { t: 66.24, tipo: 'print', img: '07', rot: 'ETAPA 5 DE 8', tit: 'DATAS', passo: 5,
    kf: [[66.24, null], [68.36, [70, 535, 861, 801]], [71.39, [39, 976, 861, 1176]],
         [74.00, [70, 535, 861, 801]], [76.20, [39, 810, 861, 935]]] },
  { t: 77.62, tipo: 'art57', rot: 'ICA 100-40', tit: 'ARTIGO 57', passo: 5 },
  { t: 80.62, tipo: 'print', img: '12', rot: 'RESULTADO PROVÁVEL', tit: 'CORRIGIDO', passo: 5,
    kf: [[80.62, [39, 557, 861, 758]], [82.20, [39, 308, 861, 519]]] },
  // --- etapa 6 ---
  { t: 84.46, tipo: 'print', img: '08', rot: 'ETAPA 6 DE 8', tit: 'PERÍODOS', passo: 6,
    kf: [[84.46, null], [86.72, [39, 634, 861, 783]], [90.72, [39, 92, 861, 586]], [96.20, [39, 1122, 861, 1256]]] },
  // --- etapa 7 ---
  { t: 98.84, tipo: 'print', img: '09', rot: 'ETAPA 7 DE 8', tit: 'DOCS', passo: 7,
    kf: [[98.84, null], [101.08, [39, 137, 861, 520]], [104.30, [39, 546, 861, 812]]] },
  { t: 105.90, tipo: 'aviso', rot: 'O APP AVISA', tit: 'NÃO LÊ ANEXO', passo: 7 },
  // --- etapa 8 ---
  { t: 108.58, tipo: 'print', img: '10', rot: 'ETAPA 8 DE 8', tit: 'VERIFICAÇÃO', passo: 8,
    kf: [[108.58, null], [110.83, [70, 708, 861, 775]], [115.00, [39, 121, 861, 640]], [117.16, [50, 790, 850, 890]]] },
  { t: 118.18, tipo: 'print', img: '11', rot: 'DEPOIS DE ENVIAR', tit: 'APROVADO', passo: 9,
    kf: [[118.18, [39, 109, 861, 549]], [119.30, [39, 614, 861, 745]]] },
  // --- meus voos ---
  { t: 120.48, tipo: 'print', img: '15', rot: 'DEPOIS DE ENVIAR', tit: 'MEUS VOOS', passo: 9,
    kf: [[120.48, null], [122.28, [525, 270, 861, 737]]] },
  // --- fecho ---
  { t: 126.74, tipo: 'limites', rot: 'APROVAÇÃO AUTOMÁTICA', tit: 'O QUE ELA NÃO FAZ', passo: 9 },
  { t: 131.72, tipo: 'fim', rot: 'DO MAPA AO PROTOCOLO', tit: 'PASSO A PASSO', passo: 9 },
];
