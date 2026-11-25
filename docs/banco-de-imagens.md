# Banco de imagens

Fotos e vídeos de acervos abertos para Motion (modo explainer e fundos) e Criativos, sem
gastar crédito do Higgsfield. Ferramenta: `nucleo/banco.py`.

O Pexels pausou a emissão de chaves novas no fim de setembro de 2026, sem data para
voltar. Por isso a ferramenta usa três outras fontes:

| Fonte | O que tem | Chave | Para que serve | Limites |
|---|---|---|---|---|
| **Openverse** | cerca de 915 milhões de imagens Creative Commons e de domínio público (Flickr, Wikimedia e museus) | não precisa | foto real: lugares, fatos, notícia, história, objetos | 20 buscas por minuto e 200 por dia; fotos do Flickr vêm com 1.024 px |
| **Wikimedia Commons** | vídeos e fotos em resolução cheia | não precisa | vídeo real (voo de drone, cidade, evento), mapa, documento histórico | barra pedidos seguidos: a ferramenta espera e tenta de novo |
| **Pixabay** | fotos e vídeos "de banco", com cara de produção | chave gratuita, na variável `PIXABAY_API_KEY` | imagem genérica e bonita: pessoas, escritório, tecnologia, natureza | 100 pedidos por minuto; foto com 1.280 px pela chave comum |

Testado em 25/11: Openverse (busca, folha, download, crédito) e Wikimedia (vídeo, do
download aos quadros). O Pixabay está escrito conforme a documentação, mas **ainda não
foi testado**, porque falta a chave.

O que esperar de cada um: o Openverse é enorme, mas é acervo de gente comum e de
instituições, não banco de estoque. A busca traz muita coisa fora do assunto e foto
pequena. Rende bem para fato real e história; rende mal para "imagem bonita genérica",
que é o papel do Pixabay.

## O que precisa no ambiente

- Hosts liberados: `api.openverse.org`, `live.staticflickr.com`, `upload.wikimedia.org`,
  `commons.wikimedia.org`, `pixabay.com`, `cdn.pixabay.com`.
- Para o Pixabay, a chave gratuita (aparece em pixabay.com/api/docs para quem está
  logado) na variável `PIXABAY_API_KEY` do ambiente, cadastrada pelo João. Ela vai na
  própria chamada, então não serve como segredo de rede. Nunca no chat, nunca em arquivo.

## Como usar

```bash
B=projetos/<id>/midia/banco                                  # fora do git
python3 -I nucleo/banco.py buscar "drone flight" --tipo video --n 10 --out $B
python3 -I nucleo/banco.py buscar "kyiv night" --tipo foto --n 15 --out $B
#   -> olhar $B/folha-foto.jpg (ou folha-video.jpg): o número amarelo identifica cada item
python3 -I nucleo/banco.py baixar 7 --tipo foto --nome ceu --out $B
python3 -I nucleo/banco.py baixar 1 --tipo video --nome voo --out $B
python3 -I nucleo/banco.py quadros $B/voo.webm --inicio 2 --dur 4 --out <trabalho>/img/voo
python3 -I nucleo/banco.py creditos $B                        # créditos para a tela e para o post
```

- `--fonte auto` (padrão) usa o Pixabay quando a chave existe; sem ela, Openverse para
  foto e Wikimedia para vídeo. Dá para forçar com `--fonte openverse|commons|pixabay`.
- Buscar em inglês rende mais. A busca vem em retrato por padrão
  (`--orientacao paisagem|qualquer` muda).
- Vídeo não entra direto no renderizador: `quadros` transforma o trecho escolhido em
  quadros 1080x1920, e a cena `foto` do modo explainer os toca com `seq`, `quadros` e
  `fps` ([motion](tipos/motion.md), modo 5).
- Foto com menos de 1.500 px fica mole em tela cheia: usar em cartão, na moldura da cena
  `destaque` ou como fundo escurecido (`fundo`).

## Licenças

| Licença | Pode | Obrigação |
|---|---|---|
| CC0, domínio público | tudo | nenhuma (o crédito é registrado mesmo assim) |
| CC BY | uso comercial e modificação | **crédito obrigatório**: título, autor, licença e origem |
| Pixabay Content License | uso comercial e modificação | dizer de onde veio |
| CC BY-SA | idem, mas o vídeo teria de sair com a mesma licença | só com `--com-sa` e depois de perguntar ao João |
| CC com NC ou ND | não entra | a ferramenta nem busca |

## Regras

- **Só material com licença** que permite uso comercial e modificação. Imagem achada em
  busca comum, rede social ou site de terceiros continua valendo só como referência.
- **Crédito sempre registrado.** Cada download entra em `creditos.json` (título, autor,
  página, licença, data). O crédito aparece na tela (`credito` da cena) e vai na legenda
  do post; `banco.py creditos` monta as duas linhas.
- **A licença diz respeito à foto, não ao que ela mostra.** Cartaz de filme, logotipo,
  capa, obra de arte e marca que apareçam na imagem continuam sendo de terceiros: não
  usar imagem cujo assunto principal seja esse.
- **A escolha é mostrada ao João** antes de entrar no vídeo: a folha com as opções ou as
  imagens escolhidas, junto com a aprovação dos textos.
- **Gente identificável:** em vídeo de conteúdo, só como figurante, nunca como se fosse a
  pessoa de quem se fala. Em anúncio, evitar rosto de acervo: parece endosso de quem não
  conhece a marca. Nunca usar para ilustrar crime, doença ou acusação.
- **Não é prova, a não ser que seja.** Foto de acervo ilustra. Só se apresenta como
  registro do fato narrado quando a página de origem confirma lugar, data e autor; nesse
  caso a origem entra nas fontes do projeto. Se puder confundir, leva "Imagem ilustrativa".
- Sem montagem que mude o sentido da foto.
