# -*- coding: utf-8 -*-
"""Pantallas UI-16 a UI-23 (administración) y tableros móviles UI-M1 y UI-M2."""
from bocetos_lib import Canvas, C, tw

REG = []


def pantalla(**kw):
    def deco(fn):
        kw["draw"] = fn
        REG.append(kw)
        return fn
    return deco


# ----------------------------------------------------------------------------- UI-16
@pantalla(
    id="UI-16", nombre="Informes y exportaciones", file="UI-16-informes", size=(1280, 900),
    actores="Administrador y superadministrador (el operativo exporta solo sus clientes desde los listados)",
    ucs="UC-25 (con UC-24 para exportar desde listados)", frs="FR-090 a FR-093, FR-100 a FR-102, FR-111, NFR-11",
    acceso="Menú «Informes».",
    objetivo="Generar un informe con filtros claros, obtenerlo en segundo plano si es grande y descargarlo sabiendo con qué datos y a qué hora se generó.",
    elementos=[
        (1, "Catálogo de informes", "Antigüedad de deuda, facturación por periodo, cobros, clientes en riesgo, actividad por usuario", "Seleccionar uno abre sus filtros.", "Cada administrador solo ve los informes de su ámbito."),
        (2, "Filtros", "Periodo, cliente, responsable, estado, rango", "Se validan antes de generar.", "Un periodo inválido (inicio posterior al fin) se marca en el campo (FR-091)."),
        (3, "Vista previa y totales", "Primeras filas y total de registros e importes", "Indica la hora de generación y los criterios aplicados.", "Los totales coinciden con el dashboard (UI-17) para el mismo criterio (AD-11)."),
        (4, "Formato de exportación", "CSV o PDF", "Se elige antes de exportar.", "Las exportaciones respetan los permisos del usuario (FR-093)."),
        (5, "Botón «Generar y exportar»", "—", "Si el volumen es grande se genera en segundo plano y se avisa al terminar.", "Se deshabilita al pulsar (NFR-10)."),
        (6, "Mis exportaciones", "Nombre, hora, formato, estado y descarga", "Descarga cuando está lista; las caducadas se regeneran.", "Las exportaciones masivas de datos sensibles quedan auditadas (FR-101); llevan fecha, filtros y usuario (FR-100)."),
    ],
    situaciones=[
        ("Éxito", "Archivo listo con marca de hora y criterios.", "Descarga desde (6)."),
        ("Informe grande", "Mensaje «Te avisaremos cuando esté listo» y fila «En proceso».", "Notificación al terminar (UI-12)."),
        ("Filtros inválidos", "Campo marcado con el motivo.", "Corregir y repetir."),
        ("Sin resultados", "Mensaje «No hay datos para estos filtros».", "Ampliar filtros."),
    ])
def ui16(c):
    x, y, w = c.shell("Informes y exportaciones", "Informes", role=2, crumbs="Administración / Informes")
    c.card(x, y + 6, 280, 330, "Informes")
    for i, (t, a) in enumerate([("Antigüedad de la deuda", True), ("Facturación por periodo", False), ("Cobros y conciliación", False),
                                ("Clientes en riesgo", False), ("Actividad por usuario", False)]):
        yy = y + 54 + i * 44
        if a:
            c.rect(x + 8, yy, 264, 38, fill=C["accent_bg"], stroke=C["accent"], r=8)
        c.text(x + 20, yy + 24, t, 13, 700 if a else 400, C["accent"] if a else C["ink"])
    c.mark(1, x + 276, y + 8)
    fx = x + 300
    fw = w - 300
    c.card(fx, y + 6, fw, 190, "Antigüedad de la deuda · filtros")
    c.input(fx + 16, y + 76, 150, "Desde", "01/01/2026")
    c.input(fx + 176, y + 76, 150, "Hasta", "31/12/2025", state="error", hint="Debe ser posterior al inicio")
    c.input(fx + 336, y + 76, 170, "Responsable", "Todos", select=True)
    c.input(fx + 516, y + 76, 150, "Estado", "Vencidas", select=True)
    c.mark(2, fx + fw - 6, y + 8)
    c.text(fx + 16, y + 150, "Formato", 12, 600, C["neu"])
    c.radio(fx + 80, y + 150, "CSV", True)
    c.radio(fx + 150, y + 150, "PDF", False)
    c.mark(4, fx + 220, y + 144)
    c.button(fx + fw - 200, y + 140, "Generar y exportar", "primary", 184, 34)
    c.mark(5, fx + fw - 6, y + 140)
    c.card(fx, y + 210, fw, 200, "Vista previa · generado el 09/12/2026 10:42")
    cols = [("Tramo", 150), ("Facturas", 100), ("Importe", 130), ("% del total", 110)]
    rows = [["0–30 días", ("num", "14"), ("num", "9.120 €"), ("num", "73 %")], ["31–60 días", ("num", "5"), ("num", "2.480 €"), ("num", "20 %")],
            ["Más de 60 días", ("num", "2"), ("num", "820 €"), ("num", "7 %")]]
    c.table(fx + 16, y + 262, cols, rows, rowh=32, w=490)
    c.text(fx + 530, y + 290, "Total: 21 facturas · 12.420 €", 13, 700)
    c.text(fx + 530, y + 312, "Coincide con el dashboard (UI-17).", 11.5, 400, C["mute"])
    c.mark(3, fx + fw - 6, y + 212)
    c.card(x, y + 430, w, 210, "Mis exportaciones")
    cols = [("Informe", 260), ("Hora", 150), ("Formato", 90), ("Estado", 140), ("", 140)]
    rows = [["Antigüedad de la deuda", "09/12 10:42", "CSV", ("b", "ok", "Listo"), ("btn", "Descargar")],
            ["Facturación 2026", "09/12 10:30", "PDF", ("b", "info", "En proceso"), ""],
            ["Cobros noviembre", "08/12 17:05", "CSV", ("b", "neu", "Caducado"), ("btn", "Regenerar")]]
    c.table(x + 16, y + 482, cols, rows, rowh=34, w=780)
    c.mark(6, x + w - 6, y + 432)


