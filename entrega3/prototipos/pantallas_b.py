# -*- coding: utf-8 -*-
"""Pantallas UI-08 a UI-15 (facturas, aprobaciones, cobros, notificaciones, incidencias, revisión, asignaciones)."""
from bocetos_lib import Canvas, C, tw

REG = []


def pantalla(**kw):
    def deco(fn):
        kw["draw"] = fn
        REG.append(kw)
        return fn
    return deco


# ----------------------------------------------------------------------------- UI-08
@pantalla(
    id="UI-08", nombre="Editor de factura puntual y presupuesto", file="UI-08-editor-factura", size=(1280, 900),
    actores="Usuario operativo (clientes asignados con permiso de crear facturas), administrador y superadministrador",
    ucs="UC-11 y UC-12 (vista previa y emisión; UC-13 y UC-16 como consecuencia)", frs="FR-010, FR-044 a FR-047, FR-051 a FR-058, FR-079, FR-119, NFR-04, NFR-10, NFR-12, NFR-17",
    acceso="«Nueva factura» en la ficha (UI-05), «Rectificar» en UI-09 (editor en modo rectificativa) o «Convertir en factura» desde un presupuesto aceptado.",
    objetivo="Preparar una factura puntual (o un presupuesto) con varias líneas, revisarla en vista previa y emitirla sin errores ni duplicados.",
    elementos=[
        (1, "Pestañas «Factura puntual» / «Presupuesto»", "Tipo de documento", "El presupuesto se envía, se marca aceptado o rechazado y se convierte en factura reutilizando líneas.", "El presupuesto y la factura conservan identidad e historial propios."),
        (2, "Cliente, serie y fechas", "Cliente, serie (se asigna al emitir), emisión, vencimiento, moneda", "El vencimiento propone el plazo del cliente o el general; es editable.", "Un vencimiento inusual exigirá aprobación (FR-079)."),
        (3, "Líneas de la factura", "Concepto, cantidad, precio unitario, descuento, impuesto, subtotal", "Añadir, duplicar, ordenar o quitar línea; el subtotal se recalcula.", "Cantidad y precio inválidos se marcan en la celda (UC-11 E1). Importes con precisión decimal (NFR-12)."),
        (4, "Buscador de conceptos frecuentes", "Catálogo ligero con precio orientativo e impuesto por defecto", "Rellena una línea; después se pueden ajustar descripción y precio.", "Cambiar el catálogo no altera facturas existentes (RB-13)."),
        (5, "Totales", "Base imponible, impuestos por tipo, total", "Calculados en servidor y mostrados tal cual se guardarán y saldrán en el PDF.", "Los totales cuadran al céntimo."),
        (6, "Avisos y bloqueos previos a emitir", "Datos fiscales que faltan; importe atípico para el cliente", "El bloqueo impide emitir e indica qué falta; la advertencia no bloquea.", "Una factura emitida no se edita después: se rectifica (UC-15)."),
        (7, "Vista previa", "PDF con marca de agua «BORRADOR»", "Actualiza al editar; incluye logotipo, datos fiscales, líneas, impuestos y datos de soporte.", "La marca de agua desaparece solo en el PDF definitivo emitido."),
        (8, "Botones «Guardar borrador», «Vista previa completa» y «Emitir y enviar»", "—", "Emitir asigna serie y número, genera el PDF y lo envía; si hay excepciones pide aprobación y lo explica.", "Se deshabilita al pulsar; un doble clic no duplica ni consume otro número (NFR-10, UC-12 E2)."),
    ],
    situaciones=[
        ("Éxito", "Factura emitida con número único, PDF conservado y envío en curso.", "UI-09 Detalle de factura."),
        ("Faltan datos fiscales", "Bloqueo (6) con el dato que falta y enlace a la ficha.", "UI-04 en edición; el borrador se conserva."),
        ("Requiere aprobación", "La factura queda «Pendiente de aprobación» con el motivo visible.", "UI-10; se emite al aprobarse."),
        ("Periodo cerrado", "Mensaje «El periodo está cerrado; solo procede el procedimiento excepcional auditado» (E3).", "Cambiar la fecha o pedir apoyo."),
        ("Cierre accidental de la pestaña", "El borrador se recupera al volver (FR-119).", "UI-08 con lo escrito."),
    ])
def ui08(c):
    x, y, w = c.shell("Nueva factura puntual", "Facturas", role=1, crumbs="Operación / Facturas / Nueva",
                      action=[("Guardar borrador", "secondary"), ("Emitir y enviar", "primary")])
    c.mark(8, c.w - 24, 70)
    c.tabs(x, y - 10, ["Factura puntual", "Presupuesto"], 0, x + 560)
    c.mark(1, x + 300, y - 14)
    lw = 760
    c.card(x, y + 36, lw, 150, "Datos generales")
    c.input(x + 16, y + 108, 230, "Cliente", "Constructora Alfa S.L.", select=True)
    c.input(x + 256, y + 108, 110, "Serie", "A (al emitir)", state="disabled")
    c.input(x + 376, y + 108, 110, "Emisión", "09/12/2026")
    c.input(x + 496, y + 108, 110, "Vencimiento", "14/12/2026")
    c.input(x + 616, y + 108, 128, "Moneda", "EUR", select=True)
    c.mark(2, x + lw + 4, y + 38)
    c.card(x, y + 198, lw, 250, "Líneas")
    cols = [("Concepto", 270), ("Cant.", 60), ("Precio", 100), ("Dto.", 60), ("IVA", 60), ("Subtotal", 120)]
    rows = [["Instalación on-premise", ("num", "1"), ("num", "1.200,00 €"), ("num", "0 %"), ("num", "21 %"), ("num", "1.200,00 €")],
            ["Formación (jornada)", ("num", "2"), ("num", "450,00 €"), ("num", "10 %"), ("num", "21 %"), ("num", "810,00 €")],
            ["Desplazamiento", ("num", "1"), ("num", "120,00 €"), ("num", "0 %"), ("num", "21 %"), ("num", "120,00 €")]]
    c.table(x + 16, y + 252, cols, rows, rowh=32, w=670)
    c.button(x + 16, y + 390, "+ Añadir línea", "secondary", 130, 30)
    c.input(x + 156, y + 390, 250, "", "Buscar concepto del catálogo…", h=30, placeholder=True)
    c.mark(3, x + lw + 4, y + 200)
    c.mark(4, x + 420, y + 384)
    c.card(x + lw - 250, y + 462, 250, 120, None)
    for i, (a, b, bold) in enumerate([("Base imponible", "2.130,00 €", False), ("IVA 21 %", "447,30 €", False), ("Total", "2.577,30 €", True)]):
        c.text(x + lw - 234, y + 490 + i * 30, a, 12.5, 700 if bold else 400, C["neu"])
        c.text(x + lw - 16, y + 490 + i * 30, b, 13 if bold else 12.5, 700 if bold else 500, C["ink"], "end")
    c.mark(5, x + lw - 6, y + 464)
    c.banner(x, y + 470, 490, "bad", "No se puede emitir: falta el domicilio fiscal del cliente.", h=40, action="Completar")
    c.banner(x, y + 520, 490, "warn", "Importe 2.577,30 € muy superior a la media (890,00 €). Puedes continuar.", h=40)
    c.mark(6, x + 6, y + 468)
    # vista previa
    vx = x + lw + 24
    vw = w - lw - 24
    c.card(vx, y + 36, vw, 560, "Vista previa")
    c.rect(vx + 20, y + 84, vw - 40, 480, fill="#fff", stroke="#94A3B8", r=3)
    c.text(vx + 36, y + 112, "TURBINE", 14, 800)
    c.text(vx + vw - 36, y + 112, "FACTURA", 12, 700, C["mute"], "end")
    c.text(vx + 36, y + 134, "Constructora Alfa S.L.", 10.5, 400, C["neu"])
    c.line(vx + 36, y + 150, vx + vw - 36, y + 150)
    for i, t in enumerate(["Instalación ..... 1.200,00", "Formación x2 ..... 810,00", "Desplazamiento ..... 120,00"]):
        c.text(vx + 36, y + 176 + i * 22, t, 10.5, 400)
    c.text(vx + vw - 36, y + 280, "Total 2.577,30 €", 12, 700, C["ink"], "end")
    c.add(f'<text x="{vx + vw / 2}" y="{y + 410}" font-family="Inter, sans-serif" font-size="46" font-weight="800" '
          f'fill="#CBD5E1" text-anchor="middle" transform="rotate(-25 {vx + vw / 2} {y + 410})">BORRADOR</text>')
    c.text(vx + 36, y + 540, "Soporte: soporte@turbine.example", 9.5, 400, C["mute"])
    c.mark(7, vx + vw - 4, y + 40)


