# FastVideo Master

Produção de vídeos verticais (Reels, Shorts, TikTok) de ponta a ponta: do tema ou do site
de uma empresa até o MP4 9:16 pronto, com narração, legenda na tela e o texto do post.

Roda dentro do Claude Code: você pede o vídeo no chat, aprova os textos, e recebe o
arquivo. Este repositório guarda a skill que conduz o trabalho, as ferramentas, os
templates de cada tipo de vídeo e o arquivo organizado de tudo que já foi produzido.

## Os quatro tipos

| | Tipo | Para quê | Você entrega | Crédito do Higgsfield | Guia |
|---|---|---|---|---|---|
| **A** | **Bonecos Palito** | histórias e conteúdos com humor ou emoção | roteiro ou tema | sim, ~2 por segundo | [palito](docs/tipos/palito.md) |
| **B** | **Motion Stories** | explicação, tutorial, checagem de fatos | roteiro, prints ou tema | só no modo de cenas geradas | [motion](docs/tipos/motion.md) |
| **C** | **Histórias com Mapas** | geopolítica, rotas, "onde isso acontece" | roteiro com países e lugares | não | [mapa](docs/tipos/mapa.md) |
| **D** | **Criativos Comerciais** | anúncio de empresa de serviço ou de aplicativo | site da empresa e, se houver, PDFs | não | [criativo](docs/tipos/criativo.md) |

Todo trabalho novo começa com a mesma pergunta: **PALITO? MOTION? MAPA? CRIATIVO?**

## Como um vídeo é feito

```mermaid
flowchart LR
  A[Pedido<br>tipo, idioma, assunto] --> B[Fonte e fatos<br>busca, site, prints]
  B --> C[Textos<br>roteirizador: uma das 11 leis]
  C --> D{Aprovação<br>na íntegra ou editado}
  D -- editar --> C
  D -- aprovado --> E[Narração<br>ElevenLabs v4]
  E --> F[Cenas e render<br>conforme o tipo]
  F --> G[Conferência<br>dos quadros]
  G --> H[Entrega<br>MP4 + legenda do post]
```

Só a etapa de cenas muda de um tipo para outro. O resto é comum e está em `nucleo/`.
Detalhes de cada etapa: [docs/esteira.md](docs/esteira.md).

## O roteirizador

Você não precisa chegar com o roteiro pronto. Mande um **link**, **prints** ou um **texto
solto** e o roteirizador devolve o roteiro no formato da esteira.

A técnica vem antes do texto: cada fonte é casada com **uma das 11 leis do João** (analogia,
quebra de mito, diagnóstico, clareza cirúrgica…), escolhida pelo tema, pelo perfil (João no
Instagram, HATI no LinkedIn) e pela alternância de grupos, para não repetir o mesmo ângulo
em sequência. Depois vêm três ganchos para escolher e uma checagem que mede o que dá para
medir (forma da lei, tamanho do gancho, frases e blocos longos, fecho). Os fatos continuam
sendo conferidos antes. Método: [docs/roteirizador.md](docs/roteirizador.md).

```bash
python3 nucleo/projeto.py leis                                     # o que o ritmo pede agora
python3 nucleo/projeto.py lei <id> 3 --perfil joao                 # grava a lei do vídeo
python3 nucleo/textos.py checar projetos/<id>/pt/textos.json --alvo 60
python3 nucleo/textos.py gancho projetos/<id>/pt/textos.json 2     # troca a abertura
```

## Aprovação de textos

Nada é narrado antes de você aprovar. Tudo que será **falado** e **escrito na tela** fica
num arquivo só, o `textos.json` do projeto, e você escolhe:

- **aprovar na íntegra**, como a IA sugeriu; ou
- **editar** qualquer fala ou texto de tela, e aprovar depois.

Como funciona, com exemplos: [docs/aprovacao-de-textos.md](docs/aprovacao-de-textos.md).

## O painel

O João não precisa do chat para produzir: há uma página privada no claude.ai onde ele pede
o vídeo, aprova ou edita os textos, acompanha as etapas e recebe o MP4 com a legenda do
post. A página guarda tudo num banco próprio e chama uma sessão do Claude Code para
produzir. Como funciona e como a sessão conversa com ela: [docs/painel.md](docs/painel.md).

