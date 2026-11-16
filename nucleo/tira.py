# python3 -I tira.py saida.jpg prev/p_*.jpg  — monta uma folha de contato para conferir quadros
import sys
from PIL import Image
out, fs = sys.argv[1], sys.argv[2:]
n = len(fs); cols = min(n, 5); rows = (n + cols - 1) // cols; w, h = 432, 768
im = Image.new('RGB', (cols * w, rows * h), '#000')
for i, f in enumerate(fs):
    im.paste(Image.open(f).resize((w, h), Image.LANCZOS), ((i % cols) * w, (i // cols) * h))
im.save(out, quality=85)