# ----------------------------------------------------------------------------- UI-09
@pantalla(
    id="UI-09", nombre="Detalle de factura", file="UI-09-detalle-factura", size=(1280, 960),
    actores="Usuario operativo (clientes asignados), administrador y superadministrador (rectificar y cancelar deuda: administrador)",
    ucs="UC-12, UC-13, UC-15, UC-17 (consulta), UC-18 (A1), UC-19 y UC-21", frs="FR-048, FR-049, FR-056, FR-061 a FR-065, FR-066, FR-070, FR-070.1, FR-071 a FR-075, FR-125 a FR-127, A-14, RB-18",
    acceso="Desde UI-02, UI-03, UI-05, UI-10 o UI-11, o tras emitir en UI-08.",
    objetivo="Conocer el estado completo de una factura (documento, entrega y cobro), operar sobre ella y entender qué pasó.",
    elementos=[
        (1, "Tres estados independientes", "Documento (borrador…rectificada), entrega (cola…rebotada) y cobro (pendiente, vencida, pagada, incobrable)", "Solo lectura; cada uno con su texto y color.", "«Pagada» solo aparece si hay cobro conciliado; incobrable, anulada y rectificada nunca equivalen a pagada (RB-18)."),
        (2, "Barra de acciones", "Descargar PDF, Reenviar, Rectificar, Pausar seguimiento, Declarar incobrable", "Se habilitan según el estado y el rol (el estado del documento decide qué es posible).", "Rectificar y declarar incobrable piden permiso administrativo y aprobación (UI-10)."),
        (3, "Resumen económico", "Base, impuestos, total, cobrado y pendiente", "Pulsar «Pendiente» muestra los movimientos asociados.", "Importes con precisión decimal; coinciden con el PDF."),
        (4, "Pestañas", "Líneas, Envíos, Cobros, Comentarios, Adjuntos, Historial", "Cambian el contenido sin salir de la factura.", "El historial recoge quién cambió qué y cuándo (FR-048)."),
        (5, "Tabla de envíos", "Fecha, canal, destinatario, estado, original o reintento, plantilla y versión usada", "«Corregir contacto y reintentar» reenvía el mismo documento.", "Un reintento nunca crea otra factura ni otro número (FR-064)."),
        (6, "Aviso de rebote", "Destinatario e incidencia abierta", "Enlace a la incidencia (UI-13).", "La factura no se marca como notificada hasta que haya un envío correcto (FR-063)."),
        (7, "Seguimiento de cobro", "Próximo recordatorio, plazo pactado, pausa con motivo y fecha de revisión", "«Pausar seguimiento» exige motivo y fecha de revisión.", "Durante la pausa no salen correos, pero internamente sigue pendiente y alguien debe revisarla (FR-075)."),
        (8, "Panel de comentarios y adjuntos", "Comentarios con menciones y notas restringidas a administradores; adjuntos con tipo y descripción", "Menciona con @; descarga según permisos.", "Mencionar a quien no tiene acceso se impide (UC-21 E2)."),
    ],
    situaciones=[
        ("Éxito (reenvío)", "Nuevo intento marcado como reintento; estado de entrega actualizado.", "UI-09."),
        ("Rebote o fallo de envío", "Aviso (6), incidencia abierta y responsable notificado.", "Corregir contacto y reintentar, o UI-13."),
        ("Factura emitida con error", "El botón Rectificar abre el editor en modo rectificativa; no hay edición directa.", "UI-08 (rectificativa) y UI-10 si requiere aprobación."),
        ("Periodo cerrado", "Acciones económicas deshabilitadas con explicación.", "Procedimiento excepcional auditado (UI-18)."),
    ])
