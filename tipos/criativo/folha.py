# python3 -I folha.py <pasta_img> <saida.jpg> — folha numerada das imagens do site
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageOps
d, out = sys.argv[1], sys.argv[2]
fs = sorted(f for f in os.listdir(d) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')))
F = ImageFont.truetype('/root/.fonts/Montserrat-ExtraBold.ttf', 30); f2 = ImageFont.truetype('/root/.fonts/Montserrat-ExtraBold.ttf', 20)
cols, w, h, pad = 4, 480, 360, 16
rows = (len(fs) + cols - 1) // cols
im = Image.new('RGB', (cols * (w + pad) + pad, rows * (h + 70 + pad) + pad), '#0B1424'); dr = ImageDraw.Draw(im)
for i, f in enumerate(fs):
    a = ImageOps.exif_transpose(Image.open(os.path.join(d, f))); tam = a.size
    if a.mode in ('RGBA', 'LA', 'P'):
        a = a.convert('RGBA'); bg = Image.new('RGBA', a.size, '#1B2947'); bg.alpha_composite(a); a = bg
    a = a.convert('RGB'); a.thumbnail((w, h), Image.LANCZOS)
    x = pad + (i % cols) * (w + pad); y = pad + (i // cols) * (h + 70 + pad)
    dr.rectangle([x, y, x + w, y + h], fill='#111C33'); im.paste(a, (x + (w - a.width) // 2, y + (h - a.height) // 2))
    dr.rectangle([x, y, x + 64, y + 48], fill='#00FBFA'); dr.text((x + 32, y + 24), str(i + 1), font=F, fill='#0A1322', anchor='mm')
    dr.text((x, y + h + 10), f.split('__')[-1], font=f2, fill='#fff'); dr.text((x, y + h + 38), f'{tam[0]}x{tam[1]}', font=f2, fill='#9FB0CC')
    print(i + 1, f, tam)
im.save(out, quality=88)
