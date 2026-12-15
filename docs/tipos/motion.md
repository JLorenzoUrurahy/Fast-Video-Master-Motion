# Tipo B — Motion Stories

Vídeo de motion graphics sem apresentador. Tem **cinco modos**, e a escolha depende do que
o assunto pede:

| Modo | Quando usar | Crédito do Higgsfield | Onde está |
|---|---|---|---|
| **Cenas geradas** | história com gente, lugares e ação | sim, ~2 créditos por segundo | preset *Editorial Motion Graphics* (abaixo) |
| **Prints** | tutorial de app, documento, norma, dado | não | `tipos/motion/prints/` |
| **Checagem** | fato x boato, linha do tempo, selos | não | `tipos/motion/checagem/` |
| **Arte pronta** | o João manda os cartazes e os elementos recortados | não | `tipos/motion/arte/` |
| **Explainer** | explicar com gráficos animados: número, gráfico, lista, comparação, linha do tempo, foto de banco | não | `tipos/motion/explainer/` |

Todos usam a mesma narração (`nucleo/narrar.py`) e a mesma legenda queimada
(`nucleo/legenda.py`). Exemplos entregues: vídeos 1, 2 e 5 do `registro/videos.md`.

# Modo 1 — Cenas geradas (Higgsfield)

Confirmado em 09/11 via `get_explainer_presets`. Os dois são presets de explainer, 9:16:

- **MOTION** → `Editorial Motion Graphics`, preset id `56fc6472-33b7-45dc-83ff-80c71d40aec6`
- **BONECO PALITO** → `Stickman Cartoon`, preset id `237dd06c-3729-4895-9672-1c623c4266e0`

Outros presets na conta (caso o João queira variar): Watercolor Chronicle, Fairy Tale &
Myth, Paper Diorama, Pastel Flat 2D, Colorful 3D, Hand Drawn, Poster Vector, Mannequin,
Whiteboard Doodle, 3D Papercraft, Mixed Media, Low Poly, 2D Illustrator, Pixel Art,
Claymotion, Isometric Flat Vector, 3D Mix, Studio 3D, Fluffy Toy, Paper collage.

## Como roda de verdade (testado em 09/11)

O Higgsfield é usado **por MCP**, não por API com chave. O fluxo oficial deles é a
workflow `faceless-video` (`get_workflow_instructions`), mas **ela narra com as vozes
dela e proíbe voz de fora** — o que atropela o rodízio do ElevenLabs. Decisão do João
em 09/11: **o rodízio manda**. Então usamos o Higgsfield só para a imagem e montamos
voz e legenda aqui:

1. `get_explainer_presets` → `resolve_explainer_preset` com o id do preset → devolve o
   `media_id` da imagem de estilo do card.
2. **Chave de estilo** — 1 imagem em `seedream_v5_pro`, `resolution:"1k"`, no aspecto do
   vídeo, com dois doadores em `image_references`: o `media_id` do card e a referência
   canônica do estilo (em `references/style-editorial-collage.md`), importada com
   `media_import_url`. A fórmula de estilo vem **literal** desse arquivo, com UMA cor de
   acento travada para o vídeo inteiro.
3. **Elenco** — personagens (2:3), placas de cenário (no aspecto do vídeo) e props (1:1),
   todos em `seedream_v5_pro` 1k com a chave de estilo como referência e a fórmula
   repetida byte a byte. Dê um prop próprio ao fio condutor para ele não se transformar.
4. **Blocos** — `minimax_h3`, `duration:10`, `resolution:"2K"`, aspecto explícito,
   no máximo 7 referências por bloco (cenário → personagens → props). Cada bloco é UMA
   cena de cinco cortes duros de ~2 s, com um impacto por bloco, e no máximo 2 blocos
   seguidos no mesmo cenário.
5. **Montagem aqui**: concat → `nucleo/legenda.py` → ffmpeg queima a legenda e casa a narração.
6. **Legenda do post** e, se pedido, o `.srt` (`nucleo/legenda.py --srt <nome-do-video>.srt`).

