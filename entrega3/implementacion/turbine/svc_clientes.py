"""Clientes, importación CSV, etiquetas, suscripciones y barrido de facturación mensual (UC-06..UC-10, UC-14)."""
import csv
import io
import json
import re
from datetime import date
from decimal import Decimal

from .conciliacion import saldo_pendiente
from .estados import transicionar
from .nucleo import (D, ErrorNegocio, NoEncontrado, ahora, auditar, config, dinero, fila, filas, hoy, nuevo_id,
                     transaccion)
from .patrones import Evento, FacturaRecurrenteFactory
from .svc_base import Base, validar_datos_fiscales
from .tarifas import Suscripcion, estrategia_para

NIF_ES = re.compile(r"^([A-Z]\d{7}[A-Z0-9]|\d{8}[A-Z]|[XYZ]\d{7}[A-Z])$")
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
CAMPOS_CLIENTE = ["nif", "razonSocial", "nombreComercial", "pais", "moneda", "domicilio", "emailFacturacion",
                  "telefono", "sector"]


def validar_cliente(d: dict, borrador=False) -> dict:
    """Devuelve {campo: mensaje}. Validación fiscal completa salvo en borrador."""
    err = {}
    nif = (d.get("nif") or "").strip().upper()
    if not nif:
        err["nif"] = "El NIF es obligatorio."
    elif (d.get("pais") or "ES") == "ES" and not NIF_ES.match(nif):
        err["nif"] = "Formato de NIF/CIF español no válido (por ejemplo, B12345678)."
    if not (d.get("razonSocial") or "").strip():
        err["razonSocial"] = "La razón social es obligatoria."
    if d.get("emailFacturacion") and not EMAIL.match(d["emailFacturacion"].strip()):
        err["emailFacturacion"] = "Correo no válido."
    if not borrador:
        if not (d.get("domicilio") or "").strip():
            err["domicilio"] = "El domicilio fiscal es necesario para facturar."
        if not (d.get("emailFacturacion") or "").strip():
            err["emailFacturacion"] = "Indica al menos un contacto de facturación."
    return err