# ----------------------------------------------------------------------------- UI-17
@pantalla(
    id="UI-17", nombre="Dashboard financiero", file="UI-17-dashboard", size=(1280, 880),
    actores="Administrador y superadministrador",
    ucs="UC-26", frs="FR-094 a FR-098, NFR-06, NFR-12, AD-11",
    acceso="Menú «Dashboard financiero».",
    objetivo="Ver de un vistazo la salud financiera y poder explicar cada cifra: de dónde sale, con qué criterio y con qué facturas.",
    elementos=[
        (1, "Selector de periodo", "Mes, trimestre, año", "Recalcula todas las cifras.", "Fecha y hora del último cálculo visibles."),
        (2, "Cifras clave", "Facturado, cobrado, pendiente, vencido, % de cobro", "Cada cifra es pulsable.", "Facturado = cobrado + pendiente: el dashboard avisa si no cuadra."),
        (3, "Gráfico de evolución", "Facturado y cobrado por mes", "Pasar el ratón muestra el valor exacto.", "Misma información en tabla para accesibilidad (NFR-14)."),
        (4, "Antigüedad de la deuda", "Tramos 0–30, 31–60, más de 60 días", "Pulsar un tramo abre el listado de facturas.", "Coincide con UI-16 para el mismo periodo."),
        (5, "Clientes con más deuda", "Cliente, importe y días de retraso", "Pulsar abre la ficha (UI-05).", "Solo clientes dentro del ámbito del usuario."),
        (6, "Panel «Cómo se calcula»", "Definición, criterio, fecha de corte y facturas incluidas", "Se abre al pulsar una cifra.", "Permite a un administrador justificar cualquier número (AD-11)."),
    ],
    situaciones=[
        ("Éxito", "Cifras y gráficos actualizados con hora de cálculo.", "UI-17."),
        ("Periodo sin datos", "Mensaje «No hay facturación en este periodo».", "Cambiar periodo."),
        ("Cálculo en curso", "Indicador de carga y última cifra válida marcada como anterior.", "Esperar."),
        ("Cifras que no cuadran", "Aviso con enlace a la comprobación de integridad (UI-23).", "Revisar."),
    ])
def ui17(c):
    x, y, w = c.shell("Dashboard financiero", "Dashboard financiero", role=2, crumbs="Administración / Dashboard financiero")
    c.input(x + w - 200, y - 28, 184, "", "Noviembre 2026", select=True, h=30)
    c.mark(1, x + w - 210, y - 32)
    kw = (w - 4 * 12) // 5
    for i, (a, b, s2, k) in enumerate([("Facturado", "71.340 €", "38 facturas", None), ("Cobrado", "58.920 €", "83 %", "ok"),
                                        ("Pendiente", "12.420 €", "21 facturas", "warn"), ("Vencido", "3.300 €", "7 facturas", "bad"),
                                        ("% de cobro", "82,6 %", "objetivo 85 %", None)]):
        c.kpi(x + i * (kw + 12), y + 6, kw, a, b, s2, k)
    c.mark(2, x + w - 4, y + 4)
    c.card(x, y + 106, 600, 300, "Evolución mensual")
    bars = [(52, 48), (60, 55), (58, 50), (66, 61), (70, 64), (71, 59)]
    for i, (f, co) in enumerate(bars):
        bx = x + 40 + i * 90
        c.rect(bx, y + 380 - f * 3.2, 30, f * 3.2, fill=C["accent"], stroke="none", r=3)
        c.rect(bx + 34, y + 380 - co * 3.2, 30, co * 3.2, fill="#22C55E", stroke="none", r=3)
        c.text(bx + 32, y + 398, ["Jun", "Jul", "Ago", "Sep", "Oct", "Nov"][i], 11, 400, C["mute"], "middle")
    c.text(x + 440, y + 140, "■ Facturado  ■ Cobrado", 11.5, 400, C["neu"])
    c.mark(3, x + 596, y + 108)
    c.card(x + 620, y + 106, w - 620, 300, "Antigüedad de la deuda")
    for i, (t, v, p) in enumerate([("0–30 días", "9.120 €", 73), ("31–60 días", "2.480 €", 20), ("Más de 60 días", "820 €", 7)]):
        yy = y + 160 + i * 56
        c.text(x + 636, yy, t, 12.5, 600)
        c.text(x + w - 16, yy, v, 12.5, 700, C["ink"], "end")
        c.progress(x + 636, yy + 12, w - 620 - 32, p)
    c.mark(4, x + w - 4, y + 108)
    c.card(x, y + 420, 600, 250, "Clientes con más deuda")
    cols = [("Cliente", 230), ("Importe", 110), ("Retraso", 100)]
    rows = [["Constructora Alfa S.L.", ("num", "2.670 €"), ("num", "8 d")], ["Logística Brisa S.A.", ("num", "1.900 €"), ("num", "21 d")],
            ["Estudio Mirador S.L.", ("num", "1.230 €"), ("num", "4 d")]]
    c.table(x + 16, y + 468, cols, rows, rowh=36, w=460)
    c.mark(5, x + 596, y + 422)
    c.card(x + 620, y + 420, w - 620, 250, "Cómo se calcula: Pendiente")
    c.text(x + 636, y + 474, "Suma del total de facturas emitidas no pagadas,", 12)
    c.text(x + 636, y + 492, "sin anuladas, rectificadas ni incobrables.", 12)
    c.text(x + 636, y + 520, "Corte: 09/12/2026 10:42 · 21 facturas", 12, 600, C["neu"])
    c.button(x + 636, y + 544, "Ver facturas incluidas", "secondary", 180, 30)
    c.mark(6, x + w - 4, y + 422)


