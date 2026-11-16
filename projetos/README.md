# Projetos

Um projeto por vídeo (ou por conjunto do mesmo vídeo em várias línguas).

```
projetos/AAAA-MM-DD_assunto-titulo/
├── projeto.json        tipo, modo, assunto, idiomas, estado, fontes, voz e entregas
├── pt/                 uma pasta por idioma
│   ├── textos.json     o que será falado e escrito, com estado de aprovação e histórico de edições
│   ├── roteiro.txt     exportado do textos.json aprovado (é o que vai para a narração)
│   ├── trocas.json     falado → escrito, para a legenda (ex.: "Hati" → "HATI")
│   ├── textos.js       textos de tela aprovados, lidos pelo renderizador
│   ├── cenas.js        tempos e imagens do vídeo (nos tipos renderizados aqui)
│   └── legenda-post.txt
└── midia/              narração, quadros e MP4 — fora do git
```

Estados, em ordem: `roteiro` → `textos-aprovados` → `narrado` → `renderizado` → `entregue`.

```bash
python3 nucleo/projeto.py novo --tipo palito --assunto "TDAH" --titulo "Os lutos silenciosos"
python3 nucleo/projeto.py lista --assunto HATI
python3 nucleo/projeto.py estado <id> narrado
python3 nucleo/projeto.py registro        # atualiza registro/videos.md
```

O **assunto** é o que organiza: um cliente (HATI), um tema (Drones, TDAH, Jiu-jitsu) ou uma
série (Checagem). Usar sempre a mesma grafia para o mesmo assunto.

Os cinco primeiros projetos são anteriores ao `textos.json`: guardam o roteiro e a legenda
do post como foram entregues. O exemplo completo do fluxo atual é
`2026-11-15_hati-criativo-institucional/`.

Material confidencial de cliente (PDF, contrato, lista de clientes) **não entra aqui**:
serve de fonte durante o trabalho e fica fora do repositório.
