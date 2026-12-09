"""Incidencias, comentarios, adjuntos, notificaciones, informes, asignaciones, cierres, auditoría, plantillas,
usuarios, configuración, salud, revisión de tarifa y API externa (UC-02..05, 09, 20..30)."""
import csv
import io
import json
import os
import re
import calendar
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from .conciliacion import saldo_pendiente
from .nucleo import (D, ErrorNegocio, NoEncontrado, ahora, config, dinero, fila, filas, hoy, nuevo_id, periodos_de,
                     transaccion)
from .patrones import (ActivarSuplenteComando, EjecutorDeLote, Evento, ReasignarClienteComando)
from .seguridad import DOMINIO, hash_password
from .svc_base import Base
from .svc_facturas import VARIABLES

DATA_DIR = Path(os.environ.get("TURBINE_DATA", Path(__file__).resolve().parents[1] / "data"))
EXT_PERMITIDAS = {".pdf", ".png", ".jpg", ".jpeg", ".txt", ".csv", ".xlsx", ".docx", ".eml"}
MAX_ADJUNTO = 5 * 1024 * 1024
CLAVES_CONFIG = {
    "iva_pct": "IVA por defecto (%)", "dias_vencimiento": "Días de vencimiento", "umbral_descuento_pct": "Umbral de descuento sin aprobación (%)",
    "umbral_aprobacion_factura": "Umbral de importe que requiere aprobación (€)", "dias_recordatorio_1": "Primer recordatorio (días tras el vencimiento)",
    "dias_recordatorio_2": "Segundo recordatorio (días tras el vencimiento)", "serie_factura": "Serie de facturación",
    "intentos_max": "Intentos fallidos antes de bloquear", "bloqueo_min": "Minutos de bloqueo", "inactividad_min": "Inactividad de sesión (minutos)"}