def ui09(c):
    x, y, w = c.shell("Factura A-000123", "Facturas", role=2, crumbs="Operación / Facturas / A-000123",
                      action=[("Descargar PDF", "secondary"), ("Reenviar", "secondary"), ("Rectificar", "secondary"),
                              ("Declarar incobrable", "danger")])
    c.mark(2, 540, 72)
    bx = x
    for lb, k in [("Emitida", "info"), ("Entrega: rebotada", "bad"), ("Cobro: vencida", "bad"), ("Seguimiento pausado hasta 12/12", "warn")]:
        bx += c.badge(bx, y - 12, lb, k) + 8
    c.text(x, y + 22, "Constructora Alfa S.L. · NIF B00000001 · Emitida 01/12/2026 · Vence 06/12/2026 (plazo general de 5 días)", 12, 400, C["mute"])
    c.mark(1, bx + 8, y - 14)
    c.card(x, y + 40, 380, 150, "Resumen económico")
    for i, (a, b, k) in enumerate([("Base imponible", "735,54 €", None), ("IVA 21 %", "154,46 €", None), ("Total", "890,00 €", None), ("Cobrado", "0,00 €", None), ("Pendiente", "890,00 €", "bad")]):
        yy = y + 94 + i * 18
        c.text(x + 16, yy, a, 12, 500 if k else 400, C["neu"])
        c.text(x + 364, yy, b, 12.5, 700 if k else 500, C["bad"] if k else C["ink"], "end")
    c.mark(3, x + 376, y + 42)
    c.card(x + 396, y + 40, w - 396, 150, "Seguimiento de cobro")
    c.text(x + 412, y + 104, "Último aviso: recordatorio de vencimiento (06/12)", 12.5)
    c.text(x + 412, y + 126, "Próximo recordatorio de impago: 12/12 (suspendido)", 12.5, 600, C["warn"])
    c.text(x + 412, y + 148, "Motivo de la pausa: el cliente revisa una incidencia con su departamento financiero", 11.5, 400, C["mute"])
    c.text(x + 412, y + 168, "Fecha de revisión: 12/12/2026 · Pausado por Luis Pérez", 11.5, 400, C["mute"])
    c.button(x + w - 190, y + 150, "Reanudar recordatorios", "secondary", 176, 30)
    c.mark(7, x + w - 4, y + 42)
    c.tabs(x, y + 208, ["Líneas", "Envíos (2)", "Cobros (0)", "Comentarios (3)", "Adjuntos (1)", "Historial"], 1, x + w)
    c.mark(4, x + w - 6, y + 204)
    c.banner(x, y + 256, w, "bad", "El correo a ana.ruiz@alfa.example rebotó. La factura no consta como notificada. Incidencia INC-0042 abierta.", h=40, action="Ver incidencia")
    c.mark(6, x + w + 2, y + 256)
    cols = [("Fecha", 140), ("Canal", 90), ("Destinatario", 250), ("Estado", 130), ("Tipo", 110), ("Plantilla", 150), ("", 160)]
    rows = [["01/12 00:02", "Correo", "ana.ruiz@alfa.example", ("b", "bad", "Rebotado"), ("b", "neu", "Original"), "Factura v6", ""],
            ["01/12 09:15", "Correo", "pedro@alfa.example", ("b", "ok", "Entregado"), ("b", "info", "Reintento"), "Factura v6", ""]]
    c.table(x, y + 312, cols, rows, rowh=36, w=1030)
    c.button(x + 868, y + 352, "Corregir contacto", "secondary", 150, 28)
    c.mark(5, x + 1020, y + 316)
    c.card(x, y + 440, w, 200, "Comentarios y adjuntos")
    c.text(x + 16, y + 486, "Luis Pérez · hace 2 h", 11.5, 700, C["neu"])
    c.text(x + 16, y + 504, "@Marta Gil el cliente pide una semana, dejo el seguimiento pausado hasta el 12.", 12.5)
    c.text(x + 16, y + 534, "Marta Gil · hace 1 h", 11.5, 700, C["neu"])
    c.badge(x + 160, y + 520, "Nota restringida a administradores", "warn")
    c.text(x + 16, y + 552, "Descuento negociado en el contrato: no mencionar al cliente.", 12.5)
    c.input(x + 16, y + 580, 640, "", "Escribe un comentario… usa @ para mencionar", h=34, placeholder=True)
    c.checkbox(x + 670, y + 589, "Solo administradores", False, 12)
    c.button(x + 840, y + 580, "Comentar", "primary", 100, 34)
    c.text(x + 700, y + 486, "Adjuntos", 12, 700, C["neu"])
    c.text(x + 700, y + 506, "Justificante-cliente.pdf · Justificante · 214 KB", 12)
    c.button(x + 700, y + 524, "Subir adjunto", "secondary", 120, 28)
    c.mark(8, x + w - 4, y + 442)


# ----------------------------------------------------------------------------- UI-10
@pantalla(
    id="UI-10", nombre="Bandeja de aprobaciones", file="UI-10-aprobaciones", size=(1280, 860),
    actores="Usuario operativo (solicita y consulta las suyas), administrador (resuelve) y superadministrador (resuelve por encima del umbral)",
    ucs="UC-16 (origen en UC-08, UC-09, UC-12, UC-15 y UC-19)", frs="FR-036, FR-050, FR-070, FR-079, FR-080, FR-080.1, FR-080.2, A-13, RB-11",
    acceso="Menú «Aprobaciones», aviso en UI-02 o notificación (UI-12).",
    objetivo="Resolver con criterio (y rapidez, también desde el móvil) las operaciones sensibles pendientes, entendiendo por qué requieren aprobación.",
    elementos=[
        (1, "Pestañas", "Pendientes de mí, Mis solicitudes, Resueltas", "El solicitante ve su estado (pendiente, aprobada, rechazada) y el comentario del aprobador.", "Contador de pendientes en la pestaña."),
        (2, "Lista de solicitudes", "Tipo, cliente, solicitante, importe, antigüedad", "Seleccionar muestra el detalle a la derecha.", "Ordenada por antigüedad; las más antiguas resaltadas."),
        (3, "«Por qué requiere aprobación»", "Regla que se activó y quién debe resolver", "Texto explicativo generado desde la regla configurada.", "Permite entender el motivo sin consultar a nadie."),
        (4, "Datos del cambio (antes / después)", "Descuento, precio, importe, factura o deuda afectados", "Enlace al elemento afectado.", "Se ve exactamente qué se aprobará."),
        (5, "Comentario del aprobador", "Texto libre", "Se guarda y se notifica al solicitante.", "Obligatorio al rechazar."),
        (6, "Botones «Aprobar» y «Rechazar»", "—", "Aprobar continúa la operación original; rechazar la cancela y notifica.", "Tras pulsar, se deshabilitan hasta recibir respuesta (NFR-10)."),
        (7, "«Reasignar aprobación»", "Administrador destino", "Cambia el aprobador si el original no está disponible.", "La reasignación queda registrada (FR-080.2)."),
        (8, "Aviso de separación de funciones", "Motivo", "Impide aprobar la propia solicitud cuando la regla lo exige.", "El botón Aprobar se deshabilita y se explica (UC-16 E1)."),
    ],
    situaciones=[
        ("Éxito (aprobada)", "La operación original continúa y se notifica al solicitante.", "Se vuelve al elemento (UI-09, UI-06, UI-14…)."),
        ("Rechazada", "La operación se cancela con el comentario visible.", "Bandeja; el solicitante ve la decisión."),
        ("Autoaprobación", "Aviso (8) y botón deshabilitado.", "Reasignar o esperar a otro aprobador."),
        ("Importe sobre el umbral del administrador", "Se indica que lo resuelve el superadministrador (A1).", "Reasignación automática al nivel superior."),
    ])
