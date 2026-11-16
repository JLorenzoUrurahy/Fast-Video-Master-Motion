#!/usr/bin/env python3
"""words.json -> legenda karaoke em .ass, no estilo do canal.

Blocos de ate 3 palavras, quebrados em pontuacao ou pausa, como o prep.js faz na
rota MAPA. Palavras-chave em amarelo/vermelho vindas de palavras.json.
Serve para a rota MOTION, onde o video vem pronto e so falta queimar a legenda.

Uso:
    python3 legenda.py words.json --palavras palavras.json --out legenda.ass
    ffmpeg -i video.mp4 -vf "ass=legenda.ass" ...
"""
import argparse, json, re, unicodedata
from pathlib import Path

AMARELO = "&H0023D2FF"   # ASS e BGR: #FFD21F
VERMELHO = "&H00473BFF"  # #FF3B47
BRANCO = "&H00FFFFFF"
CONTORNO = "&H00000000"

CABECALHO = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{fonte},{tam},{branco},{branco},{contorno},&H00000000,1,0,0,0,100,100,0,0,1,{borda},{sombra},2,60,60,{margem},1
Style: Assin,{fonte},{tamassin},{corassin},{corassin},{contassin},&H00000000,1,0,0,0,100,100,1,0,1,{bordassin},0,3,40,{margassinh},{margassinv},1

