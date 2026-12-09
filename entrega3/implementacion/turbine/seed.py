"""Datos de demostración: se cargan solo si la base de datos está vacía."""
import json
from datetime import date, timedelta
from decimal import Decimal

from .nucleo import D, ahora, auditar, dinero, nuevo_id
from .patrones import calcular_lineas
from .seguridad import hash_password

PASSWORD_DEMO = "Turbine2026!"
USUARIOS_DEMO = [
    ("ana.operativa@turbine.com", "Ana Operativa", "OPERATIVO"),
    ("luis.operativo@turbine.com", "Luis Operativo", "OPERATIVO"),
    ("carla.operativa@turbine.com", "Carla Operativa", "OPERATIVO"),
    ("marta.admin@turbine.com", "Marta Administradora", "ADMIN"),
    ("sergio.super@turbine.com", "Sergio Superadministrador", "SUPERADMIN"),
]
TARIFAS = {"R1": {"nombre": "Hasta 500.000 € de facturación anual", "max": 500000, "precio": "490.00"},
           "R2": {"nombre": "De 500.000 a 2.000.000 €", "max": 2000000, "precio": "890.00"},
           "R3": {"nombre": "Más de 2.000.000 €", "max": None, "precio": "1490.00"}}


def _mes(hoy: date, delta: int) -> date:
    m = hoy.month - 1 + delta
    return date(hoy.year + m // 12, m % 12 + 1, 1)


def sembrar(con, hoy: date | None = None) -> bool:
    if con.execute("SELECT COUNT(*) FROM USUARIO").fetchone()[0]:
        return False
    hoy = hoy or date.today()
    con.execute("BEGIN IMMEDIATE")
    try:
        uid = {}
        for email, nombre, rol in USUARIOS_DEMO:
            h, s = hash_password(PASSWORD_DEMO)
            i = nuevo_id(); uid[email.split(".")[0]] = i
            con.execute("INSERT INTO USUARIO(id,email,nombre,rol,passwordHash,salt,creadoEn) VALUES (?,?,?,?,?,?,?)", (i, email, nombre, rol, h, s, ahora()))
        ana, luis, carla, marta, sergio = (uid[k] for k in ("ana", "luis", "carla", "marta", "sergio"))
        for k, v in {"iva_pct": "21", "dias_vencimiento": "30", "umbral_descuento_pct": "10", "umbral_aprobacion_factura": "5000",
                     "dias_recordatorio_1": "3", "dias_recordatorio_2": "5", "serie_factura": "FAC", "intentos_max": "5", "bloqueo_min": "15",
                     "inactividad_min": "30", "tarifas": json.dumps(TARIFAS), "api_key": "demo-api-key", "webhook_secret": "whsec_demo"}.items():
            con.execute("INSERT INTO CONFIGURACION VALUES (?,?,?,?)", (k, v, ahora(), sergio))
        for codigo, canal, asunto, cuerpo in [
            ("FACTURA_ENVIO", "CORREO", "Factura {{numero}} de Turbine", "Hola {{cliente}},\n\nAdjuntamos la factura {{numero}} por {{total}} {{moneda}}, con vencimiento el {{vencimiento}}.\n\nGracias."),
            ("FACTURA_ENVIO", "WHATSAPP", None, "Hola {{cliente}}, tienes disponible la factura {{numero}} ({{total}} {{moneda}})."),
            ("RECORDATORIO_1", "CORREO", "Recordatorio: factura {{numero}} pendiente", "Hola {{cliente}}, la factura {{numero}} de {{total}} {{moneda}} venció el {{vencimiento}}."),
            ("RECORDATORIO_2", "CORREO", "Segundo aviso: factura {{numero}}", "Hola {{cliente}}, la factura {{numero}} sigue pendiente desde el {{vencimiento}}."),
            ("RECORDATORIO_2", "WHATSAPP", None, "{{cliente}}: la factura {{numero}} ({{total}} {{moneda}}) sigue pendiente.")]:
            con.execute("INSERT INTO PLANTILLA_COMUNICACION VALUES (?,?,?,?,?,?,1,1,?,?)", (nuevo_id(), codigo, canal, "es", asunto, cuerpo, sergio, ahora()))
        et = {n: nuevo_id() for n in ("Startup", "Biotech", "Internacional", "Moroso")}
        for n, i in et.items():
            con.execute("INSERT INTO ETIQUETA VALUES (?,?)", (i, n))

        def cliente(nif, razon, comercial, pais, dom, email, tel, sector, tit, sup, estado="ACTIVO", wa=0, etiquetas=()):
            c = nuevo_id()
            con.execute("INSERT INTO CLIENTE(id,nif,razonSocial,nombreComercial,pais,domicilio,emailFacturacion,telefono,sector,estado,whatsappConsentimiento,"
                        "responsablePrincipalId,responsableSuplenteId,creadoEn) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                        (c, nif, razon, comercial, pais, dom, email, tel, sector, estado, wa, tit, sup, ahora()))
            for e in etiquetas:
                con.execute("INSERT INTO CLIENTE_ETIQUETA VALUES (?,?)", (c, et[e]))
            auditar(con, marta, "CLIENTE", c, "CREAR", None, {"razonSocial": razon})
            return c

        acme = cliente("B12345678", "Acme Robotics S.L.", "Acme Robotics", "ES", "Calle Larios 10, 29005 Málaga", "facturas@acme-robotics.es", "+34600111222", "Robótica", ana, carla, wa=1, etiquetas=("Startup",))
        nova = cliente("A87654321", "NovaBio Labs S.A.", "NovaBio", "ES", "Av. de Andalucía 55, 29006 Málaga", "admin@novabio.es", "+34600333444", "Biotecnología", luis, carla, etiquetas=("Biotech",))
        pixel = cliente("B23456789", "Pixel Studio S.L.", "Pixel Studio", "ES", None, None, None, "Diseño", ana, luis, etiquetas=("Startup",))
        delta = cliente("B34567890", "Delta Logística S.L.", "Delta", "ES", "Pol. Ind. Guadalhorce 3, Málaga", "pagos@delta-logistica.es", None, "Logística", ana, luis, estado="BAJA_SOLICITADA", etiquetas=("Moroso",))
        green = cliente("B45678901", "Green Energy Iberia S.L.", "Green Energy", "ES", "Paseo de la Castellana 100, Madrid", "contabilidad@rebote-greenenergy.es", None, "Energía", ana, luis)
        quantum = cliente("GB123456789", "Quantum Consulting Ltd", "Quantum", "GB", "221B Baker Street, London", "billing@quantum.co.uk", None, "Consultoría", luis, carla, etiquetas=("Internacional",))

        def susc(c, rango, inicio, estado="ACTIVA", desc="0"):
            s = nuevo_id()
            con.execute("INSERT INTO SUSCRIPCION(id,clienteId,rango,precioMensual,fechaInicio,estado,descuentoPct,creadoEn) VALUES (?,?,?,?,?,?,?,?)",
                        (s, c, rango, TARIFAS[rango]["precio"], inicio.isoformat(), estado, desc, ahora()))
            return s
        s_acme = susc(acme, "R2", _mes(hoy, -4))
        s_nova = susc(nova, "R3", _mes(hoy, -4))
        s_green = susc(green, "R1", _mes(hoy, -4))
        susc(quantum, "R2", _mes(hoy, -2), desc="5")
        susc(delta, "R1", _mes(hoy, -5), estado="TERMINADA")

        cierre_ref = _mes(hoy, -9)
        q = (cierre_ref.month - 1) // 3 + 1
        con.execute("INSERT INTO PERIODO_CIERRE(periodo,tipo,estado,cerradoPorId,cerradoEn) VALUES (?,?,?,?,?)",
                    (f"{cierre_ref.year}-Q{q}", "TRIMESTRE", "CERRADO", marta, ahora()))
        con.execute("INSERT INTO SERIE_FACTURACION VALUES ('FAC',0)")
        con.execute("INSERT INTO SERIE_FACTURACION VALUES ('RECT',0)")

        def factura(c, lineas, fecha, tipo="PUNTUAL", estado="EMITIDA", susc_id=None, periodo=None, serie="FAC", entrega="ENVIADA", original=None, motivo=None, prevista=False):
            f = nuevo_id()
            ls, base, iva, total = calcular_lineas(lineas)
            numero = sec = None
            if estado in ("EMITIDA", "RECTIFICADA"):
                con.execute("UPDATE SERIE_FACTURACION SET ultimoSecuencial=ultimoSecuencial+1 WHERE serie=?", (serie,))
                sec = con.execute("SELECT ultimoSecuencial FROM SERIE_FACTURACION WHERE serie=?", (serie,)).fetchone()[0]
                numero = f"{serie}-{fecha.year}-{sec:04d}"
            moneda = con.execute("SELECT moneda FROM CLIENTE WHERE id=?", (c,)).fetchone()[0]
            con.execute("INSERT INTO FACTURA(id,clienteId,numero,tipo,estadoDocumento,fechaEmision,fechaVencimiento,moneda,baseImponible,impuestoTotal,total,"
                        "suscripcionId,periodo,facturaOriginalId,motivoRectificacion,serie,secuencial,estadoEntrega,creadoPorId,creadoEn) "
                        "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                        (f, c, numero, tipo, estado, fecha.isoformat() if (estado != "BORRADOR" or prevista) else None,
                         (fecha + timedelta(days=30)).isoformat(), moneda, dinero(base), dinero(iva), dinero(total), susc_id, periodo, original, motivo,
                         serie if numero else None, sec, "NO_ENVIADA" if estado == "BORRADOR" else entrega if entrega != "FECHA" else "NO_ENVIADA", ana, ahora()))
            for l in ls:
                con.execute("INSERT INTO LINEA_FACTURA VALUES (?,?,?,?,?,?,?,?)", (nuevo_id(), f, l["concepto"], l["cantidad"], l["precioUnitario"], l["ivaPct"], l["base"], l["iva"]))
            if numero:
                auditar(con, ana, "FACTURA", f, "EMITIR", {"estado": "BORRADOR"}, {"estado": estado, "numero": numero})
            return f, D(total)

        def cobro(f, importe, fecha, estado="CONCILIADO", disc=None, dif=None, fuente="STRIPE", ev=None):
            c = nuevo_id()
            con.execute("INSERT INTO COBRO(id,facturaId,fuente,eventoExternoId,referenciaExterna,fechaPago,importe,moneda,estadoConciliacion,fechaConciliacion,discrepancia,importeDiferencia) "
                        "VALUES (?,?,?,?,?,?,?,'EUR',?,?,?,?)", (c, f, fuente, ev or "evt_seed_" + c[:8], "pi_" + c[:8], fecha.isoformat() + "T10:00:00Z",
                                                                 dinero(importe), estado, ahora() if estado == "CONCILIADO" else None, disc, dif))
            auditar(con, "SISTEMA-PASARELA", "COBRO", c, "CONCILIAR" if estado == "CONCILIADO" else "REGISTRAR_POR_CONCILIAR", None, {"importe": dinero(importe)})
            return c

        def rec(c, s, delta, concepto_extra=""):
            per = _mes(hoy, delta)
            precio = D(TARIFAS[con.execute("SELECT rango FROM SUSCRIPCION WHERE id=?", (s,)).fetchone()[0]]["precio"])
            return factura(c, [{"concepto": f"Suscripción Brain {per.strftime('%Y-%m')}", "cantidad": 1, "precioUnitario": str(precio), "ivaPct": 21}], per,
                           tipo="RECURRENTE", susc_id=s, periodo=per.strftime("%Y-%m"))

        # Acme: pagadas T-3 y T-2, T-1 pendiente, borrador puntual
        f, t = rec(acme, s_acme, -3); cobro(f, t, _mes(hoy, -3) + timedelta(days=5))
        f, t = rec(acme, s_acme, -2); cobro(f, t, _mes(hoy, -2) + timedelta(days=9))
        f_acme_pend, _ = rec(acme, s_acme, -1)
        con.execute("INSERT INTO ENVIO VALUES (?,?,?,?,?,?,?,?,?,?)", (nuevo_id(), f_acme_pend, "FACTURA", "CORREO", "facturas@acme-robotics.es", "ENVIADO", 0, None, 1, ahora()))
        factura(acme, [{"concepto": "Instalación local de Brain (servicio puntual)", "cantidad": 1, "precioUnitario": "1200.00", "ivaPct": 21}], hoy, estado="BORRADOR")
        # Borrador dentro de un periodo cerrado (demuestra RB-08)
        fb, _ = factura(acme, [{"concepto": "Servicio de formación (fecha en periodo cerrado)", "cantidad": 2, "precioUnitario": "300.00", "ivaPct": 21}], cierre_ref, estado="BORRADOR", prevista=True)
        # NovaBio: recurrente pendiente, puntual con discrepancia, rectificada
        f_nova, _ = rec(nova, s_nova, -1)
        fp, tp = factura(nova, [{"concepto": "Integración on-premise", "cantidad": 1, "precioUnitario": "2000.00", "ivaPct": 21}], _mes(hoy, -2) + timedelta(days=10))
        cobro(fp, D("1500.00"), _mes(hoy, -2) + timedelta(days=20), disc="FALTANTE", dif=dinero(tp - D("1500.00")))
        fr, tr = factura(nova, [{"concepto": "Formación equipo (con error de IVA)", "cantidad": 1, "precioUnitario": "800.00", "ivaPct": 21}], _mes(hoy, -3) + timedelta(days=12), estado="RECTIFICADA")
        factura(nova, [{"concepto": "Rectificación: Formación equipo (con error de IVA)", "cantidad": 1, "precioUnitario": "-800.00", "ivaPct": 21}], _mes(hoy, -3) + timedelta(days=14),
                tipo="RECTIFICATIVA", serie="RECT", original=fr, motivo="IVA mal aplicado")
        # Delta: baja con deuda vencida
        fd, td = factura(delta, [{"concepto": "Suscripción Brain (último periodo)", "cantidad": 1, "precioUnitario": "490.00", "ivaPct": 21}], hoy - timedelta(days=70), tipo="RECURRENTE")
        # Green: entrega fallida
        fg, _ = factura(green, [{"concepto": "Suscripción Brain", "cantidad": 1, "precioUnitario": "490.00", "ivaPct": 21}], _mes(hoy, -1), tipo="RECURRENTE", susc_id=s_green, periodo=_mes(hoy, -1).strftime("%Y-%m"), entrega="FALLIDA")
        con.execute("INSERT INTO ENVIO VALUES (?,?,?,?,?,?,?,?,?,?)", (nuevo_id(), fg, "FACTURA", "CORREO", "contabilidad@rebote-greenenergy.es", "FALLIDO", 0, "Rebote: buzón inexistente (simulado).", 1, ahora()))
        # Pixel: borrador con datos fiscales incompletos
        factura(pixel, [{"concepto": "Licencia Brain (alta puntual)", "cantidad": 1, "precioUnitario": "490.00", "ivaPct": 21}], hoy, estado="BORRADOR")
        # Cobros por conciliar
        cobro(None, D("250.00"), hoy - timedelta(days=2), estado="POR_CONCILIAR", disc="SIN_ASOCIAR", dif="250.00")
        cobro(None, D("1076.90"), hoy - timedelta(days=1), estado="POR_CONCILIAR", disc="SOBRANTE", dif="100.00")

        def solicitud(tipo, c, ent, eid, motivo, sol, payload=None):
            a = nuevo_id()
            con.execute("INSERT INTO SOLICITUD_APROBACION(id,tipo,clienteId,entidadTipo,entidadId,motivo,payload,solicitanteId,creadaEn) VALUES (?,?,?,?,?,?,?,?,?)",
                        (a, tipo, c, ent, eid, motivo, json.dumps(payload or {}), sol, ahora()))
            return a
        solicitud("RECTIFICATIVA", acme, "FACTURA", f_acme_pend, "El concepto de la factura debe corregirse", ana)
        solicitud("INCOBRABLE", delta, "FACTURA", fd, "Cliente ilocalizable tras tres intentos de contacto", ana)

        def incidencia(c, f, titulo, desc, estado="ABIERTA", res=None):
            i = nuevo_id()
            con.execute("INSERT INTO INCIDENCIA(id,clienteId,facturaId,titulo,descripcion,estado,resolucion,creadaPorId,creadaEn,cerradaEn) VALUES (?,?,?,?,?,?,?,?,?,?)",
                        (i, c, f, titulo, desc, estado, res, ana, ahora(), ahora() if estado == "CERRADA" else None))
            return i
        i1 = incidencia(green, fg, "El correo de facturación rebota", "El buzón contabilidad@... devuelve el mensaje. Pedir un contacto nuevo.")
        incidencia(acme, f_acme_pend, "Cliente pide cambiar el concepto", "Solicita factura rectificativa.", "CERRADA", "Se tramitó la solicitud de rectificación.")
        con.execute("INSERT INTO COMENTARIO VALUES (?,?,?,?,?,?,?)", (nuevo_id(), "INCIDENCIA", i1, ana, "He llamado al cliente: darán otro correo mañana.", 0, ahora()))
        con.execute("INSERT INTO COMENTARIO VALUES (?,?,?,?,?,?,?)", (nuevo_id(), "INCIDENCIA", i1, marta, "Nota interna: si no responde, valorar WhatsApp.", 1, ahora()))

        def notif(tipo, titulo, cuerpo, accion, ent, eid, dest):
            n = nuevo_id()
            con.execute("INSERT INTO NOTIFICACION VALUES (?,?,?,?,?,?,?,?)", (n, tipo, titulo, cuerpo, accion, ent, eid, ahora()))
            for d in dest:
                con.execute("INSERT INTO RECIBE_NOTIFICACION(notificacionId,usuarioId) VALUES (?,?)", (n, d))
        notif("ENVIO_FALLIDO", "Envío fallido de una factura de Green Energy", "Rebote: buzón inexistente (simulado).", 1, "FACTURA", fg, [ana, luis, marta])
        notif("APROBACION", "Aprobación pendiente: rectificativa", "El concepto de la factura debe corregirse", 1, "SOLICITUD_APROBACION", "", [marta, sergio])
        notif("COBRO", "Cobro con discrepancia (faltante) en NovaBio", "Revísalo en Cobros y conciliación.", 1, "COBRO", "", [luis, carla, marta])
        notif("INFO", "Bienvenida al prototipo de Turbine", "Datos de demostración cargados.", 0, "SISTEMA", "", [ana, luis, carla, marta, sergio])
        con.execute("INSERT INTO EJECUCION_PROCESO VALUES (?,?,?,?,?,?)", (nuevo_id(), "FACTURACION_MENSUAL", "OK", json.dumps({"periodo": hoy.strftime("%Y-%m"), "emitidas": 0, "nota": "carga inicial"}), ahora(), ahora()))
        con.execute("COMMIT")
        return True
    except BaseException:
        con.execute("ROLLBACK")
        raise
