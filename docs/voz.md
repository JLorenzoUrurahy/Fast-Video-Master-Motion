# Voz — ElevenLabs v4

Toda narração sai do ElevenLabs (modelo `eleven_v4`) com o tempo de cada palavra, que é o
que sincroniza cenas e legenda. Script: `nucleo/narrar.py`. Como escrever o roteiro para o
v4 soar natural: [guia-eleven-v4.md](guia-eleven-v4.md).

```
python3 -I nucleo/narrar.py roteiro.txt --voz 2 --out PASTA            # voz do rodízio
python3 -I nucleo/narrar.py roteiro.txt --voice-id ID --idioma en --out PASTA   # voz avulsa
```

Saem `narracao.mp3` e `words.json` (`[{"w": palavra, "s": início, "e": fim}]`).

**Segurança:** a chave fica só em `ELEVENLABS_API_KEY`, nas variáveis do ambiente. Nunca
no chat, nunca em arquivo do repositório.

## O que foi verificado

- ✅ **Chave presente** — `ELEVENLABS_API_KEY` está no ambiente **"VIDEOS MOTION"**
  (`env_01CZZtdfDQPkMkD9NH1nukJL`), que é o ambiente desta conversa. O problema de
  08-09/11 (chave só no "New") está resolvido; não é mais preciso rodar pelo claude.ai/code
  escolhendo ambiente. Motivo: a conversa já abre nesse ambiente.
- ✅ **Rede liberada** — `api.elevenlabs.io` estava bloqueado (CONNECT 403, lista de hosts
  vazia). O João aprovou a liberação do host em 09/11; agora responde 200. Motivo do bloqueio
  anterior: política de rede "limited" sem nenhum host na lista.
- ✅ **Conta** — plano `creator`, 131.000 caracteres por ciclo (≈471 usados até 09/11).
- ✅ **O "v4" existe** — `eleven_v4` (qualidade, nosso padrão) e `eleven_v4_turbo` (baixa
  latência) estão na conta e suportam pt. Outros disponíveis: `eleven_v3`,
  `eleven_v3_conversational`, `eleven_multilingual_v2`, `eleven_flash_v2_5`, `eleven_turbo_v2_5`.
- ⚠ **No v4 só valem `stability` e `similarity_boost`.** Estilo, velocidade e SSML **não
  existem** no v4 (doc oficial). Pausa se faz com reticências, audio tags e estrutura do texto.
  Nossos padrões: `stability 0.40`, `similarity_boost 0.80`, `language_code pt`.
- ✅ **Audio tags entram no alinhamento e ocupam tempo real de áudio** (testado: `[sighs]`
  levou 0,72 s). O `nucleo/narrar.py` tira as tags do `words.json`: o som fica, a legenda não mostra
  a tag. **Leia o `docs/guia-eleven-v4.md` antes de escrever roteiro.**
- ✅ **Timestamps funcionam** — endpoint
  `POST /v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128`.
  Ele devolve `alignment` por **caractere**; o script agrupa em palavras e grava o
  `words.json` que o `prep.js` espera. Whisper (`tr.py`) deixa de ser necessário.
- ✅ **Os 4 voice_ids existem** na conta.
- Plano B sem chave: Higgsfield `generate_audio` com `model: text2speech_v2`,
  `variant: elevenlabs` (sem timestamps por palavra; aí usar `tr.py`).

## Vozes do rodízio — ✅ definido em 09/11
| # | voice_id | nome na conta | idioma |
|---|---|---|---|
| 1 | `4za2kOXGgUd57HRSQ1fn` | Lendário — Cheerful, Vibrant and Fun | pt-BR |
| 2 | `xNGAXaCH8MaasNuo7Hr7` | Beto — Native Brazilian Specialist | pt-BR |
| 3 | `IlrWo5tGgTuxNTHyGhWD` | Vagner De souza | pt-BR |

**Decisão do João (09/11):** o Bradford (`NNl6r8mD7vthiJatiJt1`) **saiu do rodízio**.
Motivo: é catalogado como voz britânica de inglês (`male/british/en`) e falava português
com sotaque. O rodízio passa a ter 3 vozes, todas pt-BR nativas, e o **primeiro vídeo usa
o Lendário**. O Bradford continua acessível por `--voice-id`, se o João pedir um dia.

**Regra do rodízio (decidida 09/11):** uma voz por vídeo inteiro, revezando nessa ordem de
um vídeo para o outro. Registrar no "Log de vozes" qual voz cada vídeo usou, para o próximo
pegar a seguinte.

**Inglês e outras línguas:** usam voz nativa da língua, fora do rodízio. Em inglês, a
voz usada até aqui é a **Brian** (`nPczCjzI2devNBz1zQrb`), americana e grave.

Qual voz cada vídeo usou e qual é a próxima do rodízio: [`registro/videos.md`](../registro/videos.md).

## Checagens rápidas (sem expor a chave)
```
[ -n "$ELEVENLABS_API_KEY" ] && echo ok
echo $CLAUDE_CODE_REMOTE_ENVIRONMENT_TYPE
curl -sS -H "xi-api-key: $ELEVENLABS_API_KEY" https://api.elevenlabs.io/v1/user/subscription
```
