# -*- coding: utf-8 -*-
"""Pantallas UI-01 a UI-07 (acceso, trabajo diario, búsqueda, clientes, suscripción, importación)."""
from bocetos_lib import Canvas, C, tw

REG = []


def pantalla(**kw):
    def deco(fn):
        kw["draw"] = fn
        REG.append(kw)
        return fn
    return deco


# ----------------------------------------------------------------------------- UI-01
@pantalla(
    id="UI-01", nombre="Acceso y recuperación de contraseña", file="UI-01-acceso", size=(1280, 720),
    actores="Todos los usuarios internos (superadministrador, administrador y usuario operativo)",
    ucs="UC-01", frs="FR-001, FR-002, FR-005, NFR-03, NFR-15, NFR-19, NFR-29",
    acceso="Dirección de la aplicación, sesión caducada por inactividad o enlace de recuperación recibido por correo.",
    objetivo="Entrar con correo corporativo y contraseña, o recuperar la contraseña mediante un enlace temporal.",
    elementos=[
        (1, "Campo «Correo corporativo»", "Correo electrónico", "Se valida al salir del campo y al enviar.",
         "Si el dominio no es el autorizado: «Usa tu correo corporativo de Turbine»."),
        (2, "Campo «Contraseña» con botón de mostrar/ocultar", "Contraseña (nunca se muestra salvo petición)",
         "Enter envía el formulario.", "No se indica cuál de los dos datos es incorrecto."),
        (3, "Botón «Entrar»", "—", "Abre la sesión y navega a UI-02.",
         "Se deshabilita mientras se procesa (NFR-10)."),
        (4, "Enlace «He olvidado mi contraseña»", "—", "Muestra el panel de recuperación (derecha).", "—"),
        (5, "Aviso de error de acceso", "Motivo comprensible (credenciales, dominio, cuenta desactivada)",
         "Permanece hasta el siguiente intento.", "Mensaje con `role=alert` para lectores de pantalla."),
        (6, "Aviso de bloqueo temporal", "Minutos restantes", "Se muestra tras superar los intentos fallidos.",
         "Protección básica contra fuerza bruta (NFR-29); el número de intentos es configurable (Q-09)."),
        (7, "Campo «Correo» y botón «Enviar enlace»", "Correo corporativo",
         "Envía un enlace temporal; la respuesta es la misma exista o no la cuenta.",
         "Enlace caducado: se explica y se permite pedir otro (UC-01 E4)."),
    ],
    situaciones=[
        ("Éxito", "Sesión abierta con el rol del usuario.", "UI-02 Trabajo diario."),
        ("Credenciales o dominio no válidos / cuenta desactivada", "Aviso (5) sin revelar qué dato falla.",
         "Permanece en UI-01."),
        ("Demasiados intentos", "Aviso (6) y acceso limitado temporalmente.", "Reintento tras el periodo indicado."),
        ("Sesión expirada por inactividad", "Se cierra la sesión y se pide autenticarse de nuevo (A2).",
         "UI-01; tras entrar se vuelve a la pantalla que se estaba usando."),
    ])
def ui01(c):
    c.rect(0, 0, 1280, 720, fill=C["side"], stroke="none", r=0)
    c.text(80, 90, "TURBINE", 30, 800, "#fff")
    c.text(80, 120, "Facturación y cobros · herramienta interna", 14, 400, "#94A3B8")
    # tarjeta login
    c.rect(80, 170, 470, 470, fill="#fff", r=12)
    c.text(112, 220, "Iniciar sesión", 22, 700)
    c.text(112, 244, "Solo para personal de Turbine", 12.5, 400, C["mute"])
    c.banner(112, 262, 406, "bad", "Correo o contraseña incorrectos.", h=36)
    c.mark(5, 528, 262)
    c.input(112, 330, 406, "Correo corporativo", "ana.lopez@turbine.example")
    c.mark(1, 528, 322)
    c.input(112, 396, 406, "Contraseña", "••••••••••", select=False)
    c.text(496, 417, "👁", 13, 400, C["mute"], "middle")
    c.mark(2, 528, 388)
    c.button(112, 452, "Entrar", "primary", 406, 40)
    c.mark(3, 528, 450)
    c.text(112, 520, "He olvidado mi contraseña", 13, 600, C["accent"])
    c.mark(4, 330, 515)
    c.banner(112, 548, 406, "warn", "Acceso bloqueado 10 min por intentos fallidos.", h=36)
    c.mark(6, 528, 548)
    c.text(112, 612, "Sin registro propio: las cuentas las crea el superadministrador.", 11.5, 400, C["mute"])
    # panel recuperación
    c.rect(640, 170, 560, 300, fill="#fff", r=12)
    c.text(672, 220, "Recuperar contraseña", 20, 700)
    c.text(672, 244, "Te enviaremos un enlace temporal si el correo está registrado.", 12.5, 400, C["mute"])
    c.input(672, 290, 496, "Correo corporativo", "ana.lopez@turbine.example")
    c.button(672, 350, "Enviar enlace", "primary", 160)
    c.button(844, 350, "Volver", "secondary", 100)
    c.mark(7, 1180, 282)
    c.text(672, 430, "El enlace caduca pasado un tiempo; si caduca, podrás pedir otro.", 11.5, 400, C["mute"])