class ClientesMixin(Base):
    # ------------------------------------------------------------------ clientes
    def clientes_listar(self, u, q=None, estado=None, etiqueta=None, pagina=1, tam=10, favoritos=False):
        amb, par = self.ambito(u)
        w, p = [amb], list(par)
        if q:
            w.append("(c.razonSocial LIKE ? OR c.nombreComercial LIKE ? OR c.nif LIKE ? OR c.emailFacturacion LIKE ?)")
            p += [f"%{q}%"] * 4
        if estado:
            w.append("c.estado=?"); p.append(estado)
        if etiqueta:
            w.append("EXISTS (SELECT 1 FROM CLIENTE_ETIQUETA ce WHERE ce.clienteId=c.id AND ce.etiquetaId=?)"); p.append(etiqueta)
        if favoritos:
            w.append("EXISTS (SELECT 1 FROM FAVORITO f WHERE f.clienteId=c.id AND f.usuarioId=?)"); p.append(u["id"])
        where = " AND ".join(w)
        total = self.con.execute(f"SELECT COUNT(*) FROM CLIENTE c WHERE {where}", p).fetchone()[0]
        rows = filas(self.con.execute(
            f"SELECT c.* FROM CLIENTE c WHERE {where} ORDER BY c.razonSocial LIMIT ? OFFSET ?", p + [tam, (pagina - 1) * tam]))
        nombres = self.nombres_usuarios()
        favs = {r[0] for r in self.con.execute("SELECT clienteId FROM FAVORITO WHERE usuarioId=?", (u["id"],))}
        for c in rows:
            c["titular"] = nombres.get(c["responsablePrincipalId"])
            c["suplente"] = nombres.get(c["responsableSuplenteId"])
            c["favorito"] = c["id"] in favs
            c["deuda"] = dinero(self._deuda(c["id"]))
            c["etiquetas"] = [r["nombre"] for r in self.con.execute(
                "SELECT e.nombre FROM ETIQUETA e JOIN CLIENTE_ETIQUETA ce ON ce.etiquetaId=e.id WHERE ce.clienteId=?", (c["id"],))]
        return {"total": total, "pagina": pagina, "tam": tam, "items": rows}

    def _deuda(self, cid) -> Decimal:
        t = Decimal("0")
        for r in self.con.execute("SELECT id FROM FACTURA WHERE clienteId=? AND estadoDocumento='EMITIDA' AND incobrable=0 "
                                  "AND tipo!='RECTIFICATIVA'", (cid,)):
            t += max(saldo_pendiente(self.con, r["id"]), Decimal("0"))
        return t

    def cliente_ficha(self, u, cid):
        c = self.cliente(cid)
        nombres = self.nombres_usuarios()
        c["titular"], c["suplente"] = nombres.get(c["responsablePrincipalId"]), nombres.get(c["responsableSuplenteId"])
        c["etiquetas"] = filas(self.con.execute(
            "SELECT e.id,e.nombre FROM ETIQUETA e JOIN CLIENTE_ETIQUETA ce ON ce.etiquetaId=e.id WHERE ce.clienteId=?", (cid,)))
        c["suscripcion"] = fila(self.con.execute("SELECT * FROM SUSCRIPCION WHERE clienteId=?", (cid,)).fetchone())
        c["facturas"] = [self.enriquecer_factura(f) for f in filas(self.con.execute(
            "SELECT * FROM FACTURA WHERE clienteId=? ORDER BY COALESCE(fechaEmision,creadoEn) DESC", (cid,)))]
        c["deuda"] = dinero(self._deuda(cid))
        c["incidencias"] = filas(self.con.execute("SELECT * FROM INCIDENCIA WHERE clienteId=? ORDER BY creadaEn DESC", (cid,)))
        c["historial"] = [dict(r, usuario=nombres.get(r["usuarioId"], r["usuarioId"])) for r in self.con.execute(
            "SELECT * FROM AUDITORIA_LOG WHERE (entidadAfectada='CLIENTE' AND entidadId=?) OR (entidadAfectada='SUSCRIPCION' "
            "AND entidadId IN (SELECT id FROM SUSCRIPCION WHERE clienteId=?)) ORDER BY fecha DESC LIMIT 30", (cid, cid))]
        c["datosFiscalesFaltan"] = validar_datos_fiscales(c)
        c["favorito"] = bool(self.con.execute("SELECT 1 FROM FAVORITO WHERE usuarioId=? AND clienteId=?", (u["id"], cid)).fetchone())
        return c

    def cliente_guardar(self, u, datos, cid=None, borrador=False):
        err = validar_cliente(datos, borrador)
        if err:
            raise ErrorNegocio("Revisa los campos marcados.", {"campos": err}, 422)
        nif = datos["nif"].strip().upper()
        dup = self.con.execute("SELECT id,razonSocial FROM CLIENTE WHERE nif=? AND id IS NOT ?", (nif, cid)).fetchone()
        if dup:
            raise ErrorNegocio(f"Ya existe un cliente con ese NIF: {dup['razonSocial']}. Reutiliza la ficha existente "
                               "(las fichas nunca se fusionan automáticamente, RB-15).", {"duplicadoId": dup["id"]}, 409)
        vals = {k: (datos.get(k) or None) for k in CAMPOS_CLIENTE}
        vals["nif"], vals["pais"], vals["moneda"] = nif, datos.get("pais") or "ES", datos.get("moneda") or "EUR"
        wa = int(bool(datos.get("whatsappConsentimiento")))
        with transaccion(self.con):
            if cid is None:
                cid = nuevo_id()
                titular = datos.get("responsablePrincipalId") or u["id"]
                suplente = datos.get("responsableSuplenteId")
                if not suplente:
                    r = self.con.execute("SELECT id FROM USUARIO WHERE activo=1 AND id!=? AND rol='OPERATIVO' ORDER BY nombre", (titular,)).fetchone()
                    suplente = r["id"] if r else None
                if not suplente:
                    raise ErrorNegocio("Todo cliente necesita un suplente además del titular (K-01).", codigo=422)
                self.con.execute(
                    "INSERT INTO CLIENTE(id,nif,razonSocial,nombreComercial,pais,moneda,domicilio,emailFacturacion,telefono,sector,"
                    "whatsappConsentimiento,responsablePrincipalId,responsableSuplenteId,creadoEn) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (cid, vals["nif"], vals["razonSocial"], vals["nombreComercial"], vals["pais"], vals["moneda"],
                     vals["domicilio"], vals["emailFacturacion"], vals["telefono"], vals["sector"], wa, titular, suplente, ahora()))
                self.bus.publicar(self.con, Evento("CLIENTE", "CLIENTE", cid, "CREAR", u["id"], None, {**vals, "borrador": borrador}))
            else:
                antes = self.cliente(cid)
                self.con.execute(
                    "UPDATE CLIENTE SET nif=?,razonSocial=?,nombreComercial=?,pais=?,moneda=?,domicilio=?,emailFacturacion=?,"
                    "telefono=?,sector=?,whatsappConsentimiento=? WHERE id=?",
                    (vals["nif"], vals["razonSocial"], vals["nombreComercial"], vals["pais"], vals["moneda"], vals["domicilio"],
                     vals["emailFacturacion"], vals["telefono"], vals["sector"], wa, cid))
                self.bus.publicar(self.con, Evento("CLIENTE", "CLIENTE", cid, "EDITAR", u["id"],
                                                   {k: antes.get(k) for k in vals}, vals))
            if "etiquetas" in datos:
                self.con.execute("DELETE FROM CLIENTE_ETIQUETA WHERE clienteId=?", (cid,))
                for eid in datos["etiquetas"]:
                    self.con.execute("INSERT OR IGNORE INTO CLIENTE_ETIQUETA VALUES (?,?)", (cid, eid))
        return self.cliente(cid)

    def cliente_favorito(self, u, cid):
        self.cliente(cid)
        if self.con.execute("SELECT 1 FROM FAVORITO WHERE usuarioId=? AND clienteId=?", (u["id"], cid)).fetchone():
            self.con.execute("DELETE FROM FAVORITO WHERE usuarioId=? AND clienteId=?", (u["id"], cid))
            return {"favorito": False}
        self.con.execute("INSERT INTO FAVORITO VALUES (?,?)", (u["id"], cid))
        return {"favorito": True}

    def cliente_baja(self, u, cid, fecha_efectiva=None, motivo=""):
        """RB-09 / UC-10: la baja detiene futuras mensualidades pero mantiene vivo el recobro de lo impagado."""
        c = self.cliente(cid)
        if c["estado"] in ("INACTIVO", "BAJA_SOLICITADA"):
            raise ErrorNegocio("La baja ya está registrada.", codigo=409)
        fecha_efectiva = fecha_efectiva or hoy()
        deuda = self._deuda(cid)
        nuevo = "BAJA_SOLICITADA" if deuda > 0 else "INACTIVO"
        with transaccion(self.con):
            self.con.execute("UPDATE CLIENTE SET estado=?, fechaBajaEfectiva=? WHERE id=?", (nuevo, fecha_efectiva, cid))
            self.con.execute("UPDATE SUSCRIPCION SET estado='TERMINADA' WHERE clienteId=? AND estado!='TERMINADA'", (cid,))
            self.bus.publicar(self.con, Evento("CLIENTE", "CLIENTE", cid, "BAJA", u["id"], {"estado": c["estado"]},
                                               {"estado": nuevo, "fechaEfectiva": fecha_efectiva, "motivo": motivo, "deuda": dinero(deuda)}))
        return {"estado": nuevo, "deuda": dinero(deuda),
                "mensaje": ("Baja registrada. Hay facturas pendientes: se deja de generar mensualidades y se mantiene el recobro."
                            if deuda > 0 else "Baja registrada: recurrencia cerrada y cliente inactivo.")}

    def cliente_reactivar(self, u, cid):
        c = self.cliente(cid)
        if c["estado"] not in ("INACTIVO", "BAJA_SOLICITADA", "PAUSADO"):
            raise ErrorNegocio("El cliente ya está activo.", codigo=409)
        with transaccion(self.con):
            self.con.execute("UPDATE CLIENTE SET estado='ACTIVO', fechaBajaEfectiva=NULL WHERE id=?", (cid,))
            self.con.execute("DELETE FROM SUSCRIPCION WHERE clienteId=? AND estado='TERMINADA'", (cid,))
            self.bus.publicar(self.con, Evento("CLIENTE", "CLIENTE", cid, "REACTIVAR", u["id"], {"estado": c["estado"]}, {"estado": "ACTIVO"}))
        return self.cliente(cid)

    # ------------------------------------------------------------------ etiquetas
    def etiquetas(self):
        return filas(self.con.execute(
            "SELECT e.*, (SELECT COUNT(*) FROM CLIENTE_ETIQUETA ce WHERE ce.etiquetaId=e.id) AS usos FROM ETIQUETA e ORDER BY nombre"))

    def etiqueta_crear(self, u, nombre):
        nombre = (nombre or "").strip()
        if not nombre:
            raise ErrorNegocio("El nombre de la etiqueta es obligatorio.", codigo=422)
        if self.con.execute("SELECT 1 FROM ETIQUETA WHERE lower(nombre)=lower(?)", (nombre,)).fetchone():
            raise ErrorNegocio("Ya existe una etiqueta con ese nombre.", codigo=409)
        eid = nuevo_id()
        with transaccion(self.con):
            self.con.execute("INSERT INTO ETIQUETA VALUES (?,?)", (eid, nombre))
            self.bus.publicar(self.con, Evento("ETIQUETA", "ETIQUETA", eid, "CREAR", u["id"], None, {"nombre": nombre}))
        return {"id": eid, "nombre": nombre}

    def etiqueta_borrar(self, u, eid):
        r = self.con.execute("SELECT * FROM ETIQUETA WHERE id=?", (eid,)).fetchone()
        if not r:
            raise NoEncontrado("Etiqueta no encontrada")
        with transaccion(self.con):
            self.con.execute("DELETE FROM ETIQUETA WHERE id=?", (eid,))
            self.bus.publicar(self.con, Evento("ETIQUETA", "ETIQUETA", eid, "BORRAR", u["id"], dict(r), None))
        return {"ok": True}

    # ------------------------------------------------------------------ importación CSV (UC-07)
    def csv_previsualizar(self, u, texto: str, mapeo: dict | None = None):
        texto = texto.lstrip("﻿")
        try:
            dialecto = csv.Sniffer().sniff(texto[:2000], delimiters=",;\t")
        except csv.Error:
            dialecto = csv.excel
        lector = csv.reader(io.StringIO(texto), dialecto)
        filas_csv = [r for r in lector if any(x.strip() for x in r)]
        if len(filas_csv) < 2:
            raise ErrorNegocio("El fichero no tiene filas de datos.", codigo=422)
        cab = [h.strip() for h in filas_csv[0]]
        if mapeo is None:
            mapeo = {}
            alias = {"nif": ["nif", "cif"], "razonSocial": ["razonsocial", "razon social", "razón social", "empresa", "nombre"],
                     "domicilio": ["domicilio", "direccion", "dirección"], "emailFacturacion": ["email", "correo", "emailfacturacion"],
                     "pais": ["pais", "país"], "telefono": ["telefono", "teléfono"], "sector": ["sector"]}
            for campo, als in alias.items():
                for i, h in enumerate(cab):
                    if h.lower() in als:
                        mapeo[campo] = i
                        break
        res, vistos = [], set()
        for n, fila_ in enumerate(filas_csv[1:], start=2):
            d = {campo: (fila_[i].strip() if isinstance(i, int) and i < len(fila_) else "") for campo, i in mapeo.items()}
            d["nif"] = (d.get("nif") or "").upper()
            estado, msgs = "VALIDA", []
            err = validar_cliente({**d, "pais": d.get("pais") or "ES"}, borrador=True)
            if err:
                estado, msgs = "ERROR", list(err.values())
            elif self.con.execute("SELECT 1 FROM CLIENTE WHERE nif=?", (d["nif"],)).fetchone():
                estado, msgs = "DUPLICADO", ["Ya existe un cliente con este NIF (no se fusiona automáticamente)."]
            elif d["nif"] in vistos:
                estado, msgs = "DUPLICADO", ["NIF repetido dentro del fichero."]
            else:
                faltan = validar_datos_fiscales({**d, "pais": d.get("pais") or "ES"})
                if faltan:
                    estado, msgs = "ADVERTENCIA", ["Faltan datos para facturar: " + ", ".join(faltan)]
            vistos.add(d["nif"])
            res.append({"fila": n, "datos": d, "estado": estado, "mensajes": msgs})
        resumen = {k: sum(1 for r in res if r["estado"] == k) for k in ("VALIDA", "ADVERTENCIA", "DUPLICADO", "ERROR")}
        return {"cabeceras": cab, "mapeo": mapeo, "filas": res, "resumen": resumen}

    def csv_importar(self, u, filas_prev: list[dict], solo_validas=True):
        creados, rechazados = 0, []
        ejec = nuevo_id()
        for f in filas_prev:
            if f["estado"] in ("ERROR", "DUPLICADO") or (solo_validas and f["estado"] == "ADVERTENCIA" and False):
                rechazados.append({"fila": f["fila"], "motivo": "; ".join(f["mensajes"])})
                continue
            d = f["datos"]
            try:
                self.cliente_guardar(u, {**d, "pais": d.get("pais") or "ES"}, borrador=True)
                creados += 1
            except ErrorNegocio as e:
                rechazados.append({"fila": f["fila"], "motivo": str(e)})
        with transaccion(self.con):
            self.con.execute("INSERT INTO EJECUCION_PROCESO VALUES (?,?,?,?,?,?)",
                             (ejec, "IMPORTACION_CSV", "OK" if not rechazados else "OK_CON_ERRORES",
                              json.dumps({"creados": creados, "rechazados": len(rechazados)}), ahora(), ahora()))
            self.bus.publicar(self.con, Evento("IMPORTACION", "CLIENTE", ejec, "IMPORTAR_CSV", u["id"], None,
                                               {"creados": creados, "rechazados": rechazados}))
        return {"creados": creados, "rechazados": rechazados}

    # ------------------------------------------------------------------ tarifas y suscripciones
    def tarifas(self) -> dict:
        return json.loads(config(self.con, "tarifas", "{}"))

    def suscripcion_previsualizar(self, u, cid, fecha_inicio, rango, descuento_pct="0", no_cobrar_prorrateo=False):
        c = self.cliente(cid)
        t = self.tarifas().get(rango)
        if not t:
            raise ErrorNegocio("Rango de tarifa no válido.", codigo=422)
        fi = date.fromisoformat(fecha_inicio)
        s = Suscripcion(D(t["precio"]), fi, D(descuento_pct or 0), bool(no_cobrar_prorrateo))
        est = estrategia_para(s, fi)
        importe = est.calcular(s, fi)
        import calendar
        dias_mes = calendar.monthrange(fi.year, fi.month)[1]
        dias = dias_mes - fi.day + 1
        iva = D(config(self.con, "iva_pct", "21"))
        prorrata = fi.day != 1
        return {"precioBase": t["precio"], "diasMes": dias_mes, "diasFacturados": dias, "prorrateo": prorrata,
                "estrategia": type(est).__name__, "importePrimerPeriodo": dinero(importe),
                "iva": dinero(importe * iva / 100), "totalPrimerPeriodo": dinero(importe + importe * iva / 100),
                "mensualidadCompleta": t["precio"], "ivaPct": str(iva), "primeraMensualidadCompleta": self._mes_siguiente(fi),
                "formula": f"{t['precio']} × {dias} / {dias_mes} = {dinero(D(t['precio']) * dias / dias_mes) if prorrata else t['precio']}",
                "requiereAprobacion": self._requiere_aprobacion_susc(D(descuento_pct or 0), bool(no_cobrar_prorrateo)),
                "pendienteActivacion": fi > date.today(), "clienteDatosFaltan": validar_datos_fiscales(c)}

    @staticmethod
    def _mes_siguiente(d: date) -> str:
        return date(d.year + (d.month == 12), d.month % 12 + 1, 1).isoformat()

    def _requiere_aprobacion_susc(self, descuento, no_cobrar) -> bool:
        return no_cobrar or descuento > D(config(self.con, "umbral_descuento_pct", "10"))

    def suscripcion_crear(self, u, cid, fecha_inicio, rango, descuento_pct="0", no_cobrar_prorrateo=False, motivo=""):
        c = self.cliente(cid)
        faltan = validar_datos_fiscales(c)
        if faltan:
            raise ErrorNegocio("Faltan datos fiscales: no se puede activar la suscripción.", {"faltan": faltan}, 422)
        if c["estado"] in ("INACTIVO", "BAJA_SOLICITADA"):
            raise ErrorNegocio("El cliente está de baja; reactívalo antes de contratar.", codigo=409)
        if self.con.execute("SELECT 1 FROM SUSCRIPCION WHERE clienteId=?", (cid,)).fetchone():
            raise ErrorNegocio("El cliente ya tiene una suscripción (solo puede tener una, K-02).", codigo=409)
        pv = self.suscripcion_previsualizar(u, cid, fecha_inicio, rango, descuento_pct, no_cobrar_prorrateo)
        precio = self.tarifas()[rango]["precio"]
        sid, requiere = nuevo_id(), pv["requiereAprobacion"]
        fi = date.fromisoformat(fecha_inicio)
        estado = "PENDIENTE_APROBACION" if requiere else ("PENDIENTE_ACTIVACION" if fi > date.today() else "ACTIVA")
        with transaccion(self.con):
            self.con.execute("INSERT INTO SUSCRIPCION(id,clienteId,rango,precioMensual,fechaInicio,estado,descuentoPct,noCobrarProrrateo,creadoEn) "
                             "VALUES (?,?,?,?,?,?,?,?,?)", (sid, cid, rango, precio, fecha_inicio, estado, str(D(descuento_pct or 0)),
                                                          int(bool(no_cobrar_prorrateo)), ahora()))
            self.bus.publicar(self.con, Evento("SUSCRIPCION", "SUSCRIPCION", sid, "CREAR", u["id"], None,
                                               {"clienteId": cid, "rango": rango, "estado": estado, "fechaInicio": fecha_inicio}))
            if requiere:
                aid = nuevo_id()
                self.con.execute("INSERT INTO SOLICITUD_APROBACION(id,tipo,clienteId,entidadTipo,entidadId,motivo,payload,solicitanteId,creadaEn) "
                                 "VALUES (?,?,?,?,?,?,?,?,?)",
                                 (aid, "EXCEPCION_COMERCIAL", cid, "SUSCRIPCION", sid,
                                  motivo or "Excepción comercial sobre la tarifa", json.dumps({"descuentoPct": str(descuento_pct), "noCobrarProrrateo": bool(no_cobrar_prorrateo)}),
                                  u["id"], ahora()))
                self.bus.publicar(self.con, Evento("APROBACION", "SOLICITUD_APROBACION", aid, "SOLICITAR", u["id"], None,
                                                   {"tipo": "EXCEPCION_COMERCIAL"},
                                                   notificacion={"titulo": f"Aprobación pendiente: excepción comercial de {c['razonSocial']}",
                                                                 "cuerpo": "Requiere aprobación por superar el umbral o no cobrar el prorrateo.",
                                                                 "requiereAccion": 1,
                                                                 "destinatarios": [r['id'] for r in self.con.execute("SELECT id FROM USUARIO WHERE rol IN ('ADMIN','SUPERADMIN') AND activo=1")]}))
            elif estado == "ACTIVA":
                self._generar_factura_periodo(u, self._susc(sid), fi.strftime("%Y-%m"), automatica=False)
        inicial = self._emitir_inicial(u, sid) if estado == "ACTIVA" else None
        return {"suscripcion": self._susc(sid), "previsualizacion": pv, "facturaInicial": inicial,
                "mensaje": ("Suscripción pendiente de aprobación (UC-16)." if requiere else
                            "Suscripción pendiente de activación hasta la fecha de inicio." if estado == "PENDIENTE_ACTIVACION" else
                            "Suscripción activa y factura inicial prorrateada generada.")}

    def _susc(self, sid) -> dict:
        r = self.con.execute("SELECT * FROM SUSCRIPCION WHERE id=?", (sid,)).fetchone()
        if not r:
            raise NoEncontrado("Suscripción no encontrada")
        return dict(r)

    def suscripcion_pausar(self, u, sid, motivo, desde=None, reanudacion=None):
        s = self._susc(sid)
        if s["estado"] != "ACTIVA":
            raise ErrorNegocio("Solo se puede pausar una suscripción activa.", codigo=409)
        if not (motivo or "").strip():
            raise ErrorNegocio("El motivo de la pausa es obligatorio.", {"campos": {"motivo": "Obligatorio"}}, 422)
        if not reanudacion:
            raise ErrorNegocio("Indica la fecha prevista de reactivación.", {"campos": {"reanudacion": "Obligatoria"}}, 422)
        with transaccion(self.con):
            self.con.execute("UPDATE SUSCRIPCION SET estado='PAUSADA', motivoPausa=?, pausaDesde=?, reanudacionPrevista=? WHERE id=?",
                             (motivo, desde or hoy(), reanudacion, sid))
            self.con.execute("UPDATE CLIENTE SET estado='PAUSADO' WHERE id=?", (s["clienteId"],))
            self.bus.publicar(self.con, Evento("SUSCRIPCION", "SUSCRIPCION", sid, "PAUSAR", u["id"], {"estado": "ACTIVA"},
                                               {"estado": "PAUSADA", "motivo": motivo, "reanudacion": reanudacion}))
        return self._susc(sid)

    def suscripcion_reanudar(self, u, sid):
        s = self._susc(sid)
        if s["estado"] != "PAUSADA":
            raise ErrorNegocio("La suscripción no está pausada.", codigo=409)
        with transaccion(self.con):
            self.con.execute("UPDATE SUSCRIPCION SET estado='ACTIVA', motivoPausa=NULL, reanudacionPrevista=NULL WHERE id=?", (sid,))
            self.con.execute("UPDATE CLIENTE SET estado='ACTIVO' WHERE id=?", (s["clienteId"],))
            self.bus.publicar(self.con, Evento("SUSCRIPCION", "SUSCRIPCION", sid, "REANUDAR", u["id"], {"estado": "PAUSADA"}, {"estado": "ACTIVA"}))
        return self._susc(sid)

    # ------------------------------------------------------------------ barrido mensual (UC-14, día 1)
    def _generar_factura_periodo(self, u, s: dict, periodo: str, automatica=True):
        """Crea (idempotente por UK suscripcionId+periodo) la factura del periodo con la estrategia correspondiente."""
        if self.con.execute("SELECT 1 FROM FACTURA WHERE suscripcionId=? AND periodo=?", (s["id"], periodo)).fetchone():
            return None
        fecha = date.fromisoformat(periodo + "-01")
        fi = date.fromisoformat(s["fechaInicio"])
        ref = fi if (fi.year, fi.month) == (fecha.year, fecha.month) else fecha
        sus = Suscripcion(D(s["precioMensual"]), fi, D(s["descuentoPct"]), bool(s["noCobrarProrrateo"]))
        importe = estrategia_para(sus, ref).calcular(sus, ref)
        prorrateada = (fi.year, fi.month) == (fecha.year, fecha.month) and fi.day != 1
        concepto = (f"Suscripción Brain {periodo} (prorrateo desde el {fi.strftime('%d/%m/%Y')})"
                    if prorrateada else f"Suscripción Brain {periodo}")
        fid = FacturaRecurrenteFactory(s, periodo, importe, concepto, config(self.con, "iva_pct", "21")).crear(self.con, u["id"])
        self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "CREAR_RECURRENTE", u["id"], None,
                                           {"periodo": periodo, "importe": dinero(importe), "estrategia": type(estrategia_para(sus, ref)).__name__}))
        return fid

    def facturacion_mensual(self, u, fecha=None):
        """Barrido del día 1: genera la factura del mes de `fecha` de cada suscripción activa; emite y envía las que
        tienen datos fiscales completos y deja en borrador (con aviso) las demás. Idempotente."""
        fecha = fecha or hoy()
        periodo = fecha[:7]
        generadas, omitidas, borradores = [], [], []
        pid = nuevo_id()
        for s in filas(self.con.execute("SELECT * FROM SUSCRIPCION WHERE estado IN ('ACTIVA','PENDIENTE_ACTIVACION')")):
            c = self.cliente(s["clienteId"])
            if s["estado"] == "PENDIENTE_ACTIVACION":
                if s["fechaInicio"] > fecha:
                    omitidas.append({"cliente": c["razonSocial"], "motivo": "Pendiente de activación"}); continue
                with transaccion(self.con):
                    self.con.execute("UPDATE SUSCRIPCION SET estado='ACTIVA' WHERE id=?", (s["id"],))
                s["estado"] = "ACTIVA"
            if c["estado"] in ("INACTIVO", "BAJA_SOLICITADA"):
                omitidas.append({"cliente": c["razonSocial"], "motivo": "Cliente de baja"}); continue
            if s["fechaInicio"][:7] > periodo:
                omitidas.append({"cliente": c["razonSocial"], "motivo": "Alta posterior al periodo"}); continue
            try:
                with transaccion(self.con):
                    fid = self._generar_factura_periodo(u, s, periodo)
            except ErrorNegocio as e:
                omitidas.append({"cliente": c["razonSocial"], "motivo": str(e)}); continue
            if fid is None:
                omitidas.append({"cliente": c["razonSocial"], "motivo": "Ya facturado en este periodo (idempotente)"}); continue
            if validar_datos_fiscales(c):
                borradores.append({"cliente": c["razonSocial"], "factura": fid, "motivo": "Datos fiscales incompletos"})
                with transaccion(self.con):
                    self.bus.publicar(self.con, Evento("FACTURA", "FACTURA", fid, "AVISO_BORRADOR", u["id"], auditar=False,
                                                       notificacion={"titulo": f"Factura recurrente en borrador: {c['razonSocial']}",
                                                                     "cuerpo": "Faltan datos fiscales; complétalos para emitirla.",
                                                                     "requiereAccion": 1, "destinatarios": self.destinatarios_cliente(c["id"])}))
                continue
            try:
                self.facturas_emitir_sistema(u, fid, periodo + "-01")
                generadas.append({"cliente": c["razonSocial"], "factura": fid})
            except ErrorNegocio as e:
                borradores.append({"cliente": c["razonSocial"], "factura": fid, "motivo": str(e)})
        with transaccion(self.con):
            self.con.execute("INSERT INTO EJECUCION_PROCESO VALUES (?,?,?,?,?,?)",
                             (pid, "FACTURACION_MENSUAL", "OK", json.dumps({"periodo": periodo, "emitidas": len(generadas), "borradores": len(borradores), "omitidas": len(omitidas)}), ahora(), ahora()))
            self.bus.publicar(self.con, Evento("PROCESO", "EJECUCION_PROCESO", pid, "BARRIDO_MENSUAL", u["id"], None,
                                               {"periodo": periodo, "emitidas": len(generadas), "borradores": len(borradores)}))
        return {"periodo": periodo, "emitidas": generadas, "borradores": borradores, "omitidas": omitidas}
