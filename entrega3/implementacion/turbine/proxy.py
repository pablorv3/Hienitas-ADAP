"""PD-10 Protection Proxy: única vía de la interfaz y de la API hacia la Facade.

Antes de abrir cualquier transacción de negocio comprueba (1) el rol, (2) la cartera asignada (RB-12) y (3) el
bloqueo por periodo cerrado (RB-08). Política «denegar por defecto»: un método sin regla no se puede llamar.
Los accesos denegados se auditan en su propia transacción (AD-09) y, si esa auditoría fallase, se sigue denegando.
"""
from dataclasses import dataclass
from typing import Callable

from .nucleo import AccesoDenegado, PeriodoCerrado, auditar, hoy, periodo_cerrado, transaccion

ALL = ("OPERATIVO", "ADMIN", "SUPERADMIN")
ADM = ("ADMIN", "SUPERADMIN")
SUP = ("SUPERADMIN",)


@dataclass(frozen=True)
class Regla:
    roles: tuple
    cartera: Callable | None = None     # (facade, args, kwargs) -> cliente_id | None
    periodo: Callable | None = None     # (facade, args, kwargs) -> fecha ISO | None
    sin_usuario: bool = False


def _cli(f, a, k):
    return a[0] if a else k.get("cliente_id") or k.get("cid")


def _cli_opt2(f, a, k):                   # cliente_guardar(datos, cid=None)
    return a[1] if len(a) > 1 else k.get("cid")


def _fac(f, a, k):
    return f.factura(a[0])["clienteId"] if a else f.factura(k["fid"])["clienteId"]


def _fac_guardar(f, a, k):               # factura_guardar(datos, fid=None)
    fid = a[1] if len(a) > 1 else k.get("fid")
    if fid:
        return f.factura(fid)["clienteId"]
    return a[0].get("clienteId") if a else k["datos"].get("clienteId")


def _susc(f, a, k):
    return f._susc(a[0])["clienteId"]


def _inc(f, a, k):
    return f.con.execute("SELECT clienteId FROM INCIDENCIA WHERE id=?", (a[0],)).fetchone()["clienteId"]


def _ent(f, a, k):
    tipo, eid = a[0], a[1]
    if tipo == "CLIENTE":
        return eid
    if tipo == "FACTURA":
        return f.factura(eid)["clienteId"]
    if tipo == "INCIDENCIA":
        r = f.con.execute("SELECT clienteId FROM INCIDENCIA WHERE id=?", (eid,)).fetchone()
        return r["clienteId"] if r else None
    return None


def _adj(f, a, k):
    r = f.con.execute("SELECT entidadTipo, entidadId FROM ADJUNTO WHERE id=?", (a[0],)).fetchone()
    return _ent(f, (r["entidadTipo"], r["entidadId"]), {}) if r else None


def _cobro(f, a, k):
    r = f.con.execute("SELECT f.clienteId FROM COBRO c LEFT JOIN FACTURA f ON f.id=c.facturaId WHERE c.id=?", (a[0],)).fetchone()
    return r["clienteId"] if r else None


def _sim(f, a, k):                        # simular_evento(tipo, factura_id=None, ...)
    fid = a[1] if len(a) > 1 else k.get("factura_id")
    return f.factura(fid)["clienteId"] if fid else None


def _fecha_fac(f, a, k):
    fid = a[0] if a else k.get("fid")
    fa = f.factura(fid)
    return fa["fechaEmision"] or hoy()


def _fecha_fac_guardar(f, a, k):
    fid = a[1] if len(a) > 1 else k.get("fid")
    return (f.factura(fid)["fechaEmision"] or hoy()) if fid else None


