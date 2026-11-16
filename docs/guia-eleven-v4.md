# Como usar o ElevenLabs v4 do jeito certo

Levantado da documentação oficial em 09/11/2026
([Eleven v4](https://elevenlabs.io/docs/pt/overview/capabilities/text-to-speech/eleven-v4) e
[Como criar prompts no Eleven v4](https://elevenlabs.io/docs/pt/overview/capabilities/text-to-speech/best-practices#prompting-eleven-v4)),
mais o que foi testado na nossa conta. O modelo está em desenvolvimento ativo e a doc avisa que
o comportamento pode mudar — vale reler esta página de vez em quando.

## O que o v4 aceita e o que não aceita

| | |
|---|---|
| `model_id` | `eleven_v4` (qualidade — é o nosso padrão) ou `eleven_v4_turbo` (baixa latência, para tempo real) |
| `voice_settings` | **só `stability` e `similarity_boost`** |
| Estilo e velocidade | ❌ **não existem no v4.** A doc é explícita: "Os controles deslizantes de Estilo e Velocidade não estão disponíveis no Eleven v4" |
| SSML | ❌ não é compatível. Sem `<break>` — pausa se faz com reticências, tags e estrutura do texto |
| `language_code` | ISO 639-1; `pt` para português. Mais de 90 idiomas |
| Audio tags | ✅ e com mais nuance que o v3 |
| IPA | ✅ entre barras no texto, ex. `/ˈkafɛ/` — mas **evitar na rota MAPA** (ver abaixo) |
| Timestamps | ✅ testado: `POST /v1/text-to-speech/{voice_id}/with-timestamps` funciona com o v4 |

**`stability`** — quanto a interpretação se mantém igual entre gerações. Menor = mais expressivo e
variado; maior = mais consistente. Nosso padrão: `0.40`, que dá emoção sem virar instável.

**`similarity_boost`** — quanto o resultado adere à voz de referência. Maior = mais fiel, mas pode
tirar naturalidade. Nosso padrão: `0.80`.

## Sotaque: a mudança que pega de surpresa

- Voz e idioma **iguais** → o sotaque da voz é preservado. É o nosso caso: vozes pt-BR falando pt-BR.
- Voz e idioma **diferentes** → o v4 gera fala fluente e natural no idioma de destino em vez de manter
  o sotaque da voz. Uma voz inglesa falando português tende a sair com português fluente, não com
  sotaque inglês. A doc diz que isso é deliberado, não bug, e que ainda está sendo refinado.

Foi por isso que valeu testar o Bradford antes de decidir, e por isso o rodízio ficou só com vozes
pt-BR nativas: resultado previsível.

## Audio tags

Vão **entre colchetes, no meio do texto**, antes do trecho que elas comandam.

Tags documentadas:

- **Voz e emoção:** `[laughs]`, `[laughs harder]`, `[starts laughing]`, `[wheezing]`, `[whispers]`,
  `[sighs]`, `[exhales]`, `[sarcastic]`, `[curious]`, `[excited]`, `[crying]`, `[snorts]`,
  `[mischievously]`
- **Efeitos sonoros:** `[gunshot]`, `[applause]`, `[clapping]`, `[explosion]`, `[swallows]`, `[gulps]`
- **Experimentais:** `[strong X accent]` (trocando X pelo sotaque), `[sings]`, `[woo]`, `[fart]`

A lista **não é fechada**. A doc diz para experimentar estados emocionais e ações descritivas, e os
próprios exemplos oficiais usam tags livres de várias palavras: `[casual]`, `[annoyed]`,
`[under his breath]`, `[ecstatic]`, `[dismissive]`, `[quietly curious]`, `[measured]`,
`[lower, thoughtful]`, `[soft chuckle]`, `[Quiet, measured narration]`, `[Pause, dry amusement]`,
`[Gradually building energy]`, `[Quick, light, playful pace]`, `[Low, steady voice, restrained urgency]`,
`[Voice rising into firm resolve]`.

Regras que a doc dá:

1. **Seja explícito e descreva a qualidade vocal.** O v4 também gera efeitos sonoros, então uma tag
   ambígua pode virar som em vez de interpretação. Preferir `[low, gravelly voice]` a algo que soe
   como indicação de áudio.
2. **A tag tem de combinar com a voz.** Interpretação que já existe nos dados de treino sai melhor.
   Uma voz séria não responde bem a `[giggles]`; uma voz meditativa não grita de forma convincente.
   O v4 segue tags fora do treino melhor que o v3, mas o resultado pode não ser ideal.
3. **Testar as tags com a voz escolhida** antes de usar em produção. As experimentais variam mais
   entre vozes.

## Pontuação — é ela que dá o realismo

A doc é direta: a pontuação muda muito a interpretação no v4.

- **Reticências `...`** → pausa e intensidade
- **CAIXA ALTA** → ênfase na palavra
- **Pontuação normal** → ritmo de fala natural
- **Quebra de linha / parágrafo** → estrutura e respiro; a doc diz que a estrutura do texto influencia
  fortemente o resultado

Exemplo oficial: `"It was a VERY long day [sigh] … nobody listens anymore."`

## Como isso se aplica aos nossos vídeos

### Na rota MAPA, a legenda sai do mesmo texto da narração

O `narrar.py` monta o `words.json` a partir do alinhamento da própria API. Consequências práticas:

- ✅ **As audio tags entram no alinhamento e ocupam tempo real de áudio.** Testado: num trecho,
  `[sighs]` ocupou 0,72 s. O `narrar.py` **remove as tags do `words.json`** — o suspiro continua no
  áudio, e a legenda simplesmente não mostra nada ali. Use tags à vontade.
- ⚠ **CAIXA ALTA some na legenda.** O `prep.js` passa tudo para maiúscula de qualquer jeito
  (`x.w.toUpperCase()`), então usar caixa alta para dar ênfase na voz não muda a legenda. Para
  destacar visualmente, a palavra tem de estar na lista amarela/vermelha do `palavras.json`.
- ⚠ **Reticências aparecem na legenda** (`coisa...`), porque o texto é o mesmo. Isso costuma ficar
  bom, mas é bom saber.
- ❌ **Evitar IPA entre barras.** O v4 fala certo, mas a transcrição fonética entra na legenda como
  símbolo. Se precisar de pronúncia específica de um nome, prefira escrever a palavra de um jeito que
  o modelo acerte. O `narrar.py` avisa quando encontra `/` no roteiro.
- ✅ **Não existe mais "correção de transcrição".** O texto é exatamente o que escrevemos, então o
  bloco de correções do `prep.js` ficou atrás de `TESTE_APAGAO=1` e só serve para re-renderizar o
  vídeo de teste antigo.

### Receita de roteiro para soar o mais real possível

```
[conversational, leaning in] Dezessete de novembro.

Tres paises sumiram do mapa da internet... no mesmo minuto.

[matter-of-fact] E a explicacao oficial durou quatro linhas.

[skeptical] Quatro linhas.

[quieter, confiding] O que ninguem disse foi o que apareceu nos registros de rota.
```

O que essa receita faz:
- **Gancho nos 3 primeiros segundos** — frase curta, concreta, sem rodeio.
- **Uma tag por bloco**, no começo do bloco, descrevendo a entrega e não o som.
- **Linha em branco entre blocos** — a estrutura do texto guia o ritmo.
- **Reticências** onde se quer suspense; **ponto** onde se quer corte seco.
- **Repetição curta** ("Quatro linhas.") — soa humano e dá respiro para a animação entrar.
- Tags em inglês mesmo com texto em português: é como a doc as documenta.

### Comando

```
python3 narrar.py roteiro.txt --voz 1 --out build/
```

Ele imprime a duração e o `DUR=` para passar ao `render.js`, quantas palavras foram para a legenda e
quantas tags foram removidas. Padrões: `eleven_v4`, `stability 0.40`, `similarity_boost 0.80`,
`language_code pt`. A chave só é lida de `ELEVENLABS_API_KEY`, nunca por argumento.

## Ressalvas da doc

- O v4 captura a voz de origem com muito mais fidelidade — **inclusive as imperfeições** da gravação
  (plosivas, sibilância, variação de volume). Vale mais que nunca usar voz com áudio de origem limpo.
- As tags "ainda não são perfeitas"; a confiabilidade está sendo melhorada.
- Vozes de **Voice Design** funcionam no v4, mas podem sair menos expressivas que em modelos antigos.
- O modelo está em treino contínuo: o mesmo roteiro pode soar diferente com o tempo. Reouvir antes de
  publicar, sempre.
