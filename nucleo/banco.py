#!/usr/bin/env python3
"""Banco de imagens: busca e baixa fotos e videos de acervos abertos, guardando o credito e a licenca de cada um.

  python3 -I nucleo/banco.py buscar "drone night city" --tipo foto  --n 15 --out projetos/<id>/midia/banco
  python3 -I nucleo/banco.py buscar "drone flight"     --tipo video --n 10 --out projetos/<id>/midia/banco
  python3 -I nucleo/banco.py baixar 7 --tipo foto --nome ceu --out projetos/<id>/midia/banco     # 7 = numero na folha
  python3 -I nucleo/banco.py quadros projetos/<id>/midia/banco/voo.webm --inicio 2 --dur 4 --out TRABALHO/img/voo
  python3 -I nucleo/banco.py creditos projetos/<id>/midia/banco        # creditos para a tela e para a legenda do post

Fontes (--fonte; o padrao `auto` escolhe a melhor disponivel):
  openverse  fotos   sem chave  ~900 milhoes de imagens Creative Commons e de dominio publico (Flickr, Wikimedia...)
  commons    videos  sem chave  Wikimedia Commons (tambem aceita --tipo foto)
  pixabay    os dois  com chave  banco "de estoque", na variavel PIXABAY_API_KEY (auto usa quando a variavel existe)

`buscar` grava busca-<tipo>.json e uma folha numerada (folha-<tipo>.jpg) para escolher olhando.
`baixar` pega o item pelo numero da folha, grava o arquivo e acrescenta a entrada em creditos.json.
`quadros` transforma um trecho de video em quadros 1080x1920 para a cena `foto` do modo explainer (campo `seq`).

So entram licencas que deixam usar comercialmente e modificar: CC0, dominio publico, CC BY e a do Pixabay.
CC BY-SA so com --com-sa (obriga a licenciar o video do mesmo jeito: perguntar ao Joao antes).
A chave do Pixabay fica so no ambiente (variavel PIXABAY_API_KEY). Nunca em arquivo, nunca no chat.
Regras de uso e hosts que precisam estar liberados: docs/banco-de-imagens.md.
"""
import argparse, datetime, hashlib, html, io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

UA = 'FastVideoMaster/1.0 (video production tool)'
LIC = {'cc0': 'CC0', 'pdm': 'Domínio público', 'by': 'CC BY', 'by-sa': 'CC BY-SA'}


CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'), 'fastvideo-banco')


def consulta(url):
    """Pedido de busca com cache de 24 horas (exigencia do Pixabay; nos outros, poupa o limite diario).
    A chave nunca entra no nome nem no conteudo do arquivo de cache."""
    sem_chave = re.sub(r'([?&])key=[^&]*&?', r'\1', url); arq = os.path.join(CACHE, hashlib.sha1(sem_chave.encode()).hexdigest() + '.json')
    if os.path.exists(arq) and time.time() - os.path.getmtime(arq) < 24 * 3600:
        return json.load(open(arq, encoding='utf-8'))
    d = pede(url); os.makedirs(CACHE, exist_ok=True); json.dump(d, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
    return d


def pede(url, bruto=False, tentativas=3):
    for k in range(tentativas):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=180) as r:
                d = r.read()
            return d if bruto else json.loads(d)
        except urllib.error.HTTPError as e:
            host = urllib.parse.urlparse(url).netloc
            if e.code in (429, 502, 503, 504) and k + 1 < tentativas:
                time.sleep(4 + 6 * k); continue
            corpo = e.read()[:160].decode('utf-8', 'replace').replace('\n', ' ')
            if e.code == 429: sys.exit(f'429 em {host}: limite de pedidos atingido. Espere alguns minutos e tente de novo. {corpo}')
            if e.code in (400, 401, 403) and 'pixabay' in host: sys.exit(f'{e.code} em {host}: chave do Pixabay ausente ou invalida (variavel PIXABAY_API_KEY). {corpo}')
            sys.exit(f'{e.code} em {host}: {corpo}')
        except urllib.error.URLError as e:
            sys.exit(f'sem acesso a {urllib.parse.urlparse(url).netloc}: {e.reason} (host liberado na rede do ambiente?)')
        except json.JSONDecodeError:
            if k + 1 < tentativas: time.sleep(4 + 6 * k); continue
            sys.exit(f'resposta inesperada de {urllib.parse.urlparse(url).netloc}')


def le(p, padrao):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else padrao