def ui10(c):
    x, y, w = c.shell("Aprobaciones", "Aprobaciones", role=2, crumbs="Operación / Aprobaciones")
    c.tabs(x, y - 10, ["Pendientes de mí (3)", "Mis solicitudes", "Resueltas"], 0, x + w)
    c.mark(1, x + 190, y - 14)
    cols = [("Tipo", 170), ("Cliente", 160), ("Solicitante", 100), ("Importe", 90), ("Hace", 60)]
    rows = [[("b", "info", "Descuento 15 %"), "Taller Sur S.L.", "Luis Pérez", ("num", "—"), "3 h"],
            [("b", "warn", "Factura importe alto"), "Nordic Parts AB", "Marta Gil", ("num", "14.500 €"), "5 h"],
            [("b", "neu", "Cambio de rango"), "Logística Brisa", "Ana López", ("num", "+360 €"), "1 d"]]
    c.table(x, y + 40, cols, rows, rowh=40, hl=0, w=580)
    c.mark(2, x + 586, y + 38)
    dx = x + 600
    dw = w - 600
    c.card(dx, y + 40, dw, 620, "Descuento 15 % · Taller Sur S.L.")
    c.text(dx + 16, y + 90, "Solicitado por Luis Pérez · hace 3 h", 11.5, 400, C["mute"])
    c.banner(dx + 16, y + 106, dw - 32, "info", "Por qué: supera el umbral de administrador.", h=38)
    c.text(dx + 16, y + 166, "Lo resuelve un superadministrador.", 12, 600, C["neu"])
    c.mark(3, dx + dw - 6, y + 108)
    c.text(dx + 16, y + 204, "Cambio solicitado", 12.5, 700)
    for i, (a, b) in enumerate([("Descuento", "0 %  →  15 % durante 6 meses"), ("Tarifa mensual", "890,00 €  →  756,50 €"), ("Ahorro estimado del cliente", "801,00 € en 6 meses")]):
        c.text(dx + 16, y + 232 + i * 26, a, 12, 400, C["neu"])
        c.text(dx + dw - 16, y + 232 + i * 26, b, 12.5, 600, C["ink"], "end")
        c.line(dx + 16, y + 240 + i * 26, dx + dw - 16, y + 240 + i * 26)
    c.mark(4, dx + dw - 6, y + 194)
    c.textarea(dx + 16, y + 348, dw - 32, 80, "Comentario (obligatorio al rechazar)", "Aprobado: volumen acordado con dirección.")
    c.mark(5, dx + dw - 6, y + 342)
    c.button(dx + 16, y + 452, "Rechazar", "danger", 110)
    c.button(dx + 136, y + 452, "Aprobar", "primary", 110)
    c.mark(6, dx + 256, y + 450)
    c.button(dx + 16, y + 500, "Reasignar aprobación", "secondary", 174)
    c.mark(7, dx + 196, y + 498)
    c.banner(dx + 16, y + 548, dw - 32, "warn", "No puedes aprobar tu propia solicitud.", h=38)
    c.mark(8, dx + dw - 6, y + 548)
    c.text(dx + 16, y + 604, "Aviso (8) solo si solicitante y aprobador coinciden.", 11, 400, C["mute"])


# ----------------------------------------------------------------------------- UI-11
@pantalla(
    id="UI-11", nombre="Cobros y conciliación", file="UI-11-conciliacion", size=(1280, 880),
    actores="Usuario operativo (cobros de sus clientes), administrador y superadministrador",
    ucs="UC-17", frs="FR-011, FR-066 a FR-069, FR-067.1, FR-067.2, FR-069.1, NFR-10, NFR-17, NFR-27, RB-10, RB-18",
    acceso="Menú «Cobros», aviso «Por conciliar» de UI-02 o pestaña Cobros de UI-09.",
    objetivo="Revisar los cobros que el sistema no ha podido asociar con certeza, resolver diferencias y poder deshacer una conciliación errónea con trazabilidad.",
    elementos=[
        (1, "Pestañas", "Por conciliar, Conciliados, Con diferencia", "Contador de cada estado.", "—"),
        (2, "Lista de movimientos", "Fecha, fuente (Stripe simulado), referencia, importe, concepto", "Seleccionar abre el detalle.", "Un evento repetido se ignora y se muestra «duplicado ignorado» (FR-067.1)."),
        (3, "Facturas candidatas", "Facturas con puntuación y motivo de coincidencia (importe, referencia, cliente)", "«Conciliar con esta» asocia el movimiento.", "Si hay varias candidatas con el mismo importe nunca se elige sola: la decide una persona."),
        (4, "Diferencia de importe", "Esperado, recibido y diferencia (faltante o sobrante)", "El movimiento se asocia pero la factura no pasa a pagada.", "Se señala la diferencia en rojo (FR-068, RB-10)."),
        (5, "Conclusión de la revisión", "Texto y decisión (a la espera de cobro, aceptada por dirección…)", "Registra quién y cuándo revisó.", "Obligatoria para cerrar una diferencia (FR-069)."),
        (6, "«Revertir conciliación»", "Motivo", "Deshace sin borrar el evento; queda quién la hizo, quién la revirtió y por qué.", "Motivo obligatorio; confirmación explícita (FR-069.1)."),
    ],
    situaciones=[
        ("Éxito", "Factura asociada; si el total coincide, pasa a «Pagada» y se notifica al responsable.", "UI-09 o siguiente movimiento."),
        ("Cobro sin referencia clara", "Permanece «Por conciliar» con candidatas.", "Decisión manual."),
        ("Importe distinto", "Se muestra la diferencia (4) y no se marca como pagada.", "Registrar conclusión."),
        ("Evento duplicado", "Se responde «ya procesado»: no se crea un segundo cobro ni se cambia el saldo; queda constancia.", "—"),
        ("Fallo al guardar la conciliación", "El registro del cobro y el cambio de saldo son una sola operación: si falla, no se guarda ninguna de las dos y se muestra «No se ha podido conciliar; inténtalo de nuevo».", "Reintentar; el cobro sigue «Por conciliar»."),
    ])
