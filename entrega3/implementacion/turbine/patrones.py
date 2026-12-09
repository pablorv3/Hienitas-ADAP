"""Implementación de los patrones de diseño de la Entrega 3 (PatronesDiseno.md).

PD-01 State  -> estados.py        PD-02 Strategy  -> tarifas.py
PD-03 Factory Method (aquí)       PD-04 Observer (aquí)
PD-05 Adapter de pasarela (aquí)  PD-06 Adapter de canales (aquí)
PD-07 Decorator del documento PDF (aquí)
PD-08 Facade -> servicio.py       PD-09 Command (aquí)
PD-10 Protection Proxy -> proxy.py
"""
import io
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

from .conciliacion import EventoPago
from .nucleo import (D, ErrorNegocio, NoEncontrado, ahora, auditar, config, dinero, nuevo_id, transaccion)


def redondeo(x: Decimal) -> Decimal:
    return x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# ============================================================ PD-04 Observer
@dataclass
class Evento:
    tipo: str
    entidad: str
    entidad_id: str
    accion: str
    usuario_id: str | None = None
    antes: dict | None = None
    despues: dict | None = None
    auditar: bool = True
    notificacion: dict | None = None   # {titulo, cuerpo, requiereAccion, destinatarios:[ids]}


class Observador(ABC):
    @abstractmethod
    def actualizar(self, con, ev: Evento): ...


class AuditoriaObserver(Observador):
    """Escribe AUDITORIA_LOG en la MISMA transacción que el cambio (AD-09)."""

    def actualizar(self, con, ev):
        if ev.auditar:
            auditar(con, ev.usuario_id, ev.entidad, ev.entidad_id, ev.accion, ev.antes, ev.despues)


class NotificacionObserver(Observador):
    def actualizar(self, con, ev):
        n = ev.notificacion
        if not n:
            return
        nid = nuevo_id()
        con.execute("INSERT INTO NOTIFICACION VALUES (?,?,?,?,?,?,?,?)",
                    (nid, ev.tipo, n["titulo"], n.get("cuerpo"), int(n.get("requiereAccion", 0)),
                     ev.entidad, ev.entidad_id, ahora()))
        for uid in set(n.get("destinatarios") or []):
            con.execute("INSERT OR IGNORE INTO RECIBE_NOTIFICACION(notificacionId,usuarioId) VALUES (?,?)", (nid, uid))


class EventBus:
    def __init__(self):
        self._obs: list[Observador] = [AuditoriaObserver(), NotificacionObserver()]

    def suscribir(self, o: Observador):
        self._obs.append(o)

    def publicar(self, con, ev: Evento):
        for o in self._obs:
            o.actualizar(con, ev)


# ============================================================ PD-03 Factory Method
def calcular_lineas(lineas: list[dict]) -> tuple[list[dict], Decimal, Decimal, Decimal]:
    out, base_t, iva_t = [], Decimal("0"), Decimal("0")
    for l in lineas:
        cant, pu, ivap = D(l.get("cantidad", 1)), D(l["precioUnitario"]), D(l.get("ivaPct", 21))
        if not str(l.get("concepto", "")).strip():
            raise ErrorNegocio("Cada línea necesita un concepto.", codigo=422)
        base = redondeo(cant * pu)
        iva = redondeo(base * ivap / 100)
        out.append({"concepto": l["concepto"].strip(), "cantidad": str(cant), "precioUnitario": str(pu),
                    "ivaPct": str(ivap), "base": dinero(base), "iva": dinero(iva)})
        base_t += base
        iva_t += iva
    return out, base_t, iva_t, base_t + iva_t


class FacturaFactory(ABC):
    """Creador: cada subclase conoce las reglas de creación de un tipo de factura."""
    tipo = ""

    @abstractmethod
    def datos(self, con) -> dict: ...   # cliente_id, lineas, fecha base, extras

    def crear(self, con, usuario_id) -> str:
        d = self.datos(con)
        lineas, base, iva, total = calcular_lineas(d["lineas"])
        cli = con.execute("SELECT * FROM CLIENTE WHERE id=?", (d["cliente_id"],)).fetchone()
        if not cli:
            raise NoEncontrado("Cliente no encontrado")
        fid = nuevo_id()
        venc = date.fromisoformat(d.get("fecha", date.today().isoformat())) + timedelta(
            days=int(config(con, "dias_vencimiento", "30")))
        con.execute(
            "INSERT INTO FACTURA(id,clienteId,tipo,estadoDocumento,fechaVencimiento,moneda,baseImponible,impuestoTotal,total,"
            "suscripcionId,periodo,facturaOriginalId,motivoRectificacion,notas,creadoPorId,creadoEn) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (fid, cli["id"], self.tipo, "BORRADOR", venc.isoformat(), cli["moneda"], dinero(base), dinero(iva),
             dinero(total), d.get("suscripcion_id"), d.get("periodo"), d.get("original_id"), d.get("motivo"),
             d.get("notas"), usuario_id, ahora()))
        for l in lineas:
            con.execute("INSERT INTO LINEA_FACTURA VALUES (?,?,?,?,?,?,?,?)",
                        (nuevo_id(), fid, l["concepto"], l["cantidad"], l["precioUnitario"], l["ivaPct"], l["base"], l["iva"]))
        return fid


