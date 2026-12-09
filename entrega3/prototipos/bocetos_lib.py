# -*- coding: utf-8 -*-
"""Mini librería para dibujar bocetos (wireframes) de baja/media fidelidad en SVG.

Uso: ver generar_bocetos.py. Los colores son PROVISIONALES: sustituir por la guía de
marca de Turbine (NFR-01). Las marcas numeradas (círculos) enlazan cada boceto con la
tabla «Elemento de interfaz» de report/DisenoInterfaz.md.
"""
from xml.sax.saxutils import escape

FONT = "Inter, 'Open Sans', Arial, sans-serif"

C = dict(
    bg="#F1F5F9", panel="#FFFFFF", line="#CBD5E1", ink="#0F172A", mute="#64748B",
    side="#0F172A", sidetx="#CBD5E1", accent="#2563EB", accent_bg="#DBEAFE",
    ok="#166534", ok_bg="#DCFCE7", warn="#92400E", warn_bg="#FEF3C7",
    bad="#991B1B", bad_bg="#FEE2E2", neu="#334155", neu_bg="#E2E8F0",
    mark="#BE185D",
)

BADGE = {
    "ok": (C["ok"], C["ok_bg"]), "warn": (C["warn"], C["warn_bg"]),
    "bad": (C["bad"], C["bad_bg"]), "neu": (C["neu"], C["neu_bg"]),
    "info": (C["accent"], C["accent_bg"]),
}


def tw(s, size=13, weight=400):
    """Anchura aproximada de un texto."""
    k = 0.56 if weight < 600 else 0.60
    return len(s) * size * k


