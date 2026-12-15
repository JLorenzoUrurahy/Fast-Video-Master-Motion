#!/usr/bin/env python3
"""Monta o video PALITO: cada clipe e ajustado (setpts) para durar exatamente a sua fala,
depois concat -> narracao ElevenLabs -> legenda e selos queimados.

Uso:  python3 montar.py saida.mp4 [pasta]
A pasta (padrao: a deste script) tem segmentos.json, blocks/bNN.mp4, narracao.mp3 e legenda.ass.
segmentos.json: [[n, inicio, duracao], ...] ou [[n, inicio, duracao, usa], ...] - "usa" corta o
clipe nos primeiros `usa` segundos antes de ajustar (o minimax_h3 nao gera menos de 5 s; fala
de 3 s aproveita so o comeco em vez de acelerar o clipe inteiro)."""
import json, subprocess, sys
from pathlib import Path
J = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path(__file__).resolve().parent
seg = json.loads((J / "segmentos.json").read_text())
partes = []
for n, ini, dur, *resto in seg:
    src = J / "blocks" / f"b{n:02d}.mp4"
    if not src.exists(): sys.exit(f"FALTA {src}")
    real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                                capture_output=True, text=True).stdout)
    usa = min(real, resto[0]) if resto else real
    fator = dur / usa
    out = J / "blocks" / f"n{n:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{usa:.3f}", "-i", str(src), "-an",
                    "-vf", f"setpts={fator:.5f}*PTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
                    "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(out)], check=True)
    partes.append(out); print(f"bloco {n:2d}: clipe {usa:5.2f}s -> fala {dur:5.2f}s  (x{fator:.3f})")
(J / "blocos.txt").write_text("".join(f"file '{p}'\n" for p in partes))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(J / "blocos.txt"), "-c", "copy", str(J / "bruto.mp4")], check=True)
total = sum(s[2] for s in seg)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(J / "bruto.mp4"), "-i", str(J / "narracao.mp3"),
                "-vf", f"ass={J / 'legenda.ass'}:fontsdir=/root/.fonts", "-map", "0:v", "-map", "1:a", "-af", "apad", "-t", f"{total:.2f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", sys.argv[1]], check=True)
print("final:", sys.argv[1], f"{total:.2f}s")
