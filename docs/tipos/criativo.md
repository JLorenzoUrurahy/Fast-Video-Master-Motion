# Tipo D — Criativos Comerciais

Anúncio curto (15 a 45 s) feito a partir do **site da empresa**: o site dá o texto, as
imagens, a prova e a marca. Renderizado aqui, sem Higgsfield (zero crédito). Primeiro
entregue: institucional da HATI (hatidefense.com), em português e em inglês.

Ordem obrigatória (pedido do João em 15/11: "na tarefa do criativo você precisa incluir
antes uma habilidade de entender o site e criar o roteiro perfeito"):

1. **Ler o site inteiro** — `tipos/criativo/ler-site.py URL --out PASTA` grava o texto de cada
   página, baixa as imagens, monta a `folha.jpg` numerada e o `site.json` (contatos, botões
   de ação, números, cores e fontes da marca). Host novo = uma aprovação de rede.
2. **Ficha e ângulo** — seguir `docs/tipos/criativo-roteiro.md`: 9 respostas com a frase do site que
   sustenta cada uma, 2 ou 3 ângulos (público · dor · promessa · prova · ação), o João
   escolhe um.
3. **Roteiro** no tamanho da duração, cada bloco com a imagem da folha e o texto de tela,
   gravado no `textos.json` do projeto. **O João aprova na íntegra ou edita** antes de narrar
   (ver [aprovação de textos](../aprovacao-de-textos.md)).
4. **Imagens** — a folha numerada vai para o João, que aponta as que entram e pode mandar
   outras.
5. Narração, montagem, legenda queimada, legenda do post. O tom, as cores e as fontes são
   os **da marca do cliente**, não os do nosso template de conteúdo.

Diferenças para os vídeos de conteúdo: aqui a chamada para ação com site ou contato **é o
objetivo** (a regra de "sem propaganda do site" vale só para conteúdo); só entra o que o
site afirma; cliente que o site não nomeia continua sem nome.

Arquivos em `tipos/criativo/`:
- `ler-site.py` + `folha.py` — leitura do site e folha numerada das imagens.
- `ROTEIRO.md` — o método do site ao roteiro.
- `prepara.py` — `imagens` reduz as fotos e gera o fundo desfocado de cada uma;
  `palavras` transforma o `words.json` em `words.js`, aplicando as trocas.
- `index.html` — o renderizador do anúncio (abre com `?d=pt` ou `?d=en`): foto nítida em
  cima com movimento lento de câmera e a borda se desfazendo num fundo desfocado da
  própria foto; rótulo dourado com linha; **a legenda é a tipografia principal**, frase a
  frase, cada palavra entrando quando é falada; mosaico; mapa de pontos com marcadores;
  fecho com logotipo, slogan, botão e endereço. Cores e logotipo vêm de `MARCA`.
- `render.js PASTA IDIOMA worker total` (com tempos avulsos no fim vira prévia).
- `cenas.js` por idioma — o plano do anúncio (exemplo completo em `projetos/2026-11-15_hati-criativo-institucional/`). **É o arquivo que
  muda de um anúncio para outro**: `FOTOS` (tempo, imagem, foco), `ROTULOS`, `LEG`
  (quebras de frase e palavras fortes) e `FECHO`.

## Modo app — produto digital, lista de motivos

Para aplicativo ou produto digital cujo site não tem foto, só telas de demonstração. Primeiro
entregue: "5 motivos para usar o Frixzer" (27/11/2026). Arquivos em `tipos/criativo/app/`.

- **As imagens são as telas do próprio site**, capturadas com o Playwright (`locator(...).screenshot`
  em celular, `deviceScaleFactor: 3`). Site com animação de rolagem: rolar a página inteira antes,
  senão as seções saem em branco.
- **Nome de terceiro vira genérico antes da captura** (trocar o texto no DOM): aplicativo de
  corrida, banco, apelido de cartão. Se o site tem demonstração interativa (campo que lê uma
  frase), digitar a frase do roteiro e capturar o resultado real. Testar antes de escrever a fala:
  a frase precisa de um exemplo que o leitor do site categorize bem.
- `index.html` — `capa` (número gigante que conta até N), `motivo` (selo com o número, título,
  linha de apoio e a tela; `toque` pulsa um toque num botão; `campo` digita uma frase; `icone`
  no lugar da tela), `acao` (oferta com grifo, botão e endereço) e `fecho` (logotipo, nome e
  slogan). A legenda da fala é do próprio renderizador, na fonte da marca, palavra por palavra.
- `cenas.js` traz `MARCA` (nome, logotipo, `cores` e `fontes` do site), `CENAS` e `LEG`.
- Fontes da marca: baixar as do próprio site para `fonts/` da pasta de trabalho.
- Roda com o mesmo `tipos/criativo/render.js`. As palavras da legenda saem de
  `prepara.py palavras`, que agora troca expressões inteiras ("catorze dias" vira "14 dias").
- Site que diz que o app de loja "está em testes" não leva "baixe na loja": a ação é a do
  botão do site.
- Série por funcionalidade (30/11/2026, 5 vídeos de ~22 s): cena `titulo` (gancho em duas linhas,
  a segunda em verde, com o ícone por cima) e `motivo` sem `num` (passo sem selo). Telas do
  material oficial do cliente (`03-telas/celular-claro`), recortadas sem alterar números nem textos.
- Áudio mais curto que o vídeo (fecho com respiro): `-af apad=whole_dur=<DUR> -t <DUR>`.
- Série Arken System (15/12/2026, 4 vídeos de ~23 s, um por ângulo): a fonte foi uma landing page
  publicada como **artefato** do João. Lê-se com a ferramenta de artefatos (página e arquivos
  publicados, que trazem as telas); `ler-site.py` não alcança esse endereço. A ficha e as telas da
  série ficam no projeto 1 (`arken-1-voce-aprova`).
- **Marca escura**: `cores` do `MARCA` aceita `'on-accent'` (cor do texto sobre o destaque: botão,
  grifo e selo; sem ela é branco) e `ls` (espaçamento das letras do título; fonte já apertada como a
  Inter Tight pede `-.02em`). Com fundo escuro, `mint` vira um verde fundo, senão o cadeado some.
- `motivo` ganhou `grande: '100'` (número gigante no lugar da tela) e
  `bolhas: [['me' | 'bot', texto, t], ...]` (conversa em balões, cada um entrando no seu tempo).
- `acao` com `linhas: 3` encolhe a oferta até caber em três linhas; o endereço (e-mail comprido)
  encolhe sozinho até caber na largura. `fecho` encolhe o nome da marca que não cabe e, com
  `linhas: 1`, o slogan.
- Um só diretório de trabalho serve a série inteira: `render.js PASTA v1 ...`, `v2`, etc. O segundo
  argumento é só o nome da subpasta com `textos.js`, `words.js` e `cenas.js`.
- Tela de desktop (1600x1000) não se lê em 9:16: recortar o trecho que importa (um cartão, três
  etapas do fluxo) ou usar a tela de celular. Nome de modelo de IA, logotipo de terceiro e texto em
  outra língua ficam fora do recorte.
- Ação por e-mail: a fala diz "pelo e-mail da tela" e o endereço aparece escrito; não se soletra.

O que o teste da HATI ensinou:
- Material extra do cliente (PDF de apresentação, cases) entra como **fonte**, igual ao
  site: `pdftotext` para o texto, `pdfimages` para logotipo e gráficos (juntar a imagem
  com a máscara para ter transparência). PDF marcado "confidencial" só sustenta a frase;
  nome de cliente não sai dele.
- **Sem nome de terceiro em anúncio** por padrão: prova genérica ("nos maiores eventos do
  mundo, com os clientes mais renomados"), a não ser que o João diga que pode citar.
- Imagem do site costuma ter 1024 px: não dá para tela cheia em 1080x1920. A foto ocupa a
  parte de cima e se desfaz no fundo; foto deitada com gente (`modo: 'largo'`) entra
  inteira na largura.
- Foto real de celular destoa das editoriais: escurecer com `filtro` no `cenas.js`.
- Duas línguas = duas narrações e dois `cenas.js` com os tempos de cada uma; as imagens e
  o renderizador são os mesmos. Inglês usa voz nativa, fora do rodízio.
- Layout: texto entre y 1186 e 1520, livre da interface do Reels/TikTok embaixo.
- Sem trilha: o ambiente não tem música licenciada. Colocar o áudio na hora de postar.