REGLAS: dict[str, Regla] = {
    # -- todos los usuarios
    "trabajo_diario": Regla(ALL), "buscar": Regla(ALL), "clientes_listar": Regla(ALL),
    "cliente_ficha": Regla(ALL, _cli), "cliente_guardar": Regla(ALL, _cli_opt2), "cliente_favorito": Regla(ALL, _cli),
    "cliente_baja": Regla(ALL, _cli), "cliente_reactivar": Regla(ALL, _cli),
    "etiquetas": Regla(ALL, sin_usuario=True), "tarifas": Regla(ALL, sin_usuario=True),
    "etiqueta_crear": Regla(ADM), "etiqueta_borrar": Regla(ADM),
    "csv_previsualizar": Regla(ALL), "csv_importar": Regla(ALL),
    "suscripcion_previsualizar": Regla(ALL, _cli), "suscripcion_crear": Regla(ALL, _cli),
    "suscripcion_pausar": Regla(ALL, _susc), "suscripcion_reanudar": Regla(ALL, _susc),
    "facturas_listar": Regla(ALL), "factura_detalle": Regla(ALL, _fac),
    "factura_guardar": Regla(ALL, _fac_guardar, _fecha_fac_guardar), "factura_vista_previa": Regla(ALL, _fac),
    "factura_pdf": Regla(ALL, _fac), "factura_emitir": Regla(ALL, _fac, _fecha_fac), "factura_enviar": Regla(ALL, _fac),
    "corregir_contacto": Regla(ALL, _fac), "factura_rectificar": Regla(ALL, _fac, _fecha_fac),
    "factura_incobrable": Regla(ALL, _fac, _fecha_fac), "factura_pausar_seguimiento": Regla(ALL, _fac),
    "factura_reanudar_seguimiento": Regla(ALL, _fac),
    "aprobaciones_listar": Regla(ALL), "aprobacion_resolver": Regla(ADM),
    "cobros_listar": Regla(ALL), "simular_evento": Regla(ALL, _sim), "cobro_resolver": Regla(ALL, _cobro),
    "cobro_revertir": Regla(ALL, _cobro),
    "incidencias_listar": Regla(ALL), "incidencia_crear": Regla(ALL, lambda f, a, k: a[0]),
    "incidencia_detalle": Regla(ALL, _inc), "incidencia_cerrar": Regla(ALL, _inc),
    "comentarios": Regla(ALL, _ent), "comentario_crear": Regla(ALL, _ent),
    "adjuntos_listar": Regla(ALL, _ent, sin_usuario=True), "adjunto_subir": Regla(ALL, _ent), "adjunto_descargar": Regla(ALL, _adj),
    "notificaciones": Regla(ALL), "notificacion_marcar": Regla(ALL), "notificaciones_leer_todas": Regla(ALL),
    "revisiones": Regla(ALL), "revision_proponer": Regla(ALL, _cli),
    # -- administración
    "metricas": Regla(ADM), "informe_csv": Regla(ADM), "asignaciones": Regla(ADM), "asignar_lote": Regla(ADM),
    "activar_suplentes": Regla(ADM), "cierres": Regla(ADM), "cierre_comprobaciones": Regla(ADM), "periodo_cerrar": Regla(ADM),
    "auditoria": Regla(ADM), "plantillas": Regla(ADM), "plantilla_publicar": Regla(ADM), "plantilla_vista_previa": Regla(ADM),
    "salud": Regla(ADM), "lanzar_proceso": Regla(ADM), "facturacion_mensual": Regla(ADM), "recordatorios_barrido": Regla(ADM),
    # -- sistema
    "periodo_reabrir": Regla(SUP), "usuarios": Regla(SUP), "usuario_guardar": Regla(SUP),
    "configuracion": Regla(SUP), "configuracion_guardar": Regla(SUP),
}


class ServicioFacturacionProxy:
    def __init__(self, facade):
        self._f = facade

    @property
    def facade(self):
        return self._f

    def _denegar(self, u, metodo, motivo, exc=AccesoDenegado, datos=None):
        try:                                   # auditoría propia; si falla, se sigue denegando (falla cerrado)
            with transaccion(self._f.con):
                auditar(self._f.con, u.get("id"), "PROXY", metodo, "ACCESO_DENEGADO", None, {"motivo": motivo, "rol": u.get("rol")})
        except Exception:                      # noqa: BLE001
            pass
        raise exc(motivo, datos)

    def llamar(self, u: dict, metodo: str, *args, **kwargs):
        regla = REGLAS.get(metodo)
        if regla is None:
            self._denegar(u, metodo, "Operación no permitida.")
        if u["rol"] not in regla.roles:
            self._denegar(u, metodo, "Tu rol no permite esta operación.")
        if u["rol"] == "OPERATIVO" and regla.cartera:
            cid = regla.cartera(self._f, args, kwargs)
            if cid is not None:
                c = self._f.con.execute("SELECT responsablePrincipalId p, responsableSuplenteId s FROM CLIENTE WHERE id=?", (cid,)).fetchone()
                if not c or u["id"] not in (c["p"], c["s"]):
                    self._denegar(u, metodo, "No tienes acceso a este elemento: el cliente no está en tu cartera.")
        if regla.periodo:
            fecha = regla.periodo(self._f, args, kwargs)
            if fecha:
                p = periodo_cerrado(self._f.con, fecha)
                if p:
                    self._denegar(u, metodo, f"El periodo {p} está cerrado: no se admiten cambios ordinarios (RB-08).", PeriodoCerrado, {"periodo": p})
        fn = getattr(self._f, metodo)
        return fn(*args, **kwargs) if regla.sin_usuario else fn(u, *args, **kwargs)

    # Acceso externo (UC-30): solo la consulta de deuda, con clave de API ya validada por la capa HTTP.
    def llamar_externo(self, metodo: str, *args):
        if metodo != "deuda_externa":
            raise AccesoDenegado("Operación no disponible para la API externa.")
        return self._f.deuda_externa(*args)
