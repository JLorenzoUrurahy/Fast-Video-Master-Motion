# Ambiente

O projeto roda no Claude Code em nuvem. O que precisa existir:

## Rede

Política de rede limitada, com estes hosts liberados (cada host novo é uma aprovação do
João, feita pelo próprio Claude com `update_environment`):

| Host | Para quê |
|---|---|
| `api.elevenlabs.io`, `elevenlabs.io` | narração e documentação |
| `d8j0ntlcm91z4.cloudfront.net`, `cdn.higgsfield.ai` | baixar o que o Higgsfield gera |
| site de cada cliente (ex.: `hatidefense.com`) | ler o site em Criativos |
| `api.openverse.org`, `live.staticflickr.com`, `upload.wikimedia.org`, `commons.wikimedia.org`, `pixabay.com`, `cdn.pixabay.com` | banco de imagens ([guia](banco-de-imagens.md)) |

O Chromium não lê `HTTPS_PROXY` sozinho: passar o proxy na mão
(`chromium.launch({proxy: {server: process.env.HTTPS_PROXY}})`). YouTube não é alcançável.

## Variáveis

`ELEVENLABS_API_KEY` nas variáveis do ambiente. Nunca no chat, nunca em arquivo.

A chave do Pixabay (banco de imagens) entra do mesmo jeito, na variável `PIXABAY_API_KEY`.
Openverse e Wikimedia não pedem chave.

## Ferramentas

- Chromium e Playwright (já vêm no ambiente; não reinstalar).
- `ffmpeg` com libass; `pdftotext` e `pdfimages` (poppler) para PDFs de cliente.
- Python 3 com Pillow.
- Node: `npm i world-atlas@2 topojson-client@3 d3-geo@3 @fontsource/montserrat twemoji-emojis us-atlas@3`
  numa pasta de trabalho (mapas e fontes).

## Fontes

Montserrat (licença SIL OFL). Os `.woff2` dos renderizadores estão em `tipos/*/fonts/`.
Para a legenda queimada pelo ffmpeg, instalar o `.ttf` em `/root/.fonts` a cada sessão:
o nome interno da fonte é **`Montserrat Thin Black`**; com `--fonte Montserrat` o ffmpeg
troca por outra sem avisar. Receita (com `pip install fonttools brotli`): abrir
`tipos/motion/checagem/fonts/montserrat-latin-900-normal.woff2` com `fontTools.ttLib.TTFont`,
pôr `flavor = None` e salvar como `/root/.fonts/Montserrat-Black.ttf`; depois `fc-cache -f`.

## Quando o contêiner é trocado no meio do trabalho

O disco some, menos o que já foi para o GitHub. **Fazer commit e push cedo** (roteiro, segmentos,
scripts) e lembrar que quase tudo que custa dinheiro continua guardado fora daqui:

- **Higgsfield**: imagens e clipes seguem no endereço de resultado; `jobs_wait` devolve a URL.
- **ElevenLabs**: a narração fica no histórico. `GET /v1/history` lista, `GET /v1/history/<id>/audio`
  baixa o mesmo áudio. Os tempos por palavra voltam com `POST /v1/forced-alignment` (áudio + texto
  falado). Não narrar de novo: gasta caracteres e muda os tempos.
- **Anexos do João**: somem do disco. O logotipo foi recuperado do histórico da sessão
  (`/root/.claude/projects/-home-user/<sessão>.jsonl`, imagens em base64).
- ⚠ Em 09/12/2026 a conta do ElevenLabs apareceu no plano **gratuito**, que não aceita as vozes
  do rodízio pela API (erro 402). Conferir com `GET /v1/user/subscription` antes de narrar.
  **Saída testada em 10/12**: o conector do ElevenLabs (MCP, `creative_generate_speech` com
  `eleven_v4` e o `voice_id` do rodízio) gera com as mesmas vozes mesmo no plano gratuito e já
  devolve os tempos por palavra. O áudio se baixa por `GET /v1/history/<historyItemId>/audio`
  (o id vem no `product_link` do resultado); o host `elevenlabsusercontent.com` não está liberado.

## Regravar só um trecho da narração

Pronúncia errada numa palavra não pede narração nova: gerar só do começo da frase até o fim do
vídeo, com as mesmas tags, e emendar no silêncio antes da frase (achar o ponto com `astats` em
janelas de 50 ms). `ffmpeg` com `atrim` + `afade` de 20–30 ms + `concat`. Depois trocar o rabo do
`words.json` pelos tempos novos (somando o ponto da emenda) e refazer segmentos, legenda e
cartão. Conferir a tomada com a transcrição (`scribe_v1`) antes de montar.

## Higgsfield

Usado pelo conector (MCP), não por chave. Modelos: `seedream_v5_pro` (imagem, 1,25 crédito)
e `minimax_h3` (vídeo, 2 créditos por segundo, clipes de 5 a 15 s; 4 s é recusado). Entram 3 gerações de
vídeo por vez; a quarta volta `429`. Conferir o saldo antes de começar um vídeo de Palito
ou de Motion com cenas geradas.

## Esperas

`sleep` em primeiro plano é bloqueado: rodar a espera em segundo plano e agir quando a
notificação chegar.

## Pasta de trabalho

Render e mídia pesada ficam fora do git: no `midia/` do projeto ou no rascunho da sessão.
O rascunho da sessão é apagado quando ela termina; o que importa (textos, cenas, legenda
do post) vai para a pasta do projeto antes disso.
