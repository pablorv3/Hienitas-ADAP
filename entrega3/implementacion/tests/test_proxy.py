"""PD-10 Protection Proxy: denegación por defecto, rol, cartera y periodo cerrado; denegaciones auditadas."""
import sqlite3
import pytest
from turbine.db import conectar
from turbine.nucleo import AccesoDenegado, PeriodoCerrado
from turbine.proxy import REGLAS, ServicioFacturacionProxy
from turbine.seed import sembrar
from turbine.servicio import FacturacionFacade
from turbine.patrones import EventBus

# métodos internos (los llama el sistema o la propia Facade, no el usuario)
INTERNOS = {"ambito", "cliente", "destinatarios_cliente", "deuda_externa", "enriquecer_factura", "evento_externo", "factura", "factura_completa",
            "facturas_emitir_sistema", "lineas", "nombres_usuarios", "registrar_llamada_api", "revisiones_pendientes", "usuario"}


@pytest.fixture
def ctx(tmp_path):
    con = conectar(str(tmp_path / "p.db")); sembrar(con)
    proxy = ServicioFacturacionProxy(FacturacionFacade(con, EventBus()))
    u = lambda email: dict(con.execute("SELECT * FROM USUARIO WHERE email=?", (email,)).fetchone())
    return con, proxy, u


def test_toda_operacion_publica_de_la_facade_esta_en_la_tabla_de_reglas():
    publicas = {n for n in dir(FacturacionFacade) if not n.startswith("_") and callable(getattr(FacturacionFacade, n))}
    assert publicas - set(REGLAS) - INTERNOS == set(), "Operación sin regla: el proxy debe denegar por defecto, no olvidarla"


def test_denegacion_por_defecto_de_metodo_desconocido(ctx):
    con, proxy, u = ctx
    with pytest.raises(AccesoDenegado):
        proxy.llamar(u("marta.admin@turbine.com"), "borrar_todo")


def test_operativo_no_puede_operaciones_de_administracion(ctx):
    con, proxy, u = ctx
    for m in ("auditoria", "usuarios", "configuracion", "periodo_cerrar"):
        with pytest.raises(AccesoDenegado):
            proxy.llamar(u("ana.operativa@turbine.com"), m, *(["2026-Q4"] if m == "periodo_cerrar" else []))


def test_solo_superadmin_reabre_periodo(ctx):
    con, proxy, u = ctx
    with pytest.raises(AccesoDenegado):
        proxy.llamar(u("marta.admin@turbine.com"), "periodo_reabrir", "2026-Q1", "motivo")
    proxy.llamar(u("sergio.super@turbine.com"), "periodo_reabrir", "2026-Q1", "corrección autorizada")


def test_cartera_titular_suplente_y_ajeno(ctx):
    con, proxy, u = ctx
    acme = con.execute("SELECT id FROM CLIENTE WHERE razonSocial LIKE 'Acme%'").fetchone()["id"]
    assert proxy.llamar(u("ana.operativa@turbine.com"), "cliente_ficha", acme)["id"] == acme  # titular
    assert proxy.llamar(u("carla.operativa@turbine.com"), "cliente_ficha", acme)["id"] == acme  # suplente
    with pytest.raises(AccesoDenegado):
        proxy.llamar(u("luis.operativo@turbine.com"), "cliente_ficha", acme)  # ajeno


def test_periodo_cerrado_bloquea_edicion_de_borrador(ctx):
    con, proxy, u = ctx
    f = con.execute("SELECT id FROM FACTURA WHERE estadoDocumento='BORRADOR' AND trimestreCerrado=1").fetchone() or \
        con.execute("SELECT f.id FROM FACTURA f WHERE f.estadoDocumento='BORRADOR' AND f.fechaEmision IS NOT NULL").fetchone()
    assert f, "el seed incluye un borrador dentro de un periodo cerrado"
    with pytest.raises(PeriodoCerrado):
        proxy.llamar(u("ana.operativa@turbine.com"), "factura_guardar", {"lineas": [{"concepto": "x", "cantidad": "1", "precioUnitario": "1", "ivaPct": "21"}]}, f["id"])


def test_denegacion_queda_auditada(ctx):
    con, proxy, u = ctx
    antes = con.execute("SELECT COUNT(*) FROM AUDITORIA_LOG WHERE accion LIKE 'ACCESO_DENEGADO%'").fetchone()[0]
    with pytest.raises(AccesoDenegado):
        proxy.llamar(u("ana.operativa@turbine.com"), "usuarios")
    assert con.execute("SELECT COUNT(*) FROM AUDITORIA_LOG WHERE accion LIKE 'ACCESO_DENEGADO%'").fetchone()[0] == antes + 1


def test_auditoria_es_append_only_ad09(ctx):
    con, _, _ = ctx
    with pytest.raises(sqlite3.DatabaseError):
        con.execute("UPDATE AUDITORIA_LOG SET accion='X'")
    with pytest.raises(sqlite3.DatabaseError):
        con.execute("DELETE FROM AUDITORIA_LOG")
