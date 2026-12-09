"""Autenticación (UC-01): hash PBKDF2, dominio corporativo (RB-14), bloqueo por intentos, sesiones con caducidad."""
import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

from .nucleo import ErrorNegocio, ahora, auditar, config, nuevo_id, transaccion

DOMINIO = "@turbine.com"


def hash_password(password: str, salt: str | None = None) -> tuple[str, str]:
    salt = salt or secrets.token_hex(8)
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 60_000).hex(), salt


def verificar(password: str, hash_: str, salt: str) -> bool:
    return hmac.compare_digest(hash_password(password, salt)[0], hash_)


class Sesiones:
    """Sesiones en memoria con caducidad por inactividad (NFR-15)."""

    def __init__(self):
        self._s: dict[str, dict] = {}

    def abrir(self, usuario: dict) -> str:
        t = secrets.token_urlsafe(24)
        self._s[t] = {"usuario": usuario, "ultima": datetime.now(timezone.utc)}
        return t

    def obtener(self, token: str, inactividad_min: int):
        s = self._s.get(token)
        if not s:
            return None
        if datetime.now(timezone.utc) - s["ultima"] > timedelta(minutes=inactividad_min):
            del self._s[token]
            return "CADUCADA"
        s["ultima"] = datetime.now(timezone.utc)
        return s["usuario"]

    def cerrar(self, token: str):
        self._s.pop(token, None)

    def caducar(self, token: str):  # utilidad para pruebas
        if token in self._s:
            self._s[token]["ultima"] -= timedelta(days=1)


SESIONES = Sesiones()
ENLACES_RECUPERACION: dict[str, tuple[str, datetime]] = {}


def login(con, email: str, password: str) -> dict:
    email = (email or "").strip().lower()
    if not email.endswith(DOMINIO):
        raise ErrorNegocio("Correo o contraseña incorrectos, o cuenta desactivada.", codigo=401)
    u = con.execute("SELECT * FROM USUARIO WHERE email=?", (email,)).fetchone()
    maxi, bloqueo_min = int(config(con, "intentos_max", "5")), int(config(con, "bloqueo_min", "15"))
    generico = ErrorNegocio("Correo o contraseña incorrectos, o cuenta desactivada.", codigo=401)
    if not u:
        raise generico
    if u["bloqueadoHasta"] and u["bloqueadoHasta"] > ahora():
        resto = max(1, int((datetime.fromisoformat(u["bloqueadoHasta"]) - datetime.now(timezone.utc)).total_seconds() // 60) + 1)
        raise ErrorNegocio(f"Demasiados intentos fallidos. Acceso bloqueado temporalmente: inténtalo de nuevo en {resto} minutos.",
                           {"bloqueo": True, "minutos": resto}, 429)
    if not u["activo"] or not verificar(password or "", u["passwordHash"], u["salt"]):
        with transaccion(con):
            n = u["intentosFallidos"] + 1
            hasta = (datetime.now(timezone.utc) + timedelta(minutes=bloqueo_min)).isoformat(timespec="seconds") if n >= maxi else None
            con.execute("UPDATE USUARIO SET intentosFallidos=?, bloqueadoHasta=? WHERE id=?", (0 if hasta else n, hasta, u["id"]))
            if hasta:
                auditar(con, u["id"], "USUARIO", u["id"], "BLOQUEO_TEMPORAL", None, {"hasta": hasta})
        if hasta:
            raise ErrorNegocio(f"Demasiados intentos fallidos. Acceso bloqueado temporalmente: inténtalo de nuevo en {bloqueo_min} minutos.",
                               {"bloqueo": True, "minutos": bloqueo_min}, 429)
        raise generico
    with transaccion(con):
        con.execute("UPDATE USUARIO SET intentosFallidos=0, bloqueadoHasta=NULL WHERE id=?", (u["id"],))
        auditar(con, u["id"], "USUARIO", u["id"], "LOGIN")
    usuario = {k: u[k] for k in ("id", "email", "nombre", "rol")}
    return {"token": SESIONES.abrir(usuario), "usuario": usuario}


def solicitar_recuperacion(con, email: str) -> dict:
    """Respuesta idéntica exista o no la cuenta. El «correo» se simula devolviendo el enlace solo en modo demo."""
    u = con.execute("SELECT id FROM USUARIO WHERE email=? AND activo=1", ((email or "").lower(),)).fetchone()
    enlace = None
    if u:
        tok = secrets.token_urlsafe(16)
        ENLACES_RECUPERACION[tok] = (u["id"], datetime.now(timezone.utc) + timedelta(minutes=30))
        enlace = tok
    return {"mensaje": "Si la cuenta existe, recibirás un enlace temporal por correo.", "enlaceDemo": enlace}


def restablecer(con, token: str, nueva: str):
    t = ENLACES_RECUPERACION.get(token)
    if not t or t[1] < datetime.now(timezone.utc):
        raise ErrorNegocio("El enlace ha caducado. Solicita otro.", codigo=410)
    if len(nueva or "") < 8:
        raise ErrorNegocio("La contraseña debe tener al menos 8 caracteres.", codigo=422)
    h, s = hash_password(nueva)
    with transaccion(con):
        con.execute("UPDATE USUARIO SET passwordHash=?, salt=?, intentosFallidos=0, bloqueadoHasta=NULL WHERE id=?", (h, s, t[0]))
        auditar(con, t[0], "USUARIO", t[0], "RESTABLECER_PASSWORD")
    del ENLACES_RECUPERACION[token]
