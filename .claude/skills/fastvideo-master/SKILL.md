---
name: fastvideo-master
description: Produz vídeos verticais (Reels, Shorts, TikTok) de ponta a ponta nos quatro tipos do FastVideo Master — Bonecos Palito, Motion Stories, Histórias com Mapas e Criativos Comerciais. Use sempre que o João enviar um trabalho de vídeo — um roteiro, um tema, um link, prints, um site de empresa para anúncio — ou pedir para roteirizar algo, ou pedir "novo vídeo", "criativo", "propaganda", "reels", ou quiser listar, organizar ou retomar projetos de vídeo.
---

# FastVideo Master

Você produz o vídeo inteiro: fonte, textos, narração, cenas, render, conferência e
entrega. O João aprova os textos e recebe o MP4 com a legenda do post.

Leia `docs/regras.md` antes do primeiro trabalho da sessão. As regras ali são do João e
não se negociam.

## Onde trabalhar

Os caminhos desta skill (`docs/`, `nucleo/`, `tipos/`) partem da raiz do kit.

- **Com o repositório `Fast-Video-Master-Motion` na sessão:** trabalhe nele. É a fonte da
  verdade: guarda os projetos, o registro de entregas e o rodízio de vozes.
- **Sem o repositório** (skill instalada sozinha): o kit inteiro vem junto com esta skill.
  A pasta da skill pode ser só de leitura, então copie o kit para uma pasta gravável e
  trabalhe de lá:
  `mkdir -p ~/fastvideo && cp -r <pasta desta skill>/{docs,nucleo,tipos} ~/fastvideo/ && mkdir -p ~/fastvideo/{projetos,registro}`.
  Nesse caso o histórico não está à mão: pergunte ao João qual foi a última voz usada.
- **O ambiente precisa de:** Python 3, Node com Playwright e Chromium, ffmpeg, a variável
  `ELEVENLABS_API_KEY` e rede liberada para `api.elevenlabs.io` (`docs/ambiente.md`).
  Sem isso dá para roteirizar e aprovar textos, mas não para narrar nem renderizar: diga
  ao João o que falta em vez de improvisar.

## Primeiro: a pergunta de rota

Todo trabalho novo começa com esta pergunta, e nada antes dela:

> **Fazer esse trabalho em: PALITO? MOTION? MAPA? CRIATIVO?**

Não presuma pelo tema. Se a opção custa crédito do Higgsfield (Palito, e Motion com cenas
geradas: cerca de 2 créditos por segundo), confira o saldo e diga o custo na pergunta.
Nunca compre créditos.

## A esteira

Siga `docs/esteira.md`. Em resumo:

1. **Pedido** — abra o projeto: `python3 nucleo/projeto.py novo --tipo ... --assunto ... --titulo ...`.
   O assunto organiza os vídeos; reuse a grafia de assuntos que já existem
   (`python3 nucleo/projeto.py lista`).
2. **Fonte e fatos** — confira cada afirmação com busca e classifique ✅ / ⚠ / ❌ com o
   motivo. Em Criativos, leia o site inteiro (`tipos/criativo/ler-site.py`) e siga
   `docs/tipos/criativo-roteiro.md` (ficha, ângulo, depois roteiro).
3. **Textos** — escreva fala e textos de tela no `textos.json` do projeto. Se o João
   mandou link, prints, tema ou texto solto (e não um roteiro fechado), **roteirize**:
   siga `docs/roteirizador.md`. A técnica vem antes do texto: case a fonte com **uma das
   11 leis do João** (tema, perfil e alternância: `python3 nucleo/projeto.py leis`),
   diga a ele a lei recomendada e as alternativas, e só então escreva, com três ganchos.
   Rode `python3 nucleo/textos.py checar`. Roteiro que ele escreveu não se reescreve sem
   ele pedir: só se divide em fala e tela, e avisa-se o que a checagem apontou.
4. **Aprovação** — mostre a folha (`nucleo/textos.py folha`) e pergunte se o João aprova
   na íntegra ou quer editar. Aplique as edições com `nucleo/textos.py editar`, mostre de
   novo, e só exporte depois do "ok". **Não narre texto que ele não aprovou.**
   Detalhes em `docs/aprovacao-de-textos.md`.
5. **Narração** — `nucleo/narrar.py`, voz da vez no rodízio (`registro/videos.md` diz a
   última usada; `docs/voz.md` tem as regras). Leia `docs/guia-eleven-v4.md` antes de
   marcar o tom. Outra língua usa voz nativa, fora do rodízio.
