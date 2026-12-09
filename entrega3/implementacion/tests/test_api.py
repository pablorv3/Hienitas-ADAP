"""Acceso, roles, ámbito por cartera y endpoints principales (UI-01, UI-02, UI-03, UI-05..UI-07, UI-12, UI-13)."""
from conftest import Cliente, cliente_por_nombre


def test_login_correcto_devuelve_rol(tc):
    r = tc.post("/api/auth/login", json={"email": "marta.admin@turbine.com", "password": "Turbine2026!"})
    assert r.status_code == 200 and r.json()["usuario"]["rol"] == "ADMIN"


def test_login_rechaza_dominio_no_corporativo_sin_revelar_que_dato_falla(tc):
    a = tc.post("/api/auth/login", json={"email": "alguien@gmail.com", "password": "Turbine2026!"})
    b = tc.post("/api/auth/login", json={"email": "ana.operativa@turbine.com", "password": "mala"})
    assert a.status_code in (401, 403) and b.status_code in (401, 403)
    assert a.json()["error"] == b.json()["error"]


def test_bloqueo_tras_intentos_fallidos(tc):
    for _ in range(5):
        tc.post("/api/auth/login", json={"email": "luis.operativo@turbine.com", "password": "x"})
    r = tc.post("/api/auth/login", json={"email": "luis.operativo@turbine.com", "password": "Turbine2026!"})
    assert r.status_code in (401, 423, 429)


def test_sin_token_401_y_sesion_caducada(tc, ana):
    assert tc.get("/api/clientes").status_code == 401
    from turbine import seguridad
    seguridad.SESIONES.caducar(ana.token)
    r = ana.get("/api/clientes")
    assert r.status_code == 401 and r.json()["datos"]["sesionCaducada"] is True


def test_roles_operativo_no_accede_a_administracion(ana):
    for ruta in ("/api/auditoria", "/api/usuarios", "/api/configuracion", "/api/informes/metricas", "/api/asignaciones", "/api/cierres"):
        assert ana.get(ruta).status_code == 403, ruta


def test_admin_no_ve_usuarios_ni_configuracion_pero_si_auditoria(marta):
    assert marta.get("/api/auditoria").status_code == 200
    assert marta.get("/api/usuarios").status_code == 403
    assert marta.get("/api/configuracion").status_code == 403


def test_superadmin_ve_usuarios_y_configuracion(sergio):
    assert sergio.get("/api/usuarios").status_code == 200
    assert sergio.get("/api/configuracion").status_code == 200


def test_ambito_por_cartera_rb12(ana, luis, marta):
    acme = cliente_por_nombre(marta, "Acme")
    assert ana.get(f"/api/clientes/{acme['id']}").status_code == 200  # titular
    assert luis.get(f"/api/clientes/{acme['id']}").status_code == 403  # ni titular ni suplente
    nombres_luis = {c["razonSocial"] for c in luis.get("/api/clientes").json()["items"]}
    assert "Acme Robotics S.L." not in nombres_luis
    assert len(marta.get("/api/clientes").json()["items"]) == 6  # el admin ve todo


def test_operativo_no_ve_facturas_de_otra_cartera(ana, luis, marta):
    acme = cliente_por_nombre(marta, "Acme")
    fid = next(f["id"] for f in marta.get(f"/api/facturas?clienteId={acme['id']}").json()["items"])
    assert luis.get(f"/api/facturas/{fid}").status_code == 403
    assert luis.get(f"/api/facturas/{fid}/pdf").status_code == 403


def test_trabajo_diario_tiene_bloques_y_solo_lo_permitido(ana, marta):
    d = ana.get("/api/trabajo-diario").json()
    assert set(d["contadores"]) >= {"vencidas", "porConciliar", "aprobaciones", "borradores"}
    assert d["contadores"]["vencidas"] <= marta.get("/api/trabajo-diario").json()["contadores"]["vencidas"]


def test_alta_cliente_valida_nif_y_rechaza_duplicado(ana):
    mal = ana.post("/api/clientes", {"nif": "123", "razonSocial": "X", "pais": "ES"})
    assert mal.status_code == 422 and "nif" in mal.json()["datos"]["campos"]
    ok = {"nif": "B87654321", "razonSocial": "Nueva SL", "pais": "ES", "domicilio": "Calle 1, Málaga", "emailFacturacion": "f@nueva.es"}
    assert ana.post("/api/clientes", ok).status_code == 201
    dup = ana.post("/api/clientes", ok)
    assert dup.status_code == 409 and dup.json()["datos"]["duplicadoId"]


def test_baja_mantiene_deuda_rb09(ana, marta):
    d = cliente_por_nombre(marta, "Delta")
    ficha = ana.get(f"/api/clientes/{d['id']}").json()
    assert ficha["estado"] == "BAJA_SOLICITADA" and float(ficha["deuda"]) > 0


