"""Facturas: borradores, vista previa, emisión, envío, rectificación, seguimiento y aprobaciones (UC-11..UC-19)."""
import json
from datetime import date, timedelta
from decimal import Decimal

from .conciliacion import saldo_pendiente
from .estados import TransicionInvalida, transicionar
from .nucleo import (D, ErrorNegocio, NoEncontrado, PeriodoCerrado, ahora, config, dinero, fila, filas, hoy, nuevo_id,
                     periodo_cerrado, transaccion)
from .patrones import (CANALES, Evento, FacturaPuntualFactory, FacturaRectificativaFactory, calcular_lineas,
                       construir_pdf)
from .svc_base import Base, validar_datos_fiscales

VARIABLES = {"cliente", "numero", "total", "vencimiento", "moneda"}


def render_plantilla(texto: str, datos: dict) -> str:
    for k, v in datos.items():
        texto = texto.replace("{{" + k + "}}", str(v))
    return texto


class FacturasMixin(Base):
    # ------------------------------------------------------------------ consultas
    def facturas_listar(self, u, q=None, estado=None, estado_cobro=None, entrega=None, periodo=None, tipo=None,
                        cliente_id=None, pagina=1, tam=10):
        amb, par = self.ambito(u)
        w, p = [amb], list(par)
        if q:
            w.append("(f.numero LIKE ? OR c.razonSocial LIKE ? OR c.nif LIKE ?)"); p += [f"%{q}%"] * 3
        if estado:
            w.append("f.estadoDocumento=?"); p.append(estado)
        if entrega:
            w.append("f.estadoEntrega=?"); p.append(entrega)
        if periodo:
            w.append("COALESCE(substr(f.fechaEmision,1,7), f.periodo, substr(f.creadoEn,1,7))=?"); p.append(periodo)
        if tipo:
            w.append("f.tipo=?"); p.append(tipo)
        if cliente_id:
            w.append("f.clienteId=?"); p.append(cliente_id)
        where = " AND ".join(w)
        base = f"FROM FACTURA f JOIN CLIENTE c ON c.id=f.clienteId WHERE {where}"
        rows = [self.enriquecer_factura(dict(r)) for r in self.con.execute(
            f"SELECT f.*, c.razonSocial AS cliente {base} ORDER BY COALESCE(f.fechaEmision,f.creadoEn) DESC, f.numero DESC", p)]
        if estado_cobro:
            rows = [r for r in rows if r["estadoCobro"] == estado_cobro]
        total = len(rows)
        return {"total": total, "pagina": pagina, "tam": tam, "items": rows[(pagina - 1) * tam: pagina * tam]}

    def factura_completa(self, fid) -> dict:
        f = self.enriquecer_factura(self.factura(fid))
        f["cliente"] = self.cliente(f["clienteId"])
        f["lineas"] = self.lineas(fid)
        if f.get("facturaOriginalId"):
            f["facturaOriginalNumero"] = (self.con.execute("SELECT numero FROM FACTURA WHERE id=?", (f["facturaOriginalId"],)).fetchone() or [None])[0]
        return f

    def factura_detalle(self, u, fid):
        f = self.factura_completa(fid)
        f["cobros"] = filas(self.con.execute("SELECT * FROM COBRO WHERE facturaId=? ORDER BY fechaPago", (fid,)))
        f["envios"] = filas(self.con.execute("SELECT * FROM ENVIO WHERE facturaId=? ORDER BY fecha DESC", (fid,)))
        f["rectificativas"] = filas(self.con.execute("SELECT id,numero,total,estadoDocumento FROM FACTURA WHERE facturaOriginalId=?", (fid,)))
        f["solicitudes"] = filas(self.con.execute("SELECT * FROM SOLICITUD_APROBACION WHERE entidadTipo='FACTURA' AND entidadId=? ORDER BY creadaEn DESC", (fid,)))
        f["incidencias"] = filas(self.con.execute("SELECT * FROM INCIDENCIA WHERE facturaId=? ORDER BY creadaEn DESC", (fid,)))
        nombres = self.nombres_usuarios()
        f["historial"] = [dict(r, usuario=nombres.get(r["usuarioId"], r["usuarioId"])) for r in self.con.execute(
            "SELECT * FROM AUDITORIA_LOG WHERE entidadAfectada='FACTURA' AND entidadId=? ORDER BY fecha DESC", (fid,))]
        return f

    # ------------------------------------------------------------------ borrador (UC-11)
    def factura_guardar(self, u, datos, fid=None):
        lineas = datos.get("lineas") or []
        if not lineas:
            raise ErrorNegocio("Añade al menos una línea.", {"campos": {"lineas": "Obligatorio"}}, 422)
        ls, base, iva, total = calcular_lineas(lineas)
        fecha = datos.get("fecha") or None
        with transaccion(self.con):
            if fid is None:
                if not datos.get("clienteId"):
                    raise ErrorNegocio("Elige un cliente.", {"campos": {"clienteId": "Obligatorio"}}, 422)
                c = self.cliente(datos["clienteId"])
                if c["estado"] in ("INACTIVO",):
                    raise ErrorNegocio("El cliente está inactivo; reactívalo para facturarle.", codigo=409)
                fid = FacturaPuntualFactory(datos["clienteId"], lineas, datos.get("notas")).crear(self.con, u["id"])
                if fecha:
                    self.con.execute("UPDATE FACTURA SET fechaEmision=? WHERE id=?", (fecha, fid))
                self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "CREAR_BORRADOR", u["id"], None,
                                                   {"total": dinero(total), "lineas": len(lineas)}))
            else:
                f = self.factura(fid)
                try:
                    transicionar(f["estadoDocumento"], "emitir")
                    editable = f["estadoDocumento"] == "BORRADOR"
                except TransicionInvalida:
                    editable = False
                if not editable:
                    raise ErrorNegocio("Solo se pueden editar facturas en borrador. Una factura emitida se corrige con una rectificativa.", codigo=409)
                cur = self.con.execute(
                    "UPDATE FACTURA SET baseImponible=?,impuestoTotal=?,total=?,notas=?,fechaEmision=?,version=version+1 WHERE id=? AND version=?",
                    (dinero(base), dinero(iva), dinero(total), datos.get("notas"), fecha, fid, datos.get("version", f["version"])))
                if cur.rowcount != 1:
                    raise ErrorNegocio("Otra persona ha modificado esta factura. Recarga para ver los cambios (AD-10).", codigo=409)
                self.con.execute("DELETE FROM LINEA_FACTURA WHERE facturaId=?", (fid,))
                for l in ls:
                    self.con.execute("INSERT INTO LINEA_FACTURA VALUES (?,?,?,?,?,?,?,?)",
                                     (nuevo_id(), fid, l["concepto"], l["cantidad"], l["precioUnitario"], l["ivaPct"], l["base"], l["iva"]))
                self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "EDITAR_BORRADOR", u["id"], {"total": f["total"]}, {"total": dinero(total)}))
        return self.factura_completa(fid)

    def factura_vista_previa(self, u, fid):
        f = self.factura_completa(fid)
        bloqueos = [f"Falta: {x}" for x in validar_datos_fiscales(f["cliente"])]
        avisos = []
        cerrado = periodo_cerrado(self.con, f.get("fechaEmision") or hoy())
        if cerrado:
            bloqueos.append(f"El periodo {cerrado} está cerrado (RB-08).")
        umbral = D(config(self.con, "umbral_aprobacion_factura", "5000"))
        if D(f["total"]) > umbral:
            avisos.append(f"El total supera {umbral} €: requerirá aprobación antes de emitir (UC-16).")
        if D(f["total"]) <= 0:
            bloqueos.append("El total debe ser mayor que cero.")
        return {"factura": f, "bloqueos": bloqueos, "avisos": avisos, "puedeEmitir": not bloqueos,
                "estadoDocumento": f["estadoDocumento"], "marcaAgua": f["estadoDocumento"] != "EMITIDA"}

    def factura_pdf(self, u, fid) -> tuple[bytes, str]:
        f = self.factura_completa(fid)
        f["generadoPor"] = u["nombre"]
        nombre = (f["numero"] or "BORRADOR-" + fid[:8]).replace("/", "-") + ".pdf"
        return construir_pdf(f), nombre

    # ------------------------------------------------------------------ emitir (UC-12)
    def factura_emitir(self, u, fid):
        return self._emitir(u, fid, forzar_aprobacion=True)

    def facturas_emitir_sistema(self, u, fid, fecha=None):
        r = self._emitir(u, fid, fecha_emision=fecha, forzar_aprobacion=False)
        self.factura_enviar(u, fid, "CORREO", automatico=True)
        return r

    def _emitir_inicial(self, u, susc_id):
        """Emite y envía la factura inicial prorrateada de una suscripción recién activada (UC-08 paso 5, mediante UC-14)."""
        r = self.con.execute("SELECT f.id FROM FACTURA f WHERE f.suscripcionId=? AND f.estadoDocumento='BORRADOR' ORDER BY f.creadoEn LIMIT 1", (susc_id,)).fetchone()
        if not r:
            return None
        try:
            res = self.facturas_emitir_sistema(u, r["id"])
            return {"id": r["id"], **res}
        except ErrorNegocio as e:
            return {"id": r["id"], "error": str(e)}

    def _emitir(self, u, fid, fecha_emision=None, forzar_aprobacion=True):
        f = self.factura(fid)
        c = self.cliente(f["clienteId"])
        faltan = validar_datos_fiscales(c)
        if faltan:
            raise ErrorNegocio("No se puede emitir: faltan datos fiscales.", {"faltan": faltan}, 422)
        try:
            siguiente = transicionar(f["estadoDocumento"], "emitir")
        except TransicionInvalida:
            raise ErrorNegocio(f"La factura ya está en estado {f['estadoDocumento']}: no se emite dos veces (NFR-10).", codigo=409)
        fecha = fecha_emision or f.get("fechaEmision") or hoy()
        cerrado = periodo_cerrado(self.con, fecha)
        if cerrado:
            raise PeriodoCerrado(f"El periodo {cerrado} está cerrado: no se puede emitir en él (RB-08).", {"periodo": cerrado})
        if D(f["total"]) <= 0:
            raise ErrorNegocio("El total debe ser mayor que cero.", codigo=422)
        umbral = D(config(self.con, "umbral_aprobacion_factura", "5000"))
        if forzar_aprobacion and f["estadoDocumento"] == "BORRADOR" and D(f["total"]) > umbral and f["tipo"] != "RECTIFICATIVA":
            with transaccion(self.con):
                self.con.execute("UPDATE FACTURA SET estadoDocumento=? WHERE id=?", (transicionar("BORRADOR", "solicitarAprobacion"), fid))
                self._solicitud(u, "IMPORTE_ELEVADO", c["id"], "FACTURA", fid, f"Importe {f['total']} € superior al umbral de {umbral} €", {})
            return {"estadoDocumento": "PENDIENTE_APROBACION", "mensaje": "Requiere aprobación por el importe (UC-16)."}
        serie = "RECT" if f["tipo"] == "RECTIFICATIVA" else config(self.con, "serie_factura", "FAC")
        with transaccion(self.con):
            self.con.execute("INSERT OR IGNORE INTO SERIE_FACTURACION VALUES (?,0)", (serie,))
            self.con.execute("UPDATE SERIE_FACTURACION SET ultimoSecuencial=ultimoSecuencial+1 WHERE serie=?", (serie,))
            sec = self.con.execute("SELECT ultimoSecuencial FROM SERIE_FACTURACION WHERE serie=?", (serie,)).fetchone()[0]
            numero = f"{serie}-{fecha[:4]}-{sec:04d}"
            cur = self.con.execute(
                "UPDATE FACTURA SET estadoDocumento=?,numero=?,serie=?,secuencial=?,fechaEmision=?,periodo=COALESCE(periodo,?),version=version+1 "
                "WHERE id=? AND version=? AND estadoDocumento IN ('BORRADOR','LISTA_EMITIR')",
                (siguiente, numero, serie, sec, fecha, fecha[:7], fid, f["version"]))
            if cur.rowcount != 1:
                raise ErrorNegocio("La factura ha cambiado mientras se emitía; no se ha duplicado nada (AD-10).", codigo=409)
            self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "EMITIR", u["id"], {"estado": f["estadoDocumento"]},
                                               {"estado": siguiente, "numero": numero, "total": f["total"]}))
        return {"estadoDocumento": siguiente, "numero": numero, "mensaje": f"Factura emitida con el número {numero}."}

    # ------------------------------------------------------------------ envío (UC-13)
    def _plantilla(self, codigo, canal):
        r = self.con.execute("SELECT * FROM PLANTILLA_COMUNICACION WHERE codigo=? AND canal=? AND activa=1 ORDER BY version DESC",
                             (codigo, canal)).fetchone()
        return dict(r) if r else None

    def factura_enviar(self, u, fid, canal="CORREO", automatico=False):
        f = self.factura_completa(fid)
        if f["estadoDocumento"] not in ("EMITIDA", "RECTIFICADA"):
            raise ErrorNegocio("Solo se envían facturas emitidas.", codigo=409)
        if canal not in CANALES:
            raise ErrorNegocio("Canal no válido.", codigo=422)
        previos = self.con.execute("SELECT COUNT(*) FROM ENVIO WHERE facturaId=? AND tipo='FACTURA'", (fid,)).fetchone()[0]
        pl = self._plantilla("FACTURA_ENVIO", canal)
        datos = {"cliente": f["cliente"]["razonSocial"], "numero": f["numero"], "total": f["total"], "vencimiento": f["fechaVencimiento"], "moneda": f["moneda"]}
        asunto = render_plantilla(pl["asunto"] or "", datos) if pl else f"Factura {f['numero']}"
        cuerpo = render_plantilla(pl["cuerpo"], datos) if pl else "Adjuntamos su factura."
        pdf, _ = self.factura_pdf(u, fid)
        ok, destino, motivo = CANALES[canal].enviar(f["cliente"], asunto, cuerpo, pdf)
        with transaccion(self.con):
            self.con.execute("INSERT INTO ENVIO VALUES (?,?,?,?,?,?,?,?,?,?)",
                             (nuevo_id(), fid, "FACTURA", canal, destino, "ENVIADO" if ok else "FALLIDO", int(previos > 0), motivo,
                              pl["version"] if pl else None, ahora()))
            self.con.execute("UPDATE FACTURA SET estadoEntrega=? WHERE id=?", ("ENVIADA" if ok else "FALLIDA", fid))
            self.bus.publicar(self.con, Evento("ENVIO", "FACTURA", fid, "ENVIAR" if ok else "ENVIO_FALLIDO", u["id"], None,
                                               {"canal": canal, "destino": destino, "motivo": motivo, "reintento": previos > 0},
                                               notificacion=None if ok else {
                                                   "titulo": f"Envío fallido de {f['numero']}", "cuerpo": motivo, "requiereAccion": 1,
                                                   "destinatarios": self.destinatarios_cliente(f["clienteId"])}))
        return {"ok": ok, "canal": canal, "destino": destino, "motivo": motivo,
                "mensaje": f"Factura enviada a {destino} por {canal}." if ok else f"Envío fallido: {motivo}"}

    def corregir_contacto(self, u, fid, email):
        """UC-13 A: corrige el correo del cliente tras un rebote y permite reenviar."""
        f = self.factura(fid)
        self.cliente_guardar(u, {**self.cliente(f["clienteId"]), "emailFacturacion": email}, f["clienteId"])
        return self.factura_enviar(u, fid, "CORREO")

    # ------------------------------------------------------------------ rectificar (UC-15) / incobrable (UC-19) / pausa (UC-18)
    def _solicitud(self, u, tipo, cliente_id, ent_tipo, ent_id, motivo, payload):
        aid = nuevo_id()
        self.con.execute("INSERT INTO SOLICITUD_APROBACION(id,tipo,clienteId,entidadTipo,entidadId,motivo,payload,solicitanteId,creadaEn) "
                         "VALUES (?,?,?,?,?,?,?,?,?)", (aid, tipo, cliente_id, ent_tipo, ent_id, motivo, json.dumps(payload), u["id"], ahora()))
        admins = [r["id"] for r in self.con.execute("SELECT id FROM USUARIO WHERE rol IN ('ADMIN','SUPERADMIN') AND activo=1")]
        self.bus.publicar(self.con, Evento("APROBACION", "SOLICITUD_APROBACION", aid, "SOLICITAR", u["id"], None, {"tipo": tipo, "motivo": motivo},
                                           notificacion={"titulo": f"Aprobación pendiente: {tipo.replace('_', ' ').lower()}", "cuerpo": motivo,
                                                         "requiereAccion": 1, "destinatarios": admins}))
        return aid

    def factura_rectificar(self, u, fid, motivo):
        f = self.factura(fid)
        if f["estadoDocumento"] != "EMITIDA" or f["tipo"] == "RECTIFICATIVA":
            raise ErrorNegocio("Solo se rectifican facturas emitidas que no sean ya rectificativas.", codigo=409)
        if not (motivo or "").strip():
            raise ErrorNegocio("El motivo de la rectificación es obligatorio.", {"campos": {"motivo": "Obligatorio"}}, 422)
        if self.con.execute("SELECT 1 FROM SOLICITUD_APROBACION WHERE entidadTipo='FACTURA' AND entidadId=? AND tipo='RECTIFICATIVA' AND estado='PENDIENTE'", (fid,)).fetchone():
            raise ErrorNegocio("Ya hay una solicitud de rectificación pendiente.", codigo=409)
        with transaccion(self.con):
            aid = self._solicitud(u, "RECTIFICATIVA", f["clienteId"], "FACTURA", fid, motivo, {})
        return {"solicitudId": aid, "mensaje": "Solicitud de rectificación enviada a aprobación (UC-16)."}

    def factura_incobrable(self, u, fid, motivo):
        f = self.factura(fid)
        if f["estadoDocumento"] != "EMITIDA" or f["incobrable"]:
            raise ErrorNegocio("Solo se declara incobrable una factura emitida pendiente.", codigo=409)
        if saldo_pendiente(self.con, fid) <= 0:
            raise ErrorNegocio("La factura no tiene saldo pendiente.", codigo=409)
        if not (motivo or "").strip():
            raise ErrorNegocio("El motivo es obligatorio.", {"campos": {"motivo": "Obligatorio"}}, 422)
        with transaccion(self.con):
            aid = self._solicitud(u, "INCOBRABLE", f["clienteId"], "FACTURA", fid, motivo, {})
        return {"solicitudId": aid, "mensaje": "Declaración de incobrable enviada a aprobación."}

    def factura_pausar_seguimiento(self, u, fid, hasta, motivo):
        f = self.factura(fid)
        if f["estadoDocumento"] != "EMITIDA":
            raise ErrorNegocio("Solo se pausa el seguimiento de facturas emitidas.", codigo=409)
        if not hasta or not (motivo or "").strip():
            raise ErrorNegocio("Indica motivo y fecha de revisión (FR-075).", {"campos": {"hasta": "Obligatoria", "motivo": "Obligatorio"}}, 422)
        with transaccion(self.con):
            self.con.execute("UPDATE FACTURA SET pausaSeguimientoHasta=?, pausaMotivo=? WHERE id=?", (hasta, motivo, fid))
            self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "PAUSAR_SEGUIMIENTO", u["id"], None, {"hasta": hasta, "motivo": motivo}))
        return self.factura_completa(fid)

    def factura_reanudar_seguimiento(self, u, fid):
        self.factura(fid)
        with transaccion(self.con):
            self.con.execute("UPDATE FACTURA SET pausaSeguimientoHasta=NULL, pausaMotivo=NULL WHERE id=?", (fid,))
            self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "REANUDAR_SEGUIMIENTO", u["id"]))
        return self.factura_completa(fid)

    def recordatorios_barrido(self, u, fecha=None):
        """UC-18: recordatorios de impago a los N1 y N2 días del vencimiento (configurable); idempotente por nivel."""
        fecha = fecha or hoy()
        n1, n2 = int(config(self.con, "dias_recordatorio_1", "3")), int(config(self.con, "dias_recordatorio_2", "5"))
        enviados, saltados = [], []
        for f in filas(self.con.execute("SELECT * FROM FACTURA WHERE estadoDocumento='EMITIDA' AND incobrable=0 AND tipo!='RECTIFICATIVA'")):
            if saldo_pendiente(self.con, f["id"]) <= 0:
                continue
            dias = (date.fromisoformat(fecha) - date.fromisoformat(f["fechaVencimiento"])).days
            nivel = 2 if dias >= n2 else 1 if dias >= n1 else 0
            if nivel == 0:
                continue
            if f["pausaSeguimientoHasta"] and f["pausaSeguimientoHasta"] >= fecha:
                saltados.append({"factura": f["numero"], "motivo": f"Seguimiento pausado hasta {f['pausaSeguimientoHasta']}"}); continue
            tipo = f"RECORDATORIO_{nivel}"
            if self.con.execute("SELECT 1 FROM ENVIO WHERE facturaId=? AND tipo=?", (f["id"], tipo)).fetchone():
                continue
            c = self.cliente(f["clienteId"])
            canal = "WHATSAPP" if nivel == 2 and c["whatsappConsentimiento"] else "CORREO"
            pl = self._plantilla(tipo, canal) or self._plantilla(tipo, "CORREO")
            datos = {"cliente": c["razonSocial"], "numero": f["numero"], "total": f["total"], "vencimiento": f["fechaVencimiento"], "moneda": f["moneda"]}
            ok, destino, motivo = CANALES[canal].enviar(c, render_plantilla((pl or {}).get("asunto") or "Recordatorio", datos), "", None)
            with transaccion(self.con):
                self.con.execute("INSERT INTO ENVIO VALUES (?,?,?,?,?,?,?,?,?,?)", (nuevo_id(), f["id"], tipo, canal, destino,
                                                                                    "ENVIADO" if ok else "FALLIDO", 0, motivo, (pl or {}).get("version"), ahora()))
                self.bus.publicar(self.con, Evento("RECORDATORIO", "FACTURA", f["id"], "RECORDATORIO", u["id"], None,
                                                   {"nivel": nivel, "canal": canal, "ok": ok, "dias": dias},
                                                   notificacion={"titulo": f"Recordatorio {nivel} de impago: {f['numero']}",
                                                                 "cuerpo": f"{c['razonSocial']} · {dias} días de retraso · {'enviado' if ok else 'FALLIDO: ' + str(motivo)}",
                                                                 "requiereAccion": int(nivel == 2 or not ok),
                                                                 "destinatarios": self.destinatarios_cliente(c["id"])}))
            enviados.append({"factura": f["numero"], "nivel": nivel, "canal": canal, "ok": ok})
        pid = nuevo_id()
        with transaccion(self.con):
            self.con.execute("INSERT INTO EJECUCION_PROCESO VALUES (?,?,?,?,?,?)", (pid, "RECORDATORIOS_IMPAGO", "OK",
                             json.dumps({"fecha": fecha, "enviados": len(enviados), "pausados": len(saltados)}), ahora(), ahora()))
        return {"fecha": fecha, "enviados": enviados, "pausados": saltados}

    # ------------------------------------------------------------------ aprobaciones (UC-16)
    def aprobaciones_listar(self, u, estado="PENDIENTE"):
        amb, par = self.ambito(u, "c")
        w = "WHERE s.estado=?" + (" AND (c.id IS NULL OR " + amb + ")" if u["rol"] == "OPERATIVO" else "")
        rows = filas(self.con.execute(
            f"SELECT s.*, c.razonSocial AS cliente FROM SOLICITUD_APROBACION s LEFT JOIN CLIENTE c ON c.id=s.clienteId {w} ORDER BY s.creadaEn DESC",
            [estado] + (par if u["rol"] == "OPERATIVO" else [])))
        nombres = self.nombres_usuarios()
        for r in rows:
            r["solicitante"] = nombres.get(r["solicitanteId"])
            r["resueltoPor"] = nombres.get(r["resueltoPorId"])
            r["payload"] = json.loads(r["payload"]) if r["payload"] else {}
            r["porQue"] = {"EXCEPCION_COMERCIAL": "Un descuento por encima del umbral o no cobrar el prorrateo requiere aprobación.",
                           "CAMBIO_TARIFA": "Un cambio de rango debe aprobarlo un responsable antes de cambiar lo que se factura.",
                           "RECTIFICATIVA": "Rectificar una factura emitida requiere aprobación y deja constancia.",
                           "INCOBRABLE": "Cancelar una deuda como incobrable requiere aprobación.",
                           "IMPORTE_ELEVADO": "El importe supera el umbral de aprobación configurado."}.get(r["tipo"], "")
        return rows

    def aprobacion_resolver(self, u, aid, decision, motivo=""):
        s = self.con.execute("SELECT * FROM SOLICITUD_APROBACION WHERE id=?", (aid,)).fetchone()
        if not s:
            raise NoEncontrado("Solicitud no encontrada")
        s = dict(s)
        if s["estado"] != "PENDIENTE":
            raise ErrorNegocio("La solicitud ya está resuelta.", codigo=409)
        if s["solicitanteId"] == u["id"]:
            raise ErrorNegocio("No puedes aprobar ni rechazar tu propia solicitud (separación de funciones, UC-16 E1).", codigo=403)
        if decision not in ("APROBADA", "RECHAZADA"):
            raise ErrorNegocio("Decisión no válida.", codigo=422)
        if decision == "RECHAZADA" and not (motivo or "").strip():
            raise ErrorNegocio("Indica el motivo del rechazo.", {"campos": {"motivo": "Obligatorio"}}, 422)
        with transaccion(self.con):
            self.con.execute("UPDATE SOLICITUD_APROBACION SET estado=?,resueltoPorId=?,motivoResolucion=?,resueltaEn=? WHERE id=?",
                             (decision, u["id"], motivo, ahora(), aid))
            self.bus.publicar(self.con, Evento("APROBACION", "SOLICITUD_APROBACION", aid, decision, u["id"], {"estado": "PENDIENTE"},
                                               {"estado": decision, "motivo": motivo},
                                               notificacion={"titulo": f"Solicitud {decision.lower()}: {s['tipo'].replace('_',' ').lower()}",
                                                             "cuerpo": motivo or "Resuelta.", "requiereAccion": int(decision == "RECHAZADA"),
                                                             "destinatarios": [s["solicitanteId"]]}))
            consecuencia = self._aplicar(u, s, decision)
        if s["tipo"] == "EXCEPCION_COMERCIAL" and decision == "APROBADA":
            self._emitir_inicial(u, s["entidadId"])
        return {"estado": decision, "consecuencia": consecuencia}

    def _aplicar(self, u, s, decision) -> str:
        aprob = decision == "APROBADA"
        payload = json.loads(s["payload"] or "{}")
        if s["tipo"] == "EXCEPCION_COMERCIAL":
            susc = self._susc(s["entidadId"])
            if aprob:
                estado = "PENDIENTE_ACTIVACION" if susc["fechaInicio"] > hoy() else "ACTIVA"
                self.con.execute("UPDATE SUSCRIPCION SET estado=? WHERE id=?", (estado, susc["id"]))
                if estado == "ACTIVA":
                    self._generar_factura_periodo(u, {**susc, "estado": "ACTIVA"}, susc["fechaInicio"][:7], automatica=False)
                return "Suscripción activada" + (" y factura inicial generada." if estado == "ACTIVA" else " (pendiente de la fecha de inicio).")
            self.con.execute("DELETE FROM SUSCRIPCION WHERE id=?", (susc["id"],))
            return "Excepción rechazada: se descarta la suscripción pendiente; el solicitante puede crearla de nuevo sin excepción."
        if s["tipo"] == "CAMBIO_TARIFA":
            rv = self.con.execute("SELECT * FROM REVISION_TARIFA WHERE solicitudId=?", (s["id"],)).fetchone()
            if aprob and rv:
                t = self.tarifas()[rv["rangoPropuesto"]]
                self.con.execute("UPDATE SUSCRIPCION SET rango=?, precioMensual=? WHERE clienteId=?", (rv["rangoPropuesto"], t["precio"], rv["clienteId"]))
                self.con.execute("UPDATE REVISION_TARIFA SET estado='APROBADA', fechaEfecto=? WHERE id=?", (self._mes_siguiente(date.today()), rv["id"]))
                return f"Nuevo rango {rv['rangoPropuesto']} ({t['precio']} €) con efecto desde el mes siguiente; las facturas anteriores no se reescriben."
            if rv:
                self.con.execute("UPDATE REVISION_TARIFA SET estado='RECHAZADA' WHERE id=?", (rv["id"],))
            return "Se mantiene la tarifa actual."
        if s["tipo"] == "RECTIFICATIVA" and aprob:
            o = self.factura(s["entidadId"])
            rid = FacturaRectificativaFactory(o, self.lineas(o["id"]), s["motivo"]).crear(self.con, u["id"])
            self.con.execute("UPDATE FACTURA SET estadoDocumento=?, version=version+1 WHERE id=?", (transicionar("EMITIDA", "rectificar"), o["id"]))
            self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", o["id"], "RECTIFICAR", u["id"], {"estado": "EMITIDA"}, {"estado": "RECTIFICADA", "rectificativa": rid}))
            self._emitir_rectificativa(u, rid, o)
            return "Factura rectificada: se ha emitido la rectificativa vinculada a la original."
        if s["tipo"] == "INCOBRABLE":
            if aprob:
                self.con.execute("UPDATE FACTURA SET incobrable=1, version=version+1 WHERE id=?", (s["entidadId"],))
                self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", s["entidadId"], "INCOBRABLE", u["id"], {"incobrable": 0}, {"incobrable": 1}))
                return "Deuda declarada incobrable."
            return "Se mantiene el recobro."
        if s["tipo"] == "IMPORTE_ELEVADO":
            f = self.factura(s["entidadId"])
            nuevo = transicionar(f["estadoDocumento"], "aprobar" if aprob else "devolver")
            self.con.execute("UPDATE FACTURA SET estadoDocumento=?, version=version+1 WHERE id=?", (nuevo, f["id"]))
            return "Aprobada: la factura queda lista para emitir." if aprob else "Rechazada: la factura vuelve a borrador."
        return ""

    def _emitir_rectificativa(self, u, rid, original):
        f = self.factura(rid)
        fecha = hoy()
        cerrado = periodo_cerrado(self.con, fecha)
        if cerrado:
            raise PeriodoCerrado(f"El periodo {cerrado} está cerrado.", {"periodo": cerrado})
        self.con.execute("INSERT OR IGNORE INTO SERIE_FACTURACION VALUES ('RECT',0)")
        self.con.execute("UPDATE SERIE_FACTURACION SET ultimoSecuencial=ultimoSecuencial+1 WHERE serie='RECT'")
        sec = self.con.execute("SELECT ultimoSecuencial FROM SERIE_FACTURACION WHERE serie='RECT'").fetchone()[0]
        numero = f"RECT-{fecha[:4]}-{sec:04d}"
        self.con.execute("UPDATE FACTURA SET estadoDocumento='EMITIDA',numero=?,serie='RECT',secuencial=?,fechaEmision=?,periodo=?,version=version+1 WHERE id=?",
                         (numero, sec, fecha, fecha[:7], rid))
        self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", rid, "EMITIR_RECTIFICATIVA", u["id"], None, {"numero": numero, "original": original["numero"]}))