def ui11(c):
    x, y, w = c.shell("Cobros y conciliación", "Cobros", role=1, crumbs="Operación / Cobros")
    c.tabs(x, y - 10, ["Por conciliar (3)", "Conciliados", "Con diferencia (2)"], 0, x + w)
    c.mark(1, x + 190, y - 14)
    cols = [("Fecha", 90), ("Fuente", 110), ("Referencia", 120), ("Importe", 100), ("Concepto", 130)]
    rows = [["08/12", "Stripe (sim.)", "pi_0001", ("num", "890,00 €"), "Cuota diciembre"],
            ["08/12", "Stripe (sim.)", "—", ("num", "900,00 €"), "Pago"],
            ["07/12", "Stripe (sim.)", "pi_0003", ("num", "890,00 €"), "Cuota diciembre"]]
    c.table(x, y + 40, cols, rows, rowh=40, hl=0, w=550)
    c.badge(x, y + 212, "Evento duplicado ignorado ×1 (pi_0003)", "neu")
    c.mark(2, x + 556, y + 38)
    dx = x + 570
    dw = w - 570
    c.card(dx, y + 40, dw, 330, "Movimiento pi_0001 · 890,00 €")
    c.text(dx + 16, y + 92, "Facturas candidatas", 12.5, 700)
    cols2 = [("Factura", 76), ("Cliente", 116), ("Importe", 80), ("Coincide", 76), ("", 86)]
    rows2 = [["A-000118", "Constructora Alfa", ("num", "890,00 €"), ("b", "warn", "Importe"), ("btn", "Elegir")],
             ["A-000121", "Logística Brisa", ("num", "890,00 €"), ("b", "warn", "Importe"), ("btn", "Elegir")]]
    c.table(dx + 16, y + 106, cols2, rows2, rowh=36, w=dw - 32)
    c.text(dx + 16, y + 234, "Dos facturas con el mismo importe: decide una persona.", 11.5, 400, C["mute"])
    c.mark(3, dx + dw - 6, y + 94)
    c.card(dx, y + 384, dw, 290, "Diferencia de importe · movimiento de 900,00 €")
    for i, (a, b, k) in enumerate([("Factura A-000125 (esperado)", "1.000,00 €", None), ("Recibido", "900,00 €", None), ("Diferencia pendiente", "−100,00 €", "bad")]):
        c.text(dx + 16, y + 452 + i * 24, a, 12.5, 400, C["neu"])
        c.text(dx + dw - 16, y + 452 + i * 24, b, 12.5, 700, C["bad"] if k else C["ink"], "end")
    c.mark(4, dx + dw - 6, y + 386)
    c.textarea(dx + 16, y + 540, dw - 32, 56, "Conclusión de la revisión", "Pendiente de recibir los 100,00 € restantes.")
    c.mark(5, dx + dw - 6, y + 534)
    c.button(dx + 16, y + 618, "Registrar conclusión", "primary", 170, 32)
    c.button(dx + dw - 190, y + 618, "Revertir conciliación…", "danger", 174, 32)
    c.mark(6, dx + dw - 6, y + 614)


# ----------------------------------------------------------------------------- UI-12
@pantalla(
    id="UI-12", nombre="Notificaciones y alertas", file="UI-12-notificaciones", size=(1280, 860),
    actores="Todos los usuarios internos (el administrador además ve la bandeja global)",
    ucs="UC-22", frs="FR-081, FR-082, FR-083, FR-085, FR-086, RB-16",
    acceso="Campana de la barra superior, menú o enlace desde UI-02.",
    objetivo="Recibir los eventos relevantes, distinguir los informativos de los que requieren acción y elegir qué recibir y por dónde.",
    elementos=[
        (1, "Pestañas y selector de bandeja", "Todas, Requieren acción, Informativas; Mi bandeja / Global (administrador)", "Filtran la lista.", "La bandeja global solo la ve el administrador."),
        (2, "Notificación que requiere acción", "Título, cliente, prioridad, hora y estado «Pendiente»", "«Abrir» lleva al elemento; se resuelve atendiendo lo notificado.", "No tiene botón «Marcar leída»: leído no es resuelto (RB-16)."),
        (3, "Notificación informativa", "Título, cliente y hora", "«Marcar leída» la archiva.", "Solo estas se pueden marcar como leídas."),
        (4, "Aviso al intentar marcar como leída una que requiere acción", "Motivo", "La notificación sigue pendiente.", "UC-22 E1."),
        (5, "Preferencias de recepción", "Por tipo de evento: en la aplicación, por correo o resumen diario", "Cambios inmediatos.", "El superadministrador puede reducir el ruido sin perder alertas obligatorias."),
        (6, "Alertas configurables", "Regla, umbral y destinatario (p. ej. «factura vencida más de 15 días»)", "Añadir, activar o desactivar.", "Solo reglas dentro del conjunto cerrado de condiciones y de los permisos del usuario (FR-085)."),
    ],
    situaciones=[
        ("Éxito", "Estado actualizado (leída) y contador de la campana descontado.", "UI-12."),
        ("Marcar leída una que requiere acción", "Aviso (4); permanece pendiente.", "Abrir y resolver."),
        ("Sin notificaciones", "Mensaje «Todo al día».", "—"),
    ])
def ui12(c):
    x, y, w = c.shell("Notificaciones", "Trabajo diario", role=2, crumbs="Notificaciones", notif=5)
    c.tabs(x, y - 10, ["Todas", "Requieren acción (5)", "Informativas"], 1, x + 600)
    c.rect(x + 620, y - 12, 150, 30, fill="#fff", r=15)
    c.text(x + 636, y + 8, "Bandeja: Global ▾", 12, 600)
    c.mark(1, x + 780, y - 14)
    lw = 640
    items = [("bad", "Requiere acción", "Factura A-000123 vencida (8 días)", "Constructora Alfa S.L. · hace 1 h", True),
             ("bad", "Requiere acción", "Rebote de correo en A-000131", "Estudio Mirador S.L. · hace 2 h", True),
             ("warn", "Requiere acción", "Pago 900,00 € con diferencia", "Logística Brisa S.A. · hace 3 h", True),
             ("ok", "Informativa", "Pago 890,00 € conciliado", "Nordic Parts AB · hace 5 h", False),
             ("neu", "Informativa", "Revisión anual iniciada", "Campaña 2027 · ayer", False)]
    for i, (k, lab, t, s, act) in enumerate(items):
        yy = y + 36 + i * 80
        c.rect(x, yy, lw, 70, fill="#fff", r=8)
        c.rect(x, yy, 5, 70, fill={"bad": C["bad"], "warn": "#D97706", "ok": C["ok"], "neu": "#94A3B8"}[k], stroke="none", r=0)
        c.badge(x + 20, yy + 12, lab, "bad" if act and k == "bad" else ("warn" if act else "neu"))
        c.text(x + 20, yy + 46, t, 13.5, 600)
        c.text(x + 20, yy + 62, s, 11.5, 400, C["mute"])
        if act:
            c.button(x + lw - 100, yy + 18, "Abrir", "primary", 84, 30)
            c.text(x + lw - 112, yy + 58, "Pendiente hasta resolver", 10.5, 500, C["bad"], "end")
        else:
            c.button(x + lw - 160, yy + 18, "Marcar leída", "secondary", 144, 30)
    c.mark(2, x + lw + 6, y + 40)
    c.mark(3, x + lw + 6, y + 36 + 3 * 80 + 4)
    c.banner(x, y + 450, lw, "info", "«Pago con diferencia» requiere acción: se queda pendiente hasta resolverla.", h=40)
    c.mark(4, x + lw + 6, y + 450)
    px = x + lw + 30
    pw = w - lw - 30
    c.card(px, y + 36, pw, 290, "Preferencias de recepción")
    c.text(px + 200, y + 92, "App", 11.5, 700, C["neu"], "middle")
    c.text(px + 260, y + 92, "Correo", 11.5, 700, C["neu"], "middle")
    c.text(px + 322, y + 92, "Resumen", 11.5, 700, C["neu"], "middle")
    for i, (lb, a, b, d) in enumerate([("Pago confirmado", True, False, True), ("Factura vencida", True, True, False),
                                     ("Rebote de correo", True, True, False), ("Aprobación rechazada", True, False, False),
                                     ("Revisión anual pendiente", True, False, True)]):
        yy = y + 108 + i * 32
        c.text(px + 16, yy + 14, lb, 12.5)
        for dx_, on in zip((182, 242, 312), (a, b, d)):
            c.toggle(px + dx_, yy, on)
    c.mark(5, px + pw - 6, y + 38)
    c.card(px, y + 342, pw, 200, "Alertas configurables")
    c.text(px + 16, y + 408, "Facturas vencidas más de", 12.5)
    c.input(px + 176, y + 392, 50, "", "15", h=28)
    c.text(px + 234, y + 408, "días", 12.5)
    c.toggle(px + pw - 56, y + 392, True)
    c.text(px + 16, y + 452, "Deuda de un cliente superior a", 12.5)
    c.input(px + 196, y + 436, 84, "", "5.000 €", h=28)
    c.toggle(px + pw - 56, y + 436, False)
    c.button(px + 16, y + 488, "+ Añadir alerta", "secondary", 130, 30)
    c.mark(6, px + pw - 6, y + 344)