# ----------------------------------------------------------------------------- UI-02
@pantalla(
    id="UI-02", nombre="Trabajo diario", file="UI-02-trabajo-diario", size=(1280, 800),
    actores="Todos los usuarios internos (cada uno ve solo lo permitido a su rol y a sus clientes)",
    ucs="UC-23 (también UC-22 y UC-24 como accesos)", frs="FR-084, FR-081, FR-089, NFR-04, NFR-32",
    acceso="Primera pantalla tras autenticarse (UI-01) y opción «Trabajo diario» del menú.",
    objetivo="Ver al entrar lo que requiere atención hoy y resolverlo con pocos clics.",
    elementos=[
        (1, "Contadores de bloques (fichas pulsables)", "Vencen pronto, vencidas, pagos por conciliar, entregas fallidas, aprobaciones, revisiones anuales",
         "Pulsar filtra la lista inferior por ese bloque.", "Cada contador es un enlace con etiqueta de texto, no solo color."),
        (2, "Lista «Requiere acción»", "Tipo, elemento, cliente, importe, antigüedad", "«Abrir» lleva al elemento (UI-09, UI-10, UI-11, UI-13 o UI-14) para resolverlo allí.",
         "El servidor devuelve solo elementos permitidos al rol y a los clientes asignados."),
        (3, "Panel «Mis tareas»", "Tareas heredadas por reasignación y suplencias", "Abrir la tarea.", "El suplente ve las tareas del titular ausente (UC-03 A3)."),
        (4, "Aviso de bloque no cargado", "Bloque afectado y código de incidencia", "«Reintentar» recarga solo ese bloque.", "El resto de bloques sigue disponible (UC-23 E1); sin detalles técnicos (NFR-28)."),
        (5, "Buscador global (barra superior)", "Nombre comercial, razón social, NIF, contacto, nº de factura, correo", "Ctrl K o clic; abre UI-03 con resultados.", "—"),
        (6, "Campana de notificaciones", "Número de pendientes de acción", "Abre UI-12.", "El número cuenta las que requieren acción, no las informativas."),
        (7, "Panel «Favoritos y recientes»", "Clientes marcados y últimos consultados", "Abrir la ficha (UI-05).", "Comodidad, no autorización: el servidor sigue comprobando permisos (FR-089)."),
    ],
    situaciones=[
        ("Éxito", "Se muestran los bloques con datos.", "Se abre el elemento elegido."),
        ("Sin pendientes", "Mensaje «No tienes nada pendiente hoy» (A1).", "—"),
        ("Error en un bloque", "Aviso (4) con código de incidencia; resto visible.", "Reintentar o continuar."),
    ])
def ui02(c):
    x, y, w = c.shell("Trabajo diario", "Trabajo diario", role=2, crumbs="Inicio")
    c.mark(5, 450, 8)
    c.mark(6, 1030, 10)
    tiles = [("Vencen pronto", "4", None), ("Vencidas", "7", "bad"), ("Por conciliar", "3", "warn"),
             ("Entregas fallidas", "2", "bad"), ("Aprobaciones", "2", None), ("Revisiones anuales", "5", None)]
    tw_ = (w - 5 * 12) / 6
    for i, (lb, v, k) in enumerate(tiles):
        c.kpi(x + i * (tw_ + 12), y, tw_, lb, v, "pulsa para filtrar", k, h=76)
    c.mark(1, x + 8, y - 2)
    c.banner(x, y + 90, w, "warn", "No se pudo cargar el bloque «Revisiones anuales». Código de incidencia INC-7F3A.", h=38,
             action="Reintentar")
    c.mark(4, x + w + 4, y + 90)
    c.text(x, y + 158, "Requiere acción", 15, 700)
    rows = [
        [("b", "bad", "Vencida"), "A-000123 · 890,00 €", "Constructora Alfa S.L.", "8 días", ("btn", "Abrir")],
        [("b", "warn", "Por conciliar"), "Cobro 890,00 € (Stripe sim.)", "Logística Brisa S.A.", "1 día", ("btn", "Abrir")],
        [("b", "bad", "Entrega fallida"), "A-000131 · rebote de correo", "Estudio Mirador S.L.", "2 días", ("btn", "Abrir")],
        [("b", "info", "Aprobación"), "Descuento 15 % · Taller Sur S.L.", "Solicita: Luis Pérez", "3 h", ("btn", "Abrir")],
        [("b", "neu", "Vence pronto"), "A-000140 · 1.250,00 €", "Nordic Parts AB", "en 2 días", ("btn", "Abrir")],
        [("b", "info", "Revisión anual"), "Rango 2027 · dato pendiente", "Taller Sur S.L.", "—", ("btn", "Abrir")],
    ]
    cols = [("Tipo", 130), ("Elemento", 235), ("Cliente", 165), ("Antigüedad", 90), ("", 90)]
    c.table(x, y + 172, cols, rows, rowh=38)
    c.mark(2, x + 6, y + 168)
    PW = w - 730
    px = x + 730
    c.card(px, y + 158, PW, 150, "Mis tareas")
    for i, t in enumerate(["Revisar impago · Constructora Alfa", "Corregir contacto · Estudio Mirador", "Aprobar rango 2027 · Nordic Parts"]):
        c.checkbox(px + 16, y + 206 + i * 30, t, False, 12.5)
    c.mark(3, px + PW - 4, y + 160)
    c.card(px, y + 322, PW, 150, "Favoritos y recientes")
    for i, t in enumerate(["★ Constructora Alfa S.L.", "★ Logística Brisa S.A.", "· Estudio Mirador S.L."]):
        c.text(px + 16, y + 374 + i * 30, t, 12.5)
    c.mark(7, px + PW - 4, y + 324)


