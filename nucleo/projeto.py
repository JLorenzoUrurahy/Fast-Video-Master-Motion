#!/usr/bin/env python3
"""Organiza os videos por projeto e por assunto.

Cada video (ou par de videos em linguas diferentes) e uma pasta em projetos/AAAA-MM-DD_slug/ com um
projeto.json (tipo, assunto, estado, voz, entregas) e um textos.json por idioma. Midia pesada fica em
<projeto>/midia/, fora do git.

  python3 nucleo/projeto.py novo --tipo criativo --assunto HATI --titulo "Criativo institucional" --idiomas pt,en
  python3 nucleo/projeto.py lista [--assunto HATI] [--tipo palito] [--estado entregue]
  python3 nucleo/projeto.py estado 2026-11-15_hati-criativo-institucional narrado
  python3 nucleo/projeto.py registro          # reescreve registro/videos.md a partir dos projetos entregues
  python3 nucleo/projeto.py lei <id> 3 [--perfil joao]   # grava a lei escolhida para o video (docs/roteirizador.md)
  python3 nucleo/projeto.py leis [--perfil joao]         # sequencia de leis ja usadas e o que o ritmo pede agora
"""
import argparse, datetime, json, os, re, subprocess, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.join(RAIZ, 'projetos')
TIPOS = {'palito': 'Bonecos Palito', 'motion': 'Motion Stories', 'mapa': 'Histórias com Mapas', 'criativo': 'Criativos Comerciais'}
ESTADOS = ['roteiro', 'textos-aprovados', 'narrado', 'renderizado', 'entregue']
PERFIS = ['joao', 'hati']


def leis():
    return le(os.path.join(RAIZ, 'nucleo', 'leis.json'))


def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60]


