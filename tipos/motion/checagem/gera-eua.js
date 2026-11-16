// gera tipos/motion/checagem/mapa-eua.js: contorno dos EUA (Albers, 975x610), divisas e cidades projetadas
const fs = require('fs'), topo = require('topojson-client'), d3 = require('d3-geo');
const us = require('us-atlas/states-albers-10m.json');
const r = s => s.replace(/-?\d+\.\d+/g, m => (+m).toFixed(1));
const path = d3.geoPath();
const pais = r(path(topo.feature(us, us.objects.nation)));
const divisas = r(path(topo.mesh(us, us.objects.states, (a, b) => a !== b)));
const proj = d3.geoAlbersUsa().scale(1300).translate([487.5, 305]);
const C = { NYC: [-73.9, 40.7], ATL: [-84.4, 33.7], ORD: [-87.9, 41.9], DFW: [-97.0, 32.9], DEN: [-104.7, 39.8], LAX: [-118.3, 34.0],
  SEA: [-122.3, 47.5], MIA: [-80.3, 25.8], SFO: [-122.4, 37.7], MSP: [-93.2, 44.9], PHX: [-112.0, 33.4], BOS: [-71.0, 42.4], IAH: [-95.3, 29.9], DCA: [-77.0, 38.9] };
const cid = {}; for (const k in C) cid[k] = proj(C[k]).map(v => +v.toFixed(1));
fs.writeFileSync(process.argv[2], '// gerado por gera-eua.js (us-atlas, projecao Albers USA 975x610)\nwindow.EUA = ' + JSON.stringify({ w: 975, h: 610, pais, divisas, cid }) + ';\n');
console.log(pais.length, divisas.length, cid);