# ----------------------------------------------------------------------------- UI-03
@pantalla(
    id="UI-03", nombre="Búsqueda y listados de clientes y facturas", file="UI-03-busqueda-listados", size=(1280, 800),
    actores="Todos los usuarios internos (el operativo solo ve sus clientes y los de sus suplencias)",
    ucs="UC-24 (y listado de entrada de UC-06, UC-07 y UC-11)", frs="FR-087, FR-088, FR-089, NFR-04, NFR-05, NFR-06",
    acceso="Menú «Clientes» o «Facturas», buscador global, o desde UI-02.",
    objetivo="Localizar un cliente o una factura en pocos segundos, filtrar, guardar vistas y entrar a su ficha.",
    elementos=[
        (1, "Pestañas «Clientes» / «Facturas»", "Tipo de elemento", "Cambia el listado conservando búsqueda y filtros comunes.", "—"),
        (2, "Campo de búsqueda", "Texto libre", "Busca por nombre comercial, razón social, NIF, contacto, nº de factura o correo.", "Sin resultados: mensaje «No hay resultados» con sugerencia de quitar filtros (E1)."),
        (3, "Filtros", "Estado, país, sector, etiqueta, responsable, tipo de factura", "Aplican al instante; se muestran como chips quitables.", "Los valores disponibles respetan el ámbito del usuario."),
        (4, "Vistas guardadas", "Nombre de la vista y filtros", "«Guardar vista» crea una vista personal; el desplegable las aplica.", "Nombre obligatorio y único por usuario."),
        (5, "Estrella de favorito", "Marca por usuario", "Alterna el favorito sin salir del listado.", "Estado visible como ★/☆ y con texto accesible."),
        (6, "Fila de resultado", "Nombre, NIF, país, sector, estado, responsables, deuda", "Clic abre la ficha (UI-05) o la factura (UI-09).", "Una URL directa a un elemento no permitido se rechaza en el servidor (E2)."),
        (7, "Paginación", "Rango y total", "Siempre paginado en servidor.", "No se carga todo el histórico en el navegador (NFR-06)."),
        (8, "Botones «Nuevo cliente» e «Importar CSV»", "—", "Abren UI-04 y UI-07.", "Solo visibles a quien tenga permiso."),
    ],
    situaciones=[
        ("Éxito", "Listado paginado con el total.", "Abrir ficha o factura."),
        ("Sin resultados", "Mensaje con el criterio aplicado y botón «Quitar filtros».", "Permanece en UI-03."),
        ("Acceso a elemento no permitido por URL", "Mensaje «No tienes acceso a este elemento» (403).", "UI-02."),
    ])
def ui03(c):
    x, y, w = c.shell("Clientes", "Clientes", role=2, crumbs="Operación / Clientes",
                      action=[("Importar CSV", "secondary"), ("+ Nuevo cliente", "primary")])
    c.mark(8, 1130, 62)
    c.tabs(x, y - 10, ["Clientes (1.284)", "Facturas (18.732)"], 0, x + w)
    c.mark(1, x + 160, y - 14)
    c.input(x, y + 50, 420, "Buscar", "alfa", h=34)
    c.mark(2, x + 430, y + 44)
    fx = x + 440
    for i, (lb, v) in enumerate([("Estado", "Activo"), ("País", "Todos"), ("Sector", "Construcción"), ("Responsable", "Todos")]):
        c.input(fx + i * 150, y + 50, 140, lb, v, select=True)
    c.mark(3, fx + 4 * 150 - 4, y + 44)
    c.text(x, y + 112, "Vista:", 12, 600, C["neu"])
    c.rect(x + 44, y + 98, 250, 24, fill="#fff", r=12)
    c.text(x + 56, y + 114, "Mis impagados de más de 15 días ▾", 11.5, 500)
    c.button(x + 304, y + 96, "Guardar vista", "secondary", 110, 28)
    c.mark(4, x + 424, y + 96)
    cols = [("", 40), ("Nombre comercial", 220), ("NIF", 110), ("País", 60), ("Sector", 120), ("Estado", 130),
            ("Titular / Suplente", 170), ("Deuda", 100)]
    rows = [
        [("star", True), "Constructora Alfa S.L.", "B00000001", "ES", "Construcción", ("b", "ok", "Activo"), "L. Pérez / M. Gil", ("num", "1.000,00 €")],
        [("star", False), "Constructora Alfa Norte S.L.", "B00000002", "ES", "Construcción", ("b", "warn", "Pendiente activación"), "M. Gil / L. Pérez", ("num", "0,00 €")],
        [("star", True), "Logística Brisa S.A.", "A00000003", "ES", "Logística", ("b", "ok", "Activo"), "A. López / L. Pérez", ("num", "890,00 €")],
        [("star", False), "Estudio Mirador S.L.", "B00000004", "ES", "Servicios", ("b", "warn", "Pausado"), "L. Pérez / A. López", ("num", "0,00 €")],
        [("star", False), "Nordic Parts AB", "SE5560000001", "SE", "Industria", ("b", "ok", "Activo"), "M. Gil / A. López", ("num", "1.250,00 €")],
        [("star", False), "Taller Sur S.L.", "B00000006", "ES", "Industria", ("b", "bad", "Baja solicitada"), "L. Pérez / M. Gil", ("num", "890,00 €")],
    ]
    c.table(x, y + 136, cols, rows, rowh=40, hl=0)
    c.mark(5, x + 22, y + 170)
    c.mark(6, x + 400, y + 178)
    c.text(x, y + 410, "1–6 de 1.284 · Página 1 de 214", 12, 400, C["mute"])
    c.mark(7, x + 230, y + 405)
    c.button(x + w - 200, y + 392, "‹ Anterior", "secondary", 90, 30, disabled=True)
    c.button(x + w - 100, y + 392, "Siguiente ›", "secondary", 100, 30)