class FacturaRecurrenteFactory(FacturaFactory):
    tipo = "RECURRENTE"

    def __init__(self, suscripcion: dict, periodo: str, importe: Decimal, concepto: str, iva_pct):
        self.s, self.periodo, self.importe, self.concepto, self.iva = suscripcion, periodo, importe, concepto, iva_pct

    def datos(self, con):
        return {"cliente_id": self.s["clienteId"], "suscripcion_id": self.s["id"], "periodo": self.periodo,
                "fecha": self.periodo + "-01",
                "lineas": [{"concepto": self.concepto, "cantidad": 1, "precioUnitario": str(self.importe), "ivaPct": self.iva}]}


class FacturaPuntualFactory(FacturaFactory):
    tipo = "PUNTUAL"

    def __init__(self, cliente_id, lineas, notas=None):
        self.c, self.l, self.n = cliente_id, lineas, notas

    def datos(self, con):
        return {"cliente_id": self.c, "lineas": self.l, "notas": self.n}


class FacturaRectificativaFactory(FacturaFactory):
    """Rectificativa total: copia las líneas de la original con signo negativo y queda vinculada a ella."""
    tipo = "RECTIFICATIVA"

    def __init__(self, original: dict, lineas_originales: list[dict], motivo: str):
        self.o, self.lo, self.m = original, lineas_originales, motivo

    def datos(self, con):
        neg = [{"concepto": "Rectificación: " + l["concepto"], "cantidad": l["cantidad"],
                "precioUnitario": str(-D(l["precioUnitario"])), "ivaPct": l["ivaPct"]} for l in self.lo]
        return {"cliente_id": self.o["clienteId"], "lineas": neg, "original_id": self.o["id"], "motivo": self.m}


# ============================================================ PD-05 Adapter de pasarela de pagos
@dataclass(frozen=True)
class EventoRebote:
    fuente: str
    evento_externo_id: str
    factura_id: str | None
    motivo: str


class PasarelaAdapter:
    """Traduce el formato (simulado) de Stripe al modelo interno: EventoPago o EventoRebote (PD-05)."""

    def traducir(self, payload: dict):
        tipo = payload.get("type", "")
        obj = (payload.get("data") or {}).get("object") or {}
        meta = obj.get("metadata") or {}
        if tipo == "email.bounced":
            return EventoRebote("CORREO", payload["id"], meta.get("factura_id"), obj.get("reason", "Rebote del correo"))
        if tipo == "payment_intent.succeeded":
            importe = (D(obj["amount"]) / 100)
            return EventoPago("STRIPE", payload["id"], meta.get("factura_id"), importe.quantize(Decimal("0.01")),
                              str(obj.get("currency", "eur")).upper(), obj.get("created_iso") or ahora(),
                              obj.get("id"))
        raise ErrorNegocio(f"Tipo de evento no soportado: {tipo}", codigo=422)


# ============================================================ PD-06 Adapter de canales de mensajería
class ICanal(ABC):
    nombre = ""

    @abstractmethod
    def enviar(self, cliente: dict, asunto: str, cuerpo: str, adjunto: bytes | None) -> tuple[bool, str, str | None]:
        """Devuelve (ok, destino, motivo_error)."""


class CanalCorreo(ICanal):
    nombre = "CORREO"

    def enviar(self, cliente, asunto, cuerpo, adjunto):
        d = (cliente.get("emailFacturacion") or "").strip()
        if not d:
            return False, "", "El cliente no tiene correo de facturación."
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", d):
            return False, d, "Dirección de correo no válida."
        if "rebote" in d:                       # simulación del rebote de un buzón inexistente
            return False, d, "Rebote: buzón inexistente (simulado)."
        return True, d, None