# ----------------------------------------------------------------------------- UI-18
@pantalla(
    id="UI-18", nombre="Cierre de periodos", file="UI-18-cierre-periodos", size=(1280, 820),
    actores="Administrador (cierra el periodo) y superadministrador (permiso superior para reabrirlo)",
    ucs="UC-27", frs="FR-059, FR-059.1, FR-060, RB-08",
    acceso="Menú «Cierre de periodos».",
    objetivo="Cerrar un periodo contable con comprobaciones previas visibles y, si es imprescindible, reabrirlo con un procedimiento excepcional auditado.",
    elementos=[
        (1, "Listado de periodos", "Periodo, estado (abierto, cerrado) y quién cerró", "Seleccionar muestra el detalle.", "—"),
        (2, "Comprobaciones previas", "Facturas en borrador, envíos pendientes, cobros por conciliar, aprobaciones abiertas", "Cada punto enlaza con su listado.", "No se puede cerrar con comprobaciones bloqueantes en rojo."),
        (3, "Botón «Cerrar periodo»", "—", "Pide confirmación explícita; efecto no reversible salvo procedimiento excepcional.", "Solo administradores (FR-059)."),
        (4, "Procedimiento excepcional de reapertura", "Motivo, alcance y aprobador", "Registra quién, cuándo, por qué y qué cambió.", "Exige permiso superior y motivo; queda en la auditoría (FR-059.1, UI-19)."),
        (5, "Aviso de periodo cerrado", "Mensaje en editor y detalle de factura", "Bloquea cambios económicos del periodo.", "Coherente con UI-08 y UI-09."),
    ],
    situaciones=[
        ("Éxito", "Periodo cerrado y marcado en listados.", "UI-18."),
        ("Comprobación bloqueante", "Botón deshabilitado con el motivo.", "Resolver pendiente."),
        ("Reapertura", "Periodo abierto de nuevo con rastro completo.", "UI-19."),
    ])
def ui18(c):
    x, y, w = c.shell("Cierre de periodos", "Cierre de periodos", role=2, crumbs="Administración / Cierre de periodos")
    cols = [("Periodo", 120), ("Estado", 110), ("Cerrado por", 140), ("Fecha", 100)]
    rows = [["Noviembre 2026", ("b", "warn", "Abierto"), "—", "—"], ["Octubre 2026", ("b", "ok", "Cerrado"), "Marta Gil", "05/11/2026"],
            ["Septiembre 2026", ("b", "ok", "Cerrado"), "Marta Gil", "06/10/2026"]]
    c.table(x, y + 10, cols, rows, rowh=40, hl=0, w=490)
    c.mark(1, x + 496, y + 8)
    dx = x + 520
    dw = w - 520
    c.card(dx, y + 10, dw, 360, "Cerrar noviembre 2026")
    items = [("ok", "Sin facturas en borrador"), ("bad", "2 envíos pendientes de reintento"), ("warn", "3 cobros por conciliar"), ("ok", "Sin aprobaciones abiertas")]
    for i, (k, t) in enumerate(items):
        yy = y + 66 + i * 40
        c.badge(dx + 16, yy, {"ok": "OK", "bad": "Bloquea", "warn": "Aviso"}[k], k)
        c.text(dx + 110, yy + 15, t, 12.5)
        if k != "ok":
            c.button(dx + dw - 100, yy - 4, "Ver", "secondary", 84, 26)
    c.mark(2, dx + dw - 6, y + 12)
    c.banner(dx + 16, y + 236, dw - 32, "bad", "No se puede cerrar: resuelve el punto que bloquea.", h=38)
    c.button(dx + 16, y + 300, "Cerrar periodo", "primary", 150, 34, disabled=True)
    c.mark(3, dx + 176, y + 298)
    c.card(x, y + 390, w, 190, "Procedimiento excepcional · Octubre 2026 (cerrado)")
    c.textarea(x + 16, y + 456, 520, 60, "Motivo", "Factura A-000090 emitida con la tarifa equivocada.")
    c.input(x + 560, y + 456, 220, "Aprobador", "Marta Gil", select=True)
    c.button(x + 800, y + 480, "Reabrir con auditoría", "danger", 190, 34)
    c.mark(4, x + w - 6, y + 392)
    c.banner(x, y + 600, 600, "warn", "Periodo cerrado: solo procede el procedimiento excepcional.", h=40)
    c.mark(5, x + 606, y + 598)