## Organização por assunto

Cada vídeo é uma pasta em `projetos/`, com tipo, assunto, estado, textos aprovados,
roteiro e legenda do post. Dá para listar por assunto, por tipo ou por estado:

```bash
python3 nucleo/projeto.py lista --assunto HATI
```

O que já foi entregue está em [registro/videos.md](registro/videos.md).

## Início rápido

```bash
# 1. abrir o projeto
python3 nucleo/projeto.py novo --tipo criativo --assunto "Minha Empresa" --titulo "Institucional" --idiomas pt,en

# 2. escrever os textos no textos.json do projeto, mostrar a folha e aprovar
python3 nucleo/textos.py folha    projetos/<id>/pt/textos.json
python3 nucleo/textos.py editar   projetos/<id>/pt/textos.json 3 fala "novo texto"
python3 nucleo/textos.py aprovar  projetos/<id>/pt/textos.json
python3 nucleo/textos.py exportar projetos/<id>/pt/textos.json --out projetos/<id>/pt

# 3. narrar (a chave do ElevenLabs fica no ambiente, nunca no chat)
python3 -I nucleo/narrar.py projetos/<id>/pt/roteiro.txt --voz 1 --out projetos/<id>/midia/pt

# 4. cenas e render: seguir o guia do tipo em docs/tipos/
```

Na prática esses passos são conduzidos pela skill, no chat. Os comandos existem para que
cada etapa seja repetível e fique registrada.

## Estrutura

```
Fast-Video-Master-Motion/
├── .claude/skills/fastvideo-master/   a skill que conduz o trabalho no Claude Code
├── docs/                              regras, esteira, roteirizador, voz, legendas, ambiente e o guia de cada tipo
├── nucleo/                            ferramentas comuns: projeto, textos, narração, legenda, banco de imagens, conferência
├── painel/                            a página do João no claude.ai
├── tipos/
│   ├── palito/                        montagem dos clipes do Higgsfield, cartão final com logotipo, animação local
│   ├── motion/prints/                 renderizador de prints e gráficos
│   ├── motion/checagem/               renderizador de checagem de fatos
│   ├── motion/arte/                   renderizador de arte pronta (cartazes e recortes)
│   ├── motion/explainer/              renderizador de gráficos animados e prints (18 tipos de cena) e demonstração
│   ├── mapa/                          template do mapa-múndi
│   └── criativo/                      leitor de site e renderizadores de anúncio (serviço e, em app/, aplicativo)
├── projetos/                          um projeto por vídeo, organizado por assunto
└── registro/                          o que foi entregue, com tipo, idioma, duração e voz
```

## Regras do projeto

As regras decididas pelo João (pergunta de rota, verdade dos fatos, material de terceiros,
legenda do post, segurança da chave) estão em [docs/regras.md](docs/regras.md). Elas valem
para qualquer pessoa ou agente que produza vídeo com este repositório.

## Requisitos

Claude Code em ambiente de nuvem com Chromium e Playwright, `ffmpeg`, Python 3 com Pillow,
conta no ElevenLabs (variável `ELEVENLABS_API_KEY`) e, para os tipos A e B com cenas
geradas, o conector do Higgsfield. Montagem do ambiente: [docs/ambiente.md](docs/ambiente.md).

## Estado

| Item | Situação |
|---|---|
| Bonecos Palito | em produção: 3 vídeos entregues |
| Motion Stories | em produção: 6 vídeos entregues (cenas geradas, prints, checagem, arte pronta, explainer com cenas geradas, explainer com prints) |
| Histórias com Mapas | template aprovado em teste; falta o primeiro vídeo próprio |
| Criativos Comerciais | em produção: 2 anúncios entregues (institucional de serviço em 2 idiomas; lista de motivos de um aplicativo) |
| Aprovação de textos | ferramenta pronta; ligada ao renderizador de Criativos |
| Painel | primeira versão no ar: pedidos, aprovação de textos, biblioteca dos vídeos |

Próximos passos, em ordem: produzir um vídeo inteiro pelo painel, ligar o `textos.json`
aos renderizadores dos outros tipos, e produzir o primeiro vídeo de Mapas.
