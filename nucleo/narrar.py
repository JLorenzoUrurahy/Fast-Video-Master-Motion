#!/usr/bin/env python3
"""Narracao ElevenLabs v4 -> narracao.mp3 + words.json (timestamps por palavra).

Substitui o tr.py (faster-whisper): os timestamps vem direto do ElevenLabs, ja
alinhados com o audio que vai entrar no video, e o texto e exatamente o que foi
escrito — nao precisa de "correcoes de transcricao" no prep.js.

O words.json sai no formato que o prep.js espera: [{"w": palavra, "s": inicio, "e": fim}].

As audio tags do v4 (ex.: [whispers], [sighs]) aparecem no alinhamento da API e
ocupam tempo real de audio. Elas sao removidas do words.json — o som fica, a
legenda nao mostra a tag.

Uso:
    python3 narrar.py roteiro.txt --voz 1
    python3 narrar.py roteiro.txt --voice-id xNGAXaCH8MaasNuo7Hr7 --out build/

A chave vem de ELEVENLABS_API_KEY no ambiente. Nunca passar a chave por argumento.
Ver guia-v4.md para como escrever o roteiro.
"""
import argparse, base64, json, os, re, sys, urllib.error, urllib.request
from pathlib import Path

API = "https://api.elevenlabs.io/v1"
MODELOS = ("eleven_v4", "eleven_v4_turbo")

# Rodizio decidido pelo Joao em 09/11. Uma voz por video inteiro; o proximo video
# pega a seguinte. Ver registro/videos.md antes de escolher.
RODIZIO = {
    1: ("4za2kOXGgUd57HRSQ1fn", "Lendario (pt-BR)"),
    2: ("xNGAXaCH8MaasNuo7Hr7", "Beto (pt-BR)"),
    3: ("IlrWo5tGgTuxNTHyGhWD", "Vagner (pt-BR)"),
}
# Bradford (NNl6r8mD7vthiJatiJt1) saiu do rodizio em 09/11: e voz britanica de ingles
# e falava portugues com sotaque. Ainda da pra usar via --voice-id, se o Joao pedir.

TAG = re.compile(r"^\[.*\]$")        # audio tag inteira, ex. [whispers]
ABRE = re.compile(r"^\[")            # inicio de tag de varias palavras, ex. [low, gravelly voice]
FECHA = re.compile(r"\]$")


def tokens(alignment):
    """alignment por caractere -> tokens (texto, inicio, fim), separados por espaco."""
    ch = alignment["characters"]
    ini = alignment["character_start_times_seconds"]
    fim = alignment["character_end_times_seconds"]
    out, atual, comeco, ultimo = [], "", None, 0.0
    for c, a, b in zip(ch, ini, fim):
        if c.isspace():
            if atual:
                out.append((atual, comeco, ultimo))
                atual, comeco = "", None
        else:
            if atual == "":
                comeco = a
            atual += c
            ultimo = b
    if atual:
        out.append((atual, comeco, ultimo))
    return out


def palavras(alignment):
    """Tokens -> words.json, tirando as audio tags (inclusive as de varias palavras)."""
    w, dentro_tag, tags = [], False, 0
    for t, a, b in tokens(alignment):
        if TAG.match(t):                     # [whispers]
            tags += 1
            continue
        if ABRE.match(t):                    # abre [low, gravelly voice]
            dentro_tag, tags = True, tags + 1
            if FECHA.search(t):
                dentro_tag = False
            continue
        if dentro_tag:
            if FECHA.search(t):
                dentro_tag = False
            continue
        w.append({"w": t, "s": round(a, 2), "e": round(b, 2)})
    return w, tags