# ----------------------------------------------------------------------------- UI-19
@pantalla(
    id="UI-19", nombre="Auditoría", file="UI-19-auditoria", size=(1280, 820),
    actores="Administrador y superadministrador",
    ucs="UC-28", frs="FR-016, FR-025, FR-101, FR-104, FR-109, AD-09",
    acceso="Menú «Auditoría» o enlace desde cualquier historial.",
    objetivo="Consultar quién hizo qué, cuándo y con qué antes y después, sin posibilidad de modificar el registro.",
    elementos=[
        (1, "Filtros", "Usuario, acción, entidad, cliente y fechas", "Combinables; se guardan como vista.", "Fechas validadas."),
        (2, "Registro de eventos", "Fecha y hora, usuario, acción, entidad, resultado", "Seleccionar abre el detalle.", "Solo lectura: no existen botones de edición ni borrado (AD-09)."),
        (3, "Detalle antes / después", "Valores anteriores y nuevos, origen (usuario, proceso automático, API)", "Enlace a la entidad afectada.", "Los datos sensibles se muestran enmascarados."),
        (4, "Exportar", "CSV de los eventos filtrados", "La propia exportación queda auditada.", "Respeta el ámbito del usuario."),
    ],
    situaciones=[
        ("Éxito", "Listado filtrado con totales.", "UI-19."),
        ("Sin resultados", "«No hay eventos con estos filtros».", "Ampliar filtros."),
        ("Acceso sin permiso", "Mensaje de acceso denegado.", "UI-02."),
    ])
def ui19(c):
    x, y, w = c.shell("Auditoría", "Auditoría", role=2, crumbs="Administración / Auditoría", action=[("Exportar", "secondary")])
    c.input(x, y + 10, 180, "Usuario", "Todos", select=True, h=30)
    c.input(x + 190, y + 10, 180, "Acción", "Aprobación", select=True, h=30)
    c.input(x + 380, y + 10, 140, "Desde", "01/12/2026", h=30)
    c.input(x + 530, y + 10, 140, "Hasta", "09/12/2026", h=30)
    c.mark(1, x + 682, y + 8)
    c.mark(4, c.w - 24, 70)
    cols = [("Fecha", 120), ("Usuario", 110), ("Acción", 130), ("Entidad", 130), ("Resultado", 90)]
    rows = [["09/12 10:15", "Marta Gil", "Aprobó descuento", "Taller Sur", ("b", "ok", "OK")], ["09/12 09:50", "Sistema", "Envío de factura", "A-000123", ("b", "bad", "Rebote")],
            ["08/12 17:20", "Ana López", "Revirtió conciliación", "pi_0001", ("b", "ok", "OK")], ["08/12 12:02", "Luis Pérez", "Pausó seguimiento", "A-000123", ("b", "ok", "OK")]]
    c.table(x, y + 66, cols, rows, rowh=40, hl=0, w=580)
    c.mark(2, x + 586, y + 64)
    dx = x + 610
    dw = w - 610
    c.card(dx, y + 66, dw, 330, "Aprobó descuento · Taller Sur S.L.")
    c.text(dx + 16, y + 118, "Marta Gil · 09/12/2026 10:15 · origen: usuario", 12, 400, C["mute"])
    for i, (a, b, d) in enumerate([("Descuento", "0 %", "15 %"), ("Tarifa mensual", "890,00 €", "756,50 €"), ("Estado de la solicitud", "Pendiente", "Aprobada")]):
        yy = y + 160 + i * 40
        c.text(dx + 16, yy, a, 12, 600, C["neu"])
        c.text(dx + 200, yy, b, 12.5)
        c.text(dx + 280, yy, "→", 12.5, 400, C["mute"])
        c.text(dx + 310, yy, d, 12.5, 700)
    c.text(dx + 16, y + 300, "Registro inmutable: no se puede editar ni borrar.", 11.5, 400, C["mute"])
    c.mark(3, dx + dw - 6, y + 68)


# ----------------------------------------------------------------------------- UI-20
@pantalla(
    id="UI-20", nombre="Plantillas de correo y de documento", file="UI-20-plantillas", size=(1280, 840),
    actores="Administrador y superadministrador",
    ucs="UC-05", frs="FR-106 a FR-108, FR-108.1, NFR-22, AD-07",
    acceso="Menú «Plantillas».",
    objetivo="Mantener los textos de facturas y recordatorios con versiones, vista previa y variables controladas, sin alterar lo ya enviado.",
    elementos=[
        (1, "Lista de plantillas", "Nombre, tipo (factura, recordatorio, impago), versión activa", "Seleccionar abre el editor.", "—"),
        (2, "Editor", "Asunto y cuerpo con variables como {cliente} o {importe}", "Insertar variable desde un selector.", "Una variable desconocida se marca y no deja guardar."),
        (3, "Vista previa con datos de ejemplo", "Texto resultante con un cliente de prueba", "Se actualiza al escribir.", "Nunca usa datos reales de otros clientes."),
        (4, "Historial de versiones", "Versión, autor, fecha", "Restaurar crea una versión nueva.", "Los envíos ya hechos conservan la versión usada (AD-07)."),
        (5, "Botón «Publicar versión»", "—", "La nueva versión se usa en los próximos envíos.", "Requiere permiso de administrador."),
    ],
    situaciones=[
        ("Éxito", "Nueva versión activa.", "UI-20."),
        ("Variable desconocida", "Error en el editor con la variable señalada.", "Corregir."),
        ("Restaurar versión", "Se crea versión nueva a partir de la antigua.", "UI-20."),
    ])
