from datetime import date
from decimal import Decimal as D
from turbine.tarifas import *


def sus(**k):
    return Suscripcion(D("890"), date(2026, 3, 22), **k)


def test_estandar():
    assert CalculoEstandarStrategy().calcular(sus(), date(2026, 4, 1)) == D("890.00")


def test_prorrateo_a16_caso_del_enunciado():
    # Alta el día 22 de marzo (31 días): 10 días facturados -> 890 × 10 / 31 = 287,10 (A-16)
    assert CalculoProrrateoAltaStrategy().calcular(sus(), date(2026, 3, 22)) == D("287.10")


def test_prorrateo_alta_dia_1_es_mes_completo():
    s = Suscripcion(D("890"), date(2026, 3, 1))
    assert CalculoProrrateoAltaStrategy().calcular(s, date(2026, 3, 1)) == D("890.00")


def test_mes_siguiente_sin_prorrateo():
    assert estrategia_para(sus(), date(2026, 4, 1)).calcular(sus(), date(2026, 4, 1)) == D("890.00")


def test_excepcion_comercial_sobre_prorrateo():
    s = sus(descuento_pct=D("10"))
    e = estrategia_para(s, date(2026, 3, 22))
    assert e.calcular(s, date(2026, 3, 22)) == D("258.39")  # 287,10 × 0,90 = 258,39
