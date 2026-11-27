# Tipo C — Histórias com Mapas

Mapa-múndi escuro (Mercator) com países acendendo em neon e bandeira, emojis com "pop",
cards e selos, tintas de fundo por bloco e legenda karaokê grande. Renderizado aqui, **sem
crédito do Higgsfield**. Serve para geopolítica, rotas, "onde isso acontece".

Estado: primeiro vídeo próprio produzido em 25/11/2026
(`projetos/2026-11-25_geopolitica-tres-dias-cinco-sinais/`). O teste original, com o
áudio de outro criador, nunca foi publicado; as cenas dele ficaram em
`tipos/mapa/exemplo-apagao/cenas.js` só como exemplo de formato.

## Como funciona desde 25/11: tudo o que muda está no `cenas.js`

O `index.html` não é mais editado por vídeo. Ele carrega `data.js` (mapa e legendas,
gerado pelo `prep.js`), `textos.js` (textos aprovados) e o `cenas.js` do projeto:

| No `cenas.js` | O que é |
|---|---|
| `DUR` | duração da narração |
| `CAM` | câmera: `[tempo, longitude, latitude, zoom]`; zoom 1 mostra 200 graus de largura |
| `HL` | países acesos: `[grupo, início, fim, cor]` (`c` ciano, `r` vermelho, `y` amarelo, `g` verde) |
| `LINHAS` | linha curva entre dois pontos: `[início, fim, lon1, lat1, lon2, lat2, cor, curva]` |
| `CLIPES` | cartão com clipe (quadros em `clips/<pasta>/`): `[início, fim, pasta, quadros, y, largura, altura, velocidade, etiqueta]`; a etiqueta padrão é "Ilustração · IA" |
| `ITENS` | etiquetas e ícones, montados com `T` (etiqueta), `Ti` (título), `Em` (emoji), `Pin` (ponto no mapa com nome), `Num` (número em bolinha) e `row` |
| `TINT` | tinta de fundo por trecho |

- Texto de tela entra com `tx('bloco.N')`, que busca a linha aprovada no `textos.js`.
  Nome de lugar no `Pin` é anotação do mapa.
- Palco de 720x1280; o `render.js` grava em 1080x1920. A legenda da fala é a do próprio
  template (karaokê, a partir de y 920): etiquetas ficam entre y 150 e y 870.
- Por vídeo, na pasta acima do `build/`: `words.json`, `grupos.json` (países dos
  destaques, por código ISO numérico), `palavras.json` (palavras amarelas e vermelhas da
  legenda) e `trocas.json` (forma falada para a escrita, na legenda).
- Clipe do Higgsfield vira quadros com
  `ffmpeg -i clipe.mp4 -vf "fps=30,scale=900:675:force_original_aspect_ratio=increase,crop=900:675" clips/<pasta>/f%05d.jpg`.
  Cena gerada por IA leva sempre a etiqueta na tela e o aviso na legenda do post, e não
  encena morte nem pessoa real.
- Roteiro de cada parada: a câmera voa até o lugar, o `Pin` aparece, e só então o
  cartão do clipe entra por cima, com as etiquetas embaixo.

```bash
B=projetos/<id>/midia/work/build                 # fora do git
cp tipos/mapa/{index.html,prep.js,render.js} projetos/<id>/pt/{cenas.js,textos.js} $B/
cd $B && node prep.js && node render.js previa 5 20 40        # quadros em ../prev
for k in 0 1 2 3; do node render.js $k 4 & done; wait         # quadros em ../frames
```

## Arquivos do template (`tipos/mapa/`)

✅ **09/11: os arquivos chegaram** e estão versionados aqui, primeiro exatamente como o
João enviou e depois com dois ajustes cirúrgicos (descritos abaixo).

- `index.html` — o template. Não se edita por vídeo: as cenas vêm do `cenas.js` do projeto.
- `prep.js` — projeta o mapa (world-atlas 50m) e monta legendas a partir de `words.json`
  (palavra + início/fim). Tem correções de transcrição e listas de palavras amarelas/
  vermelhas — ajustar por vídeo.
- `render.js` — Playwright renderiza frame a frame (2 workers:
  `node render.js 0 2 & node render.js 1 2`). Ajustar duração em `N`.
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