class AdminMixin(Base):
    # ------------------------------------------------------------------ trabajo diario (UC-23)
    def trabajo_diario(self, u):
        amb, par = self.ambito(u)
        hoy_ = date.today()
        items = []
        contadores = {"vencenPronto": 0, "vencidas": 0, "porConciliar": 0, "entregasFallidas": 0, "aprobaciones": 0, "revisiones": 0, "borradores": 0}
        for f in filas(self.con.execute(
                f"SELECT f.*, c.razonSocial AS cliente FROM FACTURA f JOIN CLIENTE c ON c.id=f.clienteId WHERE {amb} "
                "AND f.estadoDocumento IN ('EMITIDA','BORRADOR','LISTA_EMITIR') AND f.incobrable=0", par)):
            ant = (hoy_ - date.fromisoformat((f["fechaEmision"] or f["creadoEn"])[:10])).days
            if f["estadoDocumento"] in ("BORRADOR", "LISTA_EMITIR"):
                contadores["borradores"] += 1
                items.append({"bloque": "borradores", "tipo": "Borrador", "elemento": "Factura en borrador", "cliente": f["cliente"], "importe": f["total"],
                              "antiguedad": ant, "destino": ["factura", f["id"]]})
                continue
            if f["tipo"] == "RECTIFICATIVA":
                continue
            saldo = saldo_pendiente(self.con, f["id"])
            if saldo > 0:
                dv = (date.fromisoformat(f["fechaVencimiento"]) - hoy_).days
                if dv < 0:
                    contadores["vencidas"] += 1
                    items.append({"bloque": "vencidas", "tipo": "Vencida", "elemento": f["numero"], "cliente": f["cliente"], "importe": dinero(saldo),
                                  "antiguedad": -dv, "destino": ["factura", f["id"]]})
                elif dv <= 7:
                    contadores["vencenPronto"] += 1
                    items.append({"bloque": "vencenPronto", "tipo": "Vence pronto", "elemento": f["numero"], "cliente": f["cliente"], "importe": dinero(saldo),
                                  "antiguedad": ant, "destino": ["factura", f["id"]]})
            if f["estadoEntrega"] == "FALLIDA":
                contadores["entregasFallidas"] += 1
                items.append({"bloque": "entregasFallidas", "tipo": "Entrega fallida", "elemento": f["numero"], "cliente": f["cliente"], "importe": f["total"],
                              "antiguedad": ant, "destino": ["factura", f["id"]]})
        for r in self.cobros_listar(u, "POR_CONCILIAR", tam=100)["items"] + [x for x in self.cobros_listar(u, "DISCREPANCIA", tam=100)["items"] if x["estadoConciliacion"] == "CONCILIADO"]:
            contadores["porConciliar"] += 1
            items.append({"bloque": "porConciliar", "tipo": "Pago por conciliar" if r["estadoConciliacion"] == "POR_CONCILIAR" else "Cobro con diferencia",
                          "elemento": r["eventoExternoId"], "cliente": r.get("cliente") or "Sin asociar", "importe": r["importe"],
                          "antiguedad": 0, "destino": ["cobros", r["id"]]})
        if u["rol"] != "OPERATIVO":
            for a in self.aprobaciones_listar(u, "PENDIENTE"):
                contadores["aprobaciones"] += 1
                items.append({"bloque": "aprobaciones", "tipo": "Aprobación", "elemento": a["tipo"].replace("_", " ").title(), "cliente": a.get("cliente") or "-",
                              "importe": "", "antiguedad": 0, "destino": ["aprobaciones", a["id"]]})
        else:
            contadores["aprobaciones"] = self.con.execute("SELECT COUNT(*) FROM SOLICITUD_APROBACION WHERE solicitanteId=? AND estado='PENDIENTE'", (u["id"],)).fetchone()[0]
        contadores["revisiones"] = len(self.revisiones_pendientes(u))
        tareas = filas(self.con.execute(
            "SELECT n.* FROM NOTIFICACION n JOIN RECIBE_NOTIFICACION r ON r.notificacionId=n.id WHERE r.usuarioId=? AND n.requiereAccion=1 AND r.resuelta=0 "
            "ORDER BY n.creadaEn DESC LIMIT 8", (u["id"],)))
        recientes = filas(self.con.execute(
            f"SELECT c.id,c.razonSocial FROM CLIENTE c JOIN FAVORITO f ON f.clienteId=c.id WHERE f.usuarioId=? AND {amb} LIMIT 6", [u["id"]] + par))
        return {"contadores": contadores, "items": items, "tareas": tareas, "favoritos": recientes, "generado": ahora()}

    # ------------------------------------------------------------------ búsqueda global (UC-24)
    def buscar(self, u, q):
        q = (q or "").strip()
        if len(q) < 2:
            return {"clientes": [], "facturas": []}
        return {"clientes": self.clientes_listar(u, q=q, tam=6)["items"],
                "facturas": self.facturas_listar(u, q=q, tam=6)["items"]}

    # ------------------------------------------------------------------ incidencias / comentarios / adjuntos (UC-20, UC-21)
    def incidencias_listar(self, u, estado=None, cliente_id=None):
        amb, par = self.ambito(u)
        w, p = [amb], list(par)
        if estado:
            w.append("i.estado=?"); p.append(estado)
        if cliente_id:
            w.append("i.clienteId=?"); p.append(cliente_id)
        rows = filas(self.con.execute(
            f"SELECT i.*, c.razonSocial AS cliente, f.numero AS factura FROM INCIDENCIA i JOIN CLIENTE c ON c.id=i.clienteId "
            f"LEFT JOIN FACTURA f ON f.id=i.facturaId WHERE {' AND '.join(w)} ORDER BY i.creadaEn DESC", p))
        return rows

    def incidencia_crear(self, u, cliente_id, titulo, descripcion="", factura_id=None):
        self.cliente(cliente_id)
        if not (titulo or "").strip():
            raise ErrorNegocio("El título es obligatorio.", {"campos": {"titulo": "Obligatorio"}}, 422)
        iid = nuevo_id()
        with transaccion(self.con):
            self.con.execute("INSERT INTO INCIDENCIA(id,clienteId,facturaId,titulo,descripcion,creadaPorId,creadaEn) VALUES (?,?,?,?,?,?,?)",
                             (iid, cliente_id, factura_id, titulo.strip(), descripcion, u["id"], ahora()))
            self.bus.publicar(self.con, Evento("INCIDENCIA", "INCIDENCIA", iid, "CREAR", u["id"], None, {"titulo": titulo, "clienteId": cliente_id},
                                               notificacion={"titulo": f"Nueva incidencia: {titulo}", "requiereAccion": 1,
                                                             "destinatarios": self.destinatarios_cliente(cliente_id)}))
        return self.incidencia_detalle(u, iid)

    def incidencia_detalle(self, u, iid):
        r = self.con.execute("SELECT i.*, c.razonSocial AS cliente FROM INCIDENCIA i JOIN CLIENTE c ON c.id=i.clienteId WHERE i.id=?", (iid,)).fetchone()
        if not r:
            raise NoEncontrado("Incidencia no encontrada")
        d = dict(r)
        d["comentarios"] = self.comentarios(u, "INCIDENCIA", iid)
        d["adjuntos"] = self.adjuntos_listar("INCIDENCIA", iid)
        return d

    def incidencia_cerrar(self, u, iid, resolucion):
        i = self.incidencia_detalle(u, iid)
        if i["estado"] == "CERRADA":
            raise ErrorNegocio("La incidencia ya está cerrada.", codigo=409)
        if not (resolucion or "").strip():
            raise ErrorNegocio("No se puede cerrar una incidencia sin resolución (UC-20 E1).", {"campos": {"resolucion": "Obligatoria"}}, 422)
        with transaccion(self.con):
            self.con.execute("UPDATE INCIDENCIA SET estado='CERRADA', resolucion=?, cerradaEn=? WHERE id=?", (resolucion, ahora(), iid))
            if i["facturaId"]:
                self.con.execute("UPDATE FACTURA SET pausaSeguimientoHasta=NULL, pausaMotivo=NULL WHERE id=?", (i["facturaId"],))
            self.bus.publicar(self.con, Evento("INCIDENCIA", "INCIDENCIA", iid, "CERRAR", u["id"], {"estado": "ABIERTA"}, {"estado": "CERRADA", "resolucion": resolucion}))
        return self.incidencia_detalle(u, iid)

    def comentarios(self, u, ent_tipo, ent_id):
        rows = filas(self.con.execute("SELECT * FROM COMENTARIO WHERE entidadTipo=? AND entidadId=? ORDER BY creadoEn", (ent_tipo, ent_id)))
        nombres = self.nombres_usuarios()
        if u["rol"] == "OPERATIVO":
            rows = [r for r in rows if not r["restringido"] or r["autorId"] == u["id"]]
        for r in rows:
            r["autor"] = nombres.get(r["autorId"])
        return rows

    def comentario_crear(self, u, ent_tipo, ent_id, texto, restringido=False):
        if ent_tipo not in ("INCIDENCIA", "FACTURA", "CLIENTE"):
            raise ErrorNegocio("Entidad no válida.", codigo=422)
        if not (texto or "").strip():
            raise ErrorNegocio("El comentario no puede estar vacío.", codigo=422)
        cid = nuevo_id()
        menciones = []
        for m in set(re.findall(r"@([\w.\-]+)", texto)):
            us = self.con.execute("SELECT id,rol FROM USUARIO WHERE email=? AND activo=1", (m + DOMINIO,)).fetchone()
            if us and not (restringido and us["rol"] == "OPERATIVO"):
                menciones.append(us["id"])
        with transaccion(self.con):
            self.con.execute("INSERT INTO COMENTARIO VALUES (?,?,?,?,?,?,?)", (cid, ent_tipo, ent_id, u["id"], texto.strip(), int(bool(restringido)), ahora()))
            self.bus.publicar(self.con, Evento("COMENTARIO", ent_tipo, ent_id, "COMENTAR", u["id"], None, {"texto": texto[:200], "restringido": bool(restringido)},
                                               notificacion={"titulo": f"{u['nombre']} te ha mencionado", "cuerpo": texto[:140], "requiereAccion": 1, "destinatarios": menciones} if menciones else None))
        return {"id": cid, "menciones": len(menciones)}

    def adjuntos_listar(self, ent_tipo, ent_id):
        return filas(self.con.execute("SELECT id,nombre,mime,tamano,creadoEn FROM ADJUNTO WHERE entidadTipo=? AND entidadId=?", (ent_tipo, ent_id)))

    def adjunto_subir(self, u, ent_tipo, ent_id, nombre, mime, datos: bytes):
        ext = Path(nombre or "").suffix.lower()
        if ext not in EXT_PERMITIDAS:
            raise ErrorNegocio(f"Tipo de archivo no permitido ({ext or 'sin extensión'}). Permitidos: {', '.join(sorted(EXT_PERMITIDAS))}.", codigo=415)
        if len(datos) > MAX_ADJUNTO:
            raise ErrorNegocio("El archivo supera el tamaño máximo de 5 MB.", codigo=413)
        if not len(datos):
            raise ErrorNegocio("El archivo está vacío.", codigo=422)
        aid = nuevo_id()
        (DATA_DIR / "adjuntos").mkdir(parents=True, exist_ok=True)
        ruta = DATA_DIR / "adjuntos" / (aid + ext)
        ruta.write_bytes(datos)
        seguro = re.sub(r"[^\w.\- ]", "_", Path(nombre).name)
        with transaccion(self.con):
            self.con.execute("INSERT INTO ADJUNTO VALUES (?,?,?,?,?,?,?,?,?)", (aid, ent_tipo, ent_id, seguro, mime, len(datos), str(ruta), u["id"], ahora()))
            self.bus.publicar(self.con, Evento("ADJUNTO", ent_tipo, ent_id, "ADJUNTAR", u["id"], None, {"nombre": seguro, "tamano": len(datos)}))
        return {"id": aid, "nombre": seguro, "tamano": len(datos)}

    def adjunto_descargar(self, u, aid):
        r = self.con.execute("SELECT * FROM ADJUNTO WHERE id=?", (aid,)).fetchone()
        if not r:
            raise NoEncontrado("Adjunto no encontrado")
        return Path(r["ruta"]).read_bytes(), r["nombre"], r["mime"] or "application/octet-stream", dict(r)

    # ------------------------------------------------------------------ notificaciones (UC-22)
    def notificaciones(self, u, filtro="todas"):
        w = {"pendientes": "AND r.leida=0", "accion": "AND n.requiereAccion=1 AND r.resuelta=0", "todas": ""}.get(filtro, "")
        rows = filas(self.con.execute(
            f"SELECT n.*, r.leida, r.resuelta FROM NOTIFICACION n JOIN RECIBE_NOTIFICACION r ON r.notificacionId=n.id "
            f"WHERE r.usuarioId=? {w} ORDER BY n.creadaEn DESC LIMIT 100", (u["id"],)))
        pend = self.con.execute("SELECT COUNT(*) FROM NOTIFICACION n JOIN RECIBE_NOTIFICACION r ON r.notificacionId=n.id "
                                "WHERE r.usuarioId=? AND n.requiereAccion=1 AND r.resuelta=0", (u["id"],)).fetchone()[0]
        return {"items": rows, "pendientesAccion": pend}

    def notificacion_marcar(self, u, nid, que="leida"):
        col = "resuelta" if que == "resuelta" else "leida"
        extra = ", leida=1" if col == "resuelta" else ""
        self.con.execute(f"UPDATE RECIBE_NOTIFICACION SET {col}=1{extra} WHERE notificacionId=? AND usuarioId=?", (nid, u["id"]))
        return {"ok": True}

    def notificaciones_leer_todas(self, u):
        self.con.execute("UPDATE RECIBE_NOTIFICACION SET leida=1 WHERE usuarioId=?", (u["id"],))
        return {"ok": True}

    # ------------------------------------------------------------------ informes y dashboard (UC-25, UC-26)
    def _filtro_clientes(self, u, cliente_id=None, etiqueta=None):
        amb, par = self.ambito(u)
        w, p = [amb], list(par)
        if cliente_id:
            w.append("c.id=?"); p.append(cliente_id)
        if etiqueta:
            w.append("EXISTS (SELECT 1 FROM CLIENTE_ETIQUETA ce WHERE ce.clienteId=c.id AND ce.etiquetaId=?)"); p.append(etiqueta)
        return " AND ".join(w), p

    def metricas(self, u, desde=None, hasta=None, cliente_id=None, etiqueta=None):
        wc, p = self._filtro_clientes(u, cliente_id, etiqueta)
        desde, hasta = desde or "1900-01-01", hasta or "2999-12-31"
        mrr = Decimal("0")
        for s in self.con.execute(f"SELECT s.* FROM SUSCRIPCION s JOIN CLIENTE c ON c.id=s.clienteId WHERE s.estado='ACTIVA' AND {wc}", p):
            mrr += D(s["precioMensual"]) * (100 - D(s["descuentoPct"])) / 100
        facturado = Decimal("0"); pendiente = Decimal("0"); impagado = Decimal("0"); incobrable = Decimal("0")
        det = {"facturado": [], "pendiente": [], "impagado": [], "cobrado": [], "incobrable": []}
        for f in filas(self.con.execute(
                f"SELECT f.*, c.razonSocial AS cliente FROM FACTURA f JOIN CLIENTE c ON c.id=f.clienteId WHERE {wc} "
                "AND f.estadoDocumento IN ('EMITIDA','RECTIFICADA') AND f.fechaEmision BETWEEN ? AND ? ORDER BY f.fechaEmision", p + [desde, hasta])):
            facturado += D(f["total"])
            det["facturado"].append({"factura": f["numero"], "id": f["id"], "cliente": f["cliente"], "importe": f["total"], "fecha": f["fechaEmision"]})
            if f["estadoDocumento"] == "EMITIDA" and f["tipo"] != "RECTIFICATIVA":
                s = saldo_pendiente(self.con, f["id"])
                if s > 0 and f["incobrable"]:
                    incobrable += s
                    det["incobrable"].append({"factura": f["numero"], "id": f["id"], "cliente": f["cliente"], "importe": dinero(s), "fecha": f["fechaVencimiento"]})
                elif s > 0 and f["fechaVencimiento"] < hoy():
                    impagado += s
                    det["impagado"].append({"factura": f["numero"], "id": f["id"], "cliente": f["cliente"], "importe": dinero(s), "fecha": f["fechaVencimiento"]})
                elif s > 0:
                    pendiente += s
                    det["pendiente"].append({"factura": f["numero"], "id": f["id"], "cliente": f["cliente"], "importe": dinero(s), "fecha": f["fechaVencimiento"]})
        cobrado = Decimal("0")
        for r in filas(self.con.execute(
                f"SELECT co.*, c.razonSocial AS cliente, f.numero FROM COBRO co JOIN FACTURA f ON f.id=co.facturaId JOIN CLIENTE c ON c.id=f.clienteId "
                f"WHERE {wc} AND co.estadoConciliacion='CONCILIADO' AND substr(co.fechaPago,1,10) BETWEEN ? AND ?", p + [desde, hasta])):
            cobrado += D(r["importe"])
            det["cobrado"].append({"factura": r["numero"], "id": r["facturaId"], "cliente": r["cliente"], "importe": r["importe"], "fecha": r["fechaPago"][:10]})
        serie = []
        hoy_ = date.today()
        for k in range(5, -1, -1):
            m = (hoy_.month - 1 - k) % 12 + 1
            y = hoy_.year + ((hoy_.month - 1 - k) // 12)
            per = f"{y}-{m:02d}"
            fa = sum((D(r[0]) for r in self.con.execute(
                f"SELECT f.total FROM FACTURA f JOIN CLIENTE c ON c.id=f.clienteId WHERE {wc} AND f.estadoDocumento IN ('EMITIDA','RECTIFICADA') AND substr(f.fechaEmision,1,7)=?", p + [per])), Decimal("0"))
            co = sum((D(r[0]) for r in self.con.execute(
                f"SELECT co.importe FROM COBRO co JOIN FACTURA f ON f.id=co.facturaId JOIN CLIENTE c ON c.id=f.clienteId WHERE {wc} AND co.estadoConciliacion='CONCILIADO' AND substr(co.fechaPago,1,7)=?", p + [per])), Decimal("0"))
            serie.append({"periodo": per, "facturado": dinero(fa), "cobrado": dinero(co)})
        return {"mrr": dinero(mrr), "arr": dinero(mrr * 12), "facturado": dinero(facturado), "cobrado": dinero(cobrado), "pendiente": dinero(pendiente),
                "impagado": dinero(impagado), "incobrable": dinero(incobrable), "serie": serie, "detalle": det,
                "criterios": {"desde": desde, "hasta": hasta, "clienteId": cliente_id, "etiqueta": etiqueta,
                              "mrr": "Suma de la tarifa mensual (con descuento) de las suscripciones activas",
                              "arr": "MRR × 12", "facturado": "Facturas emitidas y rectificativas del periodo (rectificativas restan)",
                              "cobrado": "Cobros conciliados del periodo", "pendiente": "Saldo de facturas emitidas no vencidas",
                              "impagado": "Saldo de facturas emitidas vencidas, no incobrables"},
                "generado": ahora()}

    def informe_csv(self, u, tipo="facturas", desde=None, hasta=None, cliente_id=None, etiqueta=None):
        m = self.metricas(u, desde, hasta, cliente_id, etiqueta)
        out = io.StringIO()
        w = csv.writer(out, delimiter=";")
        w.writerow([f"# Informe {tipo} generado por {u['nombre']} el {ahora()}"])
        w.writerow([f"# Criterios: desde={m['criterios']['desde']} hasta={m['criterios']['hasta']} cliente={cliente_id or 'todos'} etiqueta={etiqueta or 'todas'}"])
        w.writerow(["MRR", m["mrr"], "ARR", m["arr"], "Facturado", m["facturado"], "Cobrado", m["cobrado"], "Pendiente", m["pendiente"], "Impagado", m["impagado"]])
        w.writerow([])
        w.writerow(["concepto", "factura", "cliente", "importe", "fecha"])
        for k, lista in m["detalle"].items():
            for r in lista:
                w.writerow([k, r["factura"], r["cliente"], r["importe"], r["fecha"]])
        self.bus.publicar(self.con, Evento("INFORME", "INFORME", nuevo_id(), "EXPORTAR", u["id"], None, {"tipo": tipo, "desde": desde, "hasta": hasta}))
        return out.getvalue()

    # ------------------------------------------------------------------ asignaciones (UC-03, PD-09)
    def asignaciones(self, u):
        rows = filas(self.con.execute("SELECT id,razonSocial,estado,responsablePrincipalId,responsableSuplenteId FROM CLIENTE ORDER BY razonSocial"))
        nombres = self.nombres_usuarios()
        for r in rows:
            r["titular"], r["suplente"] = nombres.get(r["responsablePrincipalId"]), nombres.get(r["responsableSuplenteId"])
        return {"clientes": rows, "usuarios": filas(self.con.execute("SELECT id,nombre,rol FROM USUARIO WHERE activo=1 ORDER BY nombre"))}

    def asignar_lote(self, u, cliente_ids, titular_id, suplente_id):
        cmds = [ReasignarClienteComando(c, titular_id, suplente_id) for c in cliente_ids]
        res = EjecutorDeLote(self.con, self.bus).ejecutar(cmds, u["id"])
        return {"correctos": res.correctos, "errores": res.errores, "total": len(cmds)}

    def activar_suplentes(self, u, cliente_ids):
        res = EjecutorDeLote(self.con, self.bus).ejecutar([ActivarSuplenteComando(c) for c in cliente_ids], u["id"])
        return {"correctos": res.correctos, "errores": res.errores, "total": len(cliente_ids)}

    # ------------------------------------------------------------------ cierre de periodos (UC-27)
    @staticmethod
    def _rango_periodo(p):
        m = re.match(r"^(\d{4})-(\d{2})$", p)
        if m:
            y, mo = int(m[1]), int(m[2])
            if not 1 <= mo <= 12:
                raise ErrorNegocio("Periodo no válido.", codigo=422)
            return "MES", f"{y}-{mo:02d}-01", f"{y}-{mo:02d}-{calendar.monthrange(y, mo)[1]:02d}"
        m = re.match(r"^(\d{4})-Q([1-4])$", p)
        if m:
            y, q = int(m[1]), int(m[2])
            ini, fin = (q - 1) * 3 + 1, q * 3
            return "TRIMESTRE", f"{y}-{ini:02d}-01", f"{y}-{fin:02d}-{calendar.monthrange(y, fin)[1]:02d}"
        raise ErrorNegocio("Usa el formato AAAA-MM o AAAA-Qn.", codigo=422)

    def cierres(self, u):
        rows = filas(self.con.execute("SELECT * FROM PERIODO_CIERRE ORDER BY periodo DESC"))
        nombres = self.nombres_usuarios()
        for r in rows:
            r["cerradoPor"], r["reabiertoPor"] = nombres.get(r["cerradoPorId"]), nombres.get(r["reabiertoPorId"])
        return rows

    def cierre_comprobaciones(self, u, periodo):
        tipo, ini, fin = self._rango_periodo(periodo)
        borr = self.con.execute("SELECT COUNT(*) FROM FACTURA WHERE estadoDocumento IN ('BORRADOR','PENDIENTE_APROBACION','LISTA_EMITIR') AND COALESCE(fechaEmision, substr(creadoEn,1,10)) BETWEEN ? AND ?", (ini, fin)).fetchone()[0]
        disc = self.con.execute("SELECT COUNT(*) FROM COBRO WHERE (estadoConciliacion='POR_CONCILIAR' OR discrepancia IS NOT NULL) AND estadoConciliacion!='REVERTIDO' AND substr(fechaPago,1,10) BETWEEN ? AND ?", (ini, fin)).fetchone()[0]
        apr = self.con.execute("SELECT COUNT(*) FROM SOLICITUD_APROBACION WHERE estado='PENDIENTE' AND substr(creadaEn,1,10) BETWEEN ? AND ?", (ini, fin)).fetchone()[0]
        emit = self.con.execute("SELECT COUNT(*) FROM FACTURA WHERE estadoDocumento IN ('EMITIDA','RECTIFICADA') AND fechaEmision BETWEEN ? AND ?", (ini, fin)).fetchone()[0]
        return {"periodo": periodo, "tipo": tipo, "desde": ini, "hasta": fin, "borradoresPendientes": borr, "cobrosConDiscrepancia": disc,
                "aprobacionesPendientes": apr, "facturasEmitidas": emit, "puedeCerrar": borr == 0 and apr == 0}

    def periodo_cerrar(self, u, periodo):
        c = self.cierre_comprobaciones(u, periodo)
        if c["hasta"] >= hoy() and c["tipo"] == "MES" and periodo >= hoy()[:7]:
            raise ErrorNegocio("No se puede cerrar un periodo que no ha terminado.", codigo=409)
        if not c["puedeCerrar"]:
            raise ErrorNegocio("Hay borradores o aprobaciones pendientes en el periodo: resuélvelos antes de cerrar.", c, 409)
        ex = self.con.execute("SELECT estado FROM PERIODO_CIERRE WHERE periodo=?", (periodo,)).fetchone()
        if ex and ex["estado"] == "CERRADO":
            raise ErrorNegocio("El periodo ya está cerrado.", codigo=409)
        with transaccion(self.con):
            self.con.execute("INSERT INTO PERIODO_CIERRE(periodo,tipo,estado,cerradoPorId,cerradoEn) VALUES (?,?,'CERRADO',?,?) "
                             "ON CONFLICT(periodo) DO UPDATE SET estado='CERRADO', cerradoPorId=excluded.cerradoPorId, cerradoEn=excluded.cerradoEn, reabiertoPorId=NULL, reabiertoEn=NULL, motivoReapertura=NULL",
                             (periodo, c["tipo"], u["id"], ahora()))
            self.bus.publicar(self.con, Evento("PERIODO", "PERIODO_CIERRE", periodo, "CERRAR", u["id"], {"estado": ex["estado"] if ex else None}, {"estado": "CERRADO", "facturas": c["facturasEmitidas"]}))
        return {"mensaje": f"Periodo {periodo} cerrado: se bloquean las ediciones ordinarias de sus facturas."}

    def periodo_reabrir(self, u, periodo, motivo):
        ex = self.con.execute("SELECT * FROM PERIODO_CIERRE WHERE periodo=?", (periodo,)).fetchone()
        if not ex or ex["estado"] != "CERRADO":
            raise ErrorNegocio("El periodo no está cerrado.", codigo=409)
        if len((motivo or "").strip()) < 10:
            raise ErrorNegocio("La reapertura es excepcional: explica el motivo (mínimo 10 caracteres).", {"campos": {"motivo": "Mínimo 10 caracteres"}}, 422)
        with transaccion(self.con):
            self.con.execute("UPDATE PERIODO_CIERRE SET estado='REABIERTO', reabiertoPorId=?, reabiertoEn=?, motivoReapertura=? WHERE periodo=?", (u["id"], ahora(), motivo, periodo))
            self.bus.publicar(self.con, Evento("PERIODO", "PERIODO_CIERRE", periodo, "REABRIR", u["id"], {"estado": "CERRADO"}, {"estado": "REABIERTO", "motivo": motivo},
                                               notificacion={"titulo": f"Periodo {periodo} reabierto", "cuerpo": motivo, "requiereAccion": 0,
                                                             "destinatarios": [r["id"] for r in self.con.execute("SELECT id FROM USUARIO WHERE rol IN ('ADMIN','SUPERADMIN')")]}))
        return {"mensaje": f"Periodo {periodo} reabierto de forma excepcional (auditado)."}

    # ------------------------------------------------------------------ auditoría (UC-28)
    def auditoria(self, u, usuario_id=None, entidad=None, accion=None, desde=None, hasta=None, q=None, pagina=1, tam=25):
        w, p = ["1=1"], []
        for col, v in (("usuarioId", usuario_id), ("entidadAfectada", entidad), ("accion", accion)):
            if v:
                w.append(f"{col}=?"); p.append(v)
        if desde:
            w.append("substr(fecha,1,10)>=?"); p.append(desde)
        if hasta:
            w.append("substr(fecha,1,10)<=?"); p.append(hasta)
        if q:
            w.append("(entidadId LIKE ? OR valoresNuevos LIKE ? OR valoresAnteriores LIKE ?)"); p += [f"%{q}%"] * 3
        where = " AND ".join(w)
        total = self.con.execute(f"SELECT COUNT(*) FROM AUDITORIA_LOG WHERE {where}", p).fetchone()[0]
        rows = filas(self.con.execute(f"SELECT * FROM AUDITORIA_LOG WHERE {where} ORDER BY fecha DESC, rowid DESC LIMIT ? OFFSET ?", p + [tam, (pagina - 1) * tam]))
        nombres = self.nombres_usuarios()
        for r in rows:
            r["usuario"] = nombres.get(r["usuarioId"], r["usuarioId"])
            for k in ("valoresAnteriores", "valoresNuevos"):
                r[k] = json.loads(r[k]) if r[k] else None
        return {"total": total, "pagina": pagina, "tam": tam, "items": rows,
                "entidades": [x[0] for x in self.con.execute("SELECT DISTINCT entidadAfectada FROM AUDITORIA_LOG ORDER BY 1")],
                "acciones": [x[0] for x in self.con.execute("SELECT DISTINCT accion FROM AUDITORIA_LOG ORDER BY 1")]}

    # ------------------------------------------------------------------ plantillas (UC-05)
    def plantillas(self, u):
        rows = filas(self.con.execute("SELECT * FROM PLANTILLA_COMUNICACION ORDER BY codigo, canal, version DESC"))
        return {"plantillas": rows, "variables": sorted(VARIABLES)}

    def plantilla_publicar(self, u, codigo, canal, asunto, cuerpo, idioma="es"):
        if not (cuerpo or "").strip():
            raise ErrorNegocio("El cuerpo es obligatorio.", {"campos": {"cuerpo": "Obligatorio"}}, 422)
        desconocidas = set(re.findall(r"\{\{(\w+)\}\}", (asunto or "") + cuerpo)) - VARIABLES
        if desconocidas:
            raise ErrorNegocio("Variables no permitidas: " + ", ".join("{{%s}}" % v for v in sorted(desconocidas)), {"campos": {"cuerpo": "Variable no permitida"}}, 422)
        v = (self.con.execute("SELECT MAX(version) FROM PLANTILLA_COMUNICACION WHERE codigo=? AND canal=? AND idioma=?", (codigo, canal, idioma)).fetchone()[0] or 0) + 1
        pid = nuevo_id()
        with transaccion(self.con):
            self.con.execute("UPDATE PLANTILLA_COMUNICACION SET activa=0 WHERE codigo=? AND canal=? AND idioma=?", (codigo, canal, idioma))
            self.con.execute("INSERT INTO PLANTILLA_COMUNICACION VALUES (?,?,?,?,?,?,?,1,?,?)", (pid, codigo, canal, idioma, asunto, cuerpo, v, u["id"], ahora()))
            self.bus.publicar(self.con, Evento("PLANTILLA", "PLANTILLA_COMUNICACION", pid, "PUBLICAR", u["id"], None, {"codigo": codigo, "canal": canal, "version": v}))
        return {"version": v, "mensaje": f"Versión {v} publicada. Lo ya enviado conserva la versión con la que se envió."}

    def plantilla_vista_previa(self, u, asunto, cuerpo):
        from .svc_facturas import render_plantilla
        ej = {"cliente": "Acme Robotics S.L.", "numero": "FAC-2026-0001", "total": "1076.90", "vencimiento": "2026-12-31", "moneda": "EUR"}
        return {"asunto": render_plantilla(asunto or "", ej), "cuerpo": render_plantilla(cuerpo or "", ej)}

    # ------------------------------------------------------------------ usuarios (UC-02)
    def usuarios(self, u):
        rows = filas(self.con.execute("SELECT id,email,nombre,rol,activo,bloqueadoHasta,creadoEn FROM USUARIO ORDER BY nombre"))
        for r in rows:
            r["clientes"] = self.con.execute("SELECT COUNT(*) FROM CLIENTE WHERE responsablePrincipalId=? OR responsableSuplenteId=?", (r["id"], r["id"])).fetchone()[0]
        return rows

    def usuario_guardar(self, u, datos, uid=None):
        err = {}
        email = (datos.get("email") or "").strip().lower()
        if uid is None:
            if not email.endswith(DOMINIO) or len(email) <= len(DOMINIO):
                err["email"] = "Usa un correo corporativo de Turbine"
            if len(datos.get("password") or "") < 8:
                err["password"] = "Mínimo 8 caracteres"
        if datos.get("rol") not in ("OPERATIVO", "ADMIN", "SUPERADMIN"):
            err["rol"] = "Rol no válido"
        if not (datos.get("nombre") or "").strip():
            err["nombre"] = "Obligatorio"
        if err:
            raise ErrorNegocio("Revisa los campos marcados.", {"campos": err}, 422)
        with transaccion(self.con):
            if uid is None:
                if self.con.execute("SELECT 1 FROM USUARIO WHERE email=?", (email,)).fetchone():
                    raise ErrorNegocio("Ya existe un usuario con ese correo.", codigo=409)
                uid = nuevo_id()
                h, s = hash_password(datos["password"])
                self.con.execute("INSERT INTO USUARIO(id,email,nombre,rol,passwordHash,salt,creadoEn) VALUES (?,?,?,?,?,?,?)", (uid, email, datos["nombre"].strip(), datos["rol"], h, s, ahora()))
                self.bus.publicar(self.con, Evento("USUARIO", "USUARIO", uid, "CREAR", u["id"], None, {"email": email, "rol": datos["rol"]}))
            else:
                antes = self.usuario(uid)
                if not antes:
                    raise NoEncontrado("Usuario no encontrado")
                activo = int(datos.get("activo", antes["activo"]))
                if not activo and antes["activo"]:
                    cl = filas(self.con.execute("SELECT id,razonSocial FROM CLIENTE WHERE responsablePrincipalId=? OR responsableSuplenteId=?", (uid, uid)))
                    if cl:
                        raise ErrorNegocio(f"{antes['nombre']} tiene {len(cl)} clientes asignados. Reasígnalos antes de desactivarlo (UI-15).", {"clientes": cl}, 409)
                if uid == u["id"] and (not activo or datos["rol"] != antes["rol"]):
                    raise ErrorNegocio("No puedes desactivarte ni cambiarte el rol a ti mismo.", codigo=409)
                self.con.execute("UPDATE USUARIO SET nombre=?, rol=?, activo=? WHERE id=?", (datos["nombre"].strip(), datos["rol"], activo, uid))
                if datos.get("password"):
                    if len(datos["password"]) < 8:
                        raise ErrorNegocio("La contraseña debe tener al menos 8 caracteres.", {"campos": {"password": "Mínimo 8 caracteres"}}, 422)
                    h, s = hash_password(datos["password"])
                    self.con.execute("UPDATE USUARIO SET passwordHash=?, salt=? WHERE id=?", (h, s, uid))
                self.bus.publicar(self.con, Evento("USUARIO", "USUARIO", uid, "EDITAR", u["id"], antes, {"nombre": datos["nombre"], "rol": datos["rol"], "activo": activo}))
        return self.usuario(uid)

    # ------------------------------------------------------------------ configuración (UC-04)
    def configuracion(self, u):
        rows = {r["clave"]: dict(r) for r in self.con.execute("SELECT * FROM CONFIGURACION")}
        return {"parametros": [{"clave": k, "etiqueta": e, "valor": rows.get(k, {}).get("valor"), "actualizadoEn": rows.get(k, {}).get("actualizadoEn")} for k, e in CLAVES_CONFIG.items()],
                "tarifas": self.tarifas()}

    def configuracion_guardar(self, u, cambios: dict, tarifas: dict | None = None):
        with transaccion(self.con):
            for k, v in cambios.items():
                if k not in CLAVES_CONFIG:
                    raise ErrorNegocio(f"Parámetro desconocido: {k}", codigo=422)
                if k != "serie_factura":
                    try:
                        if D(v) < 0:
                            raise ValueError
                    except Exception:
                        raise ErrorNegocio(f"«{CLAVES_CONFIG[k]}» debe ser un número no negativo.", {"campos": {k: "Número no válido"}}, 422)
                elif not re.match(r"^[A-Z]{2,6}$", str(v)):
                    raise ErrorNegocio("La serie son 2 a 6 letras mayúsculas.", {"campos": {k: "Formato no válido"}}, 422)
                antes = config(self.con, k)
                if str(v) != antes:
                    self.con.execute("INSERT INTO CONFIGURACION VALUES (?,?,?,?) ON CONFLICT(clave) DO UPDATE SET valor=excluded.valor, actualizadoEn=excluded.actualizadoEn, actualizadoPorId=excluded.actualizadoPorId",
                                     (k, str(v), ahora(), u["id"]))
                    self.bus.publicar(self.con, Evento("CONFIGURACION", "CONFIGURACION", k, "CAMBIAR", u["id"], {"valor": antes}, {"valor": str(v)}))
            if tarifas is not None:
                for k, t in tarifas.items():
                    if D(t["precio"]) <= 0:
                        raise ErrorNegocio("El precio de cada rango debe ser positivo.", codigo=422)
                antes = self.tarifas()
                if antes != tarifas:
                    self.con.execute("INSERT INTO CONFIGURACION VALUES ('tarifas',?,?,?) ON CONFLICT(clave) DO UPDATE SET valor=excluded.valor, actualizadoEn=excluded.actualizadoEn, actualizadoPorId=excluded.actualizadoPorId",
                                     (json.dumps(tarifas), ahora(), u["id"]))
                    self.bus.publicar(self.con, Evento("CONFIGURACION", "CONFIGURACION", "tarifas", "CAMBIAR_TARIFAS", u["id"], antes, tarifas))
        return self.configuracion(u)

    # ------------------------------------------------------------------ revisión anual de tarifa (UC-09)
    def revisiones_pendientes(self, u) -> list:
        amb, par = self.ambito(u)
        hace = (date.today() - timedelta(days=365)).isoformat()
        return filas(self.con.execute(
            f"SELECT c.id,c.razonSocial,s.rango,s.precioMensual,s.fechaInicio FROM SUSCRIPCION s JOIN CLIENTE c ON c.id=s.clienteId WHERE s.estado='ACTIVA' AND {amb} "
            "AND NOT EXISTS (SELECT 1 FROM REVISION_TARIFA r WHERE r.clienteId=c.id AND r.fechaDato>?) ORDER BY c.razonSocial", par + [hace]))

    def revisiones(self, u):
        amb, par = self.ambito(u)
        hist = filas(self.con.execute(
            f"SELECT r.*, c.razonSocial FROM REVISION_TARIFA r JOIN CLIENTE c ON c.id=r.clienteId WHERE {amb} ORDER BY r.creadaEn DESC", par))
        return {"pendientes": self.revisiones_pendientes(u), "historial": hist, "tarifas": self.tarifas()}

    def revision_proponer(self, u, cliente_id, facturacion_anual, fuente, fecha_dato):
        s = self.con.execute("SELECT * FROM SUSCRIPCION WHERE clienteId=? AND estado='ACTIVA'", (cliente_id,)).fetchone()
        if not s:
            raise ErrorNegocio("El cliente no tiene una suscripción activa.", codigo=409)
        if not (fuente or "").strip() or not fecha_dato:
            raise ErrorNegocio("La facturación verificada necesita fuente y fecha.", {"campos": {"fuente": "Obligatoria", "fechaDato": "Obligatoria"}}, 422)
        fa = D(facturacion_anual)
        propuesto = next((k for k, t in sorted(self.tarifas().items()) if t.get("max") is None or fa <= D(t["max"])), None)
        rid = nuevo_id()
        with transaccion(self.con):
            if propuesto == s["rango"]:
                self.con.execute("INSERT INTO REVISION_TARIFA VALUES (?,?,?,?,?,?,?,'SIN_CAMBIO',NULL,NULL,?,?)", (rid, cliente_id, str(fa), fuente, fecha_dato, s["rango"], propuesto, u["id"], ahora()))
                self.bus.publicar(self.con, Evento("REVISION", "REVISION_TARIFA", rid, "SIN_CAMBIO", u["id"], None, {"rango": propuesto}))
                return {"estado": "SIN_CAMBIO", "mensaje": "El rango sigue siendo el mismo: revisión registrada sin cambios."}
            sid = self._solicitud(u, "CAMBIO_TARIFA", cliente_id, "SUSCRIPCION", s["id"], f"Cambio de {s['rango']} a {propuesto} (facturación anual {fa} €, fuente: {fuente})", {"de": s["rango"], "a": propuesto})
            self.con.execute("INSERT INTO REVISION_TARIFA VALUES (?,?,?,?,?,?,?,'PROPUESTA',?,NULL,?,?)", (rid, cliente_id, str(fa), fuente, fecha_dato, s["rango"], propuesto, sid, u["id"], ahora()))
            self.bus.publicar(self.con, Evento("REVISION", "REVISION_TARIFA", rid, "PROPONER", u["id"], None, {"de": s["rango"], "a": propuesto}))
        return {"estado": "PROPUESTA", "rangoPropuesto": propuesto, "solicitudId": sid, "mensaje": "Propuesta de cambio de rango enviada a aprobación (UC-16)."}

    # ------------------------------------------------------------------ salud (UC-29) y API externa (UC-30)
    def salud(self, u):
        procesos = filas(self.con.execute("SELECT * FROM EJECUCION_PROCESO ORDER BY inicio DESC LIMIT 15"))
        c = self.con
        checks = [
            {"nombre": "Facturas emitidas sin número", "valor": c.execute("SELECT COUNT(*) FROM FACTURA WHERE estadoDocumento IN ('EMITIDA','RECTIFICADA') AND numero IS NULL").fetchone()[0]},
            {"nombre": "Cobros conciliados sin factura", "valor": c.execute("SELECT COUNT(*) FROM COBRO WHERE estadoConciliacion='CONCILIADO' AND facturaId IS NULL").fetchone()[0]},
            {"nombre": "Huecos en la numeración", "valor": self._huecos()},
            {"nombre": "Facturas con entrega fallida", "valor": c.execute("SELECT COUNT(*) FROM FACTURA WHERE estadoEntrega='FALLIDA'").fetchone()[0]},
            {"nombre": "Clientes activos sin suplente", "valor": c.execute("SELECT COUNT(*) FROM CLIENTE WHERE estado!='INACTIVO' AND responsableSuplenteId IS NULL").fetchone()[0]},
        ]
        for ch in checks:
            ch["estado"] = "OK" if ch["valor"] == 0 else "REVISAR"
        api = filas(c.execute("SELECT * FROM API_LOG ORDER BY fecha DESC LIMIT 10"))
        return {"procesos": procesos, "comprobaciones": checks, "api": api, "integraciones": [
            {"nombre": "Pasarela de pagos (simulada)", "estado": "OPERATIVA", "detalle": "Adapter PD-05 con eventos simulados"},
            {"nombre": "Correo (simulado)", "estado": "OPERATIVO", "detalle": "Canal PD-06; rebote simulado con direcciones «rebote»"},
            {"nombre": "WhatsApp (simulado)", "estado": "OPERATIVO", "detalle": "Requiere consentimiento y teléfono"}],
            "generado": ahora()}

    def _huecos(self) -> int:
        huecos = 0
        for s in self.con.execute("SELECT serie, MIN(secuencial) mn, MAX(secuencial) mx, COUNT(*) n FROM FACTURA WHERE serie IS NOT NULL GROUP BY serie"):
            huecos += (s["mx"] - s["mn"] + 1) - s["n"]
        return huecos

    def lanzar_proceso(self, u, proceso, fecha=None):
        if proceso == "FACTURACION_MENSUAL":
            return self.facturacion_mensual(u, fecha)
        if proceso == "RECORDATORIOS":
            return self.recordatorios_barrido(u, fecha)
        raise ErrorNegocio("Proceso no reconocido.", codigo=422)

    def deuda_externa(self, nif):
        c = self.con.execute("SELECT * FROM CLIENTE WHERE nif=?", (nif.upper(),)).fetchone()
        if not c:
            raise NoEncontrado("Cliente no encontrado")
        pendientes = []
        total = Decimal("0")
        for f in self.con.execute("SELECT * FROM FACTURA WHERE clienteId=? AND estadoDocumento='EMITIDA' AND incobrable=0 AND tipo!='RECTIFICATIVA'", (c["id"],)):
            s = saldo_pendiente(self.con, f["id"])
            if s > 0:
                total += s
                pendientes.append({"numero": f["numero"], "saldo": dinero(s), "vencimiento": f["fechaVencimiento"], "vencida": f["fechaVencimiento"] < hoy()})
        return {"nif": c["nif"], "razonSocial": c["razonSocial"], "deudaTotal": dinero(total), "moneda": c["moneda"], "facturasPendientes": pendientes}

    def registrar_llamada_api(self, ruta, estado, detalle=""):
        self.con.execute("INSERT INTO API_LOG VALUES (?,?,?,?,?)", (nuevo_id(), ruta, estado, detalle, ahora()))
