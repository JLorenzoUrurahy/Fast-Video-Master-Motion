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
troca por outra sem avisar.

## Higgsfield

Usado pelo conector (MCP), não por chave. Modelos: `seedream_v5_pro` (imagem, 1,25 crédito)
e `minimax_h3` (vídeo, 2 créditos por segundo, clipes de 4 a 15 s). Entram 3 gerações de
vídeo por vez; a quarta volta `429`. Conferir o saldo antes de começar um vídeo de Palito
ou de Motion com cenas geradas.

## Esperas

`sleep` em primeiro plano é bloqueado: rodar a espera em segundo plano e agir quando a
notificação chegar.

## Pasta de trabalho

Render e mídia pesada ficam fora do git: no `midia/` do projeto ou no rascunho da sessão.
O rascunho da sessão é apagado quando ela termina; o que importa (textos, cenas, legenda
do post) vai para a pasta do projeto antes disso.
