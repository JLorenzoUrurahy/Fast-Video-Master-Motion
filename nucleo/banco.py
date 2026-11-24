#!/usr/bin/env python3
"""Banco de imagens: busca e baixa fotos e videos do Pexels, guardando o credito de cada um.

  python3 -I nucleo/banco.py buscar "drone noite cidade" --tipo foto  --n 15 --out projetos/<id>/midia/banco
  python3 -I nucleo/banco.py buscar "drone flying"       --tipo video --n 12 --out projetos/<id>/midia/banco
  python3 -I nucleo/banco.py baixar 1234567 --tipo foto --out projetos/<id>/midia/banco [--nome ceu]
  python3 -I nucleo/banco.py quadros projetos/<id>/midia/banco/video-123.mp4 --inicio 2 --dur 4 --out TRABALHO/img/voo
  python3 -I nucleo/banco.py creditos projetos/<id>/midia/banco        # linha de credito para a legenda do post

`buscar` grava busca-<tipo>.json e uma folha numerada (folha-<tipo>.jpg) para escolher olhando.
`baixar` grava o arquivo e acrescenta a entrada em creditos.json (autor, pagina, licenca, data).
`quadros` transforma um trecho de video em quadros 1080x1920 para a cena `foto` do modo explainer (campo `seq`).

A chave fica so no ambiente: variavel PEXELS_API_KEY, ou segredo de rede do ambiente para api.pexels.com
(nesse caso o proxy troca o cabecalho e a chave nem chega aqui). Nunca em arquivo, nunca no chat.
Hosts que precisam estar liberados: api.pexels.com, images.pexels.com, videos.pexels.com.
Regras de uso: docs/banco-de-imagens.md.
"""
import argparse, datetime, io, json, os, subprocess, sys, urllib.error, urllib.parse, urllib.request

API = 'https://api.pexels.com'


def pede(url, bruto=False, api=True):
    h = {'User-Agent': 'fastvideo-master'}
    if api:
        k = os.environ.get('PEXELS_API_KEY')
        h['Authorization'] = k if k else 'Bearer chave-posta-pelo-ambiente'      # sem a variavel, quem poe a chave e o proxy
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120) as r:
            d = r.read()
    except urllib.error.HTTPError as e:
        corpo = e.read()[:200].decode('utf-8', 'replace')
        if e.code in (401, 403):
            sys.exit(f'{e.code} em {urllib.parse.urlparse(url).netloc}: sem chave valida do Pexels ou host nao liberado na rede do ambiente. {corpo}')
        if e.code == 429:
            sys.exit('429: limite do Pexels atingido (200 buscas por hora no plano gratuito). Espere e tente de novo.')
        sys.exit(f'{e.code} em {url}: {corpo}')
    except urllib.error.URLError as e:
        sys.exit(f'sem acesso a {urllib.parse.urlparse(url).netloc}: {e.reason}')
    return d if bruto else json.loads(d)


def le(p, padrao):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else padrao