def ui20(c):
    x, y, w = c.shell("Plantillas", "Plantillas", role=2, crumbs="Administración / Plantillas", action=[("Publicar versión", "primary")])
    c.mark(5, c.w - 24, 70)
    c.card(x, y + 6, 260, 260, "Plantillas")
    for i, (t, a) in enumerate([("Factura emitida", False), ("Recordatorio de vencimiento", True), ("Aviso de impago", False)]):
        yy = y + 54 + i * 44
        if a:
            c.rect(x + 8, yy, 244, 38, fill=C["accent_bg"], stroke=C["accent"], r=8)
        c.text(x + 20, yy + 24, t, 12.5, 700 if a else 400, C["accent"] if a else C["ink"])
    c.mark(1, x + 256, y + 8)
    ex = x + 280
    ew = w - 280
    c.card(ex, y + 6, ew, 270, "Recordatorio de vencimiento · v6")
    c.input(ex + 16, y + 84, ew - 32, "Asunto", "Recordatorio: factura {factura} vence el {vencimiento}")
    c.textarea(ex + 16, y + 150, ew - 32, 90, "Cuerpo", "Hola {cliente}, te recordamos que la factura {factura} por {importe} vence el {vencimiento}.")
    c.banner(ex + 16, y + 250, 360, "bad", "Variable desconocida: {importes}", h=28)
    c.mark(2, ex + ew - 6, y + 8)
    c.card(ex, y + 292, ew, 200, "Vista previa")
    c.text(ex + 16, y + 342, "Asunto: Recordatorio: factura A-000123 vence el 14/12/2026", 12.5, 700)
    c.text(ex + 16, y + 372, "Hola Constructora Alfa, te recordamos que la factura", 12.5)
    c.text(ex + 16, y + 392, "A-000123 por 890,00 € vence el 14/12/2026.", 12.5)
    c.text(ex + 16, y + 430, "Datos de ejemplo: cliente de prueba.", 11, 400, C["mute"])
    c.mark(3, ex + ew - 6, y + 294)
    c.card(x, y + 292, 260, 200, "Versiones")
    for i, (v, a) in enumerate([("v6 · activa · Marta Gil · 01/12", True), ("v5 · Ana López · 14/09", False), ("v4 · Ana López · 02/06", False)]):
        yy = y + 342 + i * 32
        c.text(x + 16, yy, v, 12, 700 if a else 400)
    c.button(x + 16, y + 446, "Restaurar v5", "secondary", 130, 28)
    c.mark(4, x + 256, y + 294)


# ----------------------------------------------------------------------------- UI-21
@pantalla(
    id="UI-21", nombre="Usuarios y roles", file="UI-21-usuarios-roles", size=(1280, 840),
    actores="Superadministrador",
    ucs="UC-02 y UC-03", frs="FR-003, FR-004, FR-006, FR-007, FR-013, FR-008, FR-014 a FR-016, NFR-15, RB-12",
    acceso="Menú «Usuarios y roles».",
    objetivo="Crear usuarios, asignar rol y ámbito y dar de baja a alguien sin dejar clientes huérfanos.",
    elementos=[
        (1, "Lista de usuarios", "Nombre, rol, estado, clientes asignados, último acceso", "Filtros por rol y estado.", "—"),
        (2, "Formulario de usuario", "Nombre, correo, rol", "Crear o editar; el alta envía invitación.", "Un correo ya registrado se rechaza con el motivo."),
        (3, "Permisos efectivos", "Resumen de lo que puede hacer el rol", "Solo lectura.", "Los roles son fijos: operativo, administrador, superadministrador."),
        (4, "Desactivar usuario", "Clientes que tiene asignados", "Si tiene clientes, abre la reasignación (UI-15) antes de desactivar.", "Nunca quedan clientes sin titular (UC-03, A-04)."),
        (5, "Aviso de último superadministrador", "Motivo", "Impide desactivar o degradar al único superadministrador.", "Evita perder el control del sistema."),
    ],
    situaciones=[
        ("Éxito", "Usuario creado o desactivado; invitación enviada.", "UI-21."),
        ("Correo duplicado", "Error en el campo.", "Corregir."),
        ("Usuario con clientes", "Se pide reasignar primero.", "UI-15."),
    ])
def ui21(c):
    x, y, w = c.shell("Usuarios y roles", "Usuarios y roles", role=3, crumbs="Sistema / Usuarios y roles", action=[("+ Nuevo usuario", "primary")])
    cols = [("Nombre", 150), ("Rol", 150), ("Estado", 90), ("Clientes", 70)]
    rows = [["Luis Pérez", "Operativo", ("b", "ok", "Activo"), ("num", "20")], ["Ana López", "Operativo", ("b", "ok", "Activo"), ("num", "14")],
            ["Marta Gil", "Administrador", ("b", "ok", "Activo"), ("num", "0")], ["Pablo Ruiz", "Superadministrador", ("b", "ok", "Activo"), ("num", "0")]]
    c.table(x, y + 10, cols, rows, rowh=40, hl=0, w=490)
    c.mark(1, x + 496, y + 8)
    dx = x + 520
    dw = w - 520
    c.card(dx, y + 10, dw, 330, "Luis Pérez")
    c.input(dx + 16, y + 80, 230, "Nombre", "Luis Pérez")
    c.input(dx + 256, y + 80, 230, "Correo", "luis@turbine.example")
    c.input(dx + 16, y + 148, 230, "Rol", "Usuario operativo", select=True)
    c.mark(2, dx + dw - 6, y + 12)
    c.text(dx + 16, y + 224, "Puede: gestionar sus clientes, emitir facturas, registrar incidencias.", 12)
    c.text(dx + 16, y + 244, "No puede: aprobar, cerrar periodos, ver clientes ajenos.", 12)
    c.mark(3, dx + dw - 6, y + 214)
    c.button(dx + 16, y + 286, "Desactivar usuario…", "danger", 180)
    c.mark(4, dx + 206, y + 284)
    c.banner(x, y + 230, 490, "warn", "Luis tiene 20 clientes: se pedirá reasignarlos primero (UI-15).", h=40)
    c.banner(x, y + 290, 490, "bad", "No se puede desactivar al único superadministrador.", h=40)
    c.mark(5, x + 496, y + 290)


