# A esteira: as oito etapas de um vídeo

Igual para os quatro tipos. Só a etapa 6 muda.

## 1. Pedido

Perguntar a rota (Regra 0) e abrir o projeto:

```bash
python3 nucleo/projeto.py novo --tipo <palito|motion|mapa|criativo> --assunto "..." --titulo "..." --idiomas pt
```

Definir com o João o que faltar: idioma, formato (9:16 é o padrão; 1:1 e 4:5 para anúncio
no feed) e, em Motion, o modo.

## 2. Fonte e fatos

| Tipo | De onde vem o conteúdo |
|---|---|
| Palito, Motion, Mapas | roteiro do João, ou link, prints e tema que passam pelo [roteirizador](roteirizador.md); fatos conferidos na imprensa |
| Motion · prints | os prints e documentos enviados |
| Criativos | o site inteiro (`tipos/criativo/ler-site.py`) e PDFs do cliente |

Entregar a conferência dos fatos com ✅ / ⚠ / ❌ e o motivo de cada um. Anotar as fontes em
`projeto.json`.

## 3. Textos

Escrever no `textos.json` do projeto, bloco a bloco, a **fala** e os **textos de tela**.
Quando o João manda a fonte e não o roteiro (link, prints, tema, texto solto), quem
escreve é o [roteirizador](roteirizador.md): ficha da fonte, a escolha de uma das 11 leis
do João (a técnica vem antes do texto), três ganchos e a checagem
(`python3 nucleo/textos.py checar`).
Em Criativos, antes disso, a ficha e o ângulo ([criativo-roteiro](tipos/criativo-roteiro.md)).

## 4. Aprovação

Mostrar a folha no chat. O João aprova na íntegra ou edita. Só então exportar
([aprovação de textos](aprovacao-de-textos.md)). Estado: `textos-aprovados`.

## 5. Narração

`nucleo/narrar.py` com a voz da vez ([voz](voz.md)). Saem o áudio e o tempo de cada
palavra. Estado: `narrado`.

## 6. Cenas e render

Conforme o tipo: [palito](tipos/palito.md), [motion](tipos/motion.md),
[mapa](tipos/mapa.md), [criativo](tipos/criativo.md). Os tempos das cenas saem sempre do
`words.json` da narração. Estado: `renderizado`.

## 7. Conferência

Extrair quadros do MP4 final e olhar em folha de contato (`nucleo/tira.py`): texto
cortado, sobreposição, legenda fora do lugar, imagem errada. Listar para o João o que ele
precisa ouvir (pronúncias).

## 8. Entrega

MP4 e legenda do post ([legendas](legendas.md)). Registrar a entrega em `projeto.json`
(idioma, duração, voz) e atualizar o registro:

```bash
python3 nucleo/projeto.py estado <id> entregue
python3 nucleo/projeto.py registro
```