⚠ **Limite de 4 gerações simultâneas por modelo.** Passou disso, volta
`429 rate_limit_reached` e só as 4 primeiras entram. Mandar em levas de 4 e reenviar
só os índices que falharam.

⚠ **Texto na imagem é proibido nesse estilo** e o modelo às vezes escreve mesmo assim
(no teste, a pasta voltou com "DOSSIER" impresso). Conferir as peças antes de gerar os
vídeos: um defeito no fio condutor aparece nos oito blocos.

⚠ **Hosts de rede**: `d8j0ntlcm91z4.cloudfront.net` e `cdn.higgsfield.ai` precisam estar
liberados no ambiente, senão não dá para baixar o que foi gerado. Já liberados em 09/11.
Em 11/11 entrou também `irlenmenezes.com.br`, para ler o artigo e tirar print da página.

# Modo 2 — Prints, site e gráficos da fonte

Variante da rota MOTION que **não usa o Higgsfield**: os prints do João, o print do site
tirado aqui e os gráficos refeitos com os dados da fonte são animados por um renderizador
próprio (HTML + Playwright, quadro a quadro), em `tipos/motion/prints/`. Custo de crédito: zero.
Serve para tutorial de app, documento, norma, dado — tudo que é tela ou número. Cena com
gente se movendo continua sendo Higgsfield; as duas coisas se misturam no mesmo vídeo.

| Fonte | Funciona? | Como |
|---|---|---|
| Print enviado | ✅ | a câmera segue os destaques numerados, em sincronia com a fala |
| Site | ✅ | `tipos/motion/prints/site-print.js` tira o print em 3x; o **host do site precisa ser liberado** na rede do ambiente (uma aprovação por site) |
| Gráfico da fonte | ✅ | refeito com os **dados**, não copiado como imagem — sai com número e nome escritos certo, coisa que o modelo de vídeo não faz |
| YouTube | ❌ | a rede não alcança, não há `yt-dlp`, e footage de outro criador a regra do projeto já proíbe. Dá para extrair os fatos e refazer o gráfico |

Arquivos em `tipos/motion/prints/`:
- `detecta.py` — acha em cada print anotado a faixa de cabeçalho, a faixa de legenda e as
  caixas ciano numeradas, e grava `caixas.json`. Caixa que envolve botão cheio ele não vê:
  marcar à mão no `cenas.js`.
- `cenas.js` — o plano do vídeo: cada cena com seu tempo (tirado do `words.json`), o rótulo
  do cabeçalho e os quadros-chave `[tempo, caixa]` que a câmera segue. **É o único arquivo
  que muda de um vídeo para o outro**, junto com as cenas nativas no `index.html`.
- `index.html` — o renderizador: palco, cabeçalho com a trilha de etapas, cartão do print com
  holofote que desliza de uma caixa para a outra, recorte de norma em papel com marcador, e
  as cenas nativas (versão, etapas, barras, avisos, site).
- `render.js` (`node render.js 0 3 & node render.js 1 3 & node render.js 2 3`) e `preview.js`.
- `site-print.js` — print de página em viewport de celular. O Chromium não lê `HTTPS_PROXY`
  sozinho: o script passa o proxy na mão.

Layout fixo: cabeçalho em y 122–270, cartão em y 300–1260, legenda com `--margem 380`.
Vídeo 2, versão final (135,7 s, 4.071 quadros) renderizou em ~4 min com 4 processos.
O print do site continua possível como **fonte de leitura**; como cena de vídeo, só se o
João pedir (ver "Regras de conteúdo").

# Modo 3 — Checagem de fatos

Segunda variante da rota MOTION **sem Higgsfield**: tudo é desenhado e animado aqui (HTML +
Playwright, quadro a quadro), sem print nenhum. Serve para vídeo de checagem de fatos, linha
do tempo, "o que é fato e o que é boato". Custo de crédito: zero. Na pergunta da Regra 0,
aparece como **"MOTION renderizado aqui"**.

