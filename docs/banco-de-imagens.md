# Banco de imagens

Fotos e vídeos de banco para Motion (modo explainer e fundos) e Criativos, sem gastar
crédito do Higgsfield. A fonte é o **Pexels**, pela ferramenta `nucleo/banco.py`.

## O que precisa no ambiente

- Uma chave gratuita do Pexels (criada pelo João em pexels.com/api). Ela fica **só no
  ambiente**: como segredo de rede para `api.pexels.com`, ou na variável `PEXELS_API_KEY`.
  Nunca no chat, nunca em arquivo.
- Hosts liberados na rede: `api.pexels.com`, `images.pexels.com`, `videos.pexels.com`.
- Limite do plano gratuito: 200 buscas por hora e 20.000 por mês.

## Como usar

```bash
B=projetos/<id>/midia/banco                                  # fora do git
python3 -I nucleo/banco.py buscar "drone noite cidade" --tipo foto --n 15 --out $B
python3 -I nucleo/banco.py buscar "drone flying" --tipo video --n 12 --out $B
#   -> olhar $B/folha-foto.jpg (ou folha-video.jpg): cada miniatura traz o id
python3 -I nucleo/banco.py baixar 1234567 --tipo foto --nome ceu --out $B
python3 -I nucleo/banco.py baixar 7654321 --tipo video --nome voo --out $B
python3 -I nucleo/banco.py quadros $B/voo.mp4 --inicio 2 --dur 4 --out <trabalho>/img/voo
python3 -I nucleo/banco.py creditos $B                        # linha pronta para a legenda do post
```

Buscar em inglês costuma render mais resultados. A busca vem em retrato (`portrait`) por
padrão, que é o formato do vídeo.

Vídeo de banco não entra direto no renderizador: `quadros` transforma o trecho escolhido
em quadros 1080x1920, e a cena `foto` do modo explainer os toca com `seq`, `quadros` e
`fps` ([motion](tipos/motion.md), modo 5).

## Regras

- **Só material com licença.** O Pexels permite uso comercial. Imagem achada em busca
  comum, rede social ou site de terceiros continua valendo só como referência.
- **Crédito sempre registrado.** Cada download entra em `creditos.json` (autor, página,
  licença, data). O crédito aparece na tela (`credito` da cena) e vai na legenda do post
  ("Imagens: Fulano / Pexels").
- **A escolha é mostrada ao João** antes de entrar no vídeo: a folha com as opções ou as
  imagens escolhidas, junto com a aprovação dos textos.
- **Gente identificável:** em vídeo de conteúdo, só como figurante, nunca como se fosse a
  pessoa de quem se fala. Em anúncio, evitar rosto de banco: parece endosso de quem não
  conhece a marca. Nunca usar para ilustrar crime, doença ou acusação.
- **Não é prova.** Imagem de banco ilustra; não se apresenta como registro do fato
  narrado. Se puder confundir, leva a etiqueta "Imagem ilustrativa".
- Marca, logotipo e obra de arte que apareçam na imagem continuam sendo de terceiros.
- Sem montagem que mude o sentido da foto.
