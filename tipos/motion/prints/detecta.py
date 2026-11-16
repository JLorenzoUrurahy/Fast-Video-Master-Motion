"""Acha, em cada print anotado, a faixa de cabecalho, a faixa de legenda e as caixas ciano numeradas."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

def componentes(mask):
    """Componentes conexos (4-viz) por varredura de linhas; devolve lista de (n, x0,y0,x1,y1)."""
    h, w = mask.shape
    rot = np.zeros((h, w), dtype=np.int32)
    pai = [0]
    def acha(a):
        while pai[a] != a:
            pai[a] = pai[pai[a]]; a = pai[a]
        return a
    prox = 1
    for y in range(h):
        linha = mask[y]
        xs = np.flatnonzero(linha)
        if xs.size == 0: continue
        # corridas
        quebras = np.flatnonzero(np.diff(xs) > 1)
        ini = np.concatenate(([xs[0]], xs[quebras + 1])); fim = np.concatenate((xs[quebras], [xs[-1]]))
        for a, b in zip(ini, fim):
            r = 0
            if y > 0:
                acima = rot[y - 1, a:b + 1]
                ids = np.unique(acima[acima > 0])
                if ids.size:
                    raizes = sorted({acha(int(i)) for i in ids})
                    r = raizes[0]
                    for o in raizes[1:]: pai[o] = r
            if r == 0:
                r = prox; pai.append(prox); prox += 1
            rot[y, a:b + 1] = r
    caixas = {}
    ys, xs = np.nonzero(rot)
    for y, x in zip(ys, xs):
        r = acha(int(rot[y, x]))
        c = caixas.get(r)
        if c is None: caixas[r] = [1, x, y, x, y]
        else:
            c[0] += 1
            if x < c[1]: c[1] = x
            if y < c[2]: c[2] = y
            if x > c[3]: c[3] = x
            if y > c[4]: c[4] = y
    return [tuple(int(v) for v in c) for c in caixas.values()]

def analisa(caminho, debug):
    im = Image.open(caminho).convert("RGB"); a = np.asarray(im).astype(np.int16)
    h, w, _ = a.shape
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    ciano = (R < 110) & (G > 185) & (B > 195) & (np.abs(G - B) < 60)
    # linhas ciano de ponta a ponta = divisorias do cabecalho e da legenda
    frac = ciano.mean(axis=1)
    linhas = np.flatnonzero(frac > 0.75)
    grupos = []
    for y in linhas:
        if grupos and y - grupos[-1][1] <= 3: grupos[-1][1] = int(y)
        else: grupos.append([int(y), int(y)])
    topo = grupos[0][1] + 1 if grupos else 0
    base = grupos[-1][0] if len(grupos) > 1 else h
    m = ciano.copy(); m[:topo] = False; m[base:] = False
    cs = componentes(m)
    caixas = []
    for n, x0, y0, x1, y1 in cs:
        bw, bh = x1 - x0 + 1, y1 - y0 + 1
        if bw < 120 or bh < 55: continue
        if n / (bw * bh) > 0.30: continue          # botao cheio, nao e moldura
        caixas.append([x0, y0, x1, y1])
    caixas.sort(key=lambda c: (c[1], c[0]))
    d = ImageDraw.Draw(im)
    d.line([(0, topo), (w, topo)], fill=(255, 0, 255), width=3); d.line([(0, base), (w, base)], fill=(255, 0, 255), width=3)
    for i, (x0, y0, x1, y1) in enumerate(caixas):
        d.rectangle([x0, y0, x1, y1], outline=(255, 60, 60), width=4); d.text((x1 - 40, y0 + 6), str(i + 1), fill=(255, 255, 0))
    im.save(debug)
    return {"w": w, "h": h, "topo": int(topo), "base": int(base), "caixas": caixas}

if __name__ == "__main__":
    pasta, saida = Path(sys.argv[1]), Path(sys.argv[2]); saida.mkdir(exist_ok=True)
    res = {}
    for nome in sys.argv[3:]:
        res[nome] = analisa(pasta / nome, saida / ("dbg-" + nome.replace(".jpg", ".png")))
        r = res[nome]; print(nome, f"{r['w']}x{r['h']}", "topo", r["topo"], "base", r["base"], "caixas", len(r["caixas"]), r["caixas"])
    (saida / "caixas.json").write_text(json.dumps(res, indent=1))