O que o template já tem pronto (cada um é uma cena em `NAT` no `index.html`):
- **Selo de classificação** (`selo()`): bate na tela e treme. Cores fixas: verde = FATO /
  CONFIRMADO, vermelho = SEM EVIDÊNCIA / DESCARTADA, âmbar = ESPECULAÇÃO CONTRADITA,
  ciano = ESCLARECIMENTO.
- **Mapa dos EUA** com rotas e aviões que param (`mapa-eua.js`, gerado por `gera-eua.js`
  com `npm i us-atlas@3 topojson-client d3-geo`). Outro país: trocar o gerador.
- **Linha do tempo** com dois eventos separados e **linha pontilhada que tenta ligar e não
  fecha** (`pontilhado()`), com o aviso "conexão não demonstrada".
- Janelas de e-mail com erro, interface de agente que descontrola e congela, radar com
  falha que some, painel com seta e interrogação, calendário com dia marcado, mensagens
  alarmistas desfocadas, fecho com "≠" e rodapé de atualização.

Arquivos: `cenas.js` (tempos do cabeçalho em `CAB` e as deixas `q` de cada cena, todas
tiradas do `words.json`), `index.html` (as cenas), `render.js` / `preview.js` (iguais aos
de `tipos/motion/prints/`), `nucleo/tira.py` (folha de contato para conferir quadros), `fonts/`.
Layout: cabeçalho em y 106–310 (título se ajusta sozinho para 1 ou 2 linhas), cena em
y 340–1300, legenda com `--margem 380`. Vídeo 5 (103,6 s, 3.108 quadros) renderizou em
~9 min com 4 processos.

Regras que valem para toda checagem:
- **Conferir cada afirmação na imprensa antes de narrar** e entregar a classificação
  ✅ / ⚠ / ❌ com o motivo e a fonte. Evento recente: busca no modo "extended".
- Cena que encena o boato (agente descontrolado, painel do sistema) leva a etiqueta
  **"ilustração"**, para não parecer captura real.
