#!/usr/bin/env python3
"""Acrescenta ao legenda.ass os selos do alto (NA TELA / NO TATAME), nos tempos das metades
de cada contraste. Uso: python3 selos.py legenda.ass"""
import sys
P = sys.argv[1]; s = open(P).read()
est = ("Style: SeloT,Montserrat Thin Black,58,&H00FFFFFF,&H00FFFFFF,&H00594A3D,&H00594A3D,1,0,0,0,100,100,2,0,3,18,0,8,60,60,170,1\n"
       "Style: SeloM,Montserrat Thin Black,58,&H00101010,&H00101010,&H001FC4F7,&H001FC4F7,1,0,0,0,100,100,2,0,3,18,0,8,60,60,170,1\n")
i = s.index("[Events]"); s = s[:i].rstrip("\n") + "\n" + est + "\n" + s[i:]
def t(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
selos = [(25.76, 29.0, 'T'), (29.0, 31.84, 'M'), (31.84, 34.48, 'T'), (34.48, 37.12, 'M'),
         (37.12, 40.16, 'T'), (40.16, 43.16, 'M'), (43.16, 45.96, 'T'), (45.96, 48.8, 'M')]
if not s.endswith("\n"): s += "\n"
for a, b, k in selos:
    s += f"Dialogue: 1,{t(a + 0.04)},{t(b)},Selo{k},0,0,0,,{'NA TELA' if k == 'T' else 'NO TATAME'}\n"
open(P, "w").write(s); print(len(selos), "selos")
