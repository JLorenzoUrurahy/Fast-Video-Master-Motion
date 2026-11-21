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
  python3 textos.py checar   textos.json [--alvo 60]      # a lei escolhida e a mecanica de retencao (docs/roteirizador.md)
  python3 textos.py gancho   textos.json 2                # poe o gancho alternativo 2 no bloco 1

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
    L1 = lei_do(d)
    if L1:
        rz = (d['roteirizador'].get('lei') or {}).get('porque')
        L.insert(2, f"Lei: **{L1['n']} · {L1['nome']}** ({L1['grupo']})" + (f" — {rz}" if rz else ''))
    if d.get('ganchos'):
        em_uso = (d['blocos'][0].get('fala') or '').strip()
        L.append('**Ganchos (aberturas para escolher)**')
        for k, g in enumerate(d['ganchos'], 1):
            L.append(f"- {k} · {g.get('tipo', '')}{' · em uso' if g.get('fala', '').strip() == em_uso else ''}: {g.get('fala', '')}"
                     + (f" | Tela: {g['tela']}" if g.get('tela') else '') + (f" ({g['porque']})" if g.get('porque') else ''))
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


# ---------- roteirizador (docs/roteirizador.md) ----------
# As 11 leis sao do Joao e ficam em nucleo/leis.json: escolhe-se UMA por video, antes de escrever.
# A mecanica abaixo vale para qualquer lei; DISPENSA diz o que cada lei deixa de exigir.
MEC = ['Gancho em 3 segundos', 'Gancho duplo', 'Uma ideia por vídeo', 'Promessa logo depois do gancho', 'Laço aberto',
       'Concreto ganha de abstrato', 'Frase de fala', 'Re-gancho a cada 8 a 10 segundos', 'Contraste',
       'Entrega o que prometeu', 'Fecho que pede resposta']
DISPENSA = {2: {2, 4, 5, 9}, 4: {9}, 6: {9}, 7: {9}, 9: {5, 9}, 10: {5}, 11: {5, 9}}