# ----------------------------------------------------------------------------- UI-04
@pantalla(
    id="UI-04", nombre="Alta y edición de cliente", file="UI-04-alta-cliente", size=(1280, 900),
    actores="Usuario operativo (solo sus clientes en edición), administrador y superadministrador",
    ucs="UC-06", frs="FR-009, FR-017, FR-017.1, FR-018 a FR-026, FR-088, FR-119 a FR-121, NFR-04",
    acceso="Botón «Nuevo cliente» (UI-03), «Editar» en la ficha (UI-05) o «Continuar borrador».",
    objetivo="Dar de alta un cliente estándar en menos de un minuto con valores por defecto y con todos los datos necesarios para facturar.",
    elementos=[
        (1, "Aviso de posible duplicado", "Cliente coincidente por identificador fiscal", "«Ver ficha» abre la existente; «Continuar de todas formas» permite seguir.", "Nunca se fusionan fichas automáticamente (RB-15, FR-020)."),
        (2, "Datos comerciales y fiscales", "Nombre comercial, razón social, identificador fiscal, país, moneda, impuesto, domicilio fiscal", "País, moneda e impuesto llegan con valores habituales editables.", "El formato del identificador depende del país (no se asume NIF español). Error: «Falta el NIF fiscal»."),
        (3, "Contactos del cliente", "Nombre, correo, teléfono, rol (facturación, impago), idioma, consentimiento de WhatsApp, activo", "Añadir, editar o marcar inactivo; al menos un contacto de facturación activo.", "Eliminar el único contacto de facturación de un cliente activo avisa (E2)."),
        (4, "Asignación: titular y suplente", "Dos usuarios operativos distintos", "Selectores con búsqueda; ambos obligatorios.", "«Elige dos usuarios distintos» si falta uno o coinciden (UC-06 E1; RB-12)."),
        (5, "Plazo de pago pactado y etiquetas", "Días (opcional), sector, ubicación, etiquetas", "El plazo pactado prevalece sobre el general (RB-01).", "Valor numérico positivo."),
        (6, "Indicador de borrador", "Hora del último guardado automático", "Guarda sin pulsar nada; «Guardar borrador» lo fuerza.", "Si se cierra por error, se recupera al volver (FR-119)."),
        (7, "Botones «Crear cliente» y «Cancelar»", "—", "Crear valida y abre UI-05; Cancelar conserva el borrador.", "Los errores se listan arriba y se marcan en cada campo (FR-120); ningún campo se pierde."),
    ],
    situaciones=[
        ("Éxito", "Cliente creado con estado inicial y titular/suplente asignados; mensaje de confirmación.", "UI-05 Ficha de cliente (pestaña Suscripción disponible)."),
        ("Datos obligatorios inválidos", "Resumen de errores y campos marcados.", "Permanece en UI-04 sin perder lo escrito."),
        ("Posible duplicado", "Aviso (1) con decisión del usuario.", "Continuar en UI-04 o abrir la ficha existente (UI-05)."),
        ("Cancelación", "Se conserva el borrador y se informa.", "UI-03."),
    ])
def ui04(c):
    x, y, w = c.shell("Nuevo cliente", "Clientes", role=2, crumbs="Operación / Clientes / Nuevo",
                      action=[("Guardar borrador", "secondary"), ("Crear cliente", "primary")])
    c.mark(7, c.w - 24, 70)
    c.text(x, y - 4, "Borrador guardado automáticamente a las 11:02", 11.5, 400, C["mute"])
    c.mark(6, x + 330, y - 8)
    c.banner(x, y + 8, w, "warn", "Posible duplicado: «Constructora Alfa S.L.» ya existe con el NIF B00000001.", h=38,
             action="Ver ficha")
    c.mark(1, x + w + 2, y + 8)
    c.card(x, y + 60, 640, 330, "Datos comerciales y fiscales")
    c.input(x + 16, y + 110, 300, "Nombre comercial", "Constructora Alfa")
    c.input(x + 326, y + 110, 300, "Razón social", "Constructora Alfa S.L.")
    c.input(x + 16, y + 170, 200, "NIF / identificador fiscal", "", state="error", hint="Falta el NIF fiscal")
    c.input(x + 226, y + 170, 120, "País", "España", select=True)
    c.input(x + 356, y + 170, 120, "Moneda", "EUR", select=True)
    c.input(x + 486, y + 170, 140, "Impuesto", "IVA 21 %", select=True)
    c.input(x + 16, y + 240, 610, "Domicilio fiscal", "C/ Ejemplo 1, 29000 Málaga")
    c.input(x + 16, y + 310, 200, "Plazo de pago pactado (días)", "30 (opcional)", placeholder=True)
    c.input(x + 226, y + 310, 400, "Etiquetas / sector / ubicación", "Construcción · Málaga", select=True)
    c.mark(2, x + 636, y + 108)
    c.mark(5, x + 636, y + 308)
    c.card(x + 660, y + 60, w - 660, 330, "Asignación obligatoria")
    c.input(x + 676, y + 110, w - 692, "Responsable titular", "Luis Pérez", select=True)
    c.input(x + 676, y + 170, w - 692, "Suplente", "Luis Pérez", select=True, state="error",
            hint="Elige dos usuarios distintos")
    c.text(x + 676, y + 240, "El suplente asume la gestión si el titular no está disponible.", 11.5, 400, C["mute"])
    c.mark(4, x + w - 8, y + 62)
    c.card(x, y + 410, w, 190, "Contactos")
    cols = [("Nombre", 170), ("Correo", 230), ("Teléfono", 120), ("Rol", 130), ("Idioma", 70), ("WhatsApp", 80), ("Activo", 70)]
    rows = [["Ana Ruiz", "ana.ruiz@alfa.example", "—", ("b", "info", "Facturación"), "ES", "No", "Sí"],
            ["Pedro Mora", "pedro@alfa.example", "600 000 000", ("b", "neu", "Impago"), "ES", "Sí", "Sí"]]
    c.table(x + 16, y + 452, cols, rows, rowh=34, w=900)
    c.button(x + w - 160, y + 414, "+ Añadir contacto", "secondary", 144, 28)
    c.mark(3, x + w - 6, y + 412)