# ----------------------------------------------------------------------------- UI-22
@pantalla(
    id="UI-22", nombre="Configuración del sistema", file="UI-22-configuracion", size=(1280, 840),
    actores="Superadministrador",
    ucs="UC-04 (con UC-09 para la tabla de tarifas)", frs="FR-002, FR-022, FR-052, FR-072, FR-086, FR-102 a FR-105, NFR-08, RB-01, RB-04, RB-13",
    acceso="Menú «Configuración».",
    objetivo="Ajustar sin tocar código las tarifas, plazos, umbrales de aprobación y recordatorios, dejando constancia de cada cambio.",
    elementos=[
        (1, "Pestañas de configuración", "Tarifas, Plazos y recordatorios, Umbrales de aprobación, Datos de la empresa", "Cambian la sección.", "—"),
        (2, "Tabla de tarifas por rango", "Rango, facturación mínima y máxima, precio mensual", "Editar fila; nuevas tarifas aplican hacia delante.", "Cambiar una tarifa no modifica facturas existentes."),
        (3, "Plazos y recordatorios", "Plazo general de vencimiento, días entre recordatorios y máximo de avisos", "Editable con valores válidos.", "Los tiempos de los avisos de pago solo los configura el superadministrador (FR-072)."),
        (4, "Umbrales de aprobación", "Descuento máximo del administrador e importe máximo sin aprobación", "Editable.", "Un umbral negativo o vacío se rechaza."),
        (5, "Motivo del cambio", "Texto", "Se guarda en auditoría.", "Obligatorio al guardar."),
        (6, "Botón «Guardar cambios»", "—", "Aplica y registra antes y después.", "Pide confirmación porque afecta a toda la operación."),
    ],
    situaciones=[
        ("Éxito", "Parámetros guardados y auditados.", "UI-22."),
        ("Valor inválido", "Campo marcado con el motivo.", "Corregir."),
        ("Sin motivo", "El botón guardar permanece deshabilitado.", "Escribir motivo."),
    ])
def ui22(c):
    x, y, w = c.shell("Configuración", "Configuración", role=3, crumbs="Sistema / Configuración", action=[("Guardar cambios", "primary")])
    c.mark(6, c.w - 24, 70)
    c.tabs(x, y - 10, ["Tarifas", "Plazos y recordatorios", "Umbrales de aprobación", "Empresa"], 0, x + w)
    c.mark(1, x + 4, y - 14)
    cols = [("Rango", 80), ("Facturación mín.", 160), ("Facturación máx.", 160), ("Precio mensual", 140)]
    rows = [["A", ("num", "0 €"), ("num", "2.000.000 €"), ("num", "340,00 €")], ["B", ("num", "2.000.001 €"), ("num", "5.000.000 €"), ("num", "890,00 €")],
            ["C", ("num", "5.000.001 €"), ("num", "—"), ("num", "1.250,00 €")]]
    c.table(x, y + 40, cols, rows, rowh=38, w=560)
    c.mark(2, x + 566, y + 38)
    c.card(x + 590, y + 40, w - 590, 190, "Plazos y recordatorios")
    c.input(x + 606, y + 110, 120, "Plazo general", "5 días")
    c.input(x + 736, y + 110, 150, "Entre recordatorios", "7 días")
    c.input(x + 896, y + 110, 110, "Máx. avisos", "3")
    c.mark(3, x + w - 6, y + 42)
    c.card(x, y + 260, 560, 190, "Umbrales de aprobación")
    c.input(x + 16, y + 330, 220, "Descuento máx. administrador", "10 %")
    c.input(x + 256, y + 330, 220, "Importe máx. sin aprobación", "-5", state="error", hint="Debe ser un importe positivo")
    c.mark(4, x + 566, y + 262)
    c.card(x + 590, y + 260, w - 590, 190, "Motivo del cambio")
    c.textarea(x + 606, y + 320, w - 590 - 32, 70, "", "Actualización anual de tarifas.")
    c.mark(5, x + w - 6, y + 262)


# ----------------------------------------------------------------------------- UI-23
@pantalla(
    id="UI-23", nombre="Salud del sistema", file="UI-23-salud-sistema", size=(1280, 820),
    actores="Administrador y superadministrador",
    ucs="UC-29 (monitorizar) y UC-30 (API)", frs="FR-110, FR-112, FR-113, FR-114, FR-114.1, NFR-18, NFR-21, NFR-26, NFR-28, NFR-33, AD-12",
    acceso="Menú «Salud del sistema».",
    objetivo="Saber si los trabajos automáticos, las integraciones simuladas y la API para consultar deuda funcionan, y detectar incoherencias.",
    elementos=[
        (1, "Resumen de estado", "Estado general y hora de comprobación", "Se actualiza solo.", "Un fallo se muestra con texto y color."),
        (2, "Trabajos automáticos", "Generación mensual, recordatorios, vencimientos: última ejecución y resultado", "«Reintentar» solo si falló.", "Un trabajo repetido no duplica facturas ni avisos (NFR-10)."),
        (3, "Integraciones", "Correo, pasarela de pago simulada, API de consulta de deuda", "Estado y última llamada.", "El fallo de una no detiene las demás."),
        (4, "Comprobación de integridad", "Facturado = cobrado + pendiente; números de factura sin huecos", "Se ejecuta bajo demanda y de noche.", "Una incoherencia abre una incidencia."),
        (5, "Cola de envíos", "Pendientes, fallidos y reintentos", "Enlace a las facturas afectadas.", "Visible solo para administradores."),
    ],
    situaciones=[
        ("Éxito", "Todo en verde con hora de comprobación.", "UI-23."),
        ("Trabajo fallido", "Estado en rojo, reintento y aviso.", "Reintentar."),
        ("Incoherencia", "Aviso con enlace a la incidencia.", "UI-13."),
    ])