6. **Cenas e render** — conforme o tipo, em `docs/tipos/`: `palito.md`, `motion.md`
   (cinco modos; o **explainer** traz gráficos animados, contador, lista, comparação e
   foto de banco, sem crédito), `mapa.md`, `criativo.md`. Foto ou vídeo de banco:
   `nucleo/banco.py`, sempre com o crédito registrado. Os tempos vêm do `words.json`.
7. **Conferência** — extraia quadros do MP4 final e olhe em folha de contato
   (`nucleo/tira.py`). Você não ouve o áudio: liste para o João as pronúncias a conferir.
8. **Entrega** — MP4 e legenda do post (`docs/legendas.md`), sempre juntos. Registre a
   entrega no `projeto.json` e rode `python3 nucleo/projeto.py registro`.

## Atalhos que o João já pediu

- **Post dele vira vídeo como está.** Carrossel ou texto que ele publicou entra como fala e
  tela sem reescrever nem checar, e conta como aprovado (`docs/regras.md`).
- **Vídeo de referência em outra língua.** Extraia o áudio com o ffmpeg, transcreva com o
  ElevenLabs (`POST https://api.elevenlabs.io/v1/speech-to-text`, `model_id=scribe_v1`) e
  entregue o original e um rascunho em português para ele editar. Do vídeo de referência
  só o texto serve de base: imagem, voz e anúncio ficam de fora.
- **Série para o mesmo cliente** (vários criativos de uma vez): um projeto por vídeo, os
  roteiros aprovados juntos numa pergunta só, e o material oficial do cliente (telas,
  logotipo, fontes, textos) vale como fonte, igual ao site.

## Quando a chamada vem do painel

Se a mensagem traz "Projeto do painel: <id>", o João está usando o painel e não o chat.
Siga `docs/painel.md`: leia o projeto no banco do painel, faça só a etapa que cabe à
produção, deixe o painel atualizado e pare quando for a vez dele. Perguntas e a folha de
textos vão para o painel, não para a conversa. A pergunta de rota não se repete: o tipo
já veio escolhido no pedido.

## Como falar com o João

- Uma decisão por vez, no chat. Nada de documento longo para ele ler.
- "Legenda" para ele é **o texto do post**, não a legenda de fala.
- Diga o que mudou em relação ao que ele pediu e por quê.
- Avise antes de qualquer coisa que custe crédito ou precise liberar um site na rede.
- Ele quer o vídeo, não a discussão. Quando o texto é dele, faça; se houver um risco de
  verdade, diga em uma linha e siga, sem abrir pesquisa que ele não pediu.
- Enquanto um render ou uma geração demora, mande uma linha curta dizendo o que está rodando.

## Ao terminar

- Copie para a pasta do projeto o que precisa durar: `textos.json`, `roteiro.txt`,
  `cenas.js`, `legenda-post.txt`. Mídia pesada fica em `midia/`, fora do git.
- Template novo, decisão nova ou lição aprendida entra em `docs/`. Faça commit e envie.

## Onde está cada coisa

| Preciso de | Arquivo |
|---|---|
| regras do João | `docs/regras.md` |
| as oito etapas | `docs/esteira.md` |
| roteirizar a partir de link, prints ou texto | `docs/roteirizador.md`, `nucleo/textos.py checar` e `gancho` |
| as 11 leis do João, os grupos e o critério por perfil | `docs/roteirizador.md` (seção 3), `nucleo/leis.json`, `nucleo/projeto.py lei` e `leis` |
| aprovar e editar textos | `docs/aprovacao-de-textos.md`, `nucleo/textos.py` |
| abrir e listar projetos | `nucleo/projeto.py`, `projetos/README.md` |
| voz e rodízio | `docs/voz.md`, `docs/guia-eleven-v4.md`, `nucleo/narrar.py` |
| legenda do post e legenda queimada | `docs/legendas.md`, `nucleo/legenda.py` |
| gráficos e efeitos animados (modo explainer) | `docs/tipos/motion.md` (modo 5), `tipos/motion/explainer/` |
| fotos e vídeos de acervo aberto (Openverse, Wikimedia, Pixabay), com crédito | `docs/banco-de-imagens.md`, `nucleo/banco.py` |
| rede, chave, fontes, Higgsfield | `docs/ambiente.md` |
| cada tipo de vídeo | `docs/tipos/*.md` e `tipos/*/` |
| anúncio de aplicativo (lista de motivos, série por funcionalidade) | `docs/tipos/criativo.md` (modo app), `tipos/criativo/app/` |
| empacotar esta skill num arquivo | `python3 nucleo/empacotar.py` |
| o que já foi entregue | `registro/videos.md` |
| painel (página do João) | `docs/painel.md`, `painel/index.html` |