# ----------------------------------------------------------------------------- UI-05
@pantalla(
    id="UI-05", nombre="Ficha de cliente", file="UI-05-ficha-cliente", size=(1280, 900),
    actores="Usuario operativo (clientes asignados), administrador y superadministrador",
    ucs="UC-06 (A2), UC-10, UC-08 y UC-28 (A1: línea temporal), accesos a UC-11, UC-20 y UC-03",
    frs="FR-009, FR-016, FR-024, FR-025, FR-113 a FR-118, FR-117, FR-118, RB-09, RB-18",
    acceso="Resultado de UI-03, favoritos y recientes de UI-02, o tras crear el cliente en UI-04.",
    objetivo="Ver todo lo que importa de un cliente (estado, saldo, suscripción, contactos, historia) y operar sobre él.",
    elementos=[
        (1, "Cabecera del cliente", "Nombre, estado, titular y suplente, país y moneda", "El menú «⋯» ofrece Editar, Pausar, Solicitar baja, Reactivar y Reasignar.", "Las acciones no permitidas por el estado aparecen deshabilitadas con explicación."),
        (2, "Tarjeta de saldo", "Facturado, cobrado y pendiente (no se confunden saldo y facturación)", "Pulsar una cifra muestra las facturas que la componen.", "Cada cifra se puede reconciliar con filas concretas."),
        (3, "Pestañas", "Resumen, Contactos, Suscripción, Facturas, Incidencias, Adjuntos, Línea temporal", "Cambian el contenido sin recargar la ficha.", "La pestaña activa se indica por texto y subrayado."),
        (4, "Línea temporal", "Alta, cambios de responsable y de tarifa, facturas, pagos, incidencias, pausas, baja, reactivación", "Cada evento enlaza con su elemento.", "Es una vista de negocio; la auditoría completa está en UI-19."),
        (5, "Diálogo «Solicitar baja»", "Fecha efectiva y motivo; deuda pendiente consultada", "Si hay deuda: se detienen las nuevas mensualidades desde la fecha y el recobro continúa.", "Texto explícito de las consecuencias antes de confirmar (UC-10, RB-09)."),
        (6, "Aviso de deuda en baja", "Importe pendiente y facturas afectadas", "«Ver facturas» abre UI-03 filtrado.", "La baja no borra al cliente ni su deuda (borrado lógico, FR-117)."),
    ],
    situaciones=[
        ("Éxito (baja sin deuda)", "Recurrencia cerrada en la fecha efectiva y cliente inactivo.", "Ficha con estado «Inactivo»; opción «Reactivar»."),
        ("Baja con deuda pendiente", "Se avisa (6); se registra la baja y continúa el recobro.", "Ficha con estado «Baja solicitada»."),
        ("Cancelación del diálogo", "No se cambia nada.", "Ficha."),
        ("Estado incompatible o ficha inexistente", "Mensaje con el motivo (UC-10 E1).", "UI-03."),
    ])
