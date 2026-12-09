import pytest
from turbine.estados import transicionar, TransicionInvalida


def test_camino_con_aprobacion():
    e = transicionar("BORRADOR", "solicitarAprobacion")
    e = transicionar(e, "aprobar")
    assert transicionar(e, "emitir") == "EMITIDA"


@pytest.mark.parametrize("est,op", [("EMITIDA", "emitir"), ("ANULADA", "rectificar"),
                                     ("BORRADOR", "anular"), ("PENDIENTE_APROBACION", "emitir")])
def test_transiciones_invalidas(est, op):
    with pytest.raises(TransicionInvalida):
        transicionar(est, op)