def ui23(c):
    x, y, w = c.shell("Salud del sistema", "Salud del sistema", role=2, crumbs="Administración / Salud del sistema")
    bx = x
    bx += c.badge(bx, y, "Estado general: atención", "warn") + 12
    c.text(bx, y + 16, "Comprobado hoy a las 10:45", 12, 400, C["mute"])
    c.mark(1, x + 360, y - 4)
    c.card(x, y + 30, w, 220, "Trabajos automáticos")
    cols = [("Trabajo", 260), ("Última ejecución", 170), ("Resultado", 140), ("", 120)]
    rows = [["Generación mensual de facturas", "01/12 00:00", ("b", "ok", "Correcto"), ""], ["Recordatorios de vencimiento", "09/12 08:00", ("b", "ok", "Correcto"), ""],
            ["Marcado de vencidas", "09/12 00:10", ("b", "bad", "Fallido"), ("btn", "Reintentar")]]
    c.table(x + 16, y + 82, cols, rows, rowh=36, w=730)
    c.mark(2, x + w - 6, y + 32)
    c.card(x, y + 266, 600, 190, "Integraciones")
    for i, (t, st, k) in enumerate([("Correo saliente", "Operativo", "ok"), ("Pasarela de pago (simulada)", "Operativo", "ok"), ("API de consulta de deuda", "Latencia alta", "warn")]):
        yy = y + 322 + i * 36
        c.text(x + 16, yy, t, 12.5)
        c.badge(x + 360, yy - 14, st, k)
    c.mark(3, x + 596, y + 268)
    c.card(x + 620, y + 266, w - 620, 190, "Comprobación de integridad")
    c.text(x + 636, y + 320, "Facturado = cobrado + pendiente: correcto", 12.5)
    c.text(x + 636, y + 344, "Numeración sin huecos: 1 hueco en serie B", 12.5, 600, C["bad"])
    c.button(x + 636, y + 380, "Ejecutar ahora", "secondary", 130, 30)
    c.mark(4, x + w - 6, y + 268)
    c.card(x, y + 470, w, 120, "Cola de envíos")
    c.text(x + 16, y + 526, "Pendientes: 2 · Fallidos: 1 · Reintentos programados: 1", 12.5)
    c.mark(5, x + w - 6, y + 472)


# ----------------------------------------------------------------------------- Tableros móviles
@pantalla(
    id="UI-M1", nombre="Vista móvil: trabajo diario, búsqueda y aprobaciones", file="UI-M1-movil-a", size=(1280, 800),
    actores="Usuario operativo (UI-02m, UI-03m) y administrador (UI-10m)",
    ucs="UC-23, UC-24 y UC-16", frs="FR-084, FR-087 a FR-089, FR-036, FR-050, FR-070, FR-079, FR-080, NFR-24, NFR-14, UR-32",
    acceso="Navegador del móvil con la misma sesión; menú inferior de cinco accesos.",
    objetivo="Mostrar que lo imprescindible en movilidad (qué hacer hoy, encontrar un cliente y aprobar) funciona en pantalla pequeña.",
    elementos=[
        (1, "UI-02m Trabajo diario", "Contadores y lista de tareas del día en tarjetas", "Pulsar abre la ficha o la factura.", "Un solo flujo vertical; botones de 44 px mínimo."),
        (2, "UI-03m Búsqueda", "Campo único y resultados en tarjetas", "Pulsar abre la ficha.", "Misma búsqueda que en escritorio, sin columnas."),
        (3, "UI-10m Aprobación", "Antes y después en tarjeta y botones Aprobar o Rechazar a ancho completo", "Resolver desde el móvil.", "Mismos controles y avisos que UI-10, incluida la separación de funciones."),
    ],
    situaciones=[
        ("Éxito", "Misma respuesta que en escritorio.", "Misma pantalla."),
        ("Sesión caducada", "Redirige al acceso (UI-01).", "Volver tras entrar."),
    ])
