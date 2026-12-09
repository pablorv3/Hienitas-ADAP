# -*- coding: utf-8 -*-
"""Genera, a partir de una especificación única, el .puml (fuente oficial) y un export PNG/SVG vía Mermaid equivalente."""
import re, os, subprocess, json, sys
ROOT = "/home/claude/Entrega3"
SRC = f"{ROOT}/sources"; OUT = f"{ROOT}/diagrams"; MMD = f"{ROOT}/_build/mmd"
for d in (SRC, OUT, MMD):
    os.makedirs(d, exist_ok=True)

def mm_type(t):
    return t.replace("<", "~").replace(">", "~")

def parse_member(m):
    m = m.strip()
    mt = re.match(r"^([+\-#])\s*(\w+)\((.*?)\)\s*(?::\s*(.+))?$", m)
    if mt:
        vis, name, args, ret = mt.groups()
        a_pl = args; a_mm = []
        for a in [x.strip() for x in args.split(",") if x.strip()]:
            n, _, t = a.partition(":")
            a_mm.append(f"{mm_type(t.strip())} {n.strip()}")
        pl = f"{vis} {name}({a_pl})" + (f" : {ret}" if ret else "")
        mmm = f"{vis}{name}({', '.join(a_mm)})" + (f" {mm_type(ret)}" if ret else "")
        return pl, mmm
    ma = re.match(r"^([+\-#])\s*(\w+)\s*:\s*(.+)$", m)
    if ma:
        vis, name, t = ma.groups()
        return f"{vis} {name} : {t}", f"{vis}{mm_type(t)} {name}"
    return m, m

STEREO = {"interface": "interface", "abstract": "abstract"}
PL_REL = {"impl": "..|>", "ext": "--|>", "agg": "o--", "comp": "*--", "assoc": "-->", "dep": "..>"}
MM_REL = {"impl": "..|>", "ext": "--|>", "agg": "o--", "comp": "*--", "assoc": "-->", "dep": "..>"}

def class_diagram(name, title, classes, rels, direction="TB", notes=None):
    """classes: list of (id, kind, stereo, members) ; kind in class|interface|abstract|enum"""
    pl = [f"@startuml {name}", "skinparam classAttributeIconSize 0", "hide empty members",
          f"title {title}", "left to right direction" if direction == "LR" else "top to bottom direction"]
    mm = ["---", "config:", "  theme: neutral", "---", "classDiagram", f"  direction {direction}"]
    for cid, kind, stereo, members in classes:
        head = {"class": "class", "interface": "interface", "abstract": "abstract class", "enum": "enum"}[kind]
        st = f" <<{stereo}>>" if stereo else ""
        pl.append(f"{head} {cid}{st} " + "{")
        mm.append(f"  class {cid} {{")
        if stereo:
            mm.append(f"    <<{stereo}>>")
        for m in members:
            p, q = parse_member(m)
            pl.append("  " + p); mm.append("    " + q)
        pl.append("}"); mm.append("  }")
    for a, k, b, lab in rels:
        l = f" : {lab}" if lab else ""
        if k in ("impl", "ext"):
            # a es hijo, b es padre
            pl.append(f"{a} {PL_REL[k]} {b}{l}")
            mm.append(f"  {a} {MM_REL[k]} {b}{l}")
        else:
            pl.append(f"{a} {PL_REL[k]} {b}{l}")
            mm.append(f"  {a} {MM_REL[k]} {b}{l}")
    for tgt, txt in (notes or []):
        pl.append(f'note right of {tgt}\n  {txt}\nend note')
    pl.append("@enduml")
    return "\n".join(pl), "\n".join(mm)

def seq_diagram(name, title, parts, msgs):
    """parts: [(id, label)] ; msgs: ('call'|'ret'|'note'|'alt'|'else'|'end', from, to, text)"""
    pl = [f"@startuml {name}", f"title {title}", "autonumber"]
    mm = ["---", "config:", "  theme: neutral", "---", "sequenceDiagram", "  autonumber"]
    for i, l in parts:
        pl.append(f'participant "{l}" as {i}'); mm.append(f"  participant {i} as {l}")
    for m in msgs:
        k = m[0]
        if k == "call":
            pl.append(f"{m[1]} -> {m[2]} : {m[3]}"); mm.append(f"  {m[1]}->>{m[2]}: {m[3].replace(';', ',')}")
        elif k == "ret":
            pl.append(f"{m[1]} --> {m[2]} : {m[3]}"); mm.append(f"  {m[1]}-->>{m[2]}: {m[3]}")
        elif k == "note":
            pl.append(f"note over {m[1]}, {m[2]} : {m[3]}"); mm.append(f"  Note over {m[1]},{m[2]}: {m[3].replace(';', ',')}")
        elif k == "alt":
            pl.append(f"alt {m[1]}"); mm.append(f"  alt {m[1]}")
        elif k == "else":
            pl.append(f"else {m[1]}"); mm.append(f"  else {m[1]}")
        elif k == "end":
            pl.append("end"); mm.append("  end")
    pl.append("@enduml")
    return "\n".join(pl), "\n".join(mm)