def tts(texto, voice_id, modelo, chave, estabilidade, similaridade, idioma):
    # v4 aceita apenas stability e similarity_boost. Style, speed e SSML nao existem
    # no v4 (doc oficial: "Os controles deslizantes de Estilo e Velocidade nao estao
    # disponiveis no Eleven v4, e SSML nao e compativel").
    corpo = {
        "text": texto,
        "model_id": modelo,
        "voice_settings": {"stability": estabilidade, "similarity_boost": similaridade},
    }
    if idioma:
        corpo["language_code"] = idioma
    req = urllib.request.Request(
        f"{API}/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(corpo).encode(),
        headers={"xi-api-key": chave, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        return json.load(urllib.request.urlopen(req, timeout=600))
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs respondeu {e.code}: {e.read()[:500].decode('utf-8', 'replace')}")
    except urllib.error.URLError as e:
        sys.exit(f"Nao alcancou api.elevenlabs.io: {e.reason}")


def main():
    p = argparse.ArgumentParser(description="Narracao ElevenLabs v4 com timestamps por palavra.")
    p.add_argument("roteiro", help="arquivo .txt com a narracao")
    p.add_argument("--voz", type=int, choices=sorted(RODIZIO), help="numero da voz no rodizio")
    p.add_argument("--voice-id", help="voice_id avulso, ignora o rodizio")
    p.add_argument("--modelo", default="eleven_v4", choices=MODELOS,
                   help="eleven_v4 (qualidade, padrao) ou eleven_v4_turbo (baixa latencia)")
    p.add_argument("--out", default=".", help="pasta de saida")
    p.add_argument("--estabilidade", type=float, default=0.40,
                   help="0 a 1. Menor = mais expressivo e variado; maior = mais consistente")
    p.add_argument("--similaridade", type=float, default=0.80,
                   help="0 a 1. Maior = mais fiel a voz de referencia")
    p.add_argument("--idioma", default="pt", help="codigo ISO 639-1; vazio para deixar o modelo decidir")
    a = p.parse_args()

    chave = os.environ.get("ELEVENLABS_API_KEY")
    if not chave:
        sys.exit("ELEVENLABS_API_KEY nao esta no ambiente.")
    if not a.voice_id and not a.voz:
        sys.exit("Escolha --voz N (rodizio) ou --voice-id. Confira a ultima voz em registro/videos.md.")
    for nome, v in (("--estabilidade", a.estabilidade), ("--similaridade", a.similaridade)):
        if not 0.0 <= v <= 1.0:
            sys.exit(f"{nome} tem de estar entre 0 e 1.")

    voice_id, nome = (a.voice_id, a.voice_id) if a.voice_id else RODIZIO[a.voz]
    texto = Path(a.roteiro).read_text(encoding="utf-8").strip()
    if not texto:
        sys.exit(f"{a.roteiro} esta vazio.")
    if "/" in texto:
        print("aviso: ha '/' no roteiro. Transcricao IPA entre barras e falada pelo v4, mas entra")
        print("       na legenda como simbolo fonetico. Para a rota MAPA, prefira escrever a palavra.")

    d = tts(texto, voice_id, a.modelo, chave, a.estabilidade, a.similaridade, a.idioma)
    al = d.get("alignment") or d.get("normalized_alignment")
    if not al:
        sys.exit("Resposta sem alignment — timestamps nao vieram.")
    w, tags = palavras(al)
    if not w:
        sys.exit("Nenhuma palavra sobrou depois de tirar as tags — confira o roteiro.")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "narracao.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    (out / "words.json").write_text(json.dumps(w, ensure_ascii=False), encoding="utf-8")

    dur = al["character_end_times_seconds"][-1]
    print(f"voz:     {nome}  ({voice_id})")
    print(f"modelo:  {a.modelo}  | estabilidade {a.estabilidade}  similaridade {a.similaridade}")
    print(f"audio:   {dur:.2f}s  ({len(w)} palavras na legenda, {tags} audio tags removidas)")
    print(f"render:  rode com DUR={dur:.2f} (o render.js usa isso para calcular N)")
    print(f"gravado: {out / 'narracao.mp3'} e {out / 'words.json'}")
    print("Anote a voz na entrega do projeto.json e rode: python3 nucleo/projeto.py registro")


if __name__ == "__main__":
    main()