def ui05(c):
    x, y, w = c.shell("Constructora Alfa S.L.", "Clientes", role=2, crumbs="Operación / Clientes / Constructora Alfa S.L.",
                      action=[("Nueva factura", "secondary"), ("⋯ Acciones", "secondary")])
    c.mark(1, 700, 100)
    c.badge(x + 360, y - 36, "Activo", "ok")
    c.text(x, y - 2, "NIF B00000001 · España · EUR · Titular: Luis Pérez · Suplente: Marta Gil", 12, 400, C["mute"])
    c.tabs(x, y + 6, ["Resumen", "Contactos", "Suscripción", "Facturas", "Incidencias", "Adjuntos", "Línea temporal"], 0, x + w)
    c.mark(3, x + 760, y + 6)
    # saldo
    c.card(x, y + 50, 460, 150, "Saldo del año 2026")
    for i, (lb, v, k) in enumerate([("Facturado", "10.000,00 €", None), ("Cobrado", "9.000,00 €", "ok"), ("Pendiente", "1.000,00 €", "bad")]):
        c.text(x + 16 + i * 148, y + 100, lb, 11.5, 600, C["mute"])
        c.text(x + 16 + i * 148, y + 128, v, 17, 700, {"ok": C["ok"], "bad": C["bad"]}.get(k, C["ink"]))
        c.text(x + 16 + i * 148, y + 148, "ver facturas ›", 11, 600, C["accent"])
    c.text(x + 16, y + 182, "Cada cifra enlaza con las facturas que la suman.", 11, 400, C["mute"])
    c.mark(2, x + 456, y + 52)
    c.card(x + 476, y + 50, w - 476, 150, "Suscripción")
    c.text(x + 492, y + 104, "Rango B (1–5 M€)  ·  890,00 € / mes", 13, 600)
    c.text(x + 492, y + 128, "Desde 01/03/2026 · próxima factura 01/01/2027", 12, 400, C["mute"])
    c.badge(x + 492, y + 146, "Activa", "ok")
    c.card(x, y + 214, 460, 200, "Contactos")
    for i, (n, r) in enumerate([("Ana Ruiz · ana.ruiz@alfa.example", "Facturación"), ("Pedro Mora · pedro@alfa.example", "Impago")]):
        c.text(x + 16, y + 276 + i * 40, n, 12.5)
        c.badge(x + 340, y + 262 + i * 40, r, "info" if i == 0 else "neu")
    c.card(x + 476, y + 214, w - 476, 360, "Línea temporal")
    ev = [("01/12/2026", "Factura A-000123 emitida y enviada"), ("09/12/2026", "Factura A-000123 vencida"),
          ("25/11/2026", "Pago 890,00 € conciliado (Stripe sim.)"), ("01/11/2026", "Factura A-000118 emitida"),
          ("15/10/2026", "Cambio de suplente: Marta Gil"), ("01/03/2026", "Alta de suscripción (rango B)")]
    for i, (d, t) in enumerate(ev):
        yy = y + 280 + i * 46
        c.circle(x + 500, yy - 4, 5, fill=C["accent"], stroke=C["accent"])
        if i < len(ev) - 1:
            c.line(x + 500, yy + 1, x + 500, yy + 42, C["line"], 2)
        c.text(x + 516, yy, d, 11.5, 700, C["neu"])
        c.text(x + 516, yy + 17, t, 12.5)
    c.mark(4, x + w - 12, y + 216)
    c.banner(x, y + 430, 460, "warn", "Hay 1.000,00 € pendientes: el recobro seguiría tras una baja.", h=44)
    c.mark(6, x + 466, y + 430)
    # diálogo baja
    c.scrim(0.35)
    dx, dy = 360, 250
    c.rect(dx, dy, 560, 330, fill="#fff", r=12, stroke="#94A3B8")
    c.text(dx + 24, dy + 38, "Solicitar baja de Constructora Alfa S.L.", 17, 700)
    c.input(dx + 24, dy + 78, 250, "Fecha efectiva de baja", "31/12/2026")
    c.input(dx + 290, dy + 78, 246, "Motivo", "Cierre de actividad", select=True)
    c.banner(dx + 24, dy + 140, 512, "warn", "Tiene 1 factura pendiente (1.000,00 €).", h=36)
    c.text(dx + 24, dy + 202, "• No se generarán nuevas mensualidades desde 31/12/2026.", 12.5)
    c.text(dx + 24, dy + 224, "• El recobro de la factura pendiente continúa hasta que se cobre.", 12.5)
    c.text(dx + 24, dy + 246, "• Los datos del cliente se conservan (no se borra).", 12.5)
    c.button(dx + 24, dy + 278, "Cancelar", "secondary", 110)
    c.button(dx + 330, dy + 278, "Registrar baja", "danger", 206)
    c.mark(5, dx + 556, dy + 6)


# ----------------------------------------------------------------------------- UI-06
@pantalla(
    id="UI-06", nombre="Alta y gestión de la suscripción", file="UI-06-suscripcion", size=(1280, 860),
    actores="Usuario operativo (clientes asignados), administrador y superadministrador",
    ucs="UC-08 (con UC-14 para la factura inicial y UC-16 para excepciones)", frs="FR-031, FR-033, FR-037 a FR-043, FR-042.1, FR-043.1, FR-079, RB-02, RB-05, A-16",
    acceso="Pestaña «Suscripción» de la ficha (UI-05) o paso posterior al alta del cliente.",
    objetivo="Activar la relación mensual de un cliente con su tarifa, ver el prorrateo antes de confirmar, registrar excepciones comerciales y pausar.",
    elementos=[
        (1, "Rango y tarifa sugeridos", "Rango según facturación anual declarada y precio mensual", "El rango se propone; el usuario puede cambiarlo.", "El precio sale de la tabla de tarifas configurada (UI-22), no está en el código."),
        (2, "Fecha de inicio", "Fecha", "Fecha futura: el cliente queda «Pendiente de activación» sin facturas ni recordatorios hasta ese día.", "No se permite una fecha anterior al cierre de periodo."),
        (3, "Excepciones comerciales", "Descuento (%) y duración, mes gratuito, precio pactado, no cobrar prorrateo", "Cada excepción se marca expresamente.", "Si supera el umbral se avisa «Requiere aprobación» (UC-16)."),
        (4, "Previsualización del cálculo", "Días, regla de prorrateo, importe, impuesto, total y primera mensualidad completa", "Se recalcula al cambiar fecha o excepciones; usa la misma estrategia que la factura real. La regla de prorrateo (A-16 / RB-02) está validada oficialmente por el cliente: días naturales exactos del mes de alta, redondeo HALF_UP a 2 decimales (890,00 € × 10 / 31 = 287,10 €).", "Se ve antes de confirmar (FR-042); regla única documentada (A-16, validada por el cliente)."),
        (5, "Aviso «Requiere aprobación»", "Motivo", "Al confirmar se crea la solicitud (UI-10) y la suscripción queda pendiente.", "Se explica por qué está pendiente."),
        (6, "Pausar suscripción", "Motivo, fecha de inicio, reactivación prevista", "Durante la pausa no se generan mensualidades; el cliente y su deuda antigua siguen.", "Al llegar la fecha prevista se avisa al responsable (FR-039)."),
        (7, "Botón «Confirmar alta»", "—", "Activa o deja pendiente la suscripción y genera la factura inicial prorrateada.", "Bloquea e indica qué falta si el cliente no tiene datos fiscales (E1)."),
    ],
    situaciones=[
        ("Éxito", "Suscripción activa o pendiente de activación; factura inicial prorrateada generada.", "UI-05 (pestaña Suscripción)."),
        ("Faltan datos fiscales", "Aviso «No se puede activar: falta el domicilio fiscal» con enlace para completarlo.", "UI-04 en edición."),
        ("Requiere aprobación", "Se informa del motivo y de quién resolverá.", "UI-10 (solicitud) y seguimiento en UI-02."),
        ("Cancelación", "No se guarda nada.", "UI-05."),
    ])
