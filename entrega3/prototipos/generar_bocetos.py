# -*- coding: utf-8 -*-
"""Genera los bocetos SVG/PNG de prototipos/ y el volcado pantallas.json que alimenta la documentación.
Uso:  python3 generar_bocetos.py        (requiere rsvg-convert para los PNG)
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bocetos_lib import Canvas
import pantallas_a, pantallas_b, pantallas_c

HERE = os.path.dirname(os.path.abspath(__file__))
REG = pantallas_a.REG + pantallas_b.REG + pantallas_c.REG

out = []
for p in REG:
    w, h = p["size"]
    c = Canvas(w, h)
    p["draw"](c)
    nums = sorted(set(c.marks))
    declared = sorted(e[0] for e in p["elementos"])
    if nums != declared:
        print(f"ATENCIÓN {p['id']}: marcas dibujadas {nums} != elementos {declared}")
    base = os.path.join(HERE, p["file"])
    with open(base + ".svg", "w", encoding="utf-8") as f:
        f.write(c.svg())
    subprocess.run(["rsvg-convert", "-f", "png", "-o", base + ".png", base + ".svg"], check=True)
    d = {k: v for k, v in p.items() if k != "draw"}
    out.append(d)
    print("ok", p["id"], p["file"])
with open(os.path.join(HERE, "pantallas.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
