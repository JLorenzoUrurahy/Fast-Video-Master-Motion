# Aprovação de textos

Antes de gastar narração e render, o João vê **tudo que será falado e tudo que será
escrito na tela** e decide: aprova na íntegra, como a IA sugeriu, ou edita.

## O arquivo

Cada idioma do projeto tem um `textos.json`. Em cada bloco:

- **`fala`** — o que a narração diz, escrito como deve aparecer na legenda;
- **`tela`** — os textos escritos na imagem (rótulos, títulos, botão, endereço);
- **`tom`** — como a voz deve soar (vira a marcação do Eleven v4).

```json
{
 "titulo": "HATI — Criativo institucional", "idioma": "pt", "estado": "aprovado",
 "trocas": [{"escrito": "HATI", "falado": "Hati"}],
 "blocos": [
  {"id": "gancho", "tom": "calm, confident, low", "fala": "Movimento é exposição.", "tela": []},
  {"id": "fecho", "tom": "low, assured", "fala": "HATI. Proteção estratégica.",
   "tela": ["Proteção estratégica.", "Execução sem improviso.", "Solicitar Proposta Privada", "hatidefense.com"]}
 ]
}
```

`trocas` separa o que se **escreve** do que a voz precisa **ouvir** para pronunciar certo.
O João sempre lê e edita a forma escrita.

## O fluxo

1. A IA preenche o `textos.json` e mostra a folha no chat:
   ```bash
   python3 nucleo/textos.py folha projetos/<id>/pt/textos.json
   ```
   A folha traz cada bloco numerado, com a fala, os textos de tela e a duração estimada.

2. O João responde de um dos dois jeitos:
   - **"Aprovado"** → vale como está;
   - **edição**, do jeito que for mais fácil: "no bloco 3, troca *fornecedores* por
     *empresas*", "a tela 3 do fecho vira *Fale com a HATI*", ou o texto novo inteiro.

3. Cada edição é aplicada e registrada (o que era, o que ficou, em que data):
   ```bash
   python3 nucleo/textos.py editar projetos/<id>/pt/textos.json 3 fala "texto novo"
   python3 nucleo/textos.py editar projetos/<id>/pt/textos.json fecho tela.3 "Fale com a HATI"
   python3 nucleo/textos.py editar projetos/<id>/pt/textos.json 4 tela+ "linha a mais"
   ```
   Qualquer edição devolve o arquivo ao estado de rascunho: a folha é mostrada de novo.
   Quando o texto veio do [roteirizador](roteirizador.md), a folha traz três ganchos e o
   João pode só dizer "usa o gancho 2":
   ```bash
   python3 nucleo/textos.py gancho projetos/<id>/pt/textos.json 2
   ```

4. Com o "ok" do João:
   ```bash
   python3 nucleo/textos.py aprovar  projetos/<id>/pt/textos.json     # grava "integra" ou "editado"
   python3 nucleo/textos.py exportar projetos/<id>/pt/textos.json --out projetos/<id>/pt
   ```
   Saem o `roteiro.txt` (vai para a narração), o `trocas.json` (para a legenda) e o
   `textos.js` (os textos de tela, lidos pelo renderizador).

**Sem aprovação, a exportação é recusada.** É essa trava que garante que nenhum vídeo é
narrado com texto que o João não viu.

## Depois de narrado

Mudar a **fala** depois da narração obriga a narrar e renderizar de novo. Mudar só um
**texto de tela** obriga apenas a renderizar. A folha avisa a duração estimada para que a
edição não estoure o tamanho do vídeo sem querer.

## Onde já está ligado

| Tipo | Fala | Textos de tela |
|---|---|---|
| Criativos Comerciais | ✅ pelo `roteiro.txt` exportado | ✅ o renderizador lê o `textos.js` (chave `bloco.N` no `cenas.js`) |
| Motion · checagem e prints | ✅ | ⏳ os textos de tela ainda estão dentro do `index.html` do template |
| Mapas | ✅ | ⏳ idem |
| Palito | ✅ | não se aplica: a imagem não tem texto; selos vão no `.ass` |

Nos tipos com ⏳ a aprovação já vale (o João vê e edita a folha), mas quem produz ainda
copia os textos de tela aprovados para o template à mão.