def ui06(c):
    x, y, w = c.shell("Suscripción · Constructora Alfa S.L.", "Clientes", role=2,
                      crumbs="Operación / Clientes / Constructora Alfa S.L. / Suscripción",
                      action=[("Pausar suscripción", "secondary"), ("Confirmar alta", "primary")])
    c.mark(6, 1010, 76)
    c.mark(7, c.w - 24, 70)
    c.card(x, y, 560, 520, "Condiciones")
    c.input(x + 16, y + 62, 528, "Rango de tarifa (facturación anual declarada: 4.000.000 €)", "Rango B · 1–5 M€ · 890,00 € / mes", select=True,
            hint="Sugerido según el dato de la revisión anual")
    c.mark(1, x + 556, y + 56)
    c.input(x + 16, y + 140, 250, "Fecha de inicio", "22/12/2026")
    c.input(x + 282, y + 140, 262, "Tarifa mensual acordada", "890,00 €")
    c.mark(2, x + 556, y + 134)
    c.text(x + 16, y + 214, "Excepciones comerciales (opcional)", 12.5, 700)
    c.checkbox(x + 16, y + 228, "No cobrar prorrateo del primer mes", False)
    c.checkbox(x + 16, y + 256, "Primer mes gratuito", False)
    c.checkbox(x + 16, y + 284, "Descuento", True)
    c.input(x + 130, y + 276, 70, "", "15 %", h=28)
    c.text(x + 210, y + 295, "durante", 12.5, 400)
    c.input(x + 262, y + 276, 80, "", "6 meses", h=28)
    c.checkbox(x + 16, y + 312, "Precio pactado para un servicio adicional", False)
    c.mark(3, x + 556, y + 226)
    c.banner(x + 16, y + 356, 528, "info", "El descuento del 15 % supera el umbral configurado para administradores.", h=40)
    c.text(x + 16, y + 424, "Se enviará una solicitud de aprobación a un superadministrador y la", 12, 400, C["mute"])
    c.text(x + 16, y + 442, "suscripción quedará pendiente hasta que se resuelva.", 12, 400, C["mute"])
    c.mark(5, x + 556, y + 358)
    # preview
    px = x + 580
    c.card(px, y, w - 580, 520, "Previsualización del cálculo (antes de confirmar)")
    lines = [("Fecha de alta", "22/12/2026"), ("Días restantes del mes (incl. el de alta)", "10 de 31"),
             ("Regla", "mensualidad × días restantes / días del mes"),
             ("Prorrateo", "890,00 × 10 / 31 = 287,10 €"), ("Descuento 15 % (6 meses)", "−43,07 €"),
             ("Base imponible", "244,03 €"), ("IVA 21 %", "51,25 €"), ("Total factura inicial", "295,28 €")]
    for i, (a, b) in enumerate(lines):
        yy = y + 70 + i * 36
        c.text(px + 18, yy, a, 12.5, 400, C["neu"])
        c.text(px + w - 580 - 18, yy, b, 12.5, 700 if i in (3, 7) else 500, C["ink"], "end")
        c.line(px + 14, yy + 12, px + w - 580 - 14, yy + 12)
    c.rect(px + 14, y + 370, w - 580 - 28, 70, fill=C["accent_bg"], stroke=C["accent"], r=8)
    c.text(px + 28, y + 396, "Primera mensualidad completa: 01/01/2027", 13, 700, C["accent"])
    c.text(px + 28, y + 418, "890,00 € − 15 % = 756,50 € (más IVA) · día 1 de cada mes", 12, 400, C["accent"])
    c.text(px + 18, y + 480, "Con fecha futura no se generan facturas ni recordatorios hasta ese día.", 11.5, 400, C["mute"])
    c.mark(4, px + w - 580 - 6, y + 4)
    c.text(x, y + 560, "Tras confirmar: la suscripción se activa (o queda pendiente) y se genera la factura inicial prorrateada (UC-14).", 12, 400, C["mute"])


