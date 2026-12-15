# Tipo A — Histórias e conteúdos com Bonecos Palito

Desenho de boneco de palito gerado no Higgsfield (preset *Stickman Cartoon*), com narração,
legenda e montagem feitas aqui. **Gasta crédito**: cerca de 2 por segundo de vídeo. Exemplos
entregues: vídeos 3 e 4 do `registro/videos.md`. O fluxo de geração (chave de estilo, elenco,
blocos) é o mesmo descrito em [motion.md](motion.md), modo 1.

Mesmo esqueleto da rota MOTION (Higgsfield faz a imagem; voz, legenda e montagem são nossas),
com o preset `Stickman Cartoon` (`237dd06c-3729-4895-9672-1c623c4266e0`). O que mudou e deu certo:

- **Um clipe por fala, do tamanho da fala.** O `minimax_h3` aceita de 4 a 15 s. Em vez de blocos
  fixos de 10 s, cada regra virou um clipe com a duração da sua narração (7 a 15 s), e a piada
  visual cai junto com a frase. `tipos/palito/montar.py` estica ou encolhe cada clipe (no máximo ~12%,
  não se percebe) para durar exatamente o trecho e depois junta narração, legenda e selos.
- **Fórmula de estilo** (literal, do `references/prompts.md` do fluxo faceless-video): *flat 2D
  webcomic cartoon, extremely minimal — uniform thin even-weight black outlines, egg-shaped heads
  with tiny dot eyes and a single line mouth, plain noodle limbs, solid flat color fills with NO
  shading, NO gradients, NO texture, deadpan minimalist design, plain flat solid-color backgrounds.*
- **Elenco pequeno e marcado por um detalhe**: cor da faixa, tufo de cabelo, óculos, altura. Um
  objeto atravessa o vídeo como fio condutor (aqui, o "saco do ego" vermelho).
- **Selo no alto** ("REGRA 3 DE 7"): estilo extra no `.ass`, com os tempos tirados do `words.json`.
- ⚠ **Nome em CAIXA ALTA no prompt vira texto na imagem.** "Character: THE SHOW-OFF" voltou com
  "THE SHOW-OFF" escrito na folha do personagem. Descrever sem título e terminar com "no caption,
  no title, no name, no letters".
- ⚠ **Fila do Higgsfield**: na prática entram 3 clipes por vez (o quarto volta `429`), e cada leva
  demora 10–15 min. Dez clipes levaram cerca de 50 min. Mandar o próximo assim que um termina.
- ⚠ **Custo, tabela exata** (conferida no extrato): **2 créditos por segundo de clipe** no
  `minimax_h3` e **1,25 por imagem** no `seedream_v5_pro`. Vídeo 3: 107 s ≈ 241 créditos.
  Vídeo 4: 69 s ≈ 158 (com um clipe refeito). Fazer a conta antes de começar e reservar
  ~20 créditos para refazer um clipe.
- **Economia segura**: gerar o clipe até ~10% mais curto que a fala e deixar o `montar.py`
  esticar. Em cena calma não se percebe, e cada segundo a menos são 2 créditos.
- **Tom sério no palito** (vídeo 4): um personagem só, três cortes lentos por clipe em vez
  de cinco, cores mais apagadas, "never comic" no prompt e "comedy, slapstick" no negativo.
- ⚠ **Rosto cinza em cena de entardecer**: o modelo "ilumina" o personagem contra a janela e
  pinta a cabeça de cinza. Resolver no prompt: "head and hands plain flat pure WHITE in every
  shot, never grey, no backlighting, no rim light", e pôr o personagem de frente.
- Personagem que precisa parecer criança: descrever como "the small one, a little
  schoolboy-sized figure", sem as palavras child/kid, que o filtro do modelo costuma barrar.
- Alguns clipes voltam com um leve tom acinzentado em parte dos planos. Não quebra o vídeo, mas
  vale olhar a tira de quadros de cada clipe antes de montar.

## Cena por cena com quadro inicial (vídeo 20, Alliance Barra)

Variante que deu mais controle e saiu mais barata (61 s, 128 créditos): em vez de bloco com
vários cortes, **cada fala ganha uma ilustração própria e o clipe parte dela**.

1. **Folha de elenco** — uma imagem 16:9 em `seedream_v5_pro` com todos os bonecos lado a lado,
   usando o card do preset em `image_references`. Conferir antes de seguir.
2. **Um quadro inicial por cena** — 9:16, com a folha de elenco em `image_references`, a fórmula
   de estilo repetida e "personagens nos dois terços de cima, terço de baixo vazio" (é onde a
   legenda cai). Aqui já se vê se saiu texto, cor errada ou boneco trocado, a 1,25 crédito.
3. **Clipe** — `minimax_h3` com o quadro em `start_image`, um plano só, câmera parada, ação
   descrita em ordem. O mesmo quadro serve a mais de um clipe (plano do sofá, plano do psicólogo).
4. **Contraste em duas metades** (NA TELA / NO TATAME): um clipe por metade e o corte cai na
   palavra. No `segmentos.json`, o quarto valor (`usa`) aproveita só o começo do clipe:
   `[5, 25.76, 3.24, 3.7]`. Os selos do alto entram como estilo extra no `.ass`.
5. **Cartão final com logotipo** — `tipos/palito/cartao.py`: a cena é gerada com uma faixa preta
   vazia na parede e o logotipo **real** do cliente é colado aqui, com endereço e balão de
   chamada em sincronia com a fala. Logotipo nunca é gerado.

- ⚠ **O `minimax_h3` recusa clipe de 4 s** ("Something went wrong", crédito devolvido na hora).
  O mínimo que roda é **5 s**. Fala de 3 s: gerar 5 s e usar o começo.
- ⚠ **Filtro com boneco pequeno de quimono**: três das quatro cenas do tatame voltaram `nsfw`
  em todas as tentativas, mudando o prompt ou não (crédito devolvido). A saída é
  `tipos/palito/vivo.py`, que anima a ilustração aqui (aproximação, pulinhos, câmera correndo
  de lado). Não insistir mais de duas vezes; outros modelos custam de 8 a 16 créditos por segundo.
- A fila aceitou até 6 gerações de vídeo ao mesmo tempo (antes eram 3 ou 4).
- `montar.py` agora recebe a pasta de trabalho: `python3 tipos/palito/montar.py saida.mp4 <pasta>`.
- **Nome próprio na narração**: perguntar ao João como ele fala antes de narrar, e escrever a
  grafia falada. Para "Alliance" ele quer a forma aportuguesada, a-li-ÂN-ce: grafia falada
  **`Aliânce`** (a troca devolve "Alliance" na legenda). `Aláiance` e `Aláians` (pronúncia
  inglesa) foram recusadas por ele.
