// Pré-processa: projeta o mapa (Mercator) e monta as legendas a partir da transcrição
const fs = require('fs');
const topo = require('world-atlas/countries-50m.json');
const { feature } = require('topojson-client');
const d3 = require('d3-geo');

const S = 2000 / (2 * Math.PI);
const proj = d3.geoMercator().scale(S).translate([1000, 1000]);
const path = d3.geoPath(proj).digits(1);

const countries = feature(topo, topo.objects.countries).features.filter(f => f.id !== '010');
const byId = Object.fromEntries(countries.map(f => [f.id, f]));

const EU = ['040','056','100','191','196','203','208','233','246','250','276','300','348','372','380','428','440','442','470','528','616','620','642','703','705','724','752'];
const groups = { eu: EU, uk: ['826'], jp: ['392'], ua: ['804'], us: ['840'], br: ['076'] };
// Por video: ../grupos.json com {"sigla": ["codigo ISO numerico", ...]} acrescenta ou substitui grupos de paises para os destaques (HL).
if (fs.existsSync('../grupos.json')) Object.assign(groups, JSON.parse(fs.readFileSync('../grupos.json', 'utf8')));

const land = countries.map(f => path(f)).join('');
const hl = {};
for (const [k, ids] of Object.entries(groups)) hl[k] = ids.filter(i => byId[i]).map(i => path(byId[i])).join('');

// ---- legendas ----
const words = JSON.parse(fs.readFileSync('../words.json', 'utf8'));
let w = words.map(x => ({ ...x }));

// Correções da transcrição — SÓ para o vídeo de teste (apagão 17/11), que veio do whisper.
// Elas reescrevem a primeira palavra do roteiro e trocam palavras específicas: rodar isso
// num vídeo novo corrompe a legenda. Quando a narração vem do ElevenLabs (narrar.py), o
// texto já é exatamente o que foi escrito e não há nada para corrigir — deixe desligado.
// Ligar só com: TESTE_APAGAO=1 node prep.js
if (process.env.TESTE_APAGAO === '1') {
  w[0] = { w: 'Apagão', s: 0.0, e: w[1].e }; w.splice(1, 1);
  const fix = (from, to, dropNext) => {
    for (let i = 0; i < w.length; i++) if (w[i].w === from[0] && w[i + 1] && w[i + 1].w === from[1] && (!from[2] || (w[i + 2] && w[i + 2].w === from[2]))) {
      w[i + 1].w = to; if (dropNext) { w[i + 1].e = w[i + 2].e; w.splice(i + 2, 1); }
    }
  };
  fix(['Quem', 'vem', 'de'], 'vende', true);
  fix(['Medo', 'da'], 'dá'); fix(['Clique', 'da'], 'dá');
  w.forEach(x => { if (x.w === 'radio') x.w = 'rádio'; if (x.w === 'Dark') x.w = 'dark'; if (x.w === 'Web,') x.w = 'web,'; });
}

// Formas faladas -> escritas na legenda. Por video: ../trocas.json com [{"de": "quarenta por cento", "para": "40%"}, ...]
// (o mesmo formato que o nucleo/textos.py exporta). A pontuacao da ultima palavra falada e mantida.
if (fs.existsSync('../trocas.json')) {
  const limpa = s => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
  for (const tr of JSON.parse(fs.readFileSync('../trocas.json', 'utf8')).sort((a, b) => b.de.length - a.de.length)) {
    const alvo = tr.de.split(/\s+/).map(limpa);
    for (let i = 0; i + alvo.length <= w.length; i++) {
      if (!alvo.every((a, k) => limpa(w[i + k].w) === a)) continue;
      const ult = w[i + alvo.length - 1], pont = (ult.w.match(/[.,;:!?…]+$/) || [''])[0];
      w[i] = { ...w[i], w: tr.para + pont, e: ult.e }; w.splice(i + 1, alvo.length - 1);
    }
  }
}

// Palavras destacadas. Por vídeo, criar ../palavras.json com {"y": [...], "r": [...]}
// que SUBSTITUI estas listas (as de baixo são as do vídeo de teste).
const YEL = new Set(['apagão','luz','comida','dinheiro','ouro','verdade','união','europeia','reino','unido','japão','água','três','semana','guerra','ucrânia','terremoto','tempestades','prudência','básica','família','data','17','novembro','teste','alerta','estados','unidos','minuto','dark','web','escuridão','2014','prata','inteligência','artificial','defesa','civil','brasil','hacker','junho','vende','kit','sobrevivência','visualização','clique','básico','lanterna','remédio','filhos','senhor','ninguém','sabe','vendendo']);
const RED = new Set(['mentira','perder','nenhum','imprudência','medo','perde','endividar','hacker']);
const norm = s => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
let yel = YEL, red = RED;
if (fs.existsSync('../palavras.json')) {
  const pal = JSON.parse(fs.readFileSync('../palavras.json', 'utf8'));
  yel = new Set((pal.y || []).map(norm));
  red = new Set((pal.r || []).map(norm));
  console.log('palavras.json:', yel.size, 'amarelas,', red.size, 'vermelhas');
}
w.forEach(x => { const n = norm(x.w); x.c = red.has(n) ? 'r' : yel.has(n) ? 'y' : ''; });

// agrupa em blocos de até 3 palavras, quebrando em pontuação/pausa
const chunks = []; let cur = [];
w.forEach((x, i) => {
  cur.push(x);
  const nx = w[i + 1];
  const brk = /[.,?!]$/.test(x.w) || cur.length >= 3 || !nx || (nx.s - x.e) > 0.35;
  if (brk) { chunks.push(cur); cur = []; }
});
const caps = chunks.map((c, i) => ({ s: c[0].s, e: chunks[i + 1] ? Math.min(chunks[i + 1][0].s, c[c.length - 1].e + 0.6) : c[c.length - 1].e + 1.2, w: c.map(x => ({ t: x.w.toUpperCase(), c: x.c, s: x.s })) }));

const P = (lon, lat) => proj([lon, lat]);
fs.writeFileSync('data.js', 'window.DATA=' + JSON.stringify({ land, hl, caps, S }) + ';');
fs.writeFileSync('proj.json', JSON.stringify({ test: P(0, 0) }));
console.log('land KB', (land.length / 1024) | 0, 'caps', caps.length);
