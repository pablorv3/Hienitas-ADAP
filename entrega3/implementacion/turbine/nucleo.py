"""Utilidades comunes: tiempo, identificadores, transacciones, configuración y auditoría (AD-09)."""
import json
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone, date
from decimal import Decimal


class ErrorNegocio(Exception):
    """Regla de negocio incumplida (HTTP 409/422). `datos` aporta detalle estructurado para la interfaz."""
    codigo = 409

    def __init__(self, mensaje, datos=None, codigo=None):
        super().__init__(mensaje)
        self.datos = datos or {}
        if codigo:
            self.codigo = codigo


class NoEncontrado(ErrorNegocio):
    codigo = 404


class AccesoDenegado(ErrorNegocio):
    codigo = 403


class PeriodoCerrado(ErrorNegocio):
    codigo = 423


def nuevo_id() -> str:
    return str(uuid.uuid4())


def ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def hoy() -> str:
    return date.today().isoformat()


def D(x) -> Decimal:
    return Decimal(str(x))


def dinero(x: Decimal) -> str:
    return str(x.quantize(Decimal("0.01")))


@contextmanager
def transaccion(con: sqlite3.Connection):
    """BEGIN IMMEDIATE ... COMMIT; ROLLBACK total ante cualquier excepción (AD-10)."""
    anidada = con.in_transaction
    if not anidada:
        con.execute("BEGIN IMMEDIATE")
    try:
        yield con
        if not anidada:
            con.execute("COMMIT")
    except BaseException:
        if not anidada and con.in_transaction:
            con.execute("ROLLBACK")
        raise


def auditar(con, usuario_id, entidad, entidad_id, accion, antes=None, despues=None):
    con.execute("INSERT INTO AUDITORIA_LOG VALUES (?,?,?,?,?,?,?,?)",
                (nuevo_id(), usuario_id or "SISTEMA", entidad, str(entidad_id), accion,
                 json.dumps(antes, ensure_ascii=False, default=str) if antes is not None else None,
                 json.dumps(despues, ensure_ascii=False, default=str) if despues is not None else None, ahora()))


def config(con, clave, defecto=None):
    r = con.execute("SELECT valor FROM CONFIGURACION WHERE clave=?", (clave,)).fetchone()
    return r["valor"] if r else defecto


def fila(r):
    return dict(r) if r is not None else None


def filas(rs):
    return [dict(r) for r in rs]


def periodos_de(fecha_iso: str) -> tuple[str, str]:
    """('2026-03', '2026-Q1') para una fecha ISO."""
    y, m = fecha_iso[:4], int(fecha_iso[5:7])
    return f"{y}-{m:02d}", f"{y}-Q{(m - 1) // 3 + 1}"


def periodo_cerrado(con, fecha_iso: str) -> str | None:
    """Devuelve el periodo cerrado que contiene la fecha (RB-08) o None."""
    for p in periodos_de(fecha_iso):
        r = con.execute("SELECT estado FROM PERIODO_CIERRE WHERE periodo=?", (p,)).fetchone()
        if r and r["estado"] == "CERRADO":
            return p
    return None
