#!/usr/bin/env python3
"""Aprovacao de textos: tudo que sera FALADO e ESCRITO num video passa por um textos.json antes de virar audio.

O arquivo guarda os blocos do video. Em cada bloco, `fala` e o que a narracao diz (escrita como deve
aparecer na legenda) e `tela` e a lista de textos que aparecem escritos na imagem. O dono do video pode
aprovar na integra ou editar qualquer trecho; so depois de aprovado o texto e exportado para narrar.

  python3 textos.py novo     textos.json --titulo "..." --idioma pt
  python3 textos.py folha    textos.json                  # folha de aprovacao (mostrar no chat)
  python3 textos.py editar   textos.json 3 fala "novo texto"
  python3 textos.py editar   textos.json gancho tela.1 "NOVO TEXTO DE TELA"
  python3 textos.py editar   textos.json 3 tela+ "linha a mais"     # tela-2 remove a 2a linha
  python3 textos.py aprovar  textos.json                  # registra "integra" ou "editado"
  python3 textos.py exportar textos.json --out PASTA      # roteiro.txt, trocas.json, textos.js

`trocas` resolve a diferenca entre o que se escreve e o que o TTS precisa ouvir:
  {"escrito": "HATI", "falado": "Hati"}  ->  o roteiro.txt leva "Hati", a legenda mostra "HATI".
"""
import argparse, datetime, json, os, re, sys

RITMO = {'pt': 2.4, 'en': 2.5, 'es': 2.5}        # palavras por segundo medidas nas narracoes do projeto