# ----------------------------------------------------------------------------- UI-13
@pantalla(
    id="UI-13", nombre="Incidencias de facturación", file="UI-13-incidencias", size=(1280, 900),
    actores="Usuario operativo (clientes asignados), administrador y superadministrador (notas restringidas: administrador)",
    ucs="UC-20 y UC-21", frs="FR-076, FR-077, FR-078, FR-012, FR-125 a FR-127, NFR-16, NFR-25",
    acceso="Menú «Incidencias», aviso de rebote en UI-09 o pestaña Incidencias de UI-05.",
    objetivo="Dar seguimiento interno a un problema de facturación, con comentarios, adjuntos y resolución, sin ser un sistema de tickets para clientes.",
    elementos=[
        (1, "Lista de incidencias", "Título, cliente, factura, prioridad, estado, responsable", "Seleccionar abre el detalle; filtros por estado, prioridad y responsable.", "Un operativo solo ve las de sus clientes."),
        (2, "Botón «+ Nueva incidencia»", "Cliente, factura (opcional), título, prioridad, responsable", "Crea la incidencia; también se crean automáticamente (p. ej. rebote).", "Las automáticas indican su origen."),
        (3, "Cabecera de la incidencia", "Estado (abierta, en curso, cerrada), prioridad, responsable, cliente y factura", "Cambios con registro.", "—"),
        (4, "Casilla «Pausar recordatorios de la factura»", "Sí/No", "Mientras la incidencia afecta al cobro, la factura no recibe avisos automáticos.", "Se reactivan al cerrar o reanudar; queda visible en UI-09."),
        (5, "Hilo de comentarios", "Texto, autor, fecha, menciones", "Escribir con @ para mencionar; notifica a la persona mencionada.", "No se puede mencionar a quien no tiene acceso al elemento (UC-21 E2)."),
        (6, "Comentario restringido", "Solo administradores", "Casilla «Solo administradores» al comentar.", "Un operativo no ve estas notas."),
        (7, "Adjuntos", "Nombre, tipo, descripción y tamaño", "Subir y descargar según permisos del cliente o factura.", "Formatos y tamaños limitados; un archivo ejecutable se rechaza con el motivo (NFR-25)."),
        (8, "«Cerrar incidencia»", "Resolución (obligatoria)", "Cierra y reactiva los recordatorios si estaban pausados.", "No deja cerrar sin resolución (UC-20 E1)."),
    ],
    situaciones=[
        ("Éxito (cierre)", "Incidencia cerrada con su resolución y recordatorios reactivados.", "Lista; la factura (UI-09) lo refleja."),
        ("Adjunto no permitido", "Mensaje con formatos y tamaño permitidos.", "Elegir otro archivo."),
        ("Cerrar sin resolución", "El campo se marca y se explica.", "Completar resolución."),
        ("Incidencia automática por rebote", "Aparece ya abierta con el contexto del envío.", "Corregir contacto en UI-09 y cerrar."),
    ])
def ui13(c):
    x, y, w = c.shell("Incidencias", "Incidencias", role=1, crumbs="Operación / Incidencias",
                      action=[("+ Nueva incidencia", "primary")])
    c.mark(2, c.w - 24, 70)
    cols = [("Incidencia", 190), ("Cliente", 130), ("Prio.", 70), ("Estado", 100)]
    rows = [["Correo no recibido", "Constructora Alfa", ("b", "bad", "Alta"), ("b", "info", "En curso")],
            ["NIF incorrecto", "Estudio Mirador", ("b", "warn", "Media"), ("b", "neu", "Abierta")],
            ["Pago no localizado", "Logística Brisa", ("b", "warn", "Media"), ("b", "neu", "Abierta")]]
    c.input(x, y + 20, 200, "Estado", "Abiertas", select=True, h=30)
    c.input(x + 210, y + 20, 200, "Responsable", "Todos", select=True, h=30)
    c.table(x, y + 70, cols, rows, rowh=40, hl=0, w=490)
    c.mark(1, x + 496, y + 68)
    dx = x + 520
    dw = w - 520
    c.card(dx, y + 12, dw, 640, "Correo no recibido")
    c.badge(dx + 190, y + 18, "En curso", "info")
    c.mark(3, dx + dw - 6, y + 14)
    c.text(dx + 16, y + 62, "Constructora Alfa S.L. · A-000123 · Resp.: Luis Pérez", 12, 400, C["mute"])
    c.text(dx + 16, y + 80, "Origen: automático (rebote de correo)", 11.5, 400, C["mute"])
    c.checkbox(dx + 16, y + 100, "Pausar recordatorios de la factura mientras esté abierta", True, 12.5)
    c.mark(4, dx + dw - 6, y + 100)
    c.text(dx + 16, y + 148, "Comentarios", 12.5, 700)
    c.text(dx + 16, y + 172, "Luis Pérez · hace 2 h", 11.5, 700, C["neu"])
    c.text(dx + 16, y + 190, "Llamo a Ana para confirmar el correo. @Marta Gil por si no contesta.", 12.5)
    c.mark(5, dx + dw - 6, y + 160)
    c.text(dx + 16, y + 222, "Marta Gil · hace 1 h", 11.5, 700, C["neu"])
    c.badge(dx + 150, y + 208, "Solo administradores", "warn")
    c.text(dx + 16, y + 240, "Ojo: el cliente negocia rebaja en el próximo contrato.", 12.5)
    c.mark(6, dx + dw - 6, y + 220)
    c.input(dx + 16, y + 272, dw - 32, "", "Escribe un comentario… @ para mencionar", h=34, placeholder=True)
    c.checkbox(dx + 16, y + 318, "Solo administradores", False, 12)
    c.text(dx + 16, y + 372, "Adjuntos", 12.5, 700)
    c.text(dx + 16, y + 394, "Captura-rebote.png · 118 KB", 12)
    c.button(dx + 16, y + 408, "Subir adjunto", "secondary", 130, 30)
    c.banner(dx + 160, y + 406, dw - 176, "bad", "«.exe» no permitido: usa PDF, PNG o JPG.", h=34)
    c.mark(7, dx + dw - 6, y + 372)
    c.textarea(dx + 16, y + 480, dw - 32, 56, "Resolución (obligatoria para cerrar)", "Contacto corregido; reenviada la factura.")
    c.button(dx + dw - 190, y + 556, "Cerrar incidencia", "primary", 174)
    c.mark(8, dx + dw - 6, y + 474)


