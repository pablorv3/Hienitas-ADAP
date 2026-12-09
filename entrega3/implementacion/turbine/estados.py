"""State del ciclo de vida de Factura (IEstadoFactura, Entrega 3 PD-01).

Implementa las transiciones del diseño E2 que tocan al cobro: BORRADOR → PENDIENTE_APROBACION
→ LISTA_EMITIR → EMITIDA → (ANULADA | RECTIFICADA). Operación no permitida → TransicionInvalida.
"""


class TransicionInvalida(Exception):
    pass


class EstadoFactura:
    nombre = ""
    permitidas: dict = {}

    def aplicar(self, operacion: str) -> str:
        try:
            return self.permitidas[operacion]
        except KeyError:
            raise TransicionInvalida(f"'{operacion}' no es válida en estado {self.nombre}") from None


class _E(EstadoFactura):
    def __init__(self, nombre, permitidas):
        self.nombre, self.permitidas = nombre, permitidas


ESTADOS = {e.nombre: e for e in [
    _E("BORRADOR", {"solicitarAprobacion": "PENDIENTE_APROBACION", "emitir": "EMITIDA"}),
    _E("PENDIENTE_APROBACION", {"aprobar": "LISTA_EMITIR", "devolver": "BORRADOR"}),
    _E("LISTA_EMITIR", {"emitir": "EMITIDA"}),
    _E("EMITIDA", {"anular": "ANULADA", "rectificar": "RECTIFICADA"}),
    _E("ANULADA", {}),
    _E("RECTIFICADA", {}),
]}


def transicionar(estado_actual: str, operacion: str) -> str:
    return ESTADOS[estado_actual].aplicar(operacion)
