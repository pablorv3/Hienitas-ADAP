"""API REST (FastAPI) + servidor de la interfaz web estática. Toda operación pasa por el Protection Proxy (PD-10)."""
import json
import os
from pathlib import Path

from fastapi import Body, Depends, FastAPI, File, Form, Header, Query, Request, UploadFile
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles

from . import seguridad
from .db import conectar
from .nucleo import ErrorNegocio, config, hoy
from .patrones import EventBus
from .proxy import ServicioFacturacionProxy
from .seed import PASSWORD_DEMO, USUARIOS_DEMO, sembrar
from .servicio import FacturacionFacade

RAIZ = Path(__file__).resolve().parents[1]
BUS = EventBus()
MODO_DEMO = os.environ.get("TURBINE_DEMO", "1") == "1"


def crear_app(ruta_db: str | None = None) -> FastAPI:
    ruta = ruta_db or os.environ.get("TURBINE_DB", str(RAIZ / "turbine.db"))
    con0 = conectar(ruta)
    sembrar(con0)
    con0.close()
    app = FastAPI(title="Turbine · prototipo de facturación y cobros", version="1.0")
    app.state.ruta = ruta

    @app.exception_handler(ErrorNegocio)
    async def _error(_, e: ErrorNegocio):
        return JSONResponse(status_code=e.codigo, content={"error": str(e), "datos": e.datos})

    def contexto(request: Request, authorization: str | None = Header(default=None)):
        con = conectar(app.state.ruta, esquema=False)
        request.state.con = con
        token = (authorization or "").removeprefix("Bearer ").strip()
        u = seguridad.SESIONES.obtener(token, int(config(con, "inactividad_min", "30"))) if token else None
        if u is None or u == "CADUCADA":
            con.close()
            raise ErrorNegocio("Sesión caducada por inactividad. Vuelve a acceder." if u == "CADUCADA" else "Debes iniciar sesión.",
                               {"sesionCaducada": u == "CADUCADA"}, 401)
        facade = FacturacionFacade(con, BUS)
        try:
            yield type("Ctx", (), {"u": u, "proxy": ServicioFacturacionProxy(facade), "con": con, "facade": facade,
                                   "__call__": lambda self, m, *a, **k: self.proxy.llamar(self.u, m, *a, **k)})()
        finally:
            con.close()

    C = Depends(contexto)

    # ------------------------------------------------------------------ acceso (UI-01)
    @app.get("/api/auth/demo")
    def demo():
        if not MODO_DEMO:
            return {"demo": False, "usuarios": []}
        return {"demo": True, "password": PASSWORD_DEMO, "usuarios": [{"email": e, "nombre": n, "rol": r} for e, n, r in USUARIOS_DEMO]}

    @app.post("/api/auth/login")
    def login(d: dict = Body(...)):
        con = conectar(app.state.ruta, esquema=False)
        try:
            return seguridad.login(con, d.get("email"), d.get("password"))
        finally:
            con.close()

    @app.post("/api/auth/logout")
    def logout(authorization: str | None = Header(default=None)):
        seguridad.SESIONES.cerrar((authorization or "").removeprefix("Bearer ").strip())
        return {"ok": True}

    @app.get("/api/auth/yo")
    def yo(c=C):
        return {"usuario": c.u}

    @app.post("/api/auth/recuperar")
    def recuperar(d: dict = Body(...)):
        con = conectar(app.state.ruta, esquema=False)
        try:
            r = seguridad.solicitar_recuperacion(con, d.get("email"))
            if not MODO_DEMO:
                r.pop("enlaceDemo", None)
            return r
        finally:
            con.close()

    @app.post("/api/auth/restablecer")
    def restablecer(d: dict = Body(...)):
        con = conectar(app.state.ruta, esquema=False)
        try:
            seguridad.restablecer(con, d.get("token"), d.get("password"))
            return {"ok": True}
        finally:
            con.close()

    # ------------------------------------------------------------------ consultas generales
    @app.get("/api/trabajo-diario")
    def trabajo(c=C):
        return c("trabajo_diario")

    @app.get("/api/buscar")
    def buscar(q: str = "", c=C):
        return c("buscar", q)

    @app.get("/api/tarifas")
    def tarifas(c=C):
        return c("tarifas")

    # ------------------------------------------------------------------ clientes
    @app.get("/api/clientes")
    def clientes(q: str | None = None, estado: str | None = None, etiqueta: str | None = None, pagina: int = 1,
                 favoritos: bool = False, c=C):
        return c("clientes_listar", q, estado, etiqueta, pagina, 10, favoritos)

    @app.post("/api/clientes", status_code=201)
    def cliente_crear(d: dict = Body(...), borrador: bool = False, c=C):
        return c("cliente_guardar", d, None, borrador)

    @app.post("/api/clientes/importar/previsualizar")
    async def csv_prev(archivo: UploadFile = File(...), mapeo: str | None = Form(default=None), c=C):
        datos = await archivo.read()
        try:
            texto = datos.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ErrorNegocio("Codificación no válida: guarda el CSV como UTF-8.", codigo=415)
        if not (archivo.filename or "").lower().endswith(".csv"):
            raise ErrorNegocio("El fichero debe tener extensión .csv.", codigo=415)
        m = json.loads(mapeo) if mapeo else None
        return c("csv_previsualizar", texto, m)

    @app.post("/api/clientes/importar/confirmar")
    def csv_conf(d: dict = Body(...), c=C):
        return c("csv_importar", d["filas"], d.get("soloValidas", True))

    @app.get("/api/clientes/{cid}")
    def cliente_ficha(cid: str, c=C):
        return c("cliente_ficha", cid)

    @app.put("/api/clientes/{cid}")
    def cliente_editar(cid: str, d: dict = Body(...), c=C):
        return c("cliente_guardar", d, cid)

    @app.post("/api/clientes/{cid}/favorito")
    def cliente_fav(cid: str, c=C):
        return c("cliente_favorito", cid)

    @app.post("/api/clientes/{cid}/baja")
    def cliente_baja(cid: str, d: dict = Body(default={}), c=C):
        return c("cliente_baja", cid, d.get("fechaEfectiva"), d.get("motivo", ""))

    @app.post("/api/clientes/{cid}/reactivar")
    def cliente_reactivar(cid: str, c=C):
        return c("cliente_reactivar", cid)

    @app.get("/api/etiquetas")
    def etiquetas(c=C):
        return c("etiquetas")

    @app.post("/api/etiquetas", status_code=201)
    def etiqueta_crear(d: dict = Body(...), c=C):
        return c("etiqueta_crear", d.get("nombre"))

    @app.delete("/api/etiquetas/{eid}")
    def etiqueta_borrar(eid: str, c=C):
        return c("etiqueta_borrar", eid)

    # ------------------------------------------------------------------ suscripciones
    @app.post("/api/suscripciones/previsualizar")
    def susc_prev(d: dict = Body(...), c=C):
        return c("suscripcion_previsualizar", d["clienteId"], d["fechaInicio"], d["rango"], d.get("descuentoPct", "0"), d.get("noCobrarProrrateo", False))

    @app.post("/api/suscripciones", status_code=201)
    def susc_crear(d: dict = Body(...), c=C):
        return c("suscripcion_crear", d["clienteId"], d["fechaInicio"], d["rango"], d.get("descuentoPct", "0"), d.get("noCobrarProrrateo", False), d.get("motivo", ""))

    @app.post("/api/suscripciones/{sid}/pausar")
    def susc_pausar(sid: str, d: dict = Body(...), c=C):
        return c("suscripcion_pausar", sid, d.get("motivo"), d.get("desde"), d.get("reanudacion"))

    @app.post("/api/suscripciones/{sid}/reanudar")
    def susc_reanudar(sid: str, c=C):
        return c("suscripcion_reanudar", sid)

    @app.post("/api/procesos/{proceso}")
    def proceso(proceso: str, d: dict = Body(default={}), c=C):
        return c("lanzar_proceso", proceso.upper().replace("-", "_"), d.get("fecha"))

    # ------------------------------------------------------------------ facturas
    @app.get("/api/facturas")
    def facturas(q: str | None = None, estado: str | None = None, estadoCobro: str | None = None, entrega: str | None = None,
                 periodo: str | None = None, tipo: str | None = None, clienteId: str | None = None, pagina: int = 1, c=C):
        return c("facturas_listar", q, estado, estadoCobro, entrega, periodo, tipo, clienteId, pagina, 10)

    @app.post("/api/facturas", status_code=201)
    def factura_crear(d: dict = Body(...), c=C):
        return c("factura_guardar", d, None)

    @app.get("/api/facturas/{fid}")
    def factura_detalle(fid: str, c=C):
        return c("factura_detalle", fid)

    @app.put("/api/facturas/{fid}")
    def factura_editar(fid: str, d: dict = Body(...), c=C):
        return c("factura_guardar", d, fid)

    @app.get("/api/facturas/{fid}/vista-previa")
    def factura_vp(fid: str, c=C):
        return c("factura_vista_previa", fid)

    @app.get("/api/facturas/{fid}/pdf")
    def factura_pdf(fid: str, c=C):
        pdf, nombre = c("factura_pdf", fid)
        return Response(pdf, media_type="application/pdf", headers={"Content-Disposition": f'inline; filename="{nombre}"'})

    @app.post("/api/facturas/{fid}/emitir")
    def factura_emitir(fid: str, c=C):
        return c("factura_emitir", fid)

    @app.post("/api/facturas/{fid}/enviar")
    def factura_enviar(fid: str, d: dict = Body(default={}), c=C):
        return c("factura_enviar", fid, d.get("canal", "CORREO"))

    @app.post("/api/facturas/{fid}/corregir-contacto")
    def factura_contacto(fid: str, d: dict = Body(...), c=C):
        return c("corregir_contacto", fid, d.get("email"))

    @app.post("/api/facturas/{fid}/rectificar")
    def factura_rect(fid: str, d: dict = Body(...), c=C):
        return c("factura_rectificar", fid, d.get("motivo"))

    @app.post("/api/facturas/{fid}/incobrable")
    def factura_inc(fid: str, d: dict = Body(...), c=C):
        return c("factura_incobrable", fid, d.get("motivo"))

    @app.post("/api/facturas/{fid}/pausar-seguimiento")
    def factura_pausa(fid: str, d: dict = Body(...), c=C):
        return c("factura_pausar_seguimiento", fid, d.get("hasta"), d.get("motivo"))

    @app.post("/api/facturas/{fid}/reanudar-seguimiento")
    def factura_reanuda(fid: str, c=C):
        return c("factura_reanudar_seguimiento", fid)

    # ------------------------------------------------------------------ aprobaciones, cobros
    @app.get("/api/aprobaciones")
    def aprobaciones(estado: str = "PENDIENTE", c=C):
        return c("aprobaciones_listar", estado)

    @app.post("/api/aprobaciones/{aid}/resolver")
    def aprob_resolver(aid: str, d: dict = Body(...), c=C):
        return c("aprobacion_resolver", aid, d.get("decision"), d.get("motivo", ""))

    @app.get("/api/cobros")
    def cobros(estado: str | None = None, c=C):
        return c("cobros_listar", estado)

    @app.post("/api/cobros/simular")
    def cobro_simular(d: dict = Body(...), c=C):
        return c("simular_evento", d.get("tipo"), d.get("facturaId"), d.get("importe"), d.get("eventoId"))

    @app.post("/api/cobros/{cid}/resolver")
    def cobro_resolver(cid: str, d: dict = Body(...), c=C):
        return c("cobro_resolver", cid, d.get("facturaId"), d.get("motivo", ""))

    @app.post("/api/cobros/{cid}/revertir")
    def cobro_revertir(cid: str, d: dict = Body(...), c=C):
        return c("cobro_revertir", cid, d.get("motivo"))

    @app.post("/api/webhooks/stripe")
    def webhook(payload: dict = Body(...), x_webhook_secret: str | None = Header(default=None)):
        con = conectar(app.state.ruta, esquema=False)
        try:
            if x_webhook_secret != config(con, "webhook_secret"):
                raise ErrorNegocio("Firma del webhook no válida.", codigo=401)
            return FacturacionFacade(con, BUS).evento_externo("SISTEMA-PASARELA", payload)
        finally:
            con.close()

    # ------------------------------------------------------------------ incidencias, comentarios, adjuntos
    @app.get("/api/incidencias")
    def incidencias(estado: str | None = None, clienteId: str | None = None, c=C):
        return c("incidencias_listar", estado, clienteId)

    @app.post("/api/incidencias", status_code=201)
    def inc_crear(d: dict = Body(...), c=C):
        return c("incidencia_crear", d.get("clienteId"), d.get("titulo"), d.get("descripcion", ""), d.get("facturaId"))

    @app.get("/api/incidencias/{iid}")
    def inc_detalle(iid: str, c=C):
        return c("incidencia_detalle", iid)

    @app.post("/api/incidencias/{iid}/cerrar")
    def inc_cerrar(iid: str, d: dict = Body(...), c=C):
        return c("incidencia_cerrar", iid, d.get("resolucion"))

    @app.get("/api/comentarios")
    def comentarios(entidadTipo: str, entidadId: str, c=C):
        return c("comentarios", entidadTipo, entidadId)

    @app.post("/api/comentarios", status_code=201)
    def comentar(d: dict = Body(...), c=C):
        return c("comentario_crear", d.get("entidadTipo"), d.get("entidadId"), d.get("texto"), d.get("restringido", False))

    @app.get("/api/adjuntos")
    def adjuntos(entidadTipo: str, entidadId: str, c=C):
        return c("adjuntos_listar", entidadTipo, entidadId)

    @app.post("/api/adjuntos", status_code=201)
    async def adjunto_subir(entidadTipo: str = Form(...), entidadId: str = Form(...), archivo: UploadFile = File(...), c=C):
        return c("adjunto_subir", entidadTipo, entidadId, archivo.filename or "", archivo.content_type, await archivo.read())

    @app.get("/api/adjuntos/{aid}/descargar")
    def adjunto_descargar(aid: str, c=C):
        datos, nombre, mime, _ = c("adjunto_descargar", aid)
        return Response(datos, media_type=mime, headers={"Content-Disposition": f'attachment; filename="{nombre}"', "X-Content-Type-Options": "nosniff"})

    # ------------------------------------------------------------------ notificaciones
    @app.get("/api/notificaciones")
    def notifs(filtro: str = "todas", c=C):
        return c("notificaciones", filtro)

    @app.post("/api/notificaciones/leer-todas")
    def notifs_todas(c=C):
        return c("notificaciones_leer_todas")

    @app.post("/api/notificaciones/{nid}/{que}")
    def notif_marcar(nid: str, que: str, c=C):
        return c("notificacion_marcar", nid, "resuelta" if que == "resuelta" else "leida")

    # ------------------------------------------------------------------ revisión de tarifa, informes
    @app.get("/api/revisiones")
    def revisiones(c=C):
        return c("revisiones")

    @app.post("/api/revisiones", status_code=201)
    def revision_proponer(d: dict = Body(...), c=C):
        return c("revision_proponer", d.get("clienteId"), d.get("facturacionAnual"), d.get("fuente"), d.get("fechaDato"))

    @app.get("/api/informes/metricas")
    def metricas(desde: str | None = None, hasta: str | None = None, clienteId: str | None = None, etiqueta: str | None = None, c=C):
        return c("metricas", desde, hasta, clienteId, etiqueta)

    @app.get("/api/informes/csv")
    def informe_csv(desde: str | None = None, hasta: str | None = None, clienteId: str | None = None, etiqueta: str | None = None, c=C):
        txt = c("informe_csv", "facturacion", desde, hasta, clienteId, etiqueta)
        return Response(txt.encode("utf-8-sig"), media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="informe-{hoy()}.csv"'})

    # ------------------------------------------------------------------ administración
    @app.get("/api/asignaciones")
    def asignaciones(c=C):
        return c("asignaciones")

    @app.post("/api/asignaciones/lote")
    def asignar(d: dict = Body(...), c=C):
        return c("asignar_lote", d.get("clienteIds", []), d.get("titularId"), d.get("suplenteId"))

    @app.post("/api/asignaciones/activar-suplentes")
    def activar(d: dict = Body(...), c=C):
        return c("activar_suplentes", d.get("clienteIds", []))

    @app.get("/api/cierres")
    def cierres(c=C):
        return c("cierres")

    @app.get("/api/cierres/{periodo}/comprobaciones")
    def cierre_comp(periodo: str, c=C):
        return c("cierre_comprobaciones", periodo)

    @app.post("/api/cierres/{periodo}/cerrar")
    def cierre_cerrar(periodo: str, c=C):
        return c("periodo_cerrar", periodo)

    @app.post("/api/cierres/{periodo}/reabrir")
    def cierre_reabrir(periodo: str, d: dict = Body(...), c=C):
        return c("periodo_reabrir", periodo, d.get("motivo"))

    @app.get("/api/auditoria")
    def auditoria(usuarioId: str | None = None, entidad: str | None = None, accion: str | None = None, desde: str | None = None,
                  hasta: str | None = None, q: str | None = None, pagina: int = 1, c=C):
        return c("auditoria", usuarioId, entidad, accion, desde, hasta, q, pagina, 25)

    @app.get("/api/plantillas")
    def plantillas(c=C):
        return c("plantillas")

    @app.post("/api/plantillas", status_code=201)
    def plantilla_pub(d: dict = Body(...), c=C):
        return c("plantilla_publicar", d.get("codigo"), d.get("canal"), d.get("asunto"), d.get("cuerpo"), d.get("idioma", "es"))

    @app.post("/api/plantillas/vista-previa")
    def plantilla_vp(d: dict = Body(...), c=C):
        return c("plantilla_vista_previa", d.get("asunto"), d.get("cuerpo"))

    @app.get("/api/usuarios")
    def usuarios(c=C):
        return c("usuarios")

    @app.post("/api/usuarios", status_code=201)
    def usuario_crear(d: dict = Body(...), c=C):
        return c("usuario_guardar", d, None)

    @app.put("/api/usuarios/{uid}")
    def usuario_editar(uid: str, d: dict = Body(...), c=C):
        return c("usuario_guardar", d, uid)

    @app.get("/api/configuracion")
    def configuracion(c=C):
        return c("configuracion")

    @app.put("/api/configuracion")
    def configuracion_guardar(d: dict = Body(...), c=C):
        return c("configuracion_guardar", d.get("parametros", {}), d.get("tarifas"))

    @app.get("/api/salud")
    def salud(c=C):
        return c("salud")

    # ------------------------------------------------------------------ API externa de consulta de deuda (UC-30)
    @app.get("/api/externa/deuda/{nif}")
    def externa_deuda(nif: str, x_api_key: str | None = Header(default=None)):
        con = conectar(app.state.ruta, esquema=False)
        facade = FacturacionFacade(con, BUS)
        try:
            if x_api_key != config(con, "api_key"):
                facade.registrar_llamada_api(f"/externa/deuda/{nif}", 401, "Clave de API no válida")
                raise ErrorNegocio("Clave de API no válida.", codigo=401)
            try:
                r = ServicioFacturacionProxy(facade).llamar_externo("deuda_externa", nif)
                facade.registrar_llamada_api(f"/externa/deuda/{nif}", 200)
                return r
            except ErrorNegocio as e:
                facade.registrar_llamada_api(f"/externa/deuda/{nif}", e.codigo, str(e))
                raise
        finally:
            con.close()

    @app.get("/api/salud-basica")
    def salud_basica():
        return {"estado": "ok"}

    app.mount("/", StaticFiles(directory=str(RAIZ / "static"), html=True), name="web")
    return app


def app_por_defecto() -> FastAPI:
    return crear_app()