class Canvas:
    def __init__(self, w, h, bg=None):
        self.w, self.h = w, h
        self.p = []
        self.marks = []
        if bg is None:
            bg = C["bg"]
        self.rect(0, 0, w, h, fill=bg, stroke="none", r=0)

    # ---------- primitivas ----------
    def add(self, s):
        self.p.append(s)

    def rect(self, x, y, w, h, fill="#fff", stroke=None, r=6, sw=1, dash=None, op=None):
        stroke = C["line"] if stroke is None else stroke
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o = f' opacity="{op}"' if op is not None else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{sw}"{d}{o}/>')

    def text(self, x, y, s, size=13, weight=400, fill=None, anchor="start", italic=False):
        fill = C["ink"] if fill is None else fill
        it = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{it}>{escape(str(s))}</text>')

    def line(self, x1, y1, x2, y2, stroke=None, sw=1, dash=None):
        stroke = C["line"] if stroke is None else stroke
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, cx, cy, r, fill="#fff", stroke=None, sw=1):
        stroke = C["line"] if stroke is None else stroke
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def bell(self, x, y, col, k=1.0):
        """Campana de notificaciones dibujada con trazos (sin emojis, para que renderice en cualquier fuente)."""
        self.add(f'<g transform="translate({x},{y - 18 * k}) scale({k})" fill="none" stroke="{col}" stroke-width="1.8" '
                 f'stroke-linecap="round" stroke-linejoin="round"><path d="M4 15 C4 8 7 4 11 4 C15 4 18 8 18 15 L20 18 L2 18 Z"/>'
                 f'<path d="M9 21 Q11 24 13 21"/></g>')

    # ---------- marcas ----------
    def mark(self, n, x, y):
        """Círculo numerado (centro en x,y)."""
        self.circle(x, y, 10, fill=C["mark"], stroke="#fff", sw=1.5)
        self.text(x, y + 4, n, size=11, weight=700, fill="#fff", anchor="middle")
        self.marks.append(n)

    # ---------- componentes ----------
    def button(self, x, y, label, kind="primary", w=None, h=34, disabled=False):
        w = w or max(80, tw(label, 13, 600) + 32)
        if kind == "primary":
            fill, st, tx = C["accent"], C["accent"], "#fff"
        elif kind == "danger":
            fill, st, tx = "#fff", C["bad"], C["bad"]
        elif kind == "dangerfill":
            fill, st, tx = C["bad"], C["bad"], "#fff"
        else:
            fill, st, tx = "#fff", "#94A3B8", C["ink"]
        if disabled:
            fill, st, tx = "#E2E8F0", "#CBD5E1", "#94A3B8"
        self.rect(x, y, w, h, fill=fill, stroke=st, r=6)
        self.text(x + w / 2, y + h / 2 + 4.5, label, 13, 600, tx, "middle")
        return w

    def input(self, x, y, w, label, value="", h=34, state="normal", hint=None, placeholder=False, select=False):
        self.text(x, y - 6, label, 11.5, 600, C["neu"])
        st = {"normal": C["line"], "error": C["bad"], "disabled": C["line"], "ok": C["ok"]}[state]
        fill = "#F8FAFC" if state == "disabled" else "#fff"
        self.rect(x, y, w, h, fill=fill, stroke=st, r=6, sw=1.6 if state == "error" else 1)
        col = C["mute"] if (placeholder or state == "disabled") else C["ink"]
        self.text(x + 10, y + h / 2 + 4.5, value, 13, 400, col)
        if select:
            self.text(x + w - 18, y + h / 2 + 4.5, "▾", 12, 400, C["mute"], "middle")
        if hint:
            fc = C["bad"] if state == "error" else C["mute"]
            self.text(x, y + h + 15, hint, 11, 400, fc)

    def textarea(self, x, y, w, h, label, value=""):
        self.text(x, y - 6, label, 11.5, 600, C["neu"])
        self.rect(x, y, w, h, fill="#fff", r=6)
        self.text(x + 10, y + 20, value, 12.5, 400, C["ink"])

    def badge(self, x, y, label, kind="neu", size=11.5):
        fg, bg = BADGE[kind]
        w = tw(label, size, 600) + 16
        self.rect(x, y, w, 20, fill=bg, stroke="none", r=10)
        self.text(x + w / 2, y + 14, label, size, 600, fg, "middle")
        return w

    def checkbox(self, x, y, label, checked=False, size=13):
        self.rect(x, y, 16, 16, fill=C["accent"] if checked else "#fff",
                  stroke=C["accent"] if checked else "#94A3B8", r=3)
        if checked:
            self.text(x + 8, y + 12.5, "✓", 12, 700, "#fff", "middle")
        if label:
            self.text(x + 24, y + 13, label, size)

    def radio(self, x, y, label, checked=False):
        self.circle(x + 8, y + 8, 8, fill="#fff", stroke=C["accent"] if checked else "#94A3B8", sw=1.5)
        if checked:
            self.circle(x + 8, y + 8, 4, fill=C["accent"], stroke=C["accent"])
        self.text(x + 24, y + 13, label, 13)

    def toggle(self, x, y, on=True):
        self.rect(x, y, 36, 20, fill=C["accent"] if on else "#CBD5E1", stroke="none", r=10)
        self.circle(x + (26 if on else 10), y + 10, 8, fill="#fff", stroke="none")

    def banner(self, x, y, w, kind, msg, h=40, action=None):
        fg, bg = BADGE[kind]
        icon = {"ok": "✓", "warn": "!", "bad": "✕", "info": "i", "neu": "i"}[kind]
        self.rect(x, y, w, h, fill=bg, stroke=fg, r=6)
        self.circle(x + 20, y + h / 2, 9, fill=fg, stroke=fg)
        self.text(x + 20, y + h / 2 + 4, icon, 11, 700, "#fff", "middle")
        self.text(x + 38, y + h / 2 + 4.5, msg, 12.5, 500, fg)
        if action:
            aw = tw(action, 12, 700) + 20
            self.rect(x + w - aw - 10, y + h / 2 - 13, aw, 26, fill="#fff", stroke=fg, r=5)
            self.text(x + w - aw / 2 - 10, y + h / 2 + 4, action, 12, 700, fg, "middle")

    def card(self, x, y, w, h, title=None, fill="#fff"):
        self.rect(x, y, w, h, fill=fill, r=8)
        if title:
            self.text(x + 16, y + 24, title, 13.5, 700)
            self.line(x, y + 36, x + w, y + 36)

    def tabs(self, x, y, labels, active=0, w=None):
        cx = x
        for i, lb in enumerate(labels):
            ww = tw(lb, 13, 600) + 28
            if i == active:
                self.text(cx + ww / 2, y + 16, lb, 13, 700, C["accent"], "middle")
                self.rect(cx, y + 26, ww, 3, fill=C["accent"], stroke="none", r=0)
            else:
                self.text(cx + ww / 2, y + 16, lb, 13, 500, C["mute"], "middle")
            cx += ww
        self.line(x, y + 29, w if w else cx, y + 29)

    def kpi(self, x, y, w, label, value, sub=None, kind=None, h=78):
        self.rect(x, y, w, h, fill="#fff", r=8)
        self.text(x + 14, y + 22, label, 11.5, 600, C["mute"])
        col = {"bad": C["bad"], "ok": C["ok"], "warn": C["warn"]}.get(kind, C["ink"])
        self.text(x + 14, y + 52, value, 22, 700, col)
        if sub:
            self.text(x + 14, y + 69, sub, 11, 400, C["mute"])

    def table(self, x, y, cols, rows, rowh=34, hl=None, w=None):
        """cols: [(titulo, ancho)]. Celda: str | ('b', kind, texto) | ('btn', texto) | ('chk', bool)."""
        tot = sum(c[1] for c in cols) if w is None else w
        self.rect(x, y, tot, rowh + rowh * len(rows), fill="#fff", r=8)
        self.rect(x, y, tot, rowh, fill="#F1F5F9", r=8)
        self.rect(x, y + rowh - 8, tot, 8, fill="#F1F5F9", stroke="none", r=0)
        cx = x
        for t, cw in cols:
            self.text(cx + 12, y + rowh / 2 + 4.5, t, 11.5, 700, C["neu"])
            cx += cw
        for i, row in enumerate(rows):
            ry = y + rowh * (i + 1)
            if hl is not None and i == hl:
                self.rect(x + 1, ry, tot - 2, rowh, fill=C["accent_bg"], stroke="none", r=0)
            self.line(x, ry, x + tot, ry)
            cx = x
            for j, cell in enumerate(row):
                cw = cols[j][1]
                if isinstance(cell, tuple):
                    if cell[0] == "b":
                        self.badge(cx + 10, ry + rowh / 2 - 10, cell[2], cell[1])
                    elif cell[0] == "btn":
                        self.rect(cx + 10, ry + rowh / 2 - 12, tw(cell[1], 12, 600) + 18, 24, fill="#fff",
                                  stroke=C["accent"], r=5)
                        self.text(cx + 10 + (tw(cell[1], 12, 600) + 18) / 2, ry + rowh / 2 + 4, cell[1], 12, 600,
                                  C["accent"], "middle")
                    elif cell[0] == "chk":
                        self.checkbox(cx + 12, ry + rowh / 2 - 8, "", cell[1])
                    elif cell[0] == "num":
                        self.text(cx + cw - 12, ry + rowh / 2 + 4.5, cell[1], 12.5, 500, C["ink"], "end")
                    elif cell[0] == "star":
                        self.text(cx + 14, ry + rowh / 2 + 5, "★" if cell[1] else "☆", 15, 400,
                                  "#D97706" if cell[1] else "#94A3B8")
                else:
                    self.text(cx + 12, ry + rowh / 2 + 4.5, cell, 12.5, 400)
                cx += cw
        return y + rowh + rowh * len(rows)

    def progress(self, x, y, w, pct, label=None):
        self.rect(x, y, w, 10, fill="#E2E8F0", stroke="none", r=5)
        self.rect(x, y, max(10, w * pct / 100), 10, fill=C["accent"], stroke="none", r=5)
        if label:
            self.text(x, y - 6, label, 11.5, 600, C["neu"])

    def scrim(self, op=0.45):
        self.rect(0, 0, self.w, self.h, fill="#0F172A", stroke="none", r=0, op=op)

    # ---------- marco de aplicación (escritorio) ----------
    NAV = [
        ("OPERACIÓN", [("Trabajo diario", 1), ("Clientes", 1), ("Facturas", 1), ("Cobros", 1),
                       ("Incidencias", 1), ("Aprobaciones", 1), ("Revisión de tarifas", 1)]),
        ("ADMINISTRACIÓN", [("Asignaciones", 2), ("Informes", 2), ("Dashboard financiero", 2),
                            ("Cierre de periodos", 2), ("Plantillas", 2), ("Auditoría", 2),
                            ("Salud del sistema", 2)]),
        ("SISTEMA", [("Usuarios y roles", 3), ("Configuración", 3)]),
    ]
    ROLE = {1: "Usuario operativo", 2: "Administrador", 3: "Superadministrador"}

    def shell(self, title, active, role=2, action=None, crumbs=None, notif=3, action_kind="primary"):
        """Dibuja barra lateral + barra superior + cabecera de página. Devuelve (x0, y0, ancho útil)."""
        W, H = self.w, self.h
        self.rect(0, 0, 220, H, fill=C["side"], stroke="none", r=0)
        self.text(20, 34, "TURBINE", 17, 800, "#fff")
        self.text(100, 34, "Facturación", 12, 400, "#94A3B8")
        y = 64
        for grp, items in self.NAV:
            if items[0][1] > role:
                continue
            self.text(20, y, grp, 10, 700, "#64748B")
            y += 10
            for it, lvl in items:
                if lvl > role:
                    continue
                if it == active:
                    self.rect(10, y, 200, 30, fill="#1E293B", stroke="none", r=6)
                    self.rect(10, y + 6, 3, 18, fill=C["accent"], stroke="none", r=1)
                    self.text(26, y + 20, it, 13, 600, "#fff")
                else:
                    self.text(26, y + 20, it, 13, 400, C["sidetx"])
                y += 32
            y += 12
        # barra superior
        self.rect(220, 0, W - 220, 56, fill="#fff", stroke=C["line"], r=0)
        self.rect(240, 11, 420, 34, fill="#F1F5F9", stroke=C["line"], r=17)
        self.text(262, 33, "Buscar cliente, NIF, factura, contacto…", 12.5, 400, C["mute"])
        self.text(640, 33, "Ctrl K", 11, 600, C["mute"], "end")
        # campana
        bx = W - 250
        self.bell(bx + 2, 32, C["ink"])
        if notif:
            self.circle(bx + 16, 18, 9, fill=C["bad"], stroke="#fff", sw=1.5)
            self.text(bx + 16, 22, notif, 10.5, 700, "#fff", "middle")
        self.circle(W - 190, 28, 14, fill=C["neu_bg"], stroke=C["line"])
        self.text(W - 190, 33, "AL", 11, 700, C["neu"], "middle")
        self.text(W - 168, 24, "Ana López", 12.5, 600)
        self.text(W - 168, 40, self.ROLE[role], 10.5, 400, C["mute"])
        self.text(W - 36, 33, "▾", 12, 400, C["mute"], "middle")
        # cabecera de página
        if crumbs:
            self.text(244, 84, crumbs, 11.5, 400, C["mute"])
        self.text(244, 112 if crumbs else 100, title, 21, 700)
        if action:
            if isinstance(action, str):
                action = [(action, action_kind)]
            ax = W - 24
            for lab, kind in reversed(action):
                w = max(80, tw(lab, 13, 600) + 32)
                ax -= w
                self.button(ax, 88 if crumbs else 76, lab, kind, w)
                ax -= 10
        return 244, (132 if crumbs else 124), W - 244 - 24

    # ---------- móvil ----------
    def phone(self, x, y, title, active=0, role_tag=None, h=700):
        w = 340
        self.rect(x, y, w, h, fill="#fff", stroke="#1E293B", r=28, sw=3)
        self.rect(x + 12, y + 14, w - 24, h - 28, fill=C["bg"], stroke="none", r=18)
        self.rect(x + 12, y + 14, w - 24, 52, fill="#fff", stroke="none", r=18)
        self.rect(x + 12, y + 40, w - 24, 26, fill="#fff", stroke="none", r=0)
        self.text(x + 28, y + 48, "☰", 18, 400, C["ink"])
        self.text(x + 58, y + 48, title, 15, 700)
        self.bell(x + w - 62, y + 46, C["ink"], 0.85)
        self.circle(x + w - 40, y + 36, 8, fill=C["bad"], stroke="#fff", sw=1.5)
        self.text(x + w - 40, y + 40, "3", 9.5, 700, "#fff", "middle")
        by = y + h - 70
        self.rect(x + 12, by, w - 24, 56, fill="#fff", stroke=C["line"], r=18)
        for i, lb in enumerate(["Inicio", "Clientes", "Facturas", "Avisos", "Más"]):
            cx = x + 12 + (w - 24) / 5 * (i + 0.5)
            col = C["accent"] if i == active else C["mute"]
            self.rect(cx - 10, by + 10, 20, 20, fill=col if i == active else "#E2E8F0", stroke="none", r=6)
            self.text(cx, by + 46, lb, 10, 600 if i == active else 400, col, "middle")
        return x + 28, y + 80, w - 56

    # ---------- salida ----------
    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}">' + "".join(self.p) + "</svg>")