def uim1(c):
    c.rect(0, 0, c.w, c.h, fill="#E2E8F0", stroke="none", r=0)
    x, y, w = c.phone(40, 40, "Trabajo diario", 0, h=720)
    for i, (a, b, k) in enumerate([("Vencidas", "7", "bad"), ("Por aprobar", "3", "warn"), ("Sin conciliar", "3", "neu")]):
        c.kpi(x + i * 96, y, 90, a, b, None, k, h=64)
    for i, (t, s2) in enumerate([("Factura A-000123 vencida", "Constructora Alfa · 8 días"), ("Rebote de correo", "Estudio Mirador"), ("Pago por conciliar", "890,00 €")]):
        yy = y + 90 + i * 96
        c.card(x, yy, w, 84, None)
        c.text(x + 12, yy + 28, t, 13, 700)
        c.text(x + 12, yy + 50, s2, 11.5, 400, C["mute"])
        c.button(x + w - 92, yy + 40, "Abrir", "primary", 80, 34)
    c.mark(1, x + w + 8, y + 90)
    x2, y2, w2 = c.phone(460, 40, "Buscar", 1, h=720)
    c.input(x2, y2, w2, "", "Cliente, NIF, factura…", h=40, placeholder=True)
    for i, (t, s2) in enumerate([("Constructora Alfa S.L.", "B00000001 · Titular Luis Pérez"), ("Constructora Beta S.L.", "B00000002 · Titular Ana López")]):
        yy = y2 + 60 + i * 84
        c.card(x2, yy, w2, 72, None)
        c.text(x2 + 12, yy + 28, t, 13, 700)
        c.text(x2 + 12, yy + 50, s2, 11.5, 400, C["mute"])
    c.mark(2, x2 + w2 + 8, y2 + 60)
    x3, y3, w3 = c.phone(880, 40, "Aprobación", 3, h=720)
    c.card(x3, y3, w3, 330, None)
    c.text(x3 + 12, y3 + 30, "Descuento 15 % · Taller Sur", 13, 700)
    c.text(x3 + 12, y3 + 52, "Solicitado por Luis Pérez · hace 3 h", 11.5, 400, C["mute"])
    c.text(x3 + 12, y3 + 92, "Tarifa mensual", 12, 400, C["neu"])
    c.text(x3 + w3 - 12, y3 + 92, "890,00 € → 756,50 €", 12.5, 700, C["ink"], "end")
    c.banner(x3 + 12, y3 + 120, w3 - 24, "info", "Supera el umbral de administrador.", h=40)
    c.button(x3 + 12, y3 + 180, "Aprobar", "primary", w3 - 24, 44)
    c.button(x3 + 12, y3 + 234, "Rechazar", "danger", w3 - 24, 44)
    c.mark(3, x3 + w3 + 8, y3)


@pantalla(
    id="UI-M2", nombre="Vista móvil: detalle de factura y conciliación", file="UI-M2-movil-b", size=(1280, 800),
    actores="Usuario operativo y administrador",
    ucs="UC-12, UC-13, UC-17", frs="FR-061 a FR-065, FR-066 a FR-069, NFR-24, NFR-14, UR-32",
    acceso="Desde el listado de trabajo diario o una notificación en el móvil.",
    objetivo="Mostrar que se puede consultar el estado de una factura y conciliar un cobro desde el móvil, con los tres estados visibles.",
    elementos=[
        (1, "UI-09m Detalle de factura", "Tres estados en insignias, importes y botón de reenvío", "Reenviar y pausar seguimiento a ancho completo.", "Los estados siguen siendo independientes y con texto, no solo color."),
        (2, "UI-11m Conciliación", "Movimiento y candidatas en tarjetas", "Elegir factura candidata.", "La diferencia de importe se muestra en rojo y con texto."),
    ],
    situaciones=[
        ("Éxito", "Misma respuesta que en escritorio.", "Misma pantalla."),
        ("Acción no permitida por rol", "El botón no aparece, con texto explicativo.", "—"),
    ])
def uim2(c):
    c.rect(0, 0, c.w, c.h, fill="#E2E8F0", stroke="none", r=0)
    x, y, w = c.phone(120, 40, "Factura A-000123", 2, h=720)
    bx = x
    for lb, k in [("Emitida", "info"), ("Entrega: rebotada", "bad")]:
        bx += c.badge(bx, y, lb, k) + 6
    c.badge(x, y + 30, "Cobro: vencida", "bad")
    c.card(x, y + 70, w, 130, None)
    for i, (a, b) in enumerate([("Total", "890,00 €"), ("Cobrado", "0,00 €"), ("Pendiente", "890,00 €")]):
        c.text(x + 12, y + 104 + i * 30, a, 12.5, 400, C["neu"])
        c.text(x + w - 12, y + 104 + i * 30, b, 13, 700, C["bad"] if i == 2 else C["ink"], "end")
    c.banner(x, y + 216, w, "bad", "El correo rebotó. Incidencia INC-0042.", h=44)
    c.button(x, y + 280, "Corregir contacto y reintentar", "primary", w, 44)
    c.button(x, y + 334, "Pausar seguimiento", "secondary", w, 44)
    c.mark(1, x + w + 8, y)
    x2, y2, w2 = c.phone(560, 40, "Conciliación", 3, h=720)
    c.card(x2, y2, w2, 90, None)
    c.text(x2 + 12, y2 + 30, "pi_0001 · 890,00 €", 13, 700)
    c.text(x2 + 12, y2 + 52, "08/12 · Stripe (sim.) · Cuota diciembre", 11.5, 400, C["mute"])
    for i, (f, cl) in enumerate([("A-000118", "Constructora Alfa"), ("A-000121", "Logística Brisa")]):
        yy = y2 + 110 + i * 90
        c.card(x2, yy, w2, 80, None)
        c.text(x2 + 12, yy + 28, f + " · 890,00 €", 13, 700)
        c.text(x2 + 12, yy + 50, cl, 11.5, 400, C["mute"])
        c.button(x2 + w2 - 92, yy + 38, "Elegir", "secondary", 80, 34)
    c.text(x2, y2 + 300, "Mismo importe: decide una persona.", 11.5, 400, C["mute"])
    c.mark(2, x2 + w2 + 8, y2)
