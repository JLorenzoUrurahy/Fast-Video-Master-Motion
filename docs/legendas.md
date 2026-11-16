# Legendas: as três coisas que têm esse nome

| Nome | O que é | Quando |
|---|---|---|
| **Legenda do post** | o texto que acompanha o vídeo no Instagram/TikTok | **sempre**, junto com o MP4 |
| **Legenda queimada** | as palavras da fala escritas na imagem | sempre (em cada tipo do seu jeito) |
| **`.srt`** | arquivo de legenda separado | só a pedido |

⚠ Quando o João diz "legenda", ele quer dizer **o texto do post**. Já houve confusão.

## Legenda do post

- Primeira linha é o gancho: só os ~125 primeiros caracteres aparecem antes do "mais".
- Teto de 2.200 caracteres e 30 hashtags; usar ~20, na língua do vídeo.
- **Linha de fontes no fim** quando o vídeo afirma algo sobre pessoa ou instituição real.
  Em checagem, os links vão num bloco à parte.
- Mandar 2 ou 3 ganchos alternativos para testar a primeira linha.
- Arquivo: `legenda-post.txt` na pasta do idioma do projeto.

## Legenda queimada (`nucleo/legenda.py`)

Padrão dos vídeos de conteúdo: Montserrat Black 96 px, até 3 palavras e 14 caracteres por
bloco, palavras-chave em amarelo e vermelho (`palavras.json`), assinatura `@joaoururahy`.

```
python3 -I nucleo/legenda.py words.json --palavras palavras.json --trocas trocas.json \
  --fonte "Montserrat Thin Black" --out legenda.ass --margem 380 \
  --assinatura "@joaoururahy" --assinatura-fundo escuro
```

Nos Criativos Comerciais a legenda **é a tipografia principal** e é desenhada pelo próprio
renderizador, no visual da marca do cliente (ver [tipos/criativo.md](tipos/criativo.md)).

### O que o script aprendeu nos testes
- **`--trocas trocas.json`** — o que é falado vira o que aparece escrito. A narração precisa
  de "cinquenta metros" e "Laite" para o TTS ler certo; na tela vai "50 metros" e "Lite".
  Exemplo em `tipos/motion/prints/exemplo-trocas.json`.
- **`--max-chars` (padrão 14)** — bloco não passa da largura da tela; palavra sozinha e
  comprida encolhe só ela. Antes, "OPERAÇÃO É OBRIGATÓRIO" saía cortado nas duas bordas.
- **Aviso de fonte errada.** ⚠ A Montserrat instalada aqui tem o nome interno
  **`Montserrat Thin Black`**. Com `--fonte Montserrat` o ffmpeg troca por outra fonte **sem
  avisar** (aconteceu: saiu em Inter). O script agora confere com `fc-match` e grita. Usar
  `--fonte "Montserrat Thin Black"` e `ass=legenda.ass:fontsdir=/root/.fonts`. Em sessão nova
  a fonte precisa ser instalada de novo em `/root/.fonts`.

## `.srt`

`nucleo/legenda.py words.json --srt nome-do-video.srt`, com os tempos do ElevenLabs (não
transcrever de novo). Serve para acessibilidade e busca na plataforma.
