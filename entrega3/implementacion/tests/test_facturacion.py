"""Emisión, numeración, rectificativa con aprobación, cobros/webhook, barrido mensual y PDF (UC-11..UC-19)."""
from conftest import cliente_por_nombre, nuevo_borrador


def _emitir(c, fid):
    return c.post(f"/api/facturas/{fid}/emitir")


def _acme(marta): return cliente_por_nombre(marta, "Acme")


def test_numeracion_correlativa_sin_huecos(ana, marta):
    acme = _acme(marta)
    nums = []
    for imp in ("100.00", "200.00", "300.00"):
        b = nuevo_borrador(ana, acme["id"], imp)
        r = _emitir(ana, b["id"])
        assert r.status_code == 200, r.text
        nums.append(ana.get(f"/api/facturas/{b['id']}").json())
    seq = [f["secuencial"] for f in nums]
    assert seq == list(range(seq[0], seq[0] + 3))
    assert all(f["numero"] and f["estadoDocumento"] == "EMITIDA" for f in nums)
    assert marta.get("/api/salud").json()["comprobaciones"][2]["valor"] == 0  # «Huecos en la numeración»


def test_doble_emision_es_409_y_no_consume_numero(ana, marta):
    b = nuevo_borrador(ana, _acme(marta)["id"])
    assert _emitir(ana, b["id"]).status_code == 200
    n1 = ana.get(f"/api/facturas/{b['id']}").json()["numero"]
    assert _emitir(ana, b["id"]).status_code == 409
    assert ana.get(f"/api/facturas/{b['id']}").json()["numero"] == n1


def test_factura_emitida_no_se_edita(ana, marta):
    b = nuevo_borrador(ana, _acme(marta)["id"])
    _emitir(ana, b["id"])
    r = ana.put(f"/api/facturas/{b['id']}", {"lineas": [{"concepto": "x", "cantidad": "1", "precioUnitario": "1", "ivaPct": "21"}]})
    assert r.status_code == 409


def test_concurrencia_optimista_ad10(ana, marta):
    b = nuevo_borrador(ana, _acme(marta)["id"])
    lin = [{"concepto": "Ajuste", "cantidad": "1", "precioUnitario": "50.00", "ivaPct": "21"}]
    assert ana.put(f"/api/facturas/{b['id']}", {"lineas": lin, "version": b["version"]}).status_code == 200
    viejo = ana.put(f"/api/facturas/{b['id']}", {"lineas": lin, "version": b["version"]})  # versión ya obsoleta
    assert viejo.status_code == 409


def test_importes_con_iva_decimal_exacto(ana, marta):
    r = ana.post("/api/facturas", {"clienteId": _acme(marta)["id"], "lineas": [{"concepto": "A", "cantidad": "3", "precioUnitario": "33.33", "ivaPct": "21"}]}).json()
    assert (r["baseImponible"], r["impuestoTotal"], r["total"]) == ("99.99", "21.00", "120.99")


def test_datos_fiscales_incompletos_bloquean_emision(ana, marta):
    pixel = cliente_por_nombre(marta, "Pixel")
    b = nuevo_borrador(ana, pixel["id"]) if ana.get(f"/api/clientes/{pixel['id']}").status_code == 200 else None
    if b is None:  # Pixel pertenece a otra cartera: lo prepara el administrador
        b = nuevo_borrador(marta, pixel["id"])
        ana = marta
    vp = ana.get(f"/api/facturas/{b['id']}/vista-previa").json()
    assert vp["puedeEmitir"] is False and vp["bloqueos"]
    assert _emitir(ana, b["id"]).status_code in (409, 422)


def test_rectificativa_requiere_aprobacion_y_no_hay_autoaprobacion(ana, marta):
    acme = _acme(marta)
    b = nuevo_borrador(ana, acme["id"], "500.00")
    _emitir(ana, b["id"])
    fid = b["id"]
    orig = ana.get(f"/api/facturas/{fid}").json()
    sol = ana.post(f"/api/facturas/{fid}/rectificar", {"motivo": "Error en el concepto"})
    assert sol.status_code == 200, sol.text
    pend = [s for s in marta.get("/api/aprobaciones").json() if s["entidadId"] == fid and s["estado"] == "PENDIENTE"]
    assert len(pend) == 1
    assert ana.post(f"/api/aprobaciones/{pend[0]['id']}/resolver", {"decision": "APROBADA"}).status_code == 403  # un operativo no resuelve
    assert marta.post(f"/api/aprobaciones/{pend[0]['id']}/resolver", {"decision": "APROBADA", "motivo": "ok"}).status_code == 200
    det = ana.get(f"/api/facturas/{fid}").json()
    assert det["estadoDocumento"] == "RECTIFICADA" and len(det["rectificativas"]) == 1
    rect = ana.get(f"/api/facturas/{det['rectificativas'][0]['id']}").json()
    assert rect["tipo"] == "RECTIFICATIVA" and float(rect["total"]) == -float(orig["total"]) and rect["numero"]