- Declaração de empresa ou governo entra como paráfrase atribuída ("o que a Microsoft
  afirmou"), não como citação entre aspas traduzida.
- Sem logotipo de empresa: janela genérica e o nome escrito.
- Sigla na fala: escrever por extenso o que o TTS pode ler errado ("IA" virou
  "inteligência artificial"; "SMART" foi narrado como "Smart" e trocado na legenda).
- Legenda do post com linha de fontes e os links num bloco à parte.

# Modo 4 — Arte pronta (testado em 20/11)

O João manda as imagens: cartazes inteiros para o fundo e folhas de elementos recortados
(PNG com transparência). O renderizador `tipos/motion/arte/` anima isso com os textos de
tela aprovados. Custo de crédito: zero. Exemplo completo:
`projetos/2026-11-20_geopolitica-trump-xi-e-putin-em-shenzhen-a-nova-yalta/`.

- **Preparo.** Folha de elementos vira peças soltas: caixa de corte por elemento, zerar o
  alfa abaixo de 6 e manter só o maior componente de cada recorte (tira o resto do vizinho).
  A franja vermelha que aparece na prévia do chat some quando a peça é composta sobre o
  fundo escuro. Cartaz vira `.jpg` e ganha um `_b.jpg` desfocado para preencher a tela.
- **`cenas.js`** (o que muda de um vídeo para outro):
  - `FUNDOS`: cartaz por trecho, com câmera em quadros-chave `[tempo, escala, foco x, foco y]`.
    Escala 1 = largura da tela; o foco fica preso em (540, 800). `escuro` apaga o fundo
    quando há lista por cima; `ilustra: true` liga a etiqueta "Ilustração · IA".
  - `PECAS`: recortes animados (`ent`: pop, sobe, dir, esq; `gira`, `flutua`, `pulsa`,
    `mistura: 'screen'` para brilho).
  - `TELAS`: textos de tela por chave `bloco.N` do `textos.json` aprovado. Tipos: `chip`,
    `tit` (ajusta sozinho para 1 ou 2 linhas), `tags` (três etiquetas, uma por nome),
    `item` (lista com número, x ou ponto), `selo` e `etq` (etiqueta de cor cheia, com `bate` para
    dar um pulso num momento da fala).
  - Foto solta (print, montagem) entra como peça com `moldura: 1`. Print pequeno: ampliar 2x com
    nitidez, cortar os rótulos do vídeo de origem e cobrir o que sobrar com etiquetas nossas.
- **Montagem com gente real** só entra com a etiqueta "MONTAGEM" na tela o tempo todo em que
  aparece, e com o aviso na legenda do post (decisão do João em 20/11).
- **Tom:** vídeo para Instagram pode provocar e brincar ("teoria da conspiração... ou será
  mesmo?"). O que não muda é o fato: a provocação vai na pergunta, a resposta vai certa.
- **Legenda da fala**: queimada depois pelo `nucleo/legenda.py`, com `--margem 380`.
  Listas e peças ficam acima de y 1380 para não brigar com ela.
- **Só entra texto aprovado.** O renderizador não escreve nada que não esteja no
  `textos.json`, fora a etiqueta de ilustração.
- **Imagem de pessoa real feita por IA leva a etiqueta "Ilustração · IA"** e o aviso vai
  também na legenda do post.
- Imagem pequena (menos de ~700 px) ou baixada de terceiros serve só de referência.
- Pasta de trabalho (fora do git, em `midia/work/`): `index.html` copiado de `tipos/motion/arte/`,
  `fonts/` copiado de `tipos/motion/checagem/fonts/`, `img/` com as peças, os cartazes e o
  `meta.js`, e `pt/` com `cenas.js` e `textos.js`.
- Render: `node render.js PASTA_DE_TRABALHO pt worker total`; 2.868 quadros em ~10 min com
  4 processos.

# Modo 5 — Explainer (criado em 24/11)

Vídeo explicativo feito de **cenas tipadas**, todas animadas por código: nada de crédito do
Higgsfield. O renderizador é `tipos/motion/explainer/`; o que muda de um vídeo para outro é
só o `cenas.js`. A ideia de cada efeito veio de pacotes abertos de motion graphics
(receitas em texto); o código é nosso e segue o mesmo jeito dos outros renderizadores:
`window.render(t)` desenha qualquer quadro a partir do tempo.

Demonstração com uma cena de cada tipo: `tipos/motion/explainer/demo/`.

## O `cenas.js`

```js
window.DUR = 62.4;                       // duração da narração
window.TEMA = { cor: '#FFC94A' };        // opcional: fundo, sup, tx, mudo, cor, cor2, ok, papel, tinta
window.CENAS = [
  { t: 0,   tipo: 'frase', linhas: ['gancho.1', 'gancho.2'], destaque: 2 },
  { t: 3.1, tipo: 'contador', ate: 300, rotulo: 'promessa.1', q: [3.4] },
  ...
];
```

- Cada cena vai do seu `t` até o `t` da seguinte. Os tempos saem do `words.json`.
- `q` são os tempos (absolutos, do `words.json`) em que cada elemento entra: a linha da
  frase, o item da lista, a segunda metade do antes e depois. Sem `q`, entram escalonados.
- Texto no formato `bloco.N` busca a N-ésima linha de tela daquele bloco no `textos.js`
  exportado do `textos.json` aprovado. **Todo texto de tela vem de lá**, inclusive rótulos
  e valores de gráfico: eles entram como linhas de tela do bloco, para o João aprovar.
- Toda cena aceita `chip` (etiqueta no alto), `titulo`, `fonte` (linha pequena de fonte),
  `fundo` (imagem escurecida atrás), `selo` (carimbo: `{txt, cor, q, x, y, rot}`) e
  `ia: true`, que põe a etiqueta "Ilustração · IA" no alto à direita. Com `fundo`, `borra`
  (px) desfoca a imagem e `escuro` (0 a 1) regula o quanto ela some: use os dois quando o
  fundo é um print com texto, para não brigar com a frase. Cena com imagem ou
  clipe gerado por IA leva sempre essa etiqueta.
- O `textos.js` carrega antes do `cenas.js`, então `tx('bloco.N')` já funciona na carga do
  arquivo. Serve para partir uma linha aprovada em duas (`linhas` de uma `frase`) sem
  reescrever o texto.
- Ilustração com a ação na metade de baixo: na cena `foto`, aproxime e desça o foco
  (`mov: [1.3, 1.36, .5, .8]`), senão a legenda e o degradê cobrem o assunto. `pula` continua
  o mesmo clipe numa segunda cena, para trocar a legenda sem reiniciar o movimento.
- Clipe gerado (24 fps) vira sequência de quadros a 30 fps já no tempo da cena: `setpts` para
  esticar e `minterpolate` para a câmera lenta ficar suave, em vez de baixar o `fps` da cena.

## Catálogo de cenas

| `tipo` | O que mostra | Campos | Combina com |
|---|---|---|---|
| `frase` | até quatro linhas grandes que sobem uma a uma | `linhas[]`, `destaque` (linha com tarja de cor) | gancho, virada, fecho |
| `contador` | número que cresce | `de`, `ate`, `decimais`, `prefixo`, `sufixo`, `rotulo`, `sub`, `dur` | lei 6 da mecânica (concreto) |
| `cartoes` | 2 a 6 cartões em grade simétrica | `itens[{n, t, s, rot, img}]` | Lei 7 (três níveis), panorama |
| `antes_depois` | dois cartões; o segundo entra e o primeiro recua | `antes{rot, n, t, s}`, `depois{...}` | mudança no tempo |
| `versus` | dois lados com VS no meio | `a{rot, t, s}`, `b{...}`, `risca` | Lei 3 (mito e fato) |
| `destaque` | imagem emoldurada com círculo desenhado e etiqueta | `img`, `alvo[x, y, r]` (frações da moldura), `rotulo` | print, foto, documento |
| `foto` | imagem ou trecho de vídeo em tela cheia, com movimento lento | `img` ou `seq` + `quadros` + `fps`, `mov[z0, z1, fx, fy]`, `revela: 'ripas'`, `legenda`, `credito` | banco de imagens |
| `grade` | ladrilhos iguais e um que quebra o padrão | `n`, `rotulo`, `fora`, `rotulo_fora` | "todos iguais, menos um" |
| `grafico` | barras, linha, ou barras que viram linha | `forma`, `dados[{r, v}]`, `unidade`, `destaque`, `ilustrativo` | dado da fonte |
| `lista` | até seis itens | `itens[{t, ic}]` (`ic`: `n`, `ok`, `x`, `ponto`) | passo a passo, Lei 4 (diagnóstico) |
| `linha_tempo` | até cinco datas numa linha que desce | `pontos[{d, t}]` | cronologia |
| `fluxo` | origem, dois ou três meios e destino, com pulsos de luz | `origem`, `meios[]`, `destino` | como uma coisa leva à outra |
| `ano` | linha do tempo ano a ano: o ano grande (conta a partir de `de`), os marcos (`pos` de `total`), o texto e a imagem emoldurada | `ano`, `texto`, `img`, `foco`, `alt` (altura máxima do texto) | previsões, cronologia longa |
| `citacao` | cartão de papel com a frase e um trecho grifado | `texto`, `grifo`, `autor` | Lei 2 (resposta que vira print) |
| `print` | um ou mais prints inteiros, sem corte, numa moldura; trocam em corte a cada `q[i]` | `img` ou `imgs[]`, `etiqueta` (no canto), `legenda` (tarja) e `ql` (quando ela entra), `rot` | meme, post, tuíte que o vídeo comenta |
| `feed` | prints empilhados que rolam como feed de rede social e param no último em `q[0]` | `imgs[]`, `legenda`, `ql`, `larg` | "aí você abre o Instagram e..." |
| `mural` | pilha de prints que caem um a um, inclinados | `imgs[]`, `pos[[fx, fy, rot]]`, `max`, `legenda`, `ql` | "todo mundo postando a mesma coisa" |
| `chamada` | telefone tocando, com balão de fala; em `q[2]` o aparelho é arremessado para fora | `nome`, `fala` | piada de ligação, notificação insistente |
| `estrelas` | texto grande e estrelas que acendem uma a uma em `q[1]` | `texto`, `estrelas` (a quantidade vem do tamanho do texto), `passo` | nota, nível, fecho |

## Fotos e vídeo do próprio João (reels pessoais, 14/12)

Reel narrado sobre o material dele (fotos de família, treino, trabalho) é este modo, só com
cenas `foto` e `frase`. Exemplo: `projetos/2026-12-14_jiu-jitsu-presenca/`.

- **Foto**: aplicar a rotação do EXIF (`ImageOps.exif_transpose`) e reduzir para até 2.400 px.
  Foto deitada perde mais da metade da largura no 9:16: o foco (`mov[2]`, `mov[3]`) vai no
  rosto de quem importa, e isso também tira do quadro quem não é da família.
- **Vídeo dele** vira trechos em quadros (`seq`), cada um já no tempo da cena:
  `ffmpeg -ss INI -t DUR -i v.mp4 -vf "setpts=F*PTS,fps=30,scale=1080:1920" img/<nome>/f%05d.jpg`.
  Gravação a 60 qps aguenta câmera lenta de 2x (`F=2`) sem interpolar.
- **`grad: 'leve'`** na cena `foto` clareia o degradê de baixo, para não escurecer metade de uma
  foto de gente. A legenda da fala continua legível por causa do contorno.
- Frase longa numa cena `frase` fica miúda (a linha não quebra): partir com `corta('bloco.N', ' sep')`,
  com o separador **na caixa do texto aprovado** (a maiúscula é do CSS, não do texto).
- Palavra com hífen ("jiu-jitsu") não quebra mais no hífen na `legenda` da cena `foto`.
- Narração do Beto saiu a −24 dB de média: subir com `volume=3.5dB,alimiter` na montagem.
- Texto do kit dele vale como aprovado; textos de tela só com trechos literais da fala.

## Regras do modo

- **Print de terceiro é assunto, não cenário.** Meme, post e tuíte entram pelas cenas `print`,
  `feed` e `mural`, inteiros e dentro de moldura, com `etiqueta` dizendo o que são ("meme",
  "montagem"). Quais prints entram é decisão do João, perguntada antes ([regras](../regras.md)).

- **Número é da fonte.** Gráfico e contador só mostram valor conferido na etapa de fatos.
  Dado inventado para ilustrar leva `ilustrativo: true` e a etiqueta fica na tela.
- **Uma ideia por cena**, e cada cena é uma troca: nenhuma passa de 12 segundos.
- O conteúdo fica entre y 230 e y 1380. Abaixo disso é a faixa da legenda da fala.
- Grades e cartões simétricos; texto que não cabe encolhe sozinho, nunca é cortado.
- Foto ou vídeo de banco entra pela cena `foto`, com o `credito` na tela
  ([banco de imagens](../banco-de-imagens.md)).

## Rodar

```bash
T=<pasta de trabalho, fora do git>
cp tipos/motion/explainer/index.html $T/ && cp -r tipos/motion/checagem/fonts $T/fonts
mkdir -p $T/img $T/pt            # imagens em img/; cenas.js e textos.js em pt/
node tipos/motion/explainer/render.js $T pt 0 1 2.0 7.5 12.0     # prévia: quadros em pt/prev
for k in 0 1 2 3; do node tipos/motion/explainer/render.js $T pt $k 4 & done; wait   # render: pt/frames
```

Depois, ffmpeg com a narração e a legenda da fala, como nos outros modos. A demonstração
(43 s, 1.290 quadros) renderiza em cerca de 3 minutos com 4 processos.
