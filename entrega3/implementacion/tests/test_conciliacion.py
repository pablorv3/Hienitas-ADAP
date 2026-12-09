import sqlite3, threading
from decimal import Decimal as D
import pytest
from turbine.db import conectar
from turbine.conciliacion import *


@pytest.fixture
def con(tmp_path):
    c = conectar(str(tmp_path / "t.db"))
    c.execute("INSERT INTO CLIENTE(id,nif,razonSocial) VALUES ('c1','B12345678','Acme SL')")
    c.execute("INSERT INTO FACTURA(id,clienteId,estadoDocumento,fechaVencimiento,baseImponible,impuestoTotal,total)"
              " VALUES ('f1','c1','EMITIDA','2099-01-31','100.00','21.00','121.00')")
    return c


def ev(eid="evt_1", importe="121.00", factura="f1", moneda="EUR"):
    return EventoPago("STRIPE", eid, factura, D(importe), moneda, "2026-12-01T10:00:00Z")


def n(con, t):
    return con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]


def test_concilia_y_deja_auditoria(con):
    r = ServicioConciliacion(con).procesar(ev())
    assert r.estado == "CONCILIADO"
    assert saldo_pendiente(con, "f1") == 0 and estado_cobro(con, "f1") == "PAGADA"
    assert n(con, "COBRO") == 1 and n(con, "AUDITORIA_LOG") == 1
    assert con.execute("SELECT version FROM FACTURA").fetchone()[0] == 2


def test_evento_duplicado_responde_procesado_sin_duplicar(con):
    s = ServicioConciliacion(con)
    s.procesar(ev("evt_1", "50.00"))
    r = s.procesar(ev("evt_1", "50.00"))
    assert r.estado == "YA_PROCESADO"
    assert n(con, "COBRO") == 1 and n(con, "AUDITORIA_LOG") == 1
    assert saldo_pendiente(con, "f1") == D("71.00")  # el saldo no se descuenta dos veces


def test_fallo_en_escritura_revierte_todo_y_reintento_funciona(con):
    def caida():
        raise RuntimeError("fallo simulado de disco")
    with pytest.raises(ErrorConciliacion):
        ServicioConciliacion(con, antes_de_auditar=caida).procesar(ev())
    assert n(con, "COBRO") == 0 and n(con, "AUDITORIA_LOG") == 0          # nada a medias
    assert con.execute("SELECT version FROM FACTURA").fetchone()[0] == 1
    assert saldo_pendiente(con, "f1") == D("121.00")
    assert ServicioConciliacion(con).procesar(ev()).estado == "CONCILIADO"  # reintento OK
    assert n(con, "COBRO") == 1


def test_uk_en_bd_protege_aunque_falle_la_comprobacion_previa(con):
    ServicioConciliacion(con).procesar(ev())
    s2 = ServicioConciliacion(con)
    real, llamadas = s2._ya_existe, []
    # simula una carrera: la primera comprobación (paso 1) no ve el cobro; el INSERT choca con la UK
    s2._ya_existe = lambda e: None if not llamadas.append(1) and len(llamadas) == 1 else real(e)
    assert s2.procesar(ev()).estado == "YA_PROCESADO"
    assert n(con, "COBRO") == 1 and n(con, "AUDITORIA_LOG") == 1


def test_importe_superior_al_saldo_queda_por_conciliar(con):
    r = ServicioConciliacion(con).procesar(ev(importe="500.00"))
    assert r.estado == "POR_CONCILIAR" and "saldo" in r.motivo
    assert saldo_pendiente(con, "f1") == D("121.00")
    assert con.execute("SELECT version FROM FACTURA").fetchone()[0] == 1


def test_factura_desconocida_o_no_emitida_por_conciliar(con):
    s = ServicioConciliacion(con)
    assert s.procesar(ev("e2", factura=None)).estado == "POR_CONCILIAR"
    con.execute("UPDATE FACTURA SET estadoDocumento='ANULADA'")
    assert s.procesar(ev("e3")).estado == "POR_CONCILIAR"


def test_pago_parcial_y_resto(con):
    s = ServicioConciliacion(con)
    s.procesar(ev("a", "21.00"))
    assert estado_cobro(con, "f1") == "PENDIENTE"
    s.procesar(ev("b", "100.00"))
    assert estado_cobro(con, "f1") == "PAGADA"


def test_auditoria_es_append_only(con):
    ServicioConciliacion(con).procesar(ev())
    with pytest.raises(sqlite3.DatabaseError):
        con.execute("UPDATE AUDITORIA_LOG SET accion='X'")
    with pytest.raises(sqlite3.DatabaseError):
        con.execute("DELETE FROM AUDITORIA_LOG")


def test_entregas_simultaneas_del_mismo_evento(tmp_path):
    ruta = str(tmp_path / "c.db")
    c0 = conectar(ruta)
    c0.execute("INSERT INTO CLIENTE(id,nif,razonSocial) VALUES ('c1','B1','A')")
    c0.execute("INSERT INTO FACTURA(id,clienteId,estadoDocumento,fechaVencimiento,baseImponible,impuestoTotal,total)"
               " VALUES ('f1','c1','EMITIDA','2099-01-31','100','21','121.00')")
    res = []

    def trabajador():
        c = conectar(ruta)
        c.execute("PRAGMA busy_timeout=5000")
        res.append(ServicioConciliacion(c).procesar(ev("evt_x", "121.00")).estado)
    hs = [threading.Thread(target=trabajador) for _ in range(6)]
    [h.start() for h in hs]; [h.join() for h in hs]
    assert sorted(res).count("CONCILIADO") == 1 and res.count("YA_PROCESADO") == 5
    assert n(c0, "COBRO") == 1 and n(c0, "AUDITORIA_LOG") == 1
