"""Esquema SQLite: modelo físico de la Entrega 2 (modelo_datos.puml) + ampliaciones de la Entrega 3 (U-01 a U-09).

Se respetan nombres de tabla y restricciones del ER:
 - UK (fuente, eventoExternoId) en COBRO (FR-067.1)
 - columna `version` en FACTURA (AD-10)
 - AUDITORIA_LOG de solo inserción (AD-09, triggers que impiden UPDATE/DELETE)
 - UK (suscripcionId, periodo) en FACTURA para que el barrido mensual sea idempotente
 - SUSCRIPCION.clienteId único (K-02: un cliente, una suscripción)
Los importes se guardan como texto Decimal (SQLite no tiene DECIMAL).
"""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS USUARIO (
  id TEXT PRIMARY KEY, email TEXT NOT NULL UNIQUE, nombre TEXT NOT NULL,
  rol TEXT NOT NULL CHECK (rol IN ('OPERATIVO','ADMIN','SUPERADMIN')),
  passwordHash TEXT NOT NULL, salt TEXT NOT NULL,
  activo INTEGER NOT NULL DEFAULT 1,
  intentosFallidos INTEGER NOT NULL DEFAULT 0, bloqueadoHasta TEXT,
  creadoEn TEXT);
CREATE TABLE IF NOT EXISTS CLIENTE (
  id TEXT PRIMARY KEY, nif TEXT NOT NULL UNIQUE, razonSocial TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'ACTIVO'
    CHECK (estado IN ('ACTIVO','PAUSADO','BAJA_SOLICITADA','INACTIVO')),
  nombreComercial TEXT, pais TEXT NOT NULL DEFAULT 'ES', moneda TEXT NOT NULL DEFAULT 'EUR',
  domicilio TEXT, emailFacturacion TEXT, telefono TEXT, whatsappConsentimiento INTEGER NOT NULL DEFAULT 0,
  sector TEXT, responsablePrincipalId TEXT REFERENCES USUARIO(id), responsableSuplenteId TEXT REFERENCES USUARIO(id),
  fechaBajaEfectiva TEXT, creadoEn TEXT);
CREATE TABLE IF NOT EXISTS ETIQUETA (id TEXT PRIMARY KEY, nombre TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS CLIENTE_ETIQUETA (
  clienteId TEXT NOT NULL REFERENCES CLIENTE(id) ON DELETE CASCADE,
  etiquetaId TEXT NOT NULL REFERENCES ETIQUETA(id) ON DELETE CASCADE,
  PRIMARY KEY (clienteId, etiquetaId));
CREATE TABLE IF NOT EXISTS FAVORITO (
  usuarioId TEXT NOT NULL, clienteId TEXT NOT NULL, PRIMARY KEY (usuarioId, clienteId));
CREATE TABLE IF NOT EXISTS SUSCRIPCION (
  id TEXT PRIMARY KEY, clienteId TEXT NOT NULL UNIQUE REFERENCES CLIENTE(id),
  rango TEXT NOT NULL, precioMensual TEXT NOT NULL, fechaInicio TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'ACTIVA'
    CHECK (estado IN ('PENDIENTE_APROBACION','PENDIENTE_ACTIVACION','ACTIVA','PAUSADA','TERMINADA')),
  descuentoPct TEXT NOT NULL DEFAULT '0', noCobrarProrrateo INTEGER NOT NULL DEFAULT 0,
  motivoPausa TEXT, pausaDesde TEXT, reanudacionPrevista TEXT, creadoEn TEXT);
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
  version INTEGER NOT NULL DEFAULT 1,
  suscripcionId TEXT REFERENCES SUSCRIPCION(id), periodo TEXT,
  facturaOriginalId TEXT REFERENCES FACTURA(id), motivoRectificacion TEXT,
  serie TEXT, secuencial INTEGER,
  estadoEntrega TEXT NOT NULL DEFAULT 'NO_ENVIADA' CHECK (estadoEntrega IN ('NO_ENVIADA','ENVIADA','FALLIDA')),
  pausaSeguimientoHasta TEXT, pausaMotivo TEXT, notas TEXT,
  creadoPorId TEXT, creadoEn TEXT);