# ----------------------------------------------------------------------------- UI-07
@pantalla(
    id="UI-07", nombre="Importar clientes desde CSV", file="UI-07-importar-csv", size=(1280, 820),
    actores="Usuario operativo, administrador y superadministrador",
    ucs="UC-07", frs="FR-019, FR-027, FR-028, FR-029, FR-030, NFR-11",
    acceso="Botón «Importar CSV» de UI-03.",
    objetivo="Cargar clientes de forma masiva con control previo: mapear columnas, revisar errores y duplicados y confirmar.",
    elementos=[
        (1, "Indicador de pasos", "1 Subir · 2 Mapear · 3 Revisar · 4 Resumen", "Se puede volver a un paso anterior sin perder el fichero.", "Paso actual indicado con texto y color."),
        (2, "Contadores de la revisión", "Filas totales, válidas, con error y posibles duplicados", "Informativos.", "El recuento cuadra con la tabla inferior."),
        (3, "Tabla de previsualización", "Fila, nombre, NIF, país y estado de la fila (OK, error con motivo, duplicado)", "Filtrable por estado; paginada.", "Cada error dice qué columna y qué regla falla («NIF vacío»)."),
        (4, "Política de importación", "Importar solo filas válidas / cancelar y corregir", "Condiciona el botón de confirmación.", "Política definida por el equipo (UC-07 A2)."),
        (5, "Descargar errores", "CSV con las filas rechazadas y el motivo", "Permite corregir el fichero y volver a cargarlo.", "Codificación UTF-8 sin caracteres rotos (tildes, nombres extranjeros)."),
        (6, "Botón «Importar 1.153 filas»", "Número de filas que se importarán", "Ejecuta la importación en segundo plano y abre el resumen.", "La cifra del botón evita sorpresas; sin doble envío (NFR-10)."),
    ],
    situaciones=[
        ("Éxito", "Resumen: creados, actualizados, rechazados y motivos; la operación queda registrada.", "UI-03 con el filtro «Importados»."),
        ("Formato o codificación no válidos", "El fichero se rechaza con el motivo (UC-07 E1).", "Paso 1."),
        ("Todas las filas con error", "El botón de importar queda deshabilitado y se sugiere descargar errores.", "Corregir y volver a cargar."),
        ("Cancelación", "No se crea ningún cliente.", "UI-03."),
    ])
def ui07(c):
    x, y, w = c.shell("Importar clientes desde CSV", "Clientes", role=2,
                      crumbs="Operación / Clientes / Importar", action=[("Cancelar", "secondary")])
    steps = ["1 Subir fichero", "2 Mapear columnas", "3 Revisar", "4 Resumen"]
    sx = x
    for i, s in enumerate(steps):
        wd = 180
        on = i == 2
        c.rect(sx, y - 6, wd, 34, fill=C["accent"] if on else ("#fff" if i > 2 else C["accent_bg"]), stroke=C["accent"] if i <= 2 else C["line"], r=17)
        c.text(sx + wd / 2, y + 16, s, 12.5, 600, "#fff" if on else (C["mute"] if i > 2 else C["accent"]), "middle")
        sx += wd + 10
    c.mark(1, sx, y - 8)
    for i, (lb, v, k) in enumerate([("Filas leídas", "1.200", None), ("Válidas", "1.153", "ok"), ("Con error", "31", "bad"), ("Posibles duplicados (NIF)", "16", "warn")]):
        c.kpi(x + i * 214, y + 44, 202, lb, v, None, k, h=70)
    c.mark(2, x + 4 * 214 - 8, y + 42)
    c.text(x + 870, y + 62, "Columnas mapeadas: 8 de 8", 12, 600, C["ok"])
    c.text(x + 870, y + 82, "Codificación: UTF-8 · separador «;»", 12, 400, C["mute"])
    cols = [("Fila", 70), ("Nombre comercial", 250), ("NIF", 140), ("País", 70), ("Estado de la fila", 400)]
    rows = [["2", "Constructora Alfa S.L.", "B00000001", "ES", ("b", "warn", "Duplicado: NIF ya existe (Constructora Alfa S.L.)")],
            ["3", "Logística Brisa S.A.", "A00000003", "ES", ("b", "ok", "OK")],
            ["4", "Estudio Mirador S.L.", "", "ES", ("b", "bad", "Error: NIF vacío")],
            ["5", "Nordic Parts AB", "SE5560000001", "SE", ("b", "ok", "OK")],
            ["6", "Taller Sur S.L.", "B00000006", "ESP", ("b", "bad", "Error: país «ESP» no reconocido")],
            ["7", "Nuevo Cliente S.L.", "B00000007", "ES", ("b", "ok", "OK")]]
    c.table(x, y + 136, cols, rows, rowh=38, w=930)
    c.mark(3, x + 936, y + 134)
    c.card(x + 960, y + 136, w - 960, 200, "Política")
    c.radio(x + 976, y + 184, "Importar solo filas válidas", True)
    c.radio(x + 976, y + 214, "Cancelar y corregir el fichero", False)
    c.text(x + 976, y + 262, "Las filas con duplicado se", 11.5, 400, C["mute"])
    c.text(x + 976, y + 278, "omiten; no se fusionan fichas.", 11.5, 400, C["mute"])
    c.mark(4, x + w - 6, y + 138)
    c.button(x, y + 400, "Descargar errores (CSV)", "secondary", 200)
    c.mark(5, x + 212, y + 398)
    c.button(x + 216, y + 400, "‹ Volver a mapear", "secondary", 150)
    c.button(x + w - 230, y + 400, "Importar 1.153 filas", "primary", 230, 38)
    c.mark(6, x + w - 238, y + 398)
    c.text(x, y + 474, "La importación se ejecuta en segundo plano; podrás seguir trabajando y se te avisará al terminar.", 12, 400, C["mute"])
