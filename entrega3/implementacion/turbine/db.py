"""Esquema SQLite: subconjunto del modelo físico (Entrega 2, modelo_datos.puml).

Se respetan los nombres de tabla/columna y las restricciones del ER:
UK (fuente, eventoExternoId) en COBRO (FR-067.1), columna `version` en FACTURA (AD-10)
y AUDITORIA_LOG de solo inserción (AD-09, triggers que impiden UPDATE/DELETE).
"""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS CLIENTE (
  id TEXT PRIMARY KEY, nif TEXT NOT NULL UNIQUE, razonSocial TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'ACTIVO');
CREATE TABLE IF NOT EXISTS FACTURA (
  id TEXT PRIMARY KEY,
  clienteId TEXT NOT NULL REFERENCES CLIENTE(id),
  numero TEXT, tipo TEXT NOT NULL DEFAULT 'RECURRENTE',
  estadoDocumento TEXT NOT NULL DEFAULT 'BORRADOR',
  incobrable INTEGER NOT NULL DEFAULT 0,
  fechaEmision TEXT, fechaVencimiento TEXT NOT NULL,
  moneda TEXT NOT NULL DEFAULT 'EUR',
  baseImponible TEXT NOT NULL, impuestoTotal TEXT NOT NULL, total TEXT NOT NULL,
  trimestreCerrado INTEGER NOT NULL DEFAULT 0,
  version INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS COBRO (
  id TEXT PRIMARY KEY,
  facturaId TEXT REFERENCES FACTURA(id),
  fuente TEXT NOT NULL, eventoExternoId TEXT NOT NULL,
  referenciaExterna TEXT, fechaPago TEXT NOT NULL,
  importe TEXT NOT NULL, moneda TEXT NOT NULL,
  estadoConciliacion TEXT NOT NULL,
  fechaConciliacion TEXT,
  UNIQUE (fuente, eventoExternoId));
CREATE TABLE IF NOT EXISTS AUDITORIA_LOG (
  id TEXT PRIMARY KEY, usuarioId TEXT NOT NULL,
  entidadAfectada TEXT NOT NULL, entidadId TEXT NOT NULL, accion TEXT NOT NULL,
  valoresAnteriores TEXT, valoresNuevos TEXT, fecha TEXT NOT NULL);
CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON AUDITORIA_LOG
  BEGIN SELECT RAISE(ABORT, 'AUDITORIA_LOG es solo de inserción (AD-09)'); END;
CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON AUDITORIA_LOG
  BEGIN SELECT RAISE(ABORT, 'AUDITORIA_LOG es solo de inserción (AD-09)'); END;
"""


def conectar(ruta: str = ":memory:") -> sqlite3.Connection:
    """Conexión en modo manual de transacciones: cada operación decide su BEGIN/COMMIT."""
    con = sqlite3.connect(ruta, isolation_level=None, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    return con