class CanalWhatsApp(ICanal):
    nombre = "WHATSAPP"

    def enviar(self, cliente, asunto, cuerpo, adjunto):
        t = (cliente.get("telefono") or "").strip()
        if not cliente.get("whatsappConsentimiento"):
            return False, t, "El contacto no ha dado su consentimiento para WhatsApp."
        if not t:
            return False, "", "El cliente no tiene teléfono."
        return True, t, None


CANALES = {"CORREO": CanalCorreo(), "WHATSAPP": CanalWhatsApp()}


# ============================================================ PD-07 Decorator del documento PDF
class IDocumento(ABC):
    @abstractmethod
    def render(self, pdf, f: dict): ...


def _txt(s) -> str:
    return str(s).encode("latin-1", "replace").decode("latin-1")


class DocumentoFactura(IDocumento):
    def render(self, pdf, f):
        pdf.add_page()
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(0, 9, "Turbine Labs, S.L.", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("helvetica", "", 9)
        pdf.cell(0, 5, "Facturación Brain - uso interno", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
        pdf.set_font("helvetica", "B", 12)
        titulo = "FACTURA RECTIFICATIVA" if f["tipo"] == "RECTIFICATIVA" else "FACTURA"
        pdf.cell(0, 8, _txt(f"{titulo} {f.get('numero') or '(sin numerar)'}"), new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("helvetica", "", 10)
        c = f["cliente"]
        for linea in [f"Cliente: {c.get('razonSocial','')}", f"NIF: {c.get('nif','')}",
                      f"Domicilio fiscal: {c.get('domicilio') or '-'}",
                      f"Fecha de emisión: {f.get('fechaEmision') or '-'}   Vencimiento: {f['fechaVencimiento']}"]:
            pdf.cell(0, 6, _txt(linea), new_x="LMARGIN", new_y="NEXT")
        if f.get("facturaOriginalNumero"):
            pdf.cell(0, 6, _txt(f"Rectifica a la factura {f['facturaOriginalNumero']}. Motivo: {f.get('motivoRectificacion')}"),
                     new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
        pdf.set_font("helvetica", "B", 9)
        for w, h in [(88, "Concepto"), (18, "Cant."), (28, "Precio"), (14, "IVA %"), (32, "Base")]:
            pdf.cell(w, 7, h, border=1)
        pdf.ln()
        pdf.set_font("helvetica", "", 9)
        for l in f["lineas"]:
            pdf.cell(88, 7, _txt(l["concepto"])[:52], border=1)
            pdf.cell(18, 7, l["cantidad"], border=1)
            pdf.cell(28, 7, l["precioUnitario"], border=1)
            pdf.cell(14, 7, l["ivaPct"], border=1)
            pdf.cell(32, 7, l["base"], border=1)
            pdf.ln()
        pdf.ln(3)
        pdf.set_font("helvetica", "B", 10)
        for t, v in [("Base imponible", f["baseImponible"]), ("IVA", f["impuestoTotal"]), ("TOTAL", f["total"])]:
            pdf.cell(150, 7, t, align="R")
            pdf.cell(30, 7, _txt(f"{v} {f['moneda']}"), align="R", new_x="LMARGIN", new_y="NEXT")


class DocumentoDecorator(IDocumento):
    def __init__(self, interno: IDocumento):
        self.interno = interno

    def render(self, pdf, f):
        self.interno.render(pdf, f)


class MarcaAguaBorradorDecorator(DocumentoDecorator):
    def render(self, pdf, f):
        super().render(pdf, f)
        pdf.set_font("helvetica", "B", 80)
        pdf.set_text_color(210, 210, 210)
        with pdf.rotation(angle=40, x=105, y=150):
            pdf.text(40, 160, "BORRADOR")
        pdf.set_text_color(0, 0, 0)


class NumeracionDefinitivaDecorator(DocumentoDecorator):
    def render(self, pdf, f):
        super().render(pdf, f)
        pdf.set_font("helvetica", "I", 8)
        pdf.set_y(-20)
        pdf.cell(0, 5, _txt(f"Documento definitivo nº {f.get('numero')} - emitido el {f.get('fechaEmision')}"),
                 align="C")


class CabeceraAuditoriaDecorator(DocumentoDecorator):
    """Añade quién generó el documento y cuándo (informes, PD-07)."""

    def render(self, pdf, f):
        super().render(pdf, f)
        pdf.set_font("helvetica", "I", 7)
        pdf.set_y(-12)
        pdf.cell(0, 4, _txt(f"Generado por {f.get('generadoPor','sistema')} el {ahora()}"), align="C")


def construir_pdf(f: dict) -> bytes:
    from fpdf import FPDF
    doc: IDocumento = DocumentoFactura()
    if f["estadoDocumento"] in ("BORRADOR", "PENDIENTE_APROBACION", "LISTA_EMITIR"):
        doc = MarcaAguaBorradorDecorator(doc)
    else:
        doc = NumeracionDefinitivaDecorator(doc)
    pdf = FPDF()
    pdf.set_auto_page_break(False)
    doc.render(pdf, f)
    return bytes(pdf.output())


# ============================================================ PD-09 Command
class Comando(ABC):
    id_elemento = ""

    @abstractmethod
    def ejecutar(self, con, bus: EventBus, usuario_id: str) -> str: ...


class ReasignarClienteComando(Comando):
    def __init__(self, cliente_id, titular_id, suplente_id):
        self.id_elemento, self.t, self.s = cliente_id, titular_id, suplente_id

    def ejecutar(self, con, bus, usuario_id):
        c = con.execute("SELECT * FROM CLIENTE WHERE id=?", (self.id_elemento,)).fetchone()
        if not c:
            raise NoEncontrado("Cliente no encontrado")
        if not self.t or not self.s:
            raise ErrorNegocio("Titular y suplente son obligatorios (K-01, RB-12).", codigo=422)
        if self.t == self.s:
            raise ErrorNegocio("El titular y el suplente deben ser personas distintas.", codigo=422)
        for u in (self.t, self.s):
            if not con.execute("SELECT 1 FROM USUARIO WHERE id=? AND activo=1", (u,)).fetchone():
                raise ErrorNegocio("El usuario elegido no existe o está desactivado.", codigo=422)
        con.execute("UPDATE CLIENTE SET responsablePrincipalId=?, responsableSuplenteId=? WHERE id=?",
                    (self.t, self.s, c["id"]))
        bus.publicar(con, Evento("ASIGNACION", "CLIENTE", c["id"], "REASIGNAR", usuario_id,
                                 {"titular": c["responsablePrincipalId"], "suplente": c["responsableSuplenteId"]},
                                 {"titular": self.t, "suplente": self.s},
                                 notificacion={"titulo": f"Cliente asignado: {c['razonSocial']}",
                                               "cuerpo": "Se te ha asignado como titular o suplente.",
                                               "destinatarios": [self.t, self.s]}))
        return c["razonSocial"]


class ActivarSuplenteComando(Comando):
    """El suplente pasa a titular y el titular ausente queda como suplente (UC-03 A3)."""

    def __init__(self, cliente_id):
        self.id_elemento = cliente_id

    def ejecutar(self, con, bus, usuario_id):
        c = con.execute("SELECT * FROM CLIENTE WHERE id=?", (self.id_elemento,)).fetchone()
        if not c or not c["responsableSuplenteId"]:
            raise ErrorNegocio("El cliente no tiene suplente que activar.", codigo=422)
        return ReasignarClienteComando(c["id"], c["responsableSuplenteId"], c["responsablePrincipalId"]).ejecutar(
            con, bus, usuario_id)


@dataclass
class ResultadoLote:
    correctos: list = field(default_factory=list)
    errores: list = field(default_factory=list)


class EjecutorDeLote:
    """Cada comando en SU transacción: un error no detiene a los demás (UC-03 E2) y deja el dato como estaba."""

    def __init__(self, con, bus: EventBus):
        self.con, self.bus = con, bus

    def ejecutar(self, comandos: list[Comando], usuario_id: str) -> ResultadoLote:
        r = ResultadoLote()
        for c in comandos:
            try:
                with transaccion(self.con):
                    nombre = c.ejecutar(self.con, self.bus, usuario_id)
                r.correctos.append({"id": c.id_elemento, "nombre": nombre})
            except ErrorNegocio as e:
                r.errores.append({"id": c.id_elemento, "motivo": str(e)})
            except Exception as e:  # noqa: BLE001
                r.errores.append({"id": c.id_elemento, "motivo": f"Error inesperado: {e}"})
        return r

    def reintentar_fallidos(self, resultado: ResultadoLote, comandos: list[Comando], usuario_id: str) -> ResultadoLote:
        ids = {e["id"] for e in resultado.errores}
        return self.ejecutar([c for c in comandos if c.id_elemento in ids], usuario_id)