[Events]
Format: Layer, Start, End, Style, MarginL, MarginR, MarginV, Effect, Text
"""


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn" and (c.isalnum()))


def tempo(t):
    t = max(t, 0.0)
    h, resto = divmod(t, 3600)
    m, s = divmod(resto, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def blocos(w, maximo=3, pausa=0.35, max_chars=None):
    out, atual = [], []
    for i, x in enumerate(w):
        # a palavra nova estouraria a largura da tela: fecha o bloco antes dela
        if atual and max_chars and len(" ".join(y["w"] for y in atual)) + 1 + len(x["w"]) > max_chars:
            out.append(atual)
            atual = []
        atual.append(x)
        prox = w[i + 1] if i + 1 < len(w) else None
        # aspas ou parentese depois da pontuacao nao podem esconder o fim da frase: antes?" quebra
        quebra = (re.search(r"[.,?!:;…][\"”’')\]]*$", x["w"]) or len(atual) >= maximo
                  or prox is None or (prox["s"] - x["e"]) > pausa)
        if quebra:
            out.append(atual)
            atual = []
    if atual:
        out.append(atual)
    return out


def tempo_srt(t):
    t = max(t, 0.0)
    h, resto = divmod(t, 3600)
    m, s = divmod(resto, 60)
    ms = round((s - int(s)) * 1000)
    if ms == 1000:  # evita 00:00:03,1000
        s, ms = int(s) + 1, 0
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{ms:03d}"


def quebra_linhas(texto, max_chars):
    """Parte em no maximo 2 linhas, sem cortar palavra."""
    if len(texto) <= max_chars:
        return [texto]
    palavras, linha, saida = texto.split(), "", []
    for p in palavras:
        if linha and len(linha) + 1 + len(p) > max_chars:
            saida.append(linha)
            linha = p
        else:
            linha = f"{linha} {p}".strip()
    if linha:
        saida.append(linha)
    if len(saida) > 2:  # reequilibra em duas linhas
        meio = len(palavras) // 2 + len(palavras) % 2
        saida = [" ".join(palavras[:meio]), " ".join(palavras[meio:])]
    return saida


def escreve_srt(w, destino, max_palavras=8, max_chars=42, pausa=0.45):
    """words.json -> .srt legivel, para subir junto com o video.

    Agrupa em falas maiores que os blocos de 3 palavras do karaoke: um .srt com
    uma cue a cada 3 palavras fica ilegivel e as plataformas engasgam.
    """
    bs = blocos(w, maximo=max_palavras, pausa=pausa)
    # junta blocos curtos vizinhos enquanto couber na linha e no tempo
    juntos, atual = [], []
    for b in bs:
        cand = atual + b
        texto = " ".join(x["w"] for x in cand)
        dur = cand[-1]["e"] - cand[0]["s"]
        if atual and (len(texto) > max_chars * 2 or dur > 4.5
                      or re.search(r"[.?!]$", atual[-1]["w"])):
            juntos.append(atual)
            atual = list(b)
        else:
            atual = cand
    if atual:
        juntos.append(atual)

    # Passe de costura: uma cue que termina sem ponto deixando so um rabicho curto
    # na seguinte le mal ("...publicou uma analise no" / "Washington Institute.").
    # Junta as duas quando o texto e a duracao ainda caibem.
    i = 0
    while i < len(juntos) - 1:
        a_, b_ = juntos[i], juntos[i + 1]
        aberta = not re.search(r"[.?!]$", a_[-1]["w"])
        rabicho = len(b_) <= 3
        cabe = (len(" ".join(x["w"] for x in a_ + b_)) <= max_chars * 2
                and (b_[-1]["e"] - a_[0]["s"]) <= 5.2)
        if aberta and rabicho and cabe:
            juntos[i] = a_ + b_
            del juntos[i + 1]
        else:
            i += 1

    partes = []
    for i, b in enumerate(juntos):
        ini = b[0]["s"]
        fim = b[-1]["e"] + 0.25
        if i + 1 < len(juntos):
            fim = min(fim, juntos[i + 1][0]["s"] - 0.02)
        if fim - ini < 0.7:            # cue curta demais some na tela
            fim = ini + 0.7
        texto = " ".join(x["w"] for x in b)
        partes.append(f"{i + 1}\n{tempo_srt(ini)} --> {tempo_srt(fim)}\n"
                      + "\n".join(quebra_linhas(texto, max_chars)))
    Path(destino).write_text("\n\n".join(partes) + "\n", encoding="utf-8")
    return len(juntos)


def resolve_fonte(nome):
    """Devolve (arquivo, familia) que o fontconfig entrega para esse nome.

    O libass troca de fonte CALADO quando o nome nao existe. Ja aconteceu: a Montserrat
    instalada tinha o nome interno "Montserrat Thin Black" e o video saiu em Inter.
    """
    import subprocess
    try:
        r = subprocess.run(["fc-match", "-f", "%{file}|%{family}|%{fullname}", nome],
                           capture_output=True, text=True, timeout=10).stdout.strip()
        arq, fam, cheio = (r.split("|") + ["", "", ""])[:3]
        return arq, f"{fam},{cheio}"
    except Exception:
        return "", ""


def largura_texto(texto, tam, arquivo):
    try:
        from PIL import ImageFont
        return ImageFont.truetype(arquivo, tam).getlength(texto)
    except Exception:
        return len(texto) * tam * 0.72     # estimativa para fonte black em caixa alta


def aplica_trocas(w, trocas):
    """Troca o que foi FALADO pelo que deve aparecer ESCRITO.

    A narracao precisa de "cinquenta metros" para o TTS ler certo; na tela, "50 m" le
    melhor. Cada troca e {"de": "cinquenta metros", "para": "50 m"}: casa a sequencia de
    palavras sem olhar caixa, acento ou pontuacao, preserva a pontuacao final e reparte o
    tempo do trecho entre as palavras novas.
    """
    regras = [([norm(x) for x in t["de"].split()], t["para"].split()) for t in trocas]
    out, i = [], 0
    while i < len(w):
        casou = False
        for de, para in regras:
            n = len(de)
            if n and [norm(x["w"]) for x in w[i:i + n]] == de:
                ini, fim = w[i]["s"], w[i + n - 1]["e"]
                rabo = re.search(r"[.,?!:;…]+$", w[i + n - 1]["w"])
                passo = (fim - ini) / len(para)
                for k, texto in enumerate(para):
                    if k == len(para) - 1 and rabo and not re.search(r"[.,?!:;…]$", texto):
                        texto += rabo.group(0)
                    out.append({"w": texto, "s": round(ini + k * passo, 2),
                                "e": round(ini + (k + 1) * passo, 2)})
                i += n
                casou = True
                break
        if not casou:
            out.append(w[i])
            i += 1
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("words", help="words.json gerado pelo narrar.py")
    p.add_argument("--palavras", help='palavras.json com {"y": [...], "r": [...]}')
    p.add_argument("--out", default="legenda.ass")
    p.add_argument("--srt", default="", help="tambem grava um .srt legivel neste caminho. "
                                            "REGRA: todo video entregue vai com o .srt junto")
    p.add_argument("--largura", type=int, default=1080)
    p.add_argument("--altura", type=int, default=1920)
    p.add_argument("--fonte", default="Montserrat")
    p.add_argument("--tamanho", type=int, default=0, help="0 = calcula pela altura")
    p.add_argument("--margem", type=int, default=0, help="0 = 28%% da altura")
    p.add_argument("--max-palavras", type=int, default=3)
    p.add_argument("--max-chars", type=int, default=14,
                   help="teto de caracteres por bloco; palavra sozinha maior que isso encolhe")
    p.add_argument("--trocas", help='trocas.json: [{"de": "cinquenta metros", "para": "50 m"}] - '
                                    "o que foi falado vira o que aparece escrito")
    p.add_argument("--assinatura", default="", help="ex.: @joaoururahy; vazio nao desenha")
    p.add_argument("--assinatura-fundo", choices=("claro", "escuro"), default="escuro",
                   help="cor do FUNDO atras da assinatura: 'escuro' (MAPA) ou 'claro' (MOTION)")
    a = p.parse_args()

    w = json.loads(Path(a.words).read_text(encoding="utf-8"))
    if not w:
        raise SystemExit("words.json vazio")
    if a.trocas:
        antes = len(w)
        w = aplica_trocas(w, json.loads(Path(a.trocas).read_text(encoding="utf-8")))
        print(f"trocas aplicadas: {antes} -> {len(w)} palavras")
    amarelas, vermelhas = set(), set()
    if a.palavras:
        pal = json.loads(Path(a.palavras).read_text(encoding="utf-8"))
        amarelas = {norm(x) for x in pal.get("y", [])}
        vermelhas = {norm(x) for x in pal.get("r", [])}

    arq_fonte, familia = resolve_fonte(a.fonte)
    if a.fonte.lower() not in familia.lower():
        print(f"!! AVISO: a fonte '{a.fonte}' NAO existe aqui; o ffmpeg usaria '{familia}'.")
        print("!!        Rode `fc-scan --format '%{fullname}\\n' <arquivo.ttf>` e passe o nome certo em --fonte.")

    tam = a.tamanho or round(a.altura * 0.050)
    margem = a.margem or round(a.altura * 0.28)
    tam_assin = max(14, round(a.altura * 0.0156))
    # fundo escuro -> tinta clara; fundo claro -> tinta escura. O contorno sempre contrasta,
    # para a assinatura sobreviver quando o plano muda de claro para escuro.
    if a.assinatura_fundo == "escuro":
        cor_assin, cont_assin = "&H8CFFFFFF", "&H40000000"
    else:
        cor_assin, cont_assin = "&H6E2A2A2A", "&H50FFFFFF"
    linhas = [CABECALHO.format(w=a.largura, h=a.altura, fonte=a.fonte, tam=tam,
                               branco=BRANCO, contorno=CONTORNO,
                               borda=max(3, tam // 12), sombra=max(2, tam // 20),
                               margem=margem, tamassin=tam_assin,
                               bordassin=max(2, tam_assin // 10),
                               corassin=cor_assin, contassin=cont_assin,
                               margassinh=round(a.largura * 0.039),
                               margassinv=round(a.altura * 0.135))]

    bs = blocos(w, a.max_palavras, max_chars=a.max_chars)
    cabe = a.largura - 150          # margem lateral + contorno
    encolhidos = 0
    for i, b in enumerate(bs):
        ini = b[0]["s"]
        fim = (min(bs[i + 1][0]["s"], b[-1]["e"] + 0.6) if i + 1 < len(bs)
               else b[-1]["e"] + 1.0)
        if fim <= ini:
            continue
        partes = []
        for x in b:
            n = norm(x["w"])
            cor = VERMELHO if n in vermelhas else AMARELO if n in amarelas else BRANCO
            partes.append(f"{{\\c{cor}}}{x['w'].upper()}")
        texto = " ".join(partes)
        # bloco mais largo que a tela (palavra sozinha e comprida): encolhe so ele
        larg = largura_texto(" ".join(x["w"].upper() for x in b), tam, arq_fonte)
        if larg > cabe:
            texto = f"{{\\fs{max(40, int(tam * cabe / larg))}}}" + texto
            encolhidos += 1
        # pop de entrada, como o back() do template
        efeito = r"{\fscx86\fscy86\t(0,110,\fscx100\fscy100)}"
        linhas.append(f"Dialogue: 0,{tempo(ini)},{tempo(fim)},Cap,0,0,0,,{efeito}{texto}")

    if a.assinatura:
        fim_total = w[-1]["e"] + 600  # cobre o video inteiro, sobra nao atrapalha
        linhas.append(f"Dialogue: 0,{tempo(0)},{tempo(fim_total)},Assin,0,0,0,,{a.assinatura}")

    Path(a.out).write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"{len(bs)} blocos de legenda -> {a.out}" + (f"  ({encolhidos} encolhidos para caber)" if encolhidos else ""))
    if a.srt:
        n = escreve_srt(w, a.srt)
        print(f"{n} cues -> {a.srt}  (mandar SEMPRE junto com o video)")
    print(f"fonte {a.fonte} {tam}px, margem inferior {margem}px, {a.largura}x{a.altura}")
    if a.assinatura:
        print(f"assinatura {a.assinatura} em {tam_assin}px, canto inferior direito, "
              f"para fundo {a.assinatura_fundo}")
    if a.palavras:
        print(f"{len(amarelas)} palavras amarelas, {len(vermelhas)} vermelhas")


if __name__ == "__main__":
    main()
