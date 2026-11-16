#!/usr/bin/env python3
"""Prepara a pasta de trabalho de um criativo.

  python3 -I prepara.py imagens PASTA_IMG TRABALHO        # copia e reduz as imagens, gera o fundo desfocado de cada uma
  python3 -I prepara.py palavras words.json TRABALHO/pt [trocas.json]   # grava words.js (fala -> escrita via trocas)

Em TRABALHO/img cada imagem vira <nome>.jpg (ate 2200 px) e <nome>_b.jpg (fundo desfocado e escuro, 1080x1920).
PNG com transparencia (logotipo, mapa) e copiado como esta.
"""
import json, os, re, shutil, sys
from PIL import Image, ImageFilter, ImageOps, ImageEnhance

def imagens(src, dst):
    os.makedirs(dst + '/img', exist_ok=True); meta = {}
    for f in sorted(os.listdir(src)):
        if not f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')): continue
        nome = re.sub(r'\.\w+$', '', f.split('__')[-1])
        a = ImageOps.exif_transpose(Image.open(os.path.join(src, f)))
        if a.mode in ('RGBA', 'LA') and a.getchannel('A').getextrema()[0] < 250:
            shutil.copy(os.path.join(src, f), f'{dst}/img/{nome}.png'); meta[nome] = {'w': a.width, 'h': a.height, 'png': 1}; continue
        a = a.convert('RGB'); a.thumbnail((2200, 2200), Image.LANCZOS)
        a.save(f'{dst}/img/{nome}.jpg', quality=93)
        b = ImageOps.fit(a, (270, 480), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14)).resize((1080, 1920), Image.BICUBIC)
        ImageEnhance.Brightness(b).enhance(0.42).save(f'{dst}/img/{nome}_b.jpg', quality=80)
        meta[nome] = {'w': a.width, 'h': a.height}
    open(dst + '/img/meta.js', 'w').write('window.IMG = ' + json.dumps(meta) + ';\n')
    print(len(meta), 'imagens ->', dst + '/img')

def palavras(wj, dst, trocas=None):
    w = json.load(open(wj, encoding='utf-8'))
    tr = json.load(open(trocas, encoding='utf-8')) if trocas else []
    for x in w:
        for t in tr:
            x['w'] = re.sub(r'\b' + re.escape(t['de']) + r'\b', t['para'], x['w'])
    os.makedirs(dst, exist_ok=True)
    open(dst + '/words.js', 'w', encoding='utf-8').write('window.WORDS = ' + json.dumps(w, ensure_ascii=False) + ';\n')
    print(len(w), 'palavras ->', dst + '/words.js')

if sys.argv[1] == 'imagens': imagens(sys.argv[2], sys.argv[3])
else: palavras(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