def grava(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')


def resumo(x, tipo):
    if tipo == 'foto':
        return {'id': x['id'], 'tipo': 'foto', 'w': x['width'], 'h': x['height'], 'autor': x['photographer'], 'autor_url': x['photographer_url'],
                'pagina': x['url'], 'mini': x['src']['medium'], 'original': x['src']['original'], 'descricao': x.get('alt', '')}
    arqs = [f for f in x.get('video_files', []) if f.get('file_type') == 'video/mp4' and f.get('width') and f.get('height')]
    return {'id': x['id'], 'tipo': 'video', 'w': x['width'], 'h': x['height'], 'seg': x.get('duration'), 'autor': x['user']['name'], 'autor_url': x['user']['url'],
            'pagina': x['url'], 'mini': x['image'], 'arquivos': [{'w': f['width'], 'h': f['height'], 'fps': f.get('fps'), 'link': f['link']} for f in arqs]}


def cmd_buscar(a):
    os.makedirs(a.out, exist_ok=True)
    q = urllib.parse.urlencode({'query': a.termo, 'per_page': min(a.n, 80), 'page': a.pagina, 'orientation': a.orientacao, 'locale': a.idioma})
    d = pede(f'{API}/v1/search?{q}' if a.tipo == 'foto' else f'{API}/videos/search?{q}')
    R = [resumo(x, a.tipo) for x in d.get('photos' if a.tipo == 'foto' else 'videos', [])]
    grava(f'{a.out}/busca-{a.tipo}.json', {'termo': a.termo, 'total': d.get('total_results'), 'resultados': R})
    if not R:
        print('nada encontrado para', repr(a.termo)); return
    from PIL import Image, ImageDraw
    cols, w, h = 5, 300, 420; rows = -(-len(R) // cols); S = Image.new('RGB', (cols * w, rows * h), (24, 24, 28)); dr = ImageDraw.Draw(S)
    for i, r in enumerate(R):
        try:
            im = Image.open(io.BytesIO(pede(r['mini'], bruto=True, api=False))).convert('RGB'); im.thumbnail((w - 8, h - 44))
            S.paste(im, ((i % cols) * w + (w - im.width) // 2, (i // cols) * h + 4))
        except SystemExit as e:
            print('miniatura', r['id'], 'nao veio:', e)
        dr.text(((i % cols) * w + 8, (i // cols) * h + h - 36), f"{r['id']}  {r['w']}x{r['h']}" + (f"  {r['seg']}s" if r.get('seg') else ''), fill=(255, 210, 90))
        print(f"{r['id']:>10}  {r['w']}x{r['h']}{'  ' + str(r['seg']) + 's' if r.get('seg') else ''}  {r['autor']}  {r.get('descricao', '')[:60]}")
    S.save(f'{a.out}/folha-{a.tipo}.jpg', quality=86)
    print(f"\n{len(R)} de {d.get('total_results')} resultados -> {a.out}/folha-{a.tipo}.jpg (os numeros sao os ids para o `baixar`)")


def cmd_baixar(a):
    os.makedirs(a.out, exist_ok=True)
    if a.tipo == 'foto':
        r = resumo(pede(f'{API}/v1/photos/{a.id}'), 'foto')
        url = r['original'] + '?auto=compress&cs=tinysrgb&h=2200'            # altura de sobra para o movimento de camera em 1080x1920
        arq = f"{a.nome or 'foto-' + str(a.id)}.jpg"
    else:
        r = resumo(pede(f'{API}/videos/videos/{a.id}'), 'video')
        F = sorted(r['arquivos'], key=lambda f: (f['h'] > 2160, abs(f['h'] - 1920)))   # o mais proximo de 1920 de altura, sem passar de 4K
        if not F: sys.exit('esse video nao tem arquivo mp4')
        url = F[0]['link']; arq = f"{a.nome or 'video-' + str(a.id)}.mp4"; r['baixado_em'] = f"{F[0]['w']}x{F[0]['h']}"
    dados = pede(url, bruto=True, api=False)
    open(f'{a.out}/{arq}', 'wb').write(dados)
    C = [c for c in le(f'{a.out}/creditos.json', []) if c['arquivo'] != arq]
    C.append({'arquivo': arq, 'id': r['id'], 'tipo': r['tipo'], 'autor': r['autor'], 'autor_url': r['autor_url'], 'pagina': r['pagina'],
              'origem': 'Pexels', 'licenca': 'Pexels License (https://www.pexels.com/license/)', 'baixado': datetime.date.today().isoformat()})
    grava(f'{a.out}/creditos.json', C)
    print(f"{a.out}/{arq}  ({len(dados) // 1024} KB)  autor: {r['autor']}  -> creditos.json")


def cmd_quadros(a):
    os.makedirs(a.out, exist_ok=True)
    vf = f'fps={a.fps},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(a.inicio)] + (['-t', str(a.dur)] if a.dur else []) + ['-i', a.video, '-vf', vf, '-q:v', '3', f'{a.out}/f%05d.jpg']
    subprocess.run(cmd, check=True)
    n = len([f for f in os.listdir(a.out) if f.startswith('f') and f.endswith('.jpg')])
    print(f"{n} quadros em {a.out}\nno cenas.js: {{ tipo: 'foto', seq: '{os.path.basename(os.path.normpath(a.out))}', quadros: {n}, fps: {a.fps}, ... }}")


def cmd_creditos(a):
    C = le(f'{a.pasta}/creditos.json', [])
    if not C: sys.exit('nenhum credito registrado nessa pasta')
    for c in C: print(f"{c['arquivo']:<28} {c['autor']}  {c['pagina']}")
    nomes = list(dict.fromkeys(c['autor'] for c in C))
    print('\nPara a legenda do post:\nImagens: ' + ', '.join(nomes) + ' / Pexels')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('buscar'); q.add_argument('termo'); q.add_argument('--tipo', choices=['foto', 'video'], default='foto'); q.add_argument('--n', type=int, default=15)
    q.add_argument('--pagina', type=int, default=1); q.add_argument('--orientacao', default='portrait', choices=['portrait', 'landscape', 'square']); q.add_argument('--idioma', default='pt-BR')
    q.add_argument('--out', required=True); q.set_defaults(f=cmd_buscar)
    q = s.add_parser('baixar'); q.add_argument('id', type=int); q.add_argument('--tipo', choices=['foto', 'video'], default='foto'); q.add_argument('--nome'); q.add_argument('--out', required=True); q.set_defaults(f=cmd_baixar)
    q = s.add_parser('quadros'); q.add_argument('video'); q.add_argument('--inicio', type=float, default=0); q.add_argument('--dur', type=float); q.add_argument('--fps', type=int, default=30)
    q.add_argument('--out', required=True); q.set_defaults(f=cmd_quadros)
    q = s.add_parser('creditos'); q.add_argument('pasta'); q.set_defaults(f=cmd_creditos)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