def flow_diagram(name, title, nodes, edges, direction="LR", groups=None):
    """nodes: (id, label, shape) shape in box|diamond|term|note ; edges: (a, b, label) ; groups: {title:[ids]}"""
    pl = [f"@startuml {name}", f"title {title}", "skinparam shadowing false", "skinparam rectangle {", "  RoundCorner 12", "}",
          "left to right direction" if direction == "LR" else "top to bottom direction"]
    mm = ["---", "config:", "  theme: neutral", "  flowchart:", "    htmlLabels: true", "---", f"flowchart {direction}"]
    shp_pl = {"box": "rectangle", "diamond": "rectangle", "term": "usecase", "note": "rectangle"}
    ids = {n[0]: n for n in nodes}
    def node_pl(n):
        nid, lab, sh = n
        col = {"diamond": " #FEF3C7", "term": " #E5E7EB", "note": " #FEE2E2", "box": ""}[sh]
        if sh == "term":
            return f'usecase "{lab}" as {nid}{col}'
        return f'rectangle "{lab}" as {nid}{col}'
    def node_mm(n):
        nid, lab, sh = n
        l = lab.replace("\\n", "<br/>")
        return {"box": f'{nid}["{l}"]', "diamond": f'{nid}{{"{l}"}}', "term": f'{nid}(["{l}"])', "note": f'{nid}["{l}"]:::err'}[sh]
    grouped = set()
    for gt, gids in (groups or {}).items():
        pl.append(f'package "{gt}" {{')
        mm.append(f'  subgraph {re.sub(r"[^A-Za-z0-9]", "", gt)}["{gt}"]')
        for g in gids:
            pl.append("  " + node_pl(ids[g])); mm.append("    " + node_mm(ids[g])); grouped.add(g)
        pl.append("}"); mm.append("  end")
    for n in nodes:
        if n[0] not in grouped:
            pl.append(node_pl(n)); mm.append("  " + node_mm(n))
    for a, b, lab in edges:
        l = f" : {lab}" if lab else ""
        pl.append(f"{a} --> {b}{l}")
        mm.append(f'  {a} -->|"{lab}"| {b}' if lab else f"  {a} --> {b}")
    mm.append("  classDef err fill:#FEE2E2,stroke:#B91C1C")
    pl.append("@enduml")
    return "\n".join(pl), "\n".join(mm)

def state_diagram(name, title, trans):
    pl = [f"@startuml {name}", f"title {title}", "hide empty description"]
    mm = ["---", "config:", "  theme: neutral", "---", "stateDiagram-v2", "  direction LR"]
    for a, b, lab in trans:
        la = f" : {lab}" if lab else ""
        pl.append(f"{a} --> {b}{la}"); mm.append(f"  {a} --> {b}{la}")
    pl.append("@enduml")
    return "\n".join(pl), "\n".join(mm)

def emit(fname, pair):
    pl, mm = pair
    open(f"{SRC}/{fname}.puml", "w", encoding="utf-8").write(pl + "\n")
    open(f"{MMD}/{fname}.mmd", "w", encoding="utf-8").write(mm + "\n")
    r = subprocess.run(["mmdc", "-p", f"{ROOT}/_build/pp.json", "-i", f"{MMD}/{fname}.mmd", "-o", f"{OUT}/{fname}.png",
                        "-s", "2", "-b", "white"], capture_output=True, text=True)
    if r.returncode != 0:
        print("ERROR", fname, r.stderr[-400:]); return False
    subprocess.run(["mmdc", "-p", f"{ROOT}/_build/pp.json", "-i", f"{MMD}/{fname}.mmd", "-o", f"{OUT}/{fname}.svg", "-b", "white"], capture_output=True)
    print("ok", fname); return True

if __name__ == "__main__":
    import specs
    only = sys.argv[1:]
    for fname, pair in specs.all_specs():
        if only and not any(o in fname for o in only):
            continue
        emit(fname, pair)