def le(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def grava(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def hoje():
    return datetime.date.today().isoformat()


def palavras(t):
    return len(re.findall(r"[\wÀ-ÿ'’-]+", t))


def acha(d, ref):
    """Bloco pelo numero (1, 2, 3...) ou pelo id."""
    if str(ref).isdigit() and 1 <= int(ref) <= len(d['blocos']):
        return int(ref) - 1
    for i, b in enumerate(d['blocos']):
        if b.get('id') == ref:
            return i
    sys.exit(f'bloco "{ref}" nao existe (ha {len(d["blocos"])} blocos)')


def cmd_novo(a):
    if os.path.exists(a.arquivo):
        sys.exit(f'{a.arquivo} ja existe')
    grava(a.arquivo, {
        'titulo': a.titulo, 'idioma': a.idioma, 'estado': 'rascunho', 'aprovacao': None, 'trocas': [],
        'blocos': [{'id': 'gancho', 'tom': '', 'fala': '', 'tela': []}], 'historico': []})
    print('criado', a.arquivo)


def folha(d):
    ritmo = d.get('ritmo') or RITMO.get(d.get('idioma', 'pt'), 2.4)     # "ritmo" no arquivo vale mais (tom sobrio ~1.9)
    tot = sum(palavras(b.get('fala', '')) for b in d['blocos'])
    est = d.get('estado', 'rascunho')
    L = [f"# Textos para aprovação — {d.get('titulo', '')} ({d.get('idioma', 'pt')})", '',
         f"Estado: **{est}**" + (f" ({d['aprovacao']['modo']}, {d['aprovacao']['data']})" if d.get('aprovacao') else ''),
         f"Duração estimada da fala: **~{round(tot / ritmo)} s** ({tot} palavras)", '']
    for i, b in enumerate(d['blocos'], 1):
        n = palavras(b.get('fala', ''))
        L.append(f"**{i} · {b.get('id', '')}** (~{max(1, round(n / ritmo))} s)")
        L.append(f"- Fala: {b.get('fala') or '—'}")
        tela = b.get('tela') or []
        if tela:
            L += [f"- Tela {k}: {t}" for k, t in enumerate(tela, 1)]
        else:
            L.append('- Tela: —')
        L.append('')
    if d.get('trocas'):
        L.append('Pronúncia (escrito → falado): ' + '; '.join(f"{t['escrito']} → {t['falado']}" for t in d['trocas']))
    return '\n'.join(L).rstrip() + '\n'


def cmd_folha(a):
    d = le(a.arquivo); s = folha(d)
    if a.md:
        open(a.md, 'w', encoding='utf-8').write(s)
    print(s)


def cmd_editar(a):
    d = le(a.arquivo); i = acha(d, a.bloco); b = d['blocos'][i]; campo = a.campo
    b.setdefault('tela', [])
    if campo in ('fala', 'tom', 'id'):
        antes = b.get(campo, ''); b[campo] = a.texto
    elif campo == 'tela+':
        antes = ''; b['tela'].append(a.texto)
    elif re.fullmatch(r'tela-\d+', campo):
        k = int(campo[5:]) - 1
        if not 0 <= k < len(b['tela']): sys.exit(f'o bloco {i + 1} nao tem a linha de tela {k + 1}')
        antes = b['tela'].pop(k); a.texto = ''
    elif re.fullmatch(r'tela\.\d+', campo):
        k = int(campo[5:]) - 1
        if not 0 <= k < len(b['tela']): sys.exit(f'o bloco {i + 1} nao tem a linha de tela {k + 1} (use tela+ para acrescentar)')
        antes = b['tela'][k]; b['tela'][k] = a.texto
    else:
        sys.exit('campo deve ser: fala, tom, id, tela.N, tela+ ou tela-N')
    d.setdefault('historico', []).append({'data': hoje(), 'bloco': b.get('id', i + 1), 'campo': campo, 'de': antes, 'para': a.texto})
    d['estado'] = 'rascunho'; d['aprovacao'] = None          # qualquer edicao pede nova aprovacao
    grava(a.arquivo, d)
    print(f'bloco {i + 1} ({b.get("id", "")}) · {campo} alterado. Estado voltou para rascunho.')


def cmd_aprovar(a):
    d = le(a.arquivo)
    vazios = [i + 1 for i, b in enumerate(d['blocos']) if not (b.get('fala') or b.get('tela'))]
    if vazios: sys.exit(f'blocos sem texto: {vazios}')
    d['estado'] = 'aprovado'
    d['aprovacao'] = {'modo': 'editado' if d.get('historico') else 'integra', 'data': hoje()}
    grava(a.arquivo, d)
    print(f"aprovado ({d['aprovacao']['modo']}) em {d['aprovacao']['data']}")


def cmd_exportar(a):
    d = le(a.arquivo)
    if d.get('estado') != 'aprovado' and not a.rascunho:
        sys.exit('textos ainda nao aprovados. Rode "aprovar" (ou use --rascunho para um teste).')
    os.makedirs(a.out, exist_ok=True)
    tr = d.get('trocas', [])
    def falado(t):
        for x in tr:
            t = re.sub(r'(?<![\wÀ-ÿ])' + re.escape(x['escrito']) + r'(?![\wÀ-ÿ])', x['falado'], t)
        return t
    linhas = []
    for b in d['blocos']:
        if not b.get('fala'): continue
        linhas.append((f"[{b['tom']}] " if b.get('tom') else '') + falado(b['fala']))
    open(f'{a.out}/roteiro.txt', 'w', encoding='utf-8').write('\n\n'.join(linhas) + '\n')
    # a mais longa primeiro: "seculo vinte e um" precisa ser trocada antes de "seculo vinte"
    grava(f'{a.out}/trocas.json', [{'de': x['falado'], 'para': x['escrito']} for x in sorted(tr, key=lambda x: -len(x['falado']))])
    tela = {b['id']: b.get('tela', []) for b in d['blocos']}
    open(f'{a.out}/textos.js', 'w', encoding='utf-8').write(
        '// gerado por nucleo/textos.py a partir do textos.json aprovado — nao editar aqui\nwindow.TEXTOS = '
        + json.dumps(tela, ensure_ascii=False, indent=1) + ';\n')
    print(f'{len(linhas)} blocos de fala -> {a.out}/roteiro.txt, trocas.json e textos.js')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('novo'); q.add_argument('arquivo'); q.add_argument('--titulo', default=''); q.add_argument('--idioma', default='pt'); q.set_defaults(f=cmd_novo)
    q = s.add_parser('folha'); q.add_argument('arquivo'); q.add_argument('--md'); q.set_defaults(f=cmd_folha)
    q = s.add_parser('editar'); q.add_argument('arquivo'); q.add_argument('bloco'); q.add_argument('campo'); q.add_argument('texto', nargs='?', default=''); q.set_defaults(f=cmd_editar)
    q = s.add_parser('aprovar'); q.add_argument('arquivo'); q.set_defaults(f=cmd_aprovar)
    q = s.add_parser('exportar'); q.add_argument('arquivo'); q.add_argument('--out', required=True); q.add_argument('--rascunho', action='store_true'); q.set_defaults(f=cmd_exportar)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