def le(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def grava(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')


def todos():
    out = []
    for n in sorted(os.listdir(PROJ)):
        p = os.path.join(PROJ, n, 'projeto.json')
        if os.path.exists(p):
            d = le(p); d['_pasta'] = n; out.append(d)
    # dois projetos no mesmo dia: o campo opcional "ordem" (1, 2...) diz qual foi entregue primeiro
    out.sort(key=lambda d: (d.get('criado', ''), d.get('ordem', 0), d['_pasta']))
    return out


def cmd_novo(a):
    data = a.data or datetime.date.today().isoformat()
    pid = f"{data}_{slug(a.assunto + ' ' + a.titulo)}"; pasta = os.path.join(PROJ, pid)
    if os.path.exists(pasta): sys.exit(f'{pid} ja existe')
    idiomas = [x.strip() for x in a.idiomas.split(',') if x.strip()]
    os.makedirs(os.path.join(pasta, 'midia'))
    grava(os.path.join(pasta, 'projeto.json'), {
        'id': pid, 'titulo': a.titulo, 'tipo': a.tipo, 'modo': a.modo or '', 'assunto': a.assunto, 'idiomas': idiomas,
        'estado': 'roteiro', 'criado': data, 'formato': '9:16', 'perfil': a.perfil or '', 'lei': None, 'fontes': [], 'voz': {}, 'entregas': []})
    for l in idiomas:
        os.makedirs(os.path.join(pasta, l))
        subprocess.run([sys.executable, os.path.join(RAIZ, 'nucleo', 'textos.py'), 'novo', os.path.join(pasta, l, 'textos.json'),
                        '--titulo', f'{a.assunto} — {a.titulo}', '--idioma', l], check=True, stdout=subprocess.DEVNULL)
    print('projetos/' + pid)


def cmd_lista(a):
    L = [d for d in todos() if (not a.assunto or d['assunto'].lower() == a.assunto.lower())
         and (not a.tipo or d['tipo'] == a.tipo) and (not a.estado or d['estado'] == a.estado)]
    if not L: print('nenhum projeto'); return
    for d in L:
        print(f"{d['criado']}  {d['estado']:<17} {d['tipo']:<9} {d['assunto']:<14} {d['titulo']}  [{','.join(d['idiomas'])}]")
    print(f'\n{len(L)} projeto(s). Assuntos: ' + ', '.join(sorted({d["assunto"] for d in L})))


def cmd_estado(a):
    if a.novo not in ESTADOS: sys.exit('estado deve ser um de: ' + ', '.join(ESTADOS))
    p = os.path.join(PROJ, a.id, 'projeto.json'); d = le(p); d['estado'] = a.novo; grava(p, d)
    print(a.id, '->', a.novo)


def cmd_lei(a):
    x = next((l for l in leis()['leis'] if l['n'] == a.n), None)
    if not x: sys.exit('a lei vai de 1 a 11')
    p = os.path.join(PROJ, a.id, 'projeto.json'); d = le(p)
    d['lei'] = {'n': x['n'], 'nome': x['nome'], 'grupo': x['grupo']}
    if a.perfil: d['perfil'] = a.perfil
    grava(p, d); print(f"{a.id} -> Lei {x['n']} · {x['nome']} ({x['grupo']})")


def cmd_leis(a):
    C = leis(); ritmo = C['ritmo']
    for pf in ([a.perfil] if a.perfil else PERFIS):
        U = [d for d in todos() if d.get('perfil') == pf and d.get('lei')]
        print(f"\n{C['perfis'][pf]['nome']} — vale {C['perfis'][pf]['criterio']}")
        for d in U:
            print(f"  {d['criado']}  Lei {d['lei']['n']:>2} · {d['lei']['nome']:<38} {d['lei']['grupo']:<10} {d['titulo']}")
        ult = next((d['lei'] for d in reversed(U) if d['lei']['grupo'] in ritmo), None)
        nome = lambda g: ', '.join(str(l['n']) for l in C['leis'] if l['grupo'] == g)
        if not ult:
            print(f"  Nenhum vídeo com lei registrada. O ritmo começa em {ritmo[0]} (leis {nome(ritmo[0])}).")
            continue
        prox = ritmo[(ritmo.index(ult['grupo']) + 1) % len(ritmo)]
        print(f"  Último grupo: {ult['grupo']} (Lei {ult['n']}). O ritmo pede agora: {prox} (leis {nome(prox)}).")
        print(f"  Evitar em sequência: {ult['grupo']} (leis {nome(ult['grupo'])}), a não ser que o João queira repetir.")


def cmd_registro(a):
    L = ['# Registro de vídeos entregues', '',
         'Gerado por `python3 nucleo/projeto.py registro` a partir de `projetos/*/projeto.json`. Não editar à mão.', '',
         '| # | Data | Assunto | Vídeo | Tipo | Lei | Idioma | Duração | Voz |', '|---|---|---|---|---|---|---|---|---|']
    n = 0
    for d in todos():
        for e in d.get('entregas', []):
            n += 1
            L.append(f"| {n} | {e.get('data', d['criado'])} | {d['assunto']} | {d['titulo']} | {TIPOS[d['tipo']]}"
                     f"{' · ' + d['modo'] if d.get('modo') else ''} | {d['lei']['n'] if d.get('lei') else '—'} | {e.get('idioma', '')} | {e.get('duracao', '')} | {e.get('voz', '')} |")
    rod = [e for d in todos() for e in d.get('entregas', []) if e.get('rodizio')]
    L += ['', f"Vídeos no rodízio de vozes: {len(rod)}. Última voz do rodízio: **{rod[-1]['voz'] if rod else '—'}**."]
    open(os.path.join(RAIZ, 'registro', 'videos.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(n, 'entregas -> registro/videos.md')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('novo'); q.add_argument('--tipo', required=True, choices=sorted(TIPOS)); q.add_argument('--assunto', required=True)
    q.add_argument('--titulo', required=True); q.add_argument('--idiomas', default='pt'); q.add_argument('--modo'); q.add_argument('--data'); q.add_argument('--perfil', choices=PERFIS); q.set_defaults(f=cmd_novo)
    q = s.add_parser('lista'); q.add_argument('--assunto'); q.add_argument('--tipo'); q.add_argument('--estado'); q.set_defaults(f=cmd_lista)
    q = s.add_parser('estado'); q.add_argument('id'); q.add_argument('novo'); q.set_defaults(f=cmd_estado)
    q = s.add_parser('registro'); q.set_defaults(f=cmd_registro)
    q = s.add_parser('lei'); q.add_argument('id'); q.add_argument('n', type=int); q.add_argument('--perfil', choices=PERFIS); q.set_defaults(f=cmd_lei)
    q = s.add_parser('leis'); q.add_argument('--perfil', choices=PERFIS); q.set_defaults(f=cmd_leis)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