# ----------------------------------------------------------------------------- UI-14
@pantalla(
    id="UI-14", nombre="Revisión anual de tarifa", file="UI-14-revision-tarifa", size=(1280, 860),
    actores="Usuario operativo (sus clientes), administrador y superadministrador (aprueba)",
    ucs="UC-09 (con UC-16)", frs="FR-032, FR-034, FR-035, FR-036, FR-036.1, RB-04",
    acceso="Menú «Revisión de tarifas» o aviso «Revisiones anuales» de UI-02.",
    objetivo="Revisar una vez al año el rango de facturación de cada cliente, con dato y fuente, y aprobar con control el cambio de tarifa sin tocar el pasado.",
    elementos=[
        (1, "Cabecera de la campaña", "Año, pendientes y progreso", "Muestra cuántos clientes quedan por revisar.", "—"),
        (2, "Estado de cada revisión", "Pendiente de dato, pendiente de aprobación, aprobada, rechazada", "Filtra la tabla.", "Si el dato no está disponible la revisión queda pendiente (A1)."),
        (3, "Facturación anual verificada", "Importe, fuente y fecha del dato", "Entrada manual (o fuente simulada) con referencia.", "Fuente y fecha son obligatorias."),
        (4, "Rango propuesto", "Rango calculado según la tabla de tarifas", "Se calcula solo; no se aplica solo.", "Siempre hay validación humana (FR-036)."),
        (5, "Cambio de precio", "Precio actual → precio nuevo y diferencia", "Informativo.", "Se registra quién aprueba, cuándo y los dos precios (FR-034)."),
        (6, "Fecha de efecto", "Fecha desde la que aplica", "Editable antes de aprobar.", "No se emiten facturas retroactivas (FR-036.1)."),
        (7, "Botones «Aprobar» y «Rechazar»", "Comentario", "Aprobar crea la solicitud o la resuelve según el rol; rechazar mantiene la tarifa.", "Si hay que aprobar por otro rol, se explica."),
        (8, "Aviso de impacto de una corrección antigua", "Meses afectados e importe potencial", "El sistema calcula, pero no emite nada.", "Cualquier regularización exige una acción explícita y aprobada (UC-09 E1)."),
    ],
    situaciones=[
        ("Éxito (aprobada)", "Nueva tarifa con fecha de efecto; las facturas anteriores no cambian.", "UI-14."),
        ("Dato no disponible", "La revisión queda pendiente y avisa al responsable.", "Introducir el dato más tarde."),
        ("Rechazada", "Se mantiene la tarifa actual.", "UI-14."),
        ("Corrección de una revisión anterior", "Aviso (8) con impacto.", "UI-10 para aprobar la regularización."),
    ])
def ui14(c):
    x, y, w = c.shell("Revisión anual de tarifas · campaña 2027", "Revisión de tarifas", role=1,
                      crumbs="Operación / Revisión de tarifas")
    c.progress(x, y + 6, 360, 87, "33 de 38 clientes con dato · 5 pendientes")
    c.mark(1, x + 372, y - 2)
    bx = x + 410
    for lb, k in [("Pend. dato (5)", "neu"), ("Pend. aprobación (8)", "warn"), ("Aprobadas (22)", "ok"), ("Rechazadas (3)", "bad")]:
        bx += c.badge(bx, y - 4, lb, k) + 8
    c.mark(2, bx + 4, y - 6)
    cols = [("Cliente", 160), ("Actual", 56), ("Fact. anual", 110), ("Fuente · fecha", 130), ("Propuesto", 90), ("Precio", 120), ("Efecto", 76), ("Estado", 130), ("", 90)]
    rows = [["Taller Sur S.L.", "A", ("num", "6.200.000 €"), "Cuentas · 30/11", ("b", "info", "Rango C"), "890 → 1.250 €", "01/02/27", ("b", "warn", "Pend. aprob."), ("btn", "Revisar")],
            ["Nordic Parts AB", "B", "—", "—", "—", "—", "—", ("b", "neu", "Pend. dato"), ("btn", "Introducir")],
            ["Logística Brisa S.A.", "B", ("num", "4.100.000 €"), "Cuentas · 28/11", ("b", "neu", "Rango B"), "890 → 890 €", "—", ("b", "ok", "Sin cambio"), ""],
            ["Estudio Mirador S.L.", "A", ("num", "900.000 €"), "Registro · 02/12", ("b", "neu", "Rango A"), "340 → 340 €", "—", ("b", "ok", "Sin cambio"), ""]]
    c.table(x, y + 40, cols, rows, rowh=42, hl=0, w=w - 4)
    c.mark(3, x + 400, y + 36)
    c.mark(4, x + 700, y + 36)
    c.mark(5, x + 820, y + 36)
    c.card(x, y + 270, 520, 250, "Taller Sur S.L. · propuesta de cambio de rango")
    c.input(x + 16, y + 344, 150, "Fact. anual verificada", "6.200.000 €")
    c.input(x + 176, y + 344, 170, "Fuente", "Cuentas anuales", select=True)
    c.input(x + 356, y + 344, 148, "Fecha del dato", "30/11/2026")
    c.input(x + 16, y + 412, 180, "Fecha de efecto", "01/02/2027")
    c.text(x + 210, y + 430, "No se emiten facturas retroactivas.", 12, 400, C["mute"])
    c.mark(6, x + 516, y + 272)
    c.textarea(x + 16, y + 468, 300, 40, "", "Comentario del aprobador")
    c.button(x + 330, y + 470, "Rechazar", "danger", 80, 32)
    c.button(x + 420, y + 470, "Aprobar", "primary", 84, 32)
    c.mark(7, x + 516, y + 472)
    c.banner(x + 540, y + 270, w - 540, "warn", "Corrección de 2026: impacto potencial 6 × 360 € = 2.160 €.", h=44)
    c.text(x + 540, y + 340, "El sistema solo calcula el impacto. No emite facturas retroactivas:", 12, 400, C["mute"])
    c.text(x + 540, y + 358, "toda regularización es explícita y pasa por aprobación (UI-10).", 12, 400, C["mute"])
    c.button(x + 540, y + 376, "Preparar regularización…", "secondary", 200, 32)
    c.mark(8, x + w - 6, y + 272)