def test_admin_no_aprueba_su_propia_solicitud(marta):
    acme = _acme(marta)
    b = nuevo_borrador(marta, acme["id"])
    marta.post(f"/api/facturas/{b['id']}/emitir")
    marta.post(f"/api/facturas/{b['id']}/rectificar", {"motivo": "Prueba"})
    s = next(x for x in marta.get("/api/aprobaciones").json() if x["entidadId"] == b["id"])
    r = marta.post(f"/api/aprobaciones/{s['id']}/resolver", {"decision": "APROBADA"})
    assert r.status_code in (403, 409)


def test_rechazo_exige_motivo(marta):
    s = marta.get("/api/aprobaciones").json()[0]
    assert marta.post(f"/api/aprobaciones/{s['id']}/resolver", {"decision": "RECHAZADA", "motivo": ""}).status_code in (409, 422)
    assert marta.post(f"/api/aprobaciones/{s['id']}/resolver", {"decision": "RECHAZADA", "motivo": "No procede"}).status_code == 200


# ------------------------------------------------------------------ cierre de periodos (UC-27 / RB-08)
def test_periodo_cerrado_423_en_el_borrador_del_seed(ana, marta):
    cerrados = marta.get("/api/cierres").json()
    assert any(c["estado"] == "CERRADO" for c in cerrados)
    acme = _acme(marta)
    borr = [f for f in ana.get(f"/api/facturas?clienteId={acme['id']}&estado=BORRADOR").json()["items"] if (f["fechaEmision"] or "9999") < "2026-04-01"]
    assert borr
    r = ana.put(f"/api/facturas/{borr[0]['id']}", {"lineas": [{"concepto": "x", "cantidad": "1", "precioUnitario": "1", "ivaPct": "21"}]})
    assert r.status_code == 423


def test_no_se_puede_cerrar_con_pendientes_y_si_sin_ellos(marta, sergio):
    comp = marta.get("/api/cierres/2026-Q4/comprobaciones").json()
    assert comp["puedeCerrar"] is False
    assert marta.post("/api/cierres/2026-Q4/cerrar").status_code in (409, 422)
    assert marta.get("/api/cierres/2025-Q1/comprobaciones").json()["puedeCerrar"] is True
    assert marta.post("/api/cierres/2025-Q1/cerrar").status_code == 200
    assert marta.post("/api/cierres/2025-Q1/reabrir", {"motivo": "x"}).status_code == 403  # solo superadmin
    assert sergio.post("/api/cierres/2025-Q1/reabrir", {"motivo": "Corrección autorizada"}).status_code == 200
    acciones = [a["accion"] for a in marta.get("/api/auditoria?entidad=PERIODO_CIERRE").json()["items"]]
    assert any("CERRAR" in a for a in acciones) and any("REABRIR" in a for a in acciones)


# ------------------------------------------------------------------ cobros y conciliación (UC-17)
def _evento(factura_id, importe_cent, eid):
    return {"id": eid, "type": "payment_intent.succeeded", "data": {"object": {"id": "pi_" + eid, "amount": importe_cent, "currency": "eur", "metadata": {"factura_id": factura_id}}}}


def _fac_pendiente(marta, nombre="Acme"):
    return next(f for f in marta.get(f"/api/facturas?estado=EMITIDA&q={nombre}").json()["items"] if f["tipo"] != "RECTIFICATIVA" and f["saldo"] and float(f["saldo"]) > 0)


def test_webhook_exige_secreto(tc, marta):
    f = _fac_pendiente(marta)
    r = tc.post("/api/webhooks/stripe", json=_evento(f["id"], 100, "evt_x1"))
    assert r.status_code == 401


def test_webhook_idempotente_por_evento_externo(tc, marta):
    f = _fac_pendiente(marta)
    cent = int(round(float(f["saldo"]) * 100))
    h = {"X-Webhook-Secret": "whsec_demo"}
    a = tc.post("/api/webhooks/stripe", headers=h, json=_evento(f["id"], cent, "evt_dup_1"))
    b = tc.post("/api/webhooks/stripe", headers=h, json=_evento(f["id"], cent, "evt_dup_1"))
    assert a.status_code == 200 and b.status_code == 200
    cobros = [c for c in marta.get("/api/cobros").json()["items"] if c["eventoExternoId"] == "evt_dup_1"]
    assert len(cobros) == 1
    assert float(marta.get(f"/api/facturas/{f['id']}").json()["saldo"]) == 0.0


def test_pago_parcial_y_sobrante_quedan_marcados(marta):
    f = _fac_pendiente(marta)
    p = marta.post("/api/cobros/simular", {"tipo": "PARCIAL", "facturaId": f["id"]}).json()
    assert p["discrepancia"] == "FALTANTE"
    s = marta.post("/api/cobros/simular", {"tipo": "SOBRANTE", "facturaId": f["id"]}).json()
    assert s["estado"] == "POR_CONCILIAR" and s["discrepancia"] == "SOBRANTE"