def grava(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')


def limpo(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()


# ---------- fontes: cada uma devolve itens no mesmo formato ----------
def f_openverse(a):
    lic = 'cc0,pdm,by' + (',by-sa' if a.com_sa else ''); R = []; pag = a.pagina
    while len(R) < a.n and pag < a.pagina + 4:
        q = {'q': a.termo, 'license': lic, 'source': 'flickr,wikimedia', 'page_size': 20, 'page': pag, 'mature': 'false'}
        if a.orientacao != 'qualquer': q['aspect_ratio'] = 'tall' if a.orientacao == 'retrato' else 'wide'
        d = consulta('https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(q))
        for x in d.get('results', []):
            R.append({'fonte': 'Openverse', 'origem': {'flickr': 'Flickr', 'wikimedia': 'Wikimedia Commons'}.get(x.get('source'), x.get('source')), 'tipo': 'foto',
                      'id': x['id'], 'titulo': x.get('title') or '', 'autor': x.get('creator') or 'autor não informado', 'autor_url': x.get('creator_url') or '',
                      'pagina': x.get('foreign_landing_url') or '', 'licenca': f"{LIC.get(x['license'], x['license'].upper())} {x.get('license_version') or ''}".strip(),
                      'licenca_url': x.get('license_url') or '', 'w': x.get('width'), 'h': x.get('height'), 'mini': x.get('thumbnail'), 'arquivo': x['url']})
        if pag >= d.get('page_count', 1): break
        pag += 1
    return R[:a.n], d.get('result_count')


def aceita_commons(nome, com_sa):
    n = (nome or '').lower()
    if n.startswith('cc0') or 'public domain' in n or n in ('pd', 'pdm') or n.startswith('pd-'): return True
    if re.match(r'cc by-sa', n): return com_sa
    return bool(re.match(r'cc by \d', n))


def f_commons(a):
    video = a.tipo == 'video'; prop = 'videoinfo' if video else 'imageinfo'; p = 'vi' if video else 'ii'
    q = {'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': f"filetype:{'video' if video else 'bitmap'} {a.termo}", 'gsrnamespace': 6,
         'gsrlimit': min(50, a.n * 3), 'gsroffset': (a.pagina - 1) * a.n * 3, 'prop': prop, p + 'prop': 'url|size|mime|extmetadata' + ('|derivatives' if video else ''),
         p + 'urlwidth': 330, p + 'extmetadatafilter': 'LicenseShortName|Artist|LicenseUrl|ObjectName'}
    d = consulta('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(q)); R = []
    for pg in sorted(d.get('query', {}).get('pages', {}).values(), key=lambda x: x.get('index', 0)):
        v = (pg.get(prop) or [{}])[0]; m = v.get('extmetadata', {}); lic = limpo(m.get('LicenseShortName', {}).get('value'))
        if not v.get('url') or not aceita_commons(lic, a.com_sa): continue
        if a.orientacao == 'retrato' and not video and (v.get('height') or 0) < (v.get('width') or 0): continue
        arq = v['url'].split('?')[0]
        if video:      # prefere a versao transcodificada mais proxima de 1080 de altura (o original pode ser enorme)
            D = [x for x in v.get('derivatives', []) if 'webm' in x.get('type', '') and x.get('height')]
            if D: arq = min(D, key=lambda x: (x['height'] > 1200, abs(x['height'] - 1080)))['src'].split('?')[0]
        mini = (v.get('thumburl') or '').split('?')[0].replace('thumb.wikimedia.org/wikipedia', 'upload.wikimedia.org/wikipedia')
        R.append({'fonte': 'Wikimedia Commons', 'origem': 'Wikimedia Commons', 'tipo': a.tipo, 'id': pg.get('pageid'), 'titulo': re.sub(r'^File:|\.\w+$', '', pg.get('title', '')),
                  'autor': limpo(m.get('Artist', {}).get('value'))[:80] or 'autor não informado', 'autor_url': '', 'pagina': v.get('descriptionurl') or '',
                  'licenca': lic, 'licenca_url': m.get('LicenseUrl', {}).get('value', ''), 'w': v.get('width'), 'h': v.get('height'), 'seg': round(v['duration'], 1) if v.get('duration') else None,
                  'mini': mini, 'arquivo': arq})
    return R[:a.n], None


def f_pixabay(a):
    k = os.environ.get('PIXABAY_API_KEY')
    if not k: sys.exit('falta a chave do Pixabay: variavel PIXABAY_API_KEY no ambiente (docs/banco-de-imagens.md)')
    # documentacao: https://pixabay.com/api/docs/ (chave na chamada; cache de 24 h; nada de download em massa; baixar antes de usar)
    video = a.tipo == 'video'; querem = a.orientacao != 'qualquer'
    # video nao tem filtro de orientacao na API: pede mais resultados de uma vez e separa aqui
    q = {'key': k, 'q': a.termo[:100], 'lang': a.idioma[:2], 'per_page': max(3, min(a.n * 4 if video and querem else a.n, 200)), 'page': a.pagina, 'safesearch': 'true'}
    if not video:
        q['image_type'] = 'photo'
        if querem: q['orientation'] = 'vertical' if a.orientacao == 'retrato' else 'horizontal'
    d = consulta(('https://pixabay.com/api/videos/?' if video else 'https://pixabay.com/api/?') + urllib.parse.urlencode(q)); R = []
    for x in d.get('hits', []):
        base = {'fonte': 'Pixabay', 'origem': 'Pixabay', 'tipo': a.tipo, 'id': x['id'], 'titulo': x.get('tags', ''), 'autor': x.get('user', ''), 'autor_url': f"https://pixabay.com/users/{x.get('user', '')}-{x.get('user_id', '')}/",
                'pagina': x.get('pageURL', ''), 'licenca': 'Pixabay Content License', 'licenca_url': 'https://pixabay.com/service/license-summary/'}
        if a.tipo == 'foto':
            R.append({**base, 'w': x.get('imageWidth'), 'h': x.get('imageHeight'), 'mini': x.get('webformatURL'), 'arquivo': x.get('fullHDURL') or x.get('largeImageURL')})
        else:
            V = [v for v in x.get('videos', {}).values() if v.get('url') and v.get('height')]      # `large` pode vir vazio
            if not V: continue
            v = min(V, key=lambda v: abs(max(v['height'], v['width']) - 1920))                     # o lado maior mais perto de 1920
            R.append({**base, 'w': v['width'], 'h': v['height'], 'seg': x.get('duration'), 'mini': v.get('thumbnail'), 'arquivo': v['url']})
    if video and querem:      # os que tem a orientacao pedida vem primeiro; com --so-retrato, so eles
        certo = lambda r: (r['h'] > r['w']) == (a.orientacao == 'retrato')
        R = [r for r in R if certo(r)] + ([] if a.so_retrato else [r for r in R if not certo(r)])
    return R[:a.n], d.get('totalHits')


FONTES = {'openverse': f_openverse, 'commons': f_commons, 'pixabay': f_pixabay}


def cmd_buscar(a):
    os.makedirs(a.out, exist_ok=True)
    fonte = a.fonte if a.fonte != 'auto' else 'pixabay' if os.environ.get('PIXABAY_API_KEY') else 'commons' if a.tipo == 'video' else 'openverse'
    if fonte == 'openverse' and a.tipo == 'video': sys.exit('o Openverse nao tem video: use --fonte commons ou --fonte pixabay')
    R, total = FONTES[fonte](a)
    for i, r in enumerate(R, 1): r['n'] = i
    grava(f'{a.out}/busca-{a.tipo}.json', {'termo': a.termo, 'fonte': fonte, 'total': total, 'resultados': R})
    if not R:
        print(f'nada encontrado em {fonte} para {a.termo!r} com licenca que sirva (tente em ingles, ou outra --fonte)'); return
    from PIL import Image, ImageDraw
    cols, w, h = 5, 300, 430; rows = -(-len(R) // cols); S = Image.new('RGB', (cols * w, rows * h), (24, 24, 28)); dr = ImageDraw.Draw(S)
    for i, r in enumerate(R):
        x0, y0 = (i % cols) * w, (i // cols) * h
        try:
            im = Image.open(io.BytesIO(pede(r['mini'], bruto=True, tentativas=2))).convert('RGB'); im.thumbnail((w - 8, h - 62))
            S.paste(im, (x0 + (w - im.width) // 2, y0 + 4))
        except (SystemExit, Exception) as e:
            dr.text((x0 + 10, y0 + 150), 'sem miniatura', fill=(160, 160, 170))
        dr.text((x0 + 8, y0 + h - 54), f"{r['n']}", fill=(255, 210, 90))
        dr.text((x0 + 34, y0 + h - 54), f"{r['w']}x{r['h']}" + (f"  {r['seg']}s" if r.get('seg') else '') + f"  {r['licenca']}", fill=(235, 235, 240))
        dr.text((x0 + 8, y0 + h - 36), f"{r['autor'][:26]} · {r['origem']}", fill=(170, 175, 190))
        print(f"{r['n']:>3}  {r['w']}x{r['h']}{'  ' + str(r['seg']) + 's' if r.get('seg') else ''}  {r['licenca']:<16} {r['autor'][:24]:<24} {r['titulo'][:50]}")
    S.save(f'{a.out}/folha-{a.tipo}.jpg', quality=86)
    print(f"\n{len(R)} resultados de {fonte}" + (f" (de {total})" if total else '') + f" -> {a.out}/folha-{a.tipo}.jpg  (o numero amarelo e o que vai no `baixar`)")


def cmd_baixar(a):
    B = le(f'{a.out}/busca-{a.tipo}.json', None)
    if not B: sys.exit(f'faca antes o `buscar --tipo {a.tipo}` nessa mesma pasta')
    r = next((x for x in B['resultados'] if x['n'] == a.n), None)
    if not r: sys.exit(f"a ultima busca de {a.tipo} tem {len(B['resultados'])} itens")
    if r['fonte'] == 'Pixabay' and time.time() - os.path.getmtime(f'{a.out}/busca-{a.tipo}.json') > 23 * 3600:
        sys.exit('os enderecos do Pixabay valem 24 horas: refaca o `buscar` e baixe em seguida')
    dados = pede(r['arquivo'], bruto=True)
    if a.tipo == 'foto':
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(dados))).convert('RGB')
        if im.height > 2600 or im.width > 3200: im.thumbnail((3200, 2600))        # original gigante: reduz, mantendo sobra para a camera
        arq = f"{a.nome or 'foto-' + str(a.n)}.jpg"; im.save(f'{a.out}/{arq}', quality=92); r['baixado_em'] = f'{im.width}x{im.height}'
    else:
        arq = f"{a.nome or 'video-' + str(a.n)}{os.path.splitext(urllib.parse.urlparse(r['arquivo']).path)[1] or '.mp4'}"; open(f'{a.out}/{arq}', 'wb').write(dados)
    C = [c for c in le(f'{a.out}/creditos.json', []) if c['arquivo'] != arq]
    C.append({'arquivo': arq, **{k: r.get(k) for k in ('tipo', 'titulo', 'autor', 'autor_url', 'pagina', 'origem', 'fonte', 'licenca', 'licenca_url', 'id')}, 'baixado': datetime.date.today().isoformat()})
    grava(f'{a.out}/creditos.json', C)
    print(f"{a.out}/{arq}  ({len(dados) // 1024} KB{', ' + r['baixado_em'] if r.get('baixado_em') else ''})  {r['autor']} · {r['licenca']} · {r['origem']}  -> creditos.json")
    if r.get('w') and max(r['w'], r['h']) < 1500 and a.tipo == 'foto': print('aviso: imagem pequena para tela cheia; fica melhor em cartao, moldura (cena destaque) ou fundo escurecido')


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
    print('Na tela (campo `credito` da cena):')
    for c in C: print(f"  {c['arquivo']:<22} {'Vídeo' if c['tipo'] == 'video' else 'Foto'}: {c['autor']} · {c['licenca']}")
    print('\nNa legenda do post:')
    L = [f"“{c['titulo'] or c['arquivo']}”, de {c['autor']} ({c['licenca']}, via {c['origem']})" if not c['licenca'].startswith('Pixabay') else f"{c['autor']} / Pixabay" for c in C]
    print('Imagens: ' + '; '.join(dict.fromkeys(L)) + '.')
    print('\nPaginas de origem (guardar):'); [print(' ', c['pagina']) for c in C]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('buscar'); q.add_argument('termo'); q.add_argument('--tipo', choices=['foto', 'video'], default='foto'); q.add_argument('--fonte', choices=['auto'] + sorted(FONTES), default='auto')
    q.add_argument('--n', type=int, default=15); q.add_argument('--pagina', type=int, default=1); q.add_argument('--orientacao', default='retrato', choices=['retrato', 'paisagem', 'qualquer'])
    q.add_argument('--idioma', default='pt'); q.add_argument('--com-sa', action='store_true'); q.add_argument('--so-retrato', action='store_true'); q.add_argument('--out', required=True); q.set_defaults(f=cmd_buscar)
    q = s.add_parser('baixar'); q.add_argument('n', type=int); q.add_argument('--tipo', choices=['foto', 'video'], default='foto'); q.add_argument('--nome'); q.add_argument('--out', required=True); q.set_defaults(f=cmd_baixar)
    q = s.add_parser('quadros'); q.add_argument('video'); q.add_argument('--inicio', type=float, default=0); q.add_argument('--dur', type=float); q.add_argument('--fps', type=int, default=30)
    q.add_argument('--out', required=True); q.set_defaults(f=cmd_quadros)
    q = s.add_parser('creditos'); q.add_argument('pasta'); q.set_defaults(f=cmd_creditos)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