CREATE UNIQUE INDEX IF NOT EXISTS ux_factura_susc_periodo
  ON FACTURA(suscripcionId, periodo) WHERE suscripcionId IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS ux_factura_serie_num
  ON FACTURA(serie, secuencial) WHERE serie IS NOT NULL;
CREATE TABLE IF NOT EXISTS LINEA_FACTURA (
  id TEXT PRIMARY KEY, facturaId TEXT NOT NULL REFERENCES FACTURA(id) ON DELETE CASCADE,
  concepto TEXT NOT NULL, cantidad TEXT NOT NULL, precioUnitario TEXT NOT NULL, ivaPct TEXT NOT NULL,
  base TEXT NOT NULL, iva TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS SERIE_FACTURACION (
  serie TEXT PRIMARY KEY, ultimoSecuencial INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS COBRO (
  id TEXT PRIMARY KEY,
  facturaId TEXT REFERENCES FACTURA(id),
  fuente TEXT NOT NULL, eventoExternoId TEXT NOT NULL,
  referenciaExterna TEXT, fechaPago TEXT NOT NULL,
  importe TEXT NOT NULL, moneda TEXT NOT NULL,
  estadoConciliacion TEXT NOT NULL,
  fechaConciliacion TEXT,
  discrepancia TEXT, importeDiferencia TEXT,
  resueltoPorId TEXT, motivoResolucion TEXT, revertidoEn TEXT,
  UNIQUE (fuente, eventoExternoId));
CREATE TABLE IF NOT EXISTS ENVIO (
  id TEXT PRIMARY KEY, facturaId TEXT NOT NULL REFERENCES FACTURA(id), tipo TEXT NOT NULL DEFAULT 'FACTURA',
  canal TEXT NOT NULL, destino TEXT, estado TEXT NOT NULL, esReintento INTEGER NOT NULL DEFAULT 0,
  motivo TEXT, plantillaVersion INTEGER, fecha TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS SOLICITUD_APROBACION (
  id TEXT PRIMARY KEY, tipo TEXT NOT NULL, clienteId TEXT, entidadTipo TEXT, entidadId TEXT,
  motivo TEXT NOT NULL, payload TEXT, solicitanteId TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'PENDIENTE' CHECK (estado IN ('PENDIENTE','APROBADA','RECHAZADA')),
  resueltoPorId TEXT, motivoResolucion TEXT, creadaEn TEXT NOT NULL, resueltaEn TEXT);
CREATE TABLE IF NOT EXISTS INCIDENCIA (
  id TEXT PRIMARY KEY, clienteId TEXT NOT NULL REFERENCES CLIENTE(id), facturaId TEXT REFERENCES FACTURA(id),
  titulo TEXT NOT NULL, descripcion TEXT, estado TEXT NOT NULL DEFAULT 'ABIERTA' CHECK (estado IN ('ABIERTA','CERRADA')),
  resolucion TEXT, creadaPorId TEXT NOT NULL, creadaEn TEXT NOT NULL, cerradaEn TEXT);
CREATE TABLE IF NOT EXISTS COMENTARIO (
  id TEXT PRIMARY KEY, entidadTipo TEXT NOT NULL, entidadId TEXT NOT NULL, autorId TEXT NOT NULL,
  texto TEXT NOT NULL, restringido INTEGER NOT NULL DEFAULT 0, creadoEn TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS ADJUNTO (
  id TEXT PRIMARY KEY, entidadTipo TEXT NOT NULL, entidadId TEXT NOT NULL, nombre TEXT NOT NULL,
  mime TEXT, tamano INTEGER NOT NULL, ruta TEXT NOT NULL, subidoPorId TEXT NOT NULL, creadoEn TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS NOTIFICACION (
  id TEXT PRIMARY KEY, tipo TEXT NOT NULL, titulo TEXT NOT NULL, cuerpo TEXT, requiereAccion INTEGER NOT NULL DEFAULT 0,
  entidadTipo TEXT, entidadId TEXT, creadaEn TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS RECIBE_NOTIFICACION (
  notificacionId TEXT NOT NULL REFERENCES NOTIFICACION(id) ON DELETE CASCADE, usuarioId TEXT NOT NULL,
  leida INTEGER NOT NULL DEFAULT 0, resuelta INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (notificacionId, usuarioId));
CREATE TABLE IF NOT EXISTS CONFIGURACION (
  clave TEXT PRIMARY KEY, valor TEXT NOT NULL, actualizadoEn TEXT, actualizadoPorId TEXT);
CREATE TABLE IF NOT EXISTS PLANTILLA_COMUNICACION (
  id TEXT PRIMARY KEY, codigo TEXT NOT NULL, canal TEXT NOT NULL, idioma TEXT NOT NULL DEFAULT 'es',
  asunto TEXT, cuerpo TEXT NOT NULL, version INTEGER NOT NULL, activa INTEGER NOT NULL DEFAULT 1,
  creadaPorId TEXT, creadaEn TEXT, UNIQUE (codigo, canal, idioma, version));
CREATE TABLE IF NOT EXISTS PERIODO_CIERRE (
  periodo TEXT PRIMARY KEY, tipo TEXT NOT NULL CHECK (tipo IN ('MES','TRIMESTRE')),
  estado TEXT NOT NULL CHECK (estado IN ('CERRADO','REABIERTO')),
  cerradoPorId TEXT, cerradoEn TEXT, reabiertoPorId TEXT, reabiertoEn TEXT, motivoReapertura TEXT);
CREATE TABLE IF NOT EXISTS EJECUCION_PROCESO (
  id TEXT PRIMARY KEY, proceso TEXT NOT NULL, estado TEXT NOT NULL, detalle TEXT, inicio TEXT NOT NULL, fin TEXT);
CREATE TABLE IF NOT EXISTS API_LOG (
  id TEXT PRIMARY KEY, ruta TEXT NOT NULL, estado INTEGER NOT NULL, detalle TEXT, fecha TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS REVISION_TARIFA (
  id TEXT PRIMARY KEY, clienteId TEXT NOT NULL REFERENCES CLIENTE(id), facturacionAnual TEXT NOT NULL,
  fuente TEXT NOT NULL, fechaDato TEXT NOT NULL, rangoActual TEXT, rangoPropuesto TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'PROPUESTA' CHECK (estado IN ('PROPUESTA','APROBADA','RECHAZADA','SIN_CAMBIO')),
  solicitudId TEXT, fechaEfecto TEXT, creadaPorId TEXT, creadaEn TEXT);
CREATE TABLE IF NOT EXISTS AUDITORIA_LOG (
  id TEXT PRIMARY KEY, usuarioId TEXT NOT NULL,
  entidadAfectada TEXT NOT NULL, entidadId TEXT NOT NULL, accion TEXT NOT NULL,
  valoresAnteriores TEXT, valoresNuevos TEXT, fecha TEXT NOT NULL);
CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON AUDITORIA_LOG
  BEGIN SELECT RAISE(ABORT, 'AUDITORIA_LOG es solo de inserción (AD-09)'); END;
CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON AUDITORIA_LOG
  BEGIN SELECT RAISE(ABORT, 'AUDITORIA_LOG es solo de inserción (AD-09)'); END;
"""


def conectar(ruta: str = ":memory:", esquema: bool = True) -> sqlite3.Connection:
    """Conexión en modo manual de transacciones: cada operación decide su BEGIN/COMMIT."""
    con = sqlite3.connect(ruta, isolation_level=None, check_same_thread=False, timeout=15)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    if ruta != ":memory:":
        con.execute("PRAGMA journal_mode = WAL")
    if esquema:
        con.executescript(SCHEMA)
    return con