def test_resolver_manual_y_revertir_con_auditoria(marta):
    por = next(c for c in marta.get("/api/cobros?estado=POR_CONCILIAR").json()["items"] if c["candidatas"])
    cand = por["candidatas"][0]
    assert marta.post(f"/api/cobros/{por['id']}/resolver", {"facturaId": cand["id"], "motivo": "Confirmado con el cliente"}).status_code == 200
    assert marta.post(f"/api/cobros/{por['id']}/revertir", {"motivo": "Error de asociación"}).status_code == 200
    estado = next(c for c in marta.get("/api/cobros").json()["items"] if c["id"] == por["id"])["estadoConciliacion"]
    assert estado in ("REVERTIDO", "POR_CONCILIAR")
    assert any(a["accion"].startswith("REVERTIR") for a in marta.get("/api/auditoria?entidad=COBRO").json()["items"])


def test_rebote_marca_entrega_fallida_y_notifica(marta):
    f = _fac_pendiente(marta, "Acme")
    r = marta.post("/api/cobros/simular", {"tipo": "REBOTE", "facturaId": f["id"]})
    assert r.status_code == 200
    assert marta.get(f"/api/facturas/{f['id']}").json()["estadoEntrega"] == "FALLIDA"


def test_envio_a_correo_con_rebote_simulado_y_correccion(marta):
    green = cliente_por_nombre(marta, "Green")
    fac = next(f for f in marta.get(f"/api/facturas?clienteId={green['id']}").json()["items"] if f["estadoEntrega"] == "FALLIDA")
    assert marta.post(f"/api/facturas/{fac['id']}/corregir-contacto", {"email": "contabilidad@green-energy.es"}).status_code == 200
    assert marta.get(f"/api/facturas/{fac['id']}").json()["estadoEntrega"] == "ENVIADA"


# ------------------------------------------------------------------ barridos
def test_barrido_mensual_es_idempotente(marta):
    a = marta.post("/api/procesos/facturacion_mensual").json()
    b = marta.post("/api/procesos/facturacion_mensual").json()
    assert len(a["emitidas"]) + len(a["borradores"]) > 0
    assert b["emitidas"] == [] and b["borradores"] == []


def test_recordatorios_a_3_y_5_dias(marta):
    r = marta.post("/api/procesos/recordatorios").json()
    assert {e["nivel"] for e in r["enviados"]} <= {1, 2}


# ------------------------------------------------------------------ PDF (PD-07 Decorator)
def test_pdf_borrador_y_definitivo(ana, marta):
    b = nuevo_borrador(ana, _acme(marta)["id"])
    borr = ana.get(f"/api/facturas/{b['id']}/pdf")
    assert borr.status_code == 200 and borr.headers["content-type"] == "application/pdf" and borr.content.startswith(b"%PDF")
    _emitir(ana, b["id"])
    defi = ana.get(f"/api/facturas/{b['id']}/pdf")
    assert defi.content.startswith(b"%PDF") and defi.content != borr.content
    assert ana.get(f"/api/facturas/{b['id']}").json()["numero"].replace("/", "-") in defi.headers["content-disposition"]


def test_decorators_pdf_marca_agua_solo_en_borrador_y_numeracion_solo_en_definitivo():
    from fpdf import FPDF
    from turbine.patrones import DocumentoFactura, MarcaAguaBorradorDecorator, NumeracionDefinitivaDecorator, construir_pdf

    class Espia(FPDF):
        textos = []
        def text(self, x, y, text=""): self.textos.append(text); super().text(x, y, text)
        def cell(self, *a, **k):
            if len(a) > 2 and isinstance(a[2], str): self.textos.append(a[2])
            elif k.get("text"): self.textos.append(k["text"])
            return super().cell(*a, **k)

    f = {"estadoDocumento": "BORRADOR", "tipo": "PUNTUAL", "numero": None, "fechaEmision": None, "fechaVencimiento": "2027-01-01", "moneda": "EUR",
         "cliente": {"razonSocial": "X", "nif": "B1"}, "lineas": [], "baseImponible": "0.00", "impuestoTotal": "0.00", "total": "0.00"}
    a = Espia(); Espia.textos = []; MarcaAguaBorradorDecorator(DocumentoFactura()).render(a, f)
    assert "BORRADOR" in Espia.textos
    b = Espia(); Espia.textos = []; NumeracionDefinitivaDecorator(DocumentoFactura()).render(b, {**f, "estadoDocumento": "EMITIDA", "numero": "FAC-2026-0001", "fechaEmision": "2026-12-01"})
    assert "BORRADOR" not in Espia.textos and any("FAC-2026-0001" in t for t in Espia.textos)
    assert construir_pdf(f).startswith(b"%PDF")
