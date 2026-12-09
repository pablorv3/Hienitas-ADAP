"""Strategy de cálculo de tarifa (IEstrategiaCalculoTarifa, Entrega 3 PD-02).

Importes en Decimal con redondeo half-up a 2 decimales. Un día de alta cuenta como día facturado.
A-16 (prorrateo por días naturales) es una PROPUESTA pendiente de validar con el cliente:
si cambia, solo se sustituye CalculoProrrateoAltaStrategy (ver PatronesDiseno, tabla de impacto).
"""
from abc import ABC, abstractmethod
from calendar import monthrange
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def redondear(x: Decimal) -> Decimal:
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


@dataclass
class Suscripcion:
    precio_base: Decimal
    fecha_alta: date
    descuento_pct: Decimal = Decimal("0")  # excepción comercial (requiere aprobación, UC-16)


class IEstrategiaCalculoTarifa(ABC):
    @abstractmethod
    def calcular(self, s: Suscripcion, fecha: date) -> Decimal: ...


class CalculoEstandarStrategy(IEstrategiaCalculoTarifa):
    def calcular(self, s, fecha):
        return redondear(s.precio_base)


class CalculoProrrateoAltaStrategy(IEstrategiaCalculoTarifa):
    """A-16: primer periodo = precio × días restantes del mes (incluido el de alta) / días del mes."""

    def calcular(self, s, fecha):
        if (fecha.year, fecha.month) != (s.fecha_alta.year, s.fecha_alta.month):
            return redondear(s.precio_base)
        dias_mes = monthrange(fecha.year, fecha.month)[1]
        dias = dias_mes - s.fecha_alta.day + 1
        return redondear(s.precio_base * dias / dias_mes)


class CalculoExcepcionComercialStrategy(IEstrategiaCalculoTarifa):
    """Descuento porcentual aprobado sobre la tarifa que corresponda (decorada)."""

    def __init__(self, base: IEstrategiaCalculoTarifa):
        self.base = base

    def calcular(self, s, fecha):
        importe = self.base.calcular(s, fecha)
        return redondear(importe * (Decimal("100") - s.descuento_pct) / Decimal("100"))


def estrategia_para(s: Suscripcion, fecha: date) -> IEstrategiaCalculoTarifa:
    base = (CalculoProrrateoAltaStrategy()
            if (fecha.year, fecha.month) == (s.fecha_alta.year, s.fecha_alta.month)
            else CalculoEstandarStrategy())
    return CalculoExcepcionComercialStrategy(base) if s.descuento_pct else base