# ----------------------------------------------------------------------------- UI-15
@pantalla(
    id="UI-15", nombre="Asignación de clientes y acciones masivas", file="UI-15-asignaciones", size=(1280, 900),
    actores="Administrador y superadministrador",
    ucs="UC-03", frs="FR-008, FR-013 a FR-016, FR-014.1, FR-026, FR-122 a FR-124, NFR-13, RB-12",
    acceso="Menú «Asignaciones» o «Reasignar» en la ficha (UI-05); también al desactivar un usuario con clientes (UI-21).",
    objetivo="Asignar y reasignar titular y suplente de uno o varios clientes, activar al suplente cuando el titular falta y hacerlo con control previo y resultado claro.",
    elementos=[
        (1, "Selección múltiple", "Casillas por fila y «seleccionar todos los filtrados»", "Activa la barra de acciones.", "Se indica si la selección es de la página o de todos los filtrados."),
        (2, "Barra de acciones masivas", "Número de elementos afectados", "Reasignar, etiquetar o exportar la selección.", "Siempre muestra a cuántos afecta antes de ejecutar (FR-123). No existe acción masiva «marcar como pagadas»."),
        (3, "Selector de titular y suplente", "Dos usuarios operativos distintos", "Búsqueda por nombre.", "«Elige dos usuarios distintos» si falta uno o coinciden (UC-03 E1)."),
        (4, "Resumen de impacto", "Clientes y tareas pendientes que se transferirán al nuevo titular", "Solo informativo.", "El histórico seguirá indicando quién hizo cada acción (FR-016)."),
        (5, "Botón «Confirmar reasignación»", "—", "Ejecuta en segundo plano y abre el resultado.", "Pide confirmación explícita porque es sensible; se deshabilita al pulsar (NFR-10)."),
        (6, "Resultado con éxitos y errores", "Contadores y detalle por cliente con motivo", "Los errores permiten reintentar solo los fallidos.", "Un error en un cliente no detiene los demás (UC-03 E2)."),
        (7, "«Activar suplente»", "Cliente y motivo (baja, vacaciones, fallo)", "El suplente asume la gestión sin perder la titularidad.", "Queda registrado (FR-014.1)."),
    ],
    situaciones=[
        ("Éxito", "Resultado «20 correctas»; tareas transferidas.", "UI-15 con los clientes actualizados."),
        ("Éxito parcial", "Resultado «18 correctas · 2 con error» y motivo por cliente.", "Reintentar los fallidos."),
        ("Mismo usuario como titular y suplente", "No se permite guardar y se explica la regla.", "Corregir selección."),
        ("Cancelación", "No se cambia nada.", "UI-15."),
    ])
def ui15(c):
    x, y, w = c.shell("Asignaciones de clientes", "Asignaciones", role=2, crumbs="Administración / Asignaciones")
    c.input(x, y + 16, 240, "Responsable titular actual", "Luis Pérez", select=True, h=30)
    c.input(x + 250, y + 16, 200, "Estado", "Activo", select=True, h=30)
    cols = [("", 36), ("Cliente", 210), ("Titular", 110), ("Suplente", 110), ("Suplencia", 130), ("Tareas", 60), ("", 150)]
    rows = [[("chk", True), "Constructora Alfa S.L.", "Luis Pérez", "Marta Gil", ("b", "neu", "Titular activo"), ("num", "3"), ("btn", "Activar suplente")],
            [("chk", True), "Logística Brisa S.A.", "Luis Pérez", "Ana López", ("b", "neu", "Titular activo"), ("num", "1"), ""],
            [("chk", True), "Estudio Mirador S.L.", "Luis Pérez", "Ana López", ("b", "warn", "Suplente activo"), ("num", "2"), ""],
            [("chk", False), "Taller Sur S.L.", "Luis Pérez", "Marta Gil", ("b", "neu", "Titular activo"), ("num", "0"), ""]]
    tw_ = w - 4
    c.table(x, y + 66, cols, rows, rowh=38, w=tw_)
    c.mark(1, x + 22, y + 66)
    c.mark(7, x + tw_ - 4, y + 66)
    c.rect(x, y + 270, tw_, 44, fill=C["accent_bg"], stroke=C["accent"], r=8)
    c.text(x + 16, y + 297, "20 clientes seleccionados (de 20 filtrados)", 13, 700, C["accent"])
    c.button(x + tw_ - 400, y + 277, "Reasignar…", "primary", 110, 30)
    c.button(x + tw_ - 280, y + 277, "Etiquetar", "secondary", 90, 30)
    c.button(x + tw_ - 180, y + 277, "Exportar", "secondary", 90, 30)
    c.mark(2, x + tw_ - 4, y + 270)
    pw = 470
    c.card(x, y + 336, pw, 330, "Reasignar 20 clientes")
    c.input(x + 16, y + 396, 210, "Nuevo titular", "Marta Gil", select=True)
    c.input(x + 244, y + 396, 210, "Nuevo suplente", "Marta Gil", select=True, state="error", hint="Elige dos usuarios distintos")
    c.mark(3, x + pw - 6, y + 338)
    c.rect(x + 16, y + 470, pw - 32, 84, fill="#F8FAFC", r=8)
    c.text(x + 30, y + 496, "Afecta a 20 clientes", 12.5, 700)
    c.text(x + 30, y + 518, "14 tareas pendientes pasan al nuevo titular", 12)
    c.text(x + 30, y + 540, "El histórico conserva quién hizo cada acción", 12, 400, C["mute"])
    c.mark(4, x + pw - 6, y + 470)
    c.button(x + 16, y + 580, "Confirmar reasignación", "primary", pw - 32, 38, disabled=True)
    c.mark(5, x + pw - 6, y + 580)
    rx = x + pw + 20
    rw = w - pw - 24
    c.card(rx, y + 336, rw, 330, "Resultado de la última acción masiva")
    c.badge(rx + 16, y + 390, "18 correctas", "ok")
    c.badge(rx + 130, y + 390, "2 con error", "bad")
    c.text(rx + 16, y + 444, "Estudio Mirador S.L.: suplente igual al titular.", 12.5)
    c.text(rx + 16, y + 470, "Taller Sur S.L.: asignación en curso por otro admin.", 12.5)
    c.button(rx + 16, y + 500, "Reintentar los 2 fallidos", "secondary", 190, 30)
    c.mark(6, rx + rw - 6, y + 338)