def leis():
    return le(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leis.json'))


def lei_do(d):
    """A lei escolhida no roteiro (roteirizador.lei.n), como registro de leis.json, ou None."""
    n = ((d.get('roteirizador') or {}).get('lei') or {}).get('n')
    return next((x for x in leis()['leis'] if x['n'] == n), None)
SAUDACAO = re.compile(r"^\W*(oi|olá|ola|fala|e aí|eai|bom dia|boa tarde|boa noite|hoje eu|hoje vou|hoje vamos|neste vídeo|nesse vídeo|"
                      r"meu nome|você sabia|voce sabia|hi|hello|hey|in this video|today i|did you know)\b", re.I)
PEDIDO = re.compile(r"\b(coment\w*|salv\w+|compartilh\w+|mand[ae]\w*|envi[ae]\w*|marc[ao]\w*|segu[ei]\w*|me cont[ae]\w*|me diz\w*|responde\w*|"
                    r"fale|agende|acesse|chame|peça|comment|save|share|send|follow|tell me|book|contact)\b", re.I)
VIRADA = re.compile(r"\b(mas|só que|porém|acontece que|até que|o problema|o detalhe|na verdade|but|except|until|turns out|actually)\b", re.I)
NUMERO = re.compile(r"\d|\b(um|uma|dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|vinte|trinta|quarenta|cinquenta|cem|"
                    r"mil|milh\w+|bilh\w+|metade|dobro|one|two|three|four|five|ten|hundred|thousand|million|billion)\b", re.I)


def frases(t):
    return [x.strip() for x in re.findall(r"[^.!?…]+[.!?…]*", t or '') if palavras(x)]


def norm(t):
    return ' '.join(re.findall(r"[\wÀ-ÿ]+", (t or '').lower()))


def checagem(d, alvo=None):
    """Lista de {n, lei, ok, nota}. ok: True (cumpre), False (aviso) ou None (conferir a mao)."""
    ritmo = d.get('ritmo') or RITMO.get(d.get('idioma', 'pt'), 2.4)
    B = [b for b in d['blocos'] if b.get('fala')]
    R, rot = [], d.get('roteirizador') or {}
    lei = lei_do(d); fora = DISPENSA.get(lei['n'], set()) if lei else set()
    def r(n, ok, nota):
        if n in fora: ok, nota = None, f'não se exige na Lei {lei["n"]}'
        R.append({'n': n, 'lei': MEC[n - 1], 'ok': ok, 'nota': nota})
    if not B:
        return [{'n': 0, 'lei': 'Roteiro', 'ok': False, 'nota': 'nenhum bloco tem fala'}]
    seg = lambda t: palavras(t) / ritmo
    g = B[0]; f1 = frases(g['fala'])[0]; n1 = palavras(f1)
    if SAUDACAO.search(f1): r(1, False, f'abre com saudação ou fórmula gasta: "{f1}"')
    else: r(1, n1 <= 10, f'primeira frase com {n1} palavras (~{seg(f1):.0f} s)' + ('' if n1 <= 10 else '; o limite é 10'))
    tela = (g.get('tela') or [''])[0]
    if not tela: r(2, False, 'o bloco do gancho não tem texto de tela')
    elif norm(tela) == norm(f1) or norm(tela) == norm(g['fala']): r(2, False, 'o texto de tela repete a fala; ele deve somar, não repetir')
    else: r(2, palavras(tela) <= 6, f'tela do gancho: "{tela}" ({palavras(tela)} palavras' + (')' if palavras(tela) <= 6 else '; o limite é 6)'))
    r(3, None, rot.get('ideia') or 'escreva a ideia do vídeo em uma frase e confira se todo bloco serve a ela')
    ate2 = sum(seg(b['fala']) for b in B[:2])
    r(4, None if ate2 <= 8 else False, f'os dois primeiros blocos somam ~{ate2:.0f} s' + ('' if ate2 <= 8 else '; a promessa deve caber em 8 s')
      + (f'. Promessa: {rot["promessa"]}' if rot.get('promessa') else '. Confira se a promessa está dita'))
    q = any('?' in b['fala'] for b in B[:3])
    r(5, True if (q or rot.get('laco')) else False, (rot.get('laco') or 'há pergunta aberta nos três primeiros blocos') if (q or rot.get('laco'))
      else 'nenhuma pergunta aberta nos três primeiros blocos')
    conc = any(NUMERO.search(b['fala']) or re.search(r"(?<=[a-zà-ÿ,] )[A-ZÀ-Ý][\wÀ-ÿ]+", b['fala']) for b in B[:3])
    r(6, conc, 'há número ou nome próprio logo no começo' if conc else 'os três primeiros blocos não trazem número, nome nem lugar')
    longas = [(i + 1, palavras(f)) for i, b in enumerate(B) for f in frases(b['fala']) if palavras(f) > 20]
    r(7, not longas, 'nenhuma frase passa de 20 palavras' if not longas else 'frases longas: ' + ', '.join(f'bloco {i} ({n} palavras)' for i, n in longas))
    lentos = [(i + 1, seg(b['fala'])) for i, b in enumerate(B) if seg(b['fala']) > 12]
    r(8, not lentos, f'{len(B)} blocos, o maior com ~{max(seg(b["fala"]) for b in B):.0f} s' if not lentos
      else 'blocos com mais de 12 s sem troca de cena: ' + ', '.join(f'{i} (~{s:.0f} s)' for i, s in lentos))
    v = sum(len(VIRADA.findall(b['fala'])) for b in B)
    r(9, v > 0, (rot.get('virada') or f'{v} virada(s) no texto ("mas", "só que"…)') if v else 'nenhum "mas": falta o contraste que muda a leitura')
    r(10, None, 'confira se a resposta do gancho aparece no roteiro e se ela é verdadeira')
    u = B[-1]['fala']; fecha = '?' in u or bool(PEDIDO.search(u))
    r(11, fecha, 'o último bloco termina com pergunta ou pedido' if fecha else 'o último bloco não pergunta nem pede nada a quem assiste')
    # o que a lei escolhida pede e da para contar
    if lei:
        nf = sum(len(frases(b['fala'])) for b in B); nq = sum(b['fala'].count('?') for b in B); n = lei['n']
        pede = {2: (nf <= 4, f'{nf} frases; a lei pede três, densas e citáveis'),
                4: (nq >= 3, f'{nq} pergunta(s); a lei pede três perguntas e um veredito'),
                7: (len(B) >= 5, f'{len(B)} blocos; a lei pede abertura, três níveis e fecho'),
                9: (len(B) >= 6, f'{len(B)} blocos; a lei pede cinco frases-espelho, uma por bloco, mais o fecho')}.get(n)
        R.insert(0, {'n': 0, 'lei': f'Lei {n} · {lei["nome"]} ({lei["grupo"]})', 'ok': pede[0] if pede else None,
                     'nota': pede[1] if pede else (rot.get('lei') or {}).get('porque') or 'confira se o roteiro tem a forma da lei'})
    else:
        R.insert(0, {'n': 0, 'lei': 'Lei', 'ok': False, 'nota': 'nenhuma lei escolhida (roteirizador.lei): a técnica vem antes do texto'})
    if alvo:
        tot = sum(seg(b['fala']) for b in B)
        R.append({'n': 0, 'lei': 'Duração', 'ok': abs(tot - alvo) <= max(5, alvo * .15), 'nota': f'~{tot:.0f} s de fala para um alvo de {alvo:.0f} s'})
    return R


def cmd_checar(a):
    d = le(a.arquivo); R = checagem(d, a.alvo)
    if a.json:
        print(json.dumps(R, ensure_ascii=False, indent=1)); return
    marca = {True: '✓', False: '⚠', None: '·'}
    print(f"# Checagem do roteiro — {d.get('titulo', '')} ({d.get('idioma', 'pt')})\n")
    for x in R:
        print(f"{marca[x['ok']]} {str(x['n']) + ' · ' if x['n'] else ''}{x['lei']} — {x['nota']}")
    av = sum(1 for x in R if x['ok'] is False); mao = sum(1 for x in R if x['ok'] is None)
    print(f"\n{av} aviso(s), {mao} para conferir à mão. Aviso não trava: corrija ou explique ao João.")
    if not d.get('ganchos'):
        print('Faltam os ganchos alternativos (campo "ganchos"): o roteirizador entrega três.')


def cmd_gancho(a):
    d = le(a.arquivo); G = d.get('ganchos') or []
    if not 1 <= a.n <= len(G): sys.exit(f'há {len(G)} gancho(s) no arquivo')
    g = G[a.n - 1]; b = d['blocos'][0]; b.setdefault('tela', [])
    antes = b.get('fala', ''); b['fala'] = g['fala']
    if g.get('tela'):
        if b['tela']: b['tela'][0] = g['tela']
        else: b['tela'].append(g['tela'])
    d.setdefault('historico', []).append({'data': hoje(), 'bloco': b.get('id', 1), 'campo': 'gancho', 'de': antes, 'para': g['fala']})
    d['estado'] = 'rascunho'; d['aprovacao'] = None
    grava(a.arquivo, d)
    print(f'gancho {a.n} ({g.get("tipo", "")}) no bloco 1. Estado voltou para rascunho.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('novo'); q.add_argument('arquivo'); q.add_argument('--titulo', default=''); q.add_argument('--idioma', default='pt'); q.set_defaults(f=cmd_novo)
    q = s.add_parser('folha'); q.add_argument('arquivo'); q.add_argument('--md'); q.set_defaults(f=cmd_folha)
    q = s.add_parser('editar'); q.add_argument('arquivo'); q.add_argument('bloco'); q.add_argument('campo'); q.add_argument('texto', nargs='?', default=''); q.set_defaults(f=cmd_editar)
    q = s.add_parser('aprovar'); q.add_argument('arquivo'); q.set_defaults(f=cmd_aprovar)
    q = s.add_parser('exportar'); q.add_argument('arquivo'); q.add_argument('--out', required=True); q.add_argument('--rascunho', action='store_true'); q.set_defaults(f=cmd_exportar)
    q = s.add_parser('checar'); q.add_argument('arquivo'); q.add_argument('--alvo', type=float); q.add_argument('--json', action='store_true'); q.set_defaults(f=cmd_checar)
    q = s.add_parser('gancho'); q.add_argument('arquivo'); q.add_argument('n', type=int); q.set_defaults(f=cmd_gancho)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
