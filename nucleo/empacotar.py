#!/usr/bin/env python3
"""Empacota a skill fastvideo-master num arquivo .skill, com o kit inteiro dentro.

  python3 nucleo/empacotar.py [--out PASTA]     # grava PASTA/fastvideo-master.skill (padrao: entregas/)

O arquivo e um zip com a pasta fastvideo-master/: o SKILL.md do repositorio mais docs/, nucleo/ e tipos/,
no mesmo desenho de pastas daqui, para os caminhos citados na skill e nos docs continuarem valendo.
Projetos, registro, midia e o painel nao entram: sao do repositorio, nao da skill.
"""
import argparse, os, sys, zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORA = ('__pycache__', '.DS_Store', 'node_modules', 'frames', 'prev')
EXT_FORA = ('.pyc', '.mp4', '.mp3', '.wav', '.log')

def arquivos():
    yield os.path.join(RAIZ, '.claude', 'skills', 'fastvideo-master', 'SKILL.md'), 'SKILL.md'
    for pasta in ('docs', 'nucleo', 'tipos'):
        for d, sub, fs in os.walk(os.path.join(RAIZ, pasta)):
            sub[:] = [x for x in sub if x not in FORA]
            for f in sorted(fs):
                if f in FORA or f.endswith(EXT_FORA): continue
                p = os.path.join(d, f); yield p, os.path.relpath(p, RAIZ)

def main():
    a = argparse.ArgumentParser(); a.add_argument('--out', default=os.path.join(RAIZ, 'entregas')); a = a.parse_args()
    cab = open(os.path.join(RAIZ, '.claude', 'skills', 'fastvideo-master', 'SKILL.md'), encoding='utf-8').read().split('---')[1]
    desc = [l for l in cab.splitlines() if l.startswith('description:')][0][len('description:'):].strip()
    if len(desc) > 1024 or '<' in desc or '>' in desc: sys.exit(f'descricao invalida para skill ({len(desc)} caracteres; limite 1024, sem < ou >)')
    os.makedirs(a.out, exist_ok=True); dst = os.path.join(a.out, 'fastvideo-master.skill'); n = tam = 0
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
        for p, rel in arquivos():
            z.write(p, os.path.join('fastvideo-master', rel)); n += 1; tam += os.path.getsize(p)
    print(f'{n} arquivos, {tam / 1e6:.1f} MB -> {dst} ({os.path.getsize(dst) / 1e6:.2f} MB)')

if __name__ == '__main__':
    main()
