# Tipo C — Histórias com Mapas

Mapa-múndi escuro (Mercator) com países acendendo em neon e bandeira, emojis com "pop",
cards e selos, tintas de fundo por bloco e legenda karaokê grande. Renderizado aqui, **sem
crédito do Higgsfield**. Serve para geopolítica, rotas, "onde isso acontece".

Estado: o template foi aprovado pelo João num teste ("FICOU INCRÍVEL") feito com o áudio de
outro criador, que por isso **nunca foi publicado**. Ainda não há vídeo próprio entregue
neste tipo.

## Arquivos do template (`tipos/mapa/`)

✅ **09/11: os arquivos chegaram** e estão versionados aqui, primeiro exatamente como o
João enviou e depois com dois ajustes cirúrgicos (descritos abaixo).

- `index.html` — template + roteiro de cenas do teste (câmera `CAM`, destaques `HL`,
  elementos `IT`, tintas `TINT`). Para um vídeo novo, reescrever só esses 4 blocos.
- `prep.js` — projeta o mapa (world-atlas 50m) e monta legendas a partir de `words.json`
  (palavra + início/fim). Tem correções de transcrição e listas de palavras amarelas/
  vermelhas — ajustar por vídeo.
- `render.js` — Playwright renderiza frame a frame (2 workers:
  `node render.js 0 2 & node render.js 1 2`). Ajustar duração em `N`.
- `preview.js` — `node preview.js 5 20 40` gera prints de tempos específicos para conferir.
- `tr.py` — transcrição com faster-whisper (word timestamps). **Desnecessário** quando a
  voz vem do ElevenLabs com timestamps (confirmado funcionando em 09/11). Mantido só como
  plano B.
- `nucleo/narrar.py` — Roteiro → `narracao.mp3` + `words.json` via ElevenLabs v4 com
  timestamps. Substitui o `tr.py`. Ver `docs/guia-eleven-v4.md`.
- `docs/guia-eleven-v4.md` — Como usar o v4 do jeito certo: o que ele aceita, a lista de audio
  tags, pontuação, e a receita de roteiro para soar realista.
- `exemplo-words.json` — transcrição do vídeo de teste, só como referência de formato e para
  re-renderizar o teste. O áudio daquele teste era de outro criador → nunca publicar.

## Formato do `words.json`
O `prep.js` lê `../words.json` com as chaves **`w`, `s`, `e`** (palavra, início, fim), não
`word/start/end`:
```json
[{"w": "Dezessete", "s": 0.0, "e": 0.64}, {"w": "de", "s": 0.72, "e": 0.8}]
```

## Dois ajustes no template (09/11)
- **`prep.js`** — o bloco de "correções da transcrição" era específico do vídeo de teste e
  reescrevia **a primeira palavra de qualquer roteiro** para "Apagão", além de trocar palavras
  soltas. Num vídeo novo isso corromperia a legenda em silêncio. Agora só roda com
  `TESTE_APAGAO=1 node prep.js`. Com a narração do ElevenLabs não há nada a corrigir: o texto
  é exatamente o que escrevemos.
- **`prep.js`** — as listas de palavras amarelas/vermelhas eram do vídeo de teste. Agora, se
  existir `../palavras.json` com `{"y": [...], "r": [...]}`, ele substitui as listas. Sem o
  arquivo, continua com as antigas.
- **`render.js`** — a duração estava fixa em 115,77 s. Agora vem de `DUR`:
  `DUR=97.4 node render.js 0 2 & DUR=97.4 node render.js 1 2`. O `nucleo/narrar.py` imprime o valor.

## Montar o ambiente (sessão nova)
```
mkdir build && cd build && npm init -y
npm i world-atlas@2 topojson-client@3 d3-geo@3 @fontsource/montserrat twemoji-emojis
pip install --break-system-packages faster-whisper soundfile   # só se for transcrever
```
Copiar os arquivos daqui para `build/`, `words.json` na pasta acima, gerar `node prep.js`,
render, depois:
```
ffmpeg -framerate 30 -i frames/f%05d.jpg -i narracao.mp3 -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart saida.mp4
```
Render de ~2 min leva ~3,5 min.
