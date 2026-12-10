# Turbine — prototipo funcional (Entrega 3)

Aplicación web autocontenida de facturación y cobros internos: **FastAPI + Uvicorn** sirven la API (`/api/...`) y la interfaz estática en `/`; los datos viven en **SQLite** (`turbine.db`, se crea sola). Es un **prototipo académico**: pasarela de pago, correo y WhatsApp están **simulados**.

## Arranque (3 comandos)

Requisitos: Python 3.11 o superior (probado con 3.13). La interfaz no necesita internet: el CSS de Tailwind va compilado en `static/css/tailwind.css` (para regenerarlo tras cambiar clases: `sh tools/build_css.sh`, requiere Node).

```
cd entrega3/implementacion
pip install -r requirements.txt
python -m turbine                  # o: uvicorn turbine.api:crear_app --factory --port 8000
```

Abre **http://127.0.0.1:8000**. Si la base de datos está vacía se siembran datos de demostración automáticamente. Para empezar de cero, borra `turbine.db*` y `data/` y reinicia.

Variables opcionales: `TURBINE_DB` (ruta de la base de datos), `TURBINE_DATA` (carpeta de adjuntos), `TURBINE_DEMO=0` (oculta los accesos rápidos de demostración).

## Usuarios de demostración

Contraseña de todos: `Turbine2026!`. En la pantalla de acceso hay un botón de entrada rápida por rol.

| Rol | Correo | Qué ve |
|---|---|---|
| Operativo | `ana.operativa@turbine.com` (también `luis.operativo@`, `carla.operativa@`) | Bloque **Operación**, solo de los clientes de su cartera (titular o suplente, RB-12) |
| Administrador | `marta.admin@turbine.com` | Operación sobre todos los clientes + **Administración** (aprobaciones, asignaciones, informes, dashboard, cierre de periodos, auditoría, plantillas) + **Sistema** |
| Superadministrador | `sergio.super@turbine.com` | Todo lo anterior + usuarios y roles, configuración y reapertura excepcional de periodos |

Solo se admiten correos `@turbine.com` (RB-14); tras 5 intentos fallidos la cuenta se bloquea unos minutos (parámetros en Configuración).

Datos sembrados: 6 clientes (uno con datos fiscales incompletos —Pixel Studio—, uno en baja con deuda pendiente —Delta Logística—, uno con correo que rebota —Green Energy—, uno extranjero), etiquetas, suscripciones, facturas en borrador/emitidas/rectificadas, cobros con discrepancias, aprobaciones pendientes, incidencias, notificaciones y un trimestre cerrado.

## Recorridos sugeridos para la demostración

1. **A-16 en vivo:** Operativo → Clientes → *Nuevo cliente* → pestaña *Suscripción* → alta el 22/12/2026, rango R2: la vista previa muestra `890,00 × 10 / 31 = 287,10 €`.
2. **Emisión sin huecos:** *Facturas → + Factura puntual* → *Vista previa y emitir* (PDF con marca BORRADOR antes; número correlativo y PDF definitivo después).
3. **Rectificativa con aprobación:** Operativo rectifica una factura emitida → Administrador la aprueba en *Aprobaciones* (nadie aprueba lo suyo).
4. **Conciliación:** *Cobros → ⚡ Simular evento externo* (exacto, parcial, sobrante, duplicado, sin factura, rebote) y resolver/revertir a mano.
5. **Cierre de periodo:** Administrador → *Cierre de periodos*: comprobaciones previas, confirmación y bloqueo (HTTP 423) al editar dentro de un periodo cerrado.
6. **Auditoría:** *Auditoría* muestra el antes/después de cada cambio; la tabla es de solo inserción (triggers).
7. **Barridos:** *Salud del sistema → Barrido de facturación mensual / recordatorios* (idempotentes).

## Estructura

```
turbine/
  api.py            FastAPI: rutas /api/..., autenticación Bearer, estáticos
  proxy.py          PD-10 Protection Proxy: rol, cartera y periodo cerrado; deniega por defecto
  servicio.py       PD-08 Facade (mixins svc_clientes, svc_facturas, svc_cobros, svc_admin)
  patrones.py       PD-03 Factory, PD-04 Observer, PD-05/06 Adapter, PD-07 Decorator (PDF), PD-09 Command
  tarifas.py        PD-02 Strategy (A-16 / RB-02, validada por el cliente)
  estados.py        PD-01 State
  conciliacion.py   Conciliación idempotente y atómica (UK fuente+eventoExternoId)
  db.py, seed.py    Esquema SQLite con triggers de auditoría append-only; datos de demo
  seguridad.py      PBKDF2, dominio corporativo, bloqueo, sesiones con caducidad
static/             index.html, css/app.css, js/ (módulos ES: core, shell, v_*)
tests/              70 pruebas
demo.py             demostración de consola de la conciliación (Entrega 3, parte 1)
```

## Pruebas

```
python -m pytest -q        # 70 pruebas (19 de la primera versión + 51 de API, proxy, facturación)
```

## API externa de consulta de deuda (UC-30)

```
curl -H "X-API-Key: demo-api-key" http://127.0.0.1:8000/api/externa/deuda/B12345678
```
Webhook simulado de pasarela: `POST /api/webhooks/stripe` con cabecera `X-Webhook-Secret: whsec_demo` (idempotente por id de evento).
Documentación interactiva de la API: http://127.0.0.1:8000/docs

## Limitaciones conocidas

Pasarela, correo y WhatsApp simulados; sesiones en memoria (se pierden al reiniciar); sin HTTPS, ni copias de seguridad, ni cola de trabajos (los barridos se lanzan a mano); las vistas guardadas del listado (UI-03) y las preferencias de notificación (UI-12) no están implementadas; interfaz probada de forma automática en Chromium, no en todos los navegadores. Ver [`report/ImplementacionOpcional.md`](../report/ImplementacionOpcional.md).
