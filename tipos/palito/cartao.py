#!/usr/bin/env python3
"""Cartao final do PALITO: uma cena gerada com uma faixa preta vazia na parede recebe o
logotipo do cliente (arquivo real, nunca gerado), as linhas de endereco e um balao de
chamada. Tudo entra em sincronia com a fala; sai um bNN.mp4 pronto para o montar.py.

Uso:  python3 cartao.py cartao.json saida.mp4
cartao.json (caminhos relativos a pasta do proprio json):
  {"fundo": "c14.png", "logo": "logo.png", "dur": 6.4, "desce": 70,
   "placa": [70, 160, 1010, 640],            # x0, y0, x1, y1 em 1080x1920, cobre a faixa
   "logo_t": 0.7,
   "linhas": [{"texto": "BARRA", "t": 1.35, "tam": 92, "cor": "#F9C21B", "espaco": 6},
              {"texto": "RECREIO DOS BANDEIRANTES", "t": 2.2, "tam": 40, "cor": "#FFFFFF", "espaco": 3}],
   "balao": {"texto": "MANDA UM DIRECT", "t": 3.7, "tam": 42, "caixa": [50, 730, 640, 860], "ponta": [450, 990]}}
"""
import json, math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, S = 1080, 1920, 30, 2          # S = superamostragem das camadas
FONTE = "/root/.fonts/Montserrat-Black.ttf"


def fonte(tam): return ImageFont.truetype(FONTE, tam * S)


