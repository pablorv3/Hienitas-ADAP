import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))


# ------------------------------------------------------------------ fixtures de la API (prototipo completo)
import os
import pytest as _pytest


class Cliente:
    """Envoltorio del TestClient con sesión de un usuario demo."""
    def __init__(self, tc, email=None, password="Turbine2026!"):
        self.tc = tc
        self.h = {}
        if email:
            r = tc.post("/api/auth/login", json={"email": email, "password": password})
            assert r.status_code == 200, r.text
            self.h = {"Authorization": "Bearer " + r.json()["token"]}
            self.token = r.json()["token"]
            self.usuario = r.json()["usuario"]

    def get(self, p, **k): return self.tc.get(p, headers=self.h, **k)
    def post(self, p, json=None, **k): return self.tc.post(p, headers=self.h, json=json if json is not None else {}, **k) if "files" not in k and "data" not in k else self.tc.post(p, headers=self.h, **k)
    def put(self, p, json=None): return self.tc.put(p, headers=self.h, json=json or {})


@_pytest.fixture
def app_api(tmp_path, monkeypatch):
    monkeypatch.setenv("TURBINE_DATA", str(tmp_path))
    from fastapi.testclient import TestClient
    from turbine.api import crear_app
    return crear_app(str(tmp_path / "turbine.db"))


@_pytest.fixture
def tc(app_api):
    from fastapi.testclient import TestClient
    return TestClient(app_api)


@_pytest.fixture
def ana(tc): return Cliente(tc, "ana.operativa@turbine.com")
@_pytest.fixture
def luis(tc): return Cliente(tc, "luis.operativo@turbine.com")
@_pytest.fixture
def marta(tc): return Cliente(tc, "marta.admin@turbine.com")
@_pytest.fixture
def sergio(tc): return Cliente(tc, "sergio.super@turbine.com")
@_pytest.fixture
def anon(tc): return Cliente(tc)


def cliente_por_nombre(c, texto):
    return next(x for x in c.get("/api/clientes?q=" + texto).json()["items"])


def nuevo_borrador(c, cliente_id, importe="100.00"):
    r = c.post("/api/facturas", {"clienteId": cliente_id, "lineas": [{"concepto": "Servicio puntual", "cantidad": "1", "precioUnitario": importe, "ivaPct": "21"}]})
    assert r.status_code == 201, r.text
    return r.json()
