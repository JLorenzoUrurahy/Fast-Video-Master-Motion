#!/usr/bin/env python3
"""Da vida a uma ilustracao parada quando o Higgsfield recusa animar a cena (filtro) ou quando
nao compensa gastar credito: aproximacao lenta + pulinhos do quadro inteiro. Sai um bNN.mp4.

Uso:  python3 vivo.py imagem.png saida.mp4 --dur 3.0 [--zoom0 1.04] [--zoom 1.10] [--pulo 16] [--ritmo 2.4] [--desliza 60]
"""
import argparse, math, subprocess
from pathlib import Path
from PIL import Image

W, H, FPS = 1080, 1920, 30
p = argparse.ArgumentParser()
p.add_argument("imagem"); p.add_argument("saida")
p.add_argument("--dur", type=float, default=3.0)
p.add_argument("--zoom0", type=float, default=1.04, help="aproximacao inicial")
p.add_argument("--zoom", type=float, default=1.10, help="aproximacao final")
p.add_argument("--desliza", type=float, default=0, help="px que a camera corre para o lado (+ direita, - esquerda)")
p.add_argument("--pulo", type=float, default=16, help="altura do pulinho em px; 0 = sem pulo")
p.add_argument("--ritmo", type=float, default=2.4, help="pulos por segundo")
p.add_argument("--foco", type=float, default=0.38, help="altura (0-1) para onde a aproximacao aponta")
a = p.parse_args()

im = Image.open(a.imagem).convert("RGB")
esc = max(W / im.width, H / im.height) * 2
im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)     # 2x para o corte ficar nitido
out = Path(a.saida); tmp = out.with_suffix(".quadros"); tmp.mkdir(parents=True, exist_ok=True)
n = round(a.dur * FPS)
for i in range(n):
    t = i / FPS; z = a.zoom0 + (a.zoom - a.zoom0) * (t / a.dur)
    cw, ch = 2 * W / z, 2 * H / z
    dy = -abs(math.sin(math.pi * a.ritmo * t)) * a.pulo * 2          # sobe e cai, como pulinho
    x0 = (im.width - cw) / 2 + a.desliza * 2 * (t / a.dur - 0.5) * 2
    x0 = max(0, min(im.width - cw, x0)); y0 = (im.height - ch) * a.foco - dy
    y0 = max(0, min(im.height - ch, y0))
    im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).save(tmp / f"f{i:05d}.jpg", quality=95)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(tmp / "f%05d.jpg"), "-c:v", "libx264",
                "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(out)], check=True)
for f in tmp.iterdir(): f.unlink()
tmp.rmdir(); print("vivo:", out, f"{a.dur:.2f}s")