def saida(x):                              # entrada com leve passada do ponto
    x = max(0.0, min(1.0, x)); c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def camada_texto(texto, tam, cor, espaco=0):
    f = fonte(tam); caixa = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), texto, font=f)
    larg = caixa[2] - caixa[0] + espaco * S * max(0, len(texto) - 1)
    im = Image.new("RGBA", (larg + 8 * S, caixa[3] - caixa[1] + 8 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 4 * S - caixa[0]
    for ch in texto:
        d.text((x, 4 * S - caixa[1]), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + espaco * S
    return im


def cola(base, camada, cx, cy, escala=1.0, alfa=1.0):
    """Cola a camada (em resolucao S) centrada em (cx, cy) do quadro 1080x1920."""
    if alfa <= 0 or escala <= 0: return
    w = max(1, round(camada.width / S * escala)); h = max(1, round(camada.height / S * escala))
    c = camada.resize((w, h), Image.LANCZOS)
    if alfa < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * alfa)))
    base.alpha_composite(c, (round(cx - w / 2), round(cy - h / 2)))


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text()); pasta = Path(sys.argv[1]).resolve().parent
    out = Path(sys.argv[2]); dur = cfg["dur"]; desce = cfg.get("desce", 0)
    bruto = Image.open(pasta / cfg["fundo"]).convert("RGB")
    esc = max(W / bruto.width, H / bruto.height)
    bruto = bruto.resize((round(bruto.width * esc), round(bruto.height * esc)), Image.LANCZOS)
    fundo = Image.new("RGB", (W, H), bruto.getpixel((bruto.width // 2, 6)))   # cor da parede no topo
    fundo.paste(bruto, ((W - bruto.width) // 2, desce)); fundo = fundo.convert("RGBA")

    x0, y0, x1, y1 = cfg["placa"]
    placa = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S), (0, 0, 0, 0))
    ImageDraw.Draw(placa).rounded_rectangle([0, 0, placa.width - 1, placa.height - 1], radius=18 * S, fill="#000000")
    fundo.alpha_composite(placa.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))

    logo = Image.open(pasta / cfg["logo"]).convert("RGBA")
    lw = (x1 - x0 - 60) * S; logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    logo_cy = y0 + 30 + logo.height / S / 2
    linhas = []; y = y0 + 30 + logo.height / S + 18
    for l in cfg.get("linhas", []):
        cam = camada_texto(l["texto"], l["tam"], l.get("cor", "#FFFFFF"), l.get("espaco", 0))
        linhas.append((cam, y + cam.height / S / 2, l["t"])); y += cam.height / S + 10

    b = cfg.get("balao"); balao = None
    if b:
        bx0, by0, bx1, by1 = b["caixa"]; px, py = b["ponta"]; m = 12
        cw, ch = bx1 - bx0 + 2 * m, max(by1, py) - by0 + 2 * m
        balao = Image.new("RGBA", (cw * S, ch * S), (0, 0, 0, 0)); d = ImageDraw.Draw(balao)
        r = [m * S, m * S, (bx1 - bx0 + m) * S, (by1 - by0 + m) * S]; meio = (bx0 + bx1) / 2
        ponta = [((meio - 60 - bx0 + m) * S, (by1 - by0 + m - 4) * S), ((meio + 10 - bx0 + m) * S, (by1 - by0 + m - 4) * S),
                 ((px - bx0 + m) * S, (py - by0 + m) * S)]
        d.polygon(ponta, fill="#FFFFFF", outline="#111111", width=6 * S)
        d.rounded_rectangle(r, radius=44 * S, fill="#FFFFFF", outline="#111111", width=6 * S)
        d.polygon([(ponta[0][0] + 5 * S, ponta[0][1] - 4 * S), (ponta[1][0] - 5 * S, ponta[1][1] - 4 * S),
                   (ponta[0][0] + 30 * S, ponta[0][1] + 8 * S)], fill="#FFFFFF")       # apaga a emenda
        # aviao de papel + texto
        alt = (by1 - by0) * S; ax, ay, t = (m + 34) * S, m * S + alt // 2, 34 * S
        d.polygon([(ax, ay - t * .15), (ax + t * 1.9, ay - t * .95), (ax + t * 1.25, ay + t * .95), (ax + t * .8, ay + t * .2)], fill="#111111")
        d.polygon([(ax + t * .8, ay + t * .2), (ax + t * 1.9, ay - t * .95), (ax + t * .62, ay + t * .78)], fill="#F9A01B")
        txt = camada_texto(b["texto"], b.get("tam", 46), "#111111")
        balao.alpha_composite(txt, (round(ax + t * 2.3), round(ay - txt.height / 2)))
        balao_c = (bx0 - m + cw / 2, by0 - m + ch / 2)

    tmp = out.with_suffix(".quadros"); tmp.mkdir(parents=True, exist_ok=True)
    n = round(dur * FPS)
    for i in range(n):
        t = i / FPS; q = fundo.copy()
        k = (t - cfg["logo_t"]) / 0.35
        if k > 0: cola(q, logo, (x0 + x1) / 2, logo_cy, 0.6 + 0.4 * saida(k), min(1, k * 2.5))
        for cam, cy, t0 in linhas:
            k = (t - t0) / 0.3
            if k > 0: cola(q, cam, (x0 + x1) / 2, cy, 0.7 + 0.3 * saida(k), min(1, k * 3))
        if balao is not None:
            k = (t - b["t"]) / 0.4
            if k > 0:
                pulso = 1 + 0.025 * math.sin((t - b["t"]) * 5) * (1 if k > 1 else 0)
                cola(q, balao, balao_c[0], balao_c[1], (0.5 + 0.5 * saida(k)) * pulso, min(1, k * 3))
        z = 1 + 0.035 * t / dur                                   # aproximacao lenta
        zw, zh = W / z, H / z
        q = q.convert("RGB").resize((W, H), Image.BICUBIC, box=((W - zw) / 2, (H - zh) * .35, (W + zw) / 2, (H - zh) * .35 + zh))
        q.save(tmp / f"f{i:05d}.jpg", quality=95)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(tmp / "f%05d.jpg"), "-c:v", "libx264",
                    "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(out)], check=True)
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir(); print("cartao:", out, f"{dur:.2f}s, {n} quadros")


if __name__ == "__main__":
    main()