def test_csv_previsualiza_duplicados_y_no_guarda_nada(ana, marta):
    csv = "nif,razonSocial,email\nB99999999,Nuevo SL,a@b.es\nB12345678,Duplicado,x@y.es\n"
    r = ana.tc.post("/api/clientes/importar/previsualizar", headers=ana.h, files={"archivo": ("c.csv", csv.encode(), "text/csv")})
    assert r.status_code == 200
    estados = [f["estado"] for f in r.json()["filas"]]
    assert "DUPLICADO" in estados and r.json()["resumen"]["DUPLICADO"] == 1
    assert marta.get("/api/clientes?q=Nuevo").json()["total"] == 0


def test_csv_rechaza_extension_no_csv(ana):
    r = ana.tc.post("/api/clientes/importar/previsualizar", headers=ana.h, files={"archivo": ("c.txt", b"nif\n1", "text/plain")})
    assert r.status_code == 415


def test_suscripcion_preview_a16_validada(marta):
    pixel = cliente_por_nombre(marta, "Quantum")
    r = marta.post("/api/suscripciones/previsualizar", {"clienteId": pixel["id"], "fechaInicio": "2026-12-22", "rango": "R2"})
    assert r.status_code == 200
    j = r.json()
    assert j["importePrimerPeriodo"] == "287.10" and j["diasFacturados"] == 10 and j["diasMes"] == 31
    assert j["primeraMensualidadCompleta"] == "2027-01-01"


def test_una_suscripcion_por_cliente_k02(ana, marta):
    acme = cliente_por_nombre(marta, "Acme")  # ya tiene suscripción
    r = ana.post("/api/suscripciones", {"clienteId": acme["id"], "fechaInicio": "2026-12-22", "rango": "R1"})
    assert r.status_code in (409, 422)


def test_descuento_sobre_umbral_requiere_aprobacion(marta):
    q = cliente_por_nombre(marta, "Quantum")
    p = marta.post("/api/suscripciones/previsualizar", {"clienteId": q["id"], "fechaInicio": "2026-12-22", "rango": "R2", "descuentoPct": "25"}).json()
    assert p["requiereAprobacion"] is True and p["estrategia"] == "CalculoExcepcionComercialStrategy"


def test_notificaciones_y_marcar_leida(ana):
    n = ana.get("/api/notificaciones").json()["items"]
    assert n
    assert ana.post(f"/api/notificaciones/{n[0]['id']}/leida").status_code == 200
    assert ana.post("/api/notificaciones/leer-todas").status_code == 200
    assert all(x["leida"] for x in ana.get("/api/notificaciones").json()["items"])


def test_comentarios_restringidos_solo_admin_y_autor(ana, luis, marta):
    inc = ana.get("/api/incidencias").json()[0]
    r = ana.post("/api/comentarios", {"entidadTipo": "INCIDENCIA", "entidadId": inc["id"], "texto": "Nota interna @marta.admin", "restringido": True})
    assert r.status_code == 201
    textos_marta = [c["texto"] for c in marta.get(f"/api/comentarios?entidadTipo=INCIDENCIA&entidadId={inc['id']}").json()]
    assert any("Nota interna" in t for t in textos_marta)


def test_adjunto_bloquea_extension_peligrosa_y_permite_txt(ana):
    inc = ana.get("/api/incidencias").json()[0]
    base = {"entidadTipo": "INCIDENCIA", "entidadId": inc["id"]}
    mal = ana.tc.post("/api/adjuntos", headers=ana.h, data=base, files={"archivo": ("virus.exe", b"MZ", "application/octet-stream")})
    assert mal.status_code in (415, 422)
    ok = ana.tc.post("/api/adjuntos", headers=ana.h, data=base, files={"archivo": ("nota.txt", b"hola", "text/plain")})
    assert ok.status_code == 201
    aid = ok.json()["id"]
    d = ana.get(f"/api/adjuntos/{aid}/descargar")
    assert d.status_code == 200 and d.content == b"hola"


def test_api_externa_deuda_requiere_clave(tc):
    assert tc.get("/api/externa/deuda/B12345678").status_code == 401
    r = tc.get("/api/externa/deuda/B12345678", headers={"X-API-Key": "demo-api-key"})
    assert r.status_code == 200 and float(r.json()["deudaTotal"]) > 0
    assert tc.get("/api/externa/deuda/ZZZ", headers={"X-API-Key": "demo-api-key"}).status_code == 404


def test_estaticos_y_ui_servidos(tc):
    assert tc.get("/").status_code == 200 and "Turbine" in tc.get("/").text
    assert tc.get("/js/shell.js").status_code == 200
