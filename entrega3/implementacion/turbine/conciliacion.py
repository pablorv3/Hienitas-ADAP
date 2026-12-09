"""UC-17 Conciliar cobros: procesamiento idempotente y atómico de un evento de pasarela.

Secuencia (coincide con la secuencia ds-03b de la Entrega 3):
 1. Comprobar la unicidad (fuente, eventoExternoId). Si ya existe -> resultado YA_PROCESADO, sin cambios.
 2. BEGIN IMMEDIATE. En UNA transacción: insertar COBRO, bloquear la FACTURA por versión (AD-10),
    y escribir AUDITORIA_LOG (AD-09). El «cambio de saldo» es el propio COBRO conciliado:
    el saldo es derivado (total - suma de cobros conciliados), no una columna duplicada.
 3. Si algo falla -> ROLLBACK: no queda cobro, ni auditoría, ni cambio de versión. El llamador puede reintentar.
 4. Una violación de la UK en el INSERT (carrera entre dos entregas simultáneas) se trata como YA_PROCESADO.
"""
import json
import sqlite3
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal

USUARIO_SISTEMA = "SISTEMA-PASARELA"
MAX_REINTENTOS_VERSION = 3


class ErrorConciliacion(Exception):
    """Fallo al guardar: la operación se ha revertido por completo; es seguro reintentar."""


@dataclass(frozen=True)
class EventoPago:
    fuente: str
    evento_externo_id: str
    factura_id: str | None
    importe: Decimal
    moneda: str
    fecha_pago: str
    referencia_externa: str | None = None


@dataclass(frozen=True)
class Resultado:
    estado: str  # CONCILIADO | POR_CONCILIAR | YA_PROCESADO
    cobro_id: str | None = None
    motivo: str = ""


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def saldo_pendiente(con: sqlite3.Connection, factura_id: str) -> Decimal:
    f = con.execute("SELECT total FROM FACTURA WHERE id=?", (factura_id,)).fetchone()
    pagado = sum((Decimal(r[0]) for r in con.execute(
        "SELECT importe FROM COBRO WHERE facturaId=? AND estadoConciliacion='CONCILIADO'", (factura_id,))),
        Decimal("0"))
    return Decimal(f["total"]) - pagado


def estado_cobro(con, factura_id: str) -> str:
    f = con.execute("SELECT incobrable, fechaVencimiento FROM FACTURA WHERE id=?", (factura_id,)).fetchone()
    if f["incobrable"]:
        return "INCOBRABLE"
    if saldo_pendiente(con, factura_id) <= 0:
        return "PAGADA"
    return "VENCIDA" if f["fechaVencimiento"] < _ahora()[:10] else "PENDIENTE"


class ServicioConciliacion:
    def __init__(self, con: sqlite3.Connection, antes_de_auditar=None):
        self.con = con
        # Punto de inyección de fallos para las pruebas (simula caída entre cobro y auditoría).
        self._antes_de_auditar = antes_de_auditar

    def _ya_existe(self, ev: EventoPago):
        return self.con.execute(
            "SELECT id FROM COBRO WHERE fuente=? AND eventoExternoId=?",
            (ev.fuente, ev.evento_externo_id)).fetchone()

    def procesar(self, ev: EventoPago) -> Resultado:
        existente = self._ya_existe(ev)                                   # paso 1
        if existente:
            return Resultado("YA_PROCESADO", existente["id"], "evento ya procesado")
        for _ in range(MAX_REINTENTOS_VERSION):
            try:
                return self._transaccion(ev)                              # pasos 2-3
            except _ConflictoVersion:
                continue  # otro proceso modificó la factura: releer y repetir (AD-10)
            except sqlite3.IntegrityError:
                existente = self._ya_existe(ev)                           # paso 4
                if existente:
                    return Resultado("YA_PROCESADO", existente["id"], "evento ya procesado")
                raise ErrorConciliacion("Restricción de integridad no esperada") from None
            except Exception as e:
                raise ErrorConciliacion(
                    "No se ha podido conciliar; inténtalo de nuevo. No se ha guardado ningún cambio.") from e
        raise ErrorConciliacion("Conflicto de versión persistente; inténtalo de nuevo.")

    def _transaccion(self, ev: EventoPago) -> Resultado:
        con = self.con
        con.execute("BEGIN IMMEDIATE")
        try:
            cobro_id = str(uuid.uuid4())
            factura = (con.execute("SELECT * FROM FACTURA WHERE id=?", (ev.factura_id,)).fetchone()
                       if ev.factura_id else None)
            motivo = self._motivo_no_conciliable(ev, factura)
            conciliado = motivo == ""
            con.execute(
                "INSERT INTO COBRO(id,facturaId,fuente,eventoExternoId,referenciaExterna,fechaPago,importe,moneda,"
                "estadoConciliacion,fechaConciliacion) VALUES (?,?,?,?,?,?,?,?,?,?)",
                (cobro_id, factura["id"] if factura else None, ev.fuente, ev.evento_externo_id,
                 ev.referencia_externa, ev.fecha_pago, str(ev.importe), ev.moneda,
                 "CONCILIADO" if conciliado else "POR_CONCILIAR", _ahora() if conciliado else None))
            if conciliado:
                cur = con.execute("UPDATE FACTURA SET version=version+1 WHERE id=? AND version=?",
                                  (factura["id"], factura["version"]))
                if cur.rowcount != 1:
                    raise _ConflictoVersion()
            if self._antes_de_auditar:
                self._antes_de_auditar()
            con.execute(
                "INSERT INTO AUDITORIA_LOG VALUES (?,?,?,?,?,?,?,?)",
                (str(uuid.uuid4()), USUARIO_SISTEMA, "COBRO", cobro_id,
                 "CONCILIAR" if conciliado else "REGISTRAR_POR_CONCILIAR", None,
                 json.dumps({"importe": str(ev.importe), "facturaId": ev.factura_id, "motivo": motivo}), _ahora()))
            con.execute("COMMIT")
            return Resultado("CONCILIADO" if conciliado else "POR_CONCILIAR", cobro_id, motivo)
        except BaseException:
            if con.in_transaction:
                con.execute("ROLLBACK")
            raise

    def _motivo_no_conciliable(self, ev: EventoPago, factura) -> str:
        if factura is None:
            return "factura no identificada"
        if factura["estadoDocumento"] != "EMITIDA":
            return f"factura en estado {factura['estadoDocumento']}"
        if ev.moneda != factura["moneda"]:
            return "moneda distinta"
        if ev.importe <= 0:
            return "importe no válido"
        if ev.importe > saldo_pendiente(self.con, factura["id"]):
            return "importe superior al saldo pendiente"
        return ""


class _ConflictoVersion(Exception):
    pass
