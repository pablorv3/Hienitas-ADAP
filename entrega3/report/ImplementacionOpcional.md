# Implementación opcional con IA

**Equipo:** Hienitas · **Entrega 3 (11/12/2026)** · Se presenta conforme a las condiciones del profesorado; no sustituye a ningún artefacto obligatorio.

## 1. Alcance

La primera versión de esta implementación fue un prototipo vertical acotado (conciliación, tarifa y estados). Se ha evolucionado a un **prototipo funcional autocontenido**: una aplicación web con API REST, base de datos SQLite, datos de demostración, tres roles y una interfaz que cubre las pantallas UI-01 a UI-23 y las vistas móviles UI-M1/UI-M2 de [`DisenoInterfaz.md`](DisenoInterfaz.md). Sigue siendo un **prototipo académico**: no es un producto desplegable.

| Parte del diseño | Casos de uso / requisitos | Qué se implementa |
|---|---|---|
| Acceso y roles (UI-01) | UC-01, UC-02; RB-14, NFR-15, NFR-29 | Login solo `@turbine.com`, mensaje genérico, bloqueo tras intentos fallidos, caducidad por inactividad, recuperación de contraseña con enlace temporal (en la demo se muestra en pantalla), accesos rápidos por rol |
| Clientes (UI-03..UI-05, UI-07) | UC-06, UC-07, UC-10; RB-09, RB-12, RB-15 | Listado con filtros, etiquetas y favoritos; alta/edición con validación fiscal y borrador; baja que conserva la deuda; importación CSV con mapeo, vista previa, duplicados sin fusión automática; ámbito por cartera (titular/suplente) |
| Suscripciones (UI-06, UI-14) | UC-08, UC-09, UC-14; A-16 / RB-02, K-02 | Una suscripción por cliente, vista previa en vivo del prorrateo (`890 × 10 / 31 = 287,10 €`), excepción comercial con aprobación, pausa/reanudación, revisión anual de tarifa, barrido mensual idempotente |
| Facturas (UI-08, UI-09) | UC-11..UC-13, UC-15, UC-18, UC-19; A-14 | Borradores con líneas e IVA decimal exacto, vista previa con bloqueos fiscales, emisión con serie y correlativo sin huecos, bloqueo de edición tras emitir, rectificativa por aprobación, incobrable, envío por correo/WhatsApp simulados, reenvío tras corregir contacto, pausa de recordatorios, PDF real (borrador con marca de agua; definitivo numerado) |
| Aprobaciones (UI-10) | UC-16; RB-05 | Bandeja con motivo, sin autoaprobación, rechazo con motivo obligatorio |
| Cobros (UI-11) | UC-17; FR-067.1, FR-068; AD-09, AD-10 | Conciliación idempotente y atómica (UK `(fuente, eventoExternoId)`), detección de discrepancias (faltante, sobrante, sin asociar), resolución manual, reversión auditada, webhook simulado y «Simular evento externo» (exacto, parcial, duplicado, sin factura, rebote) |
| Notificaciones e incidencias (UI-12, UI-13) | UC-20..UC-22 | Notificaciones con acción pendiente, campana, barrido de recordatorios a 3 y 5 días; incidencias con comentarios (restringidos, menciones `@`) y adjuntos (lista de extensiones, 5 MB) |
| Administración (UI-15..UI-22) | UC-02..UC-05, UC-25..UC-28 | Asignaciones masivas y activación de suplentes (Command por lote), informes y CSV, dashboard con explicación de cada cifra, cierre y reapertura de periodos con comprobaciones, visor de auditoría con antes/después, plantillas versionadas con variables, usuarios y roles, parámetros y tarifas |
| Sistema (UI-23) | UC-29, UC-30 | Comprobaciones de coherencia, estado de integraciones simuladas, ejecución manual de barridos, API de consulta de deuda con clave y registro de llamadas |
| Persistencia | ER de la Entrega 2 (con K-02) | Esquema completo en SQLite: claves foráneas, UK, índices únicos de numeración y de factura por suscripción y periodo, `version` (AD-10), triggers de auditoría de solo inserción (AD-09), borrado lógico |

### Patrones de diseño implementados

| Patrón | Dónde | Cómo |
|---|---|---|
| PD-01 State | `turbine/estados.py` | Transiciones de la factura; las inválidas lanzan `TransicionInvalida` |
| PD-02 Strategy | `turbine/tarifas.py` | Estándar, prorrateo de alta (A-16), excepción comercial |
| PD-03 Factory Method | `turbine/patrones.py` | Facturas recurrente, puntual y rectificativa |
| PD-04 Observer | `turbine/patrones.py` | `EventBus`: la auditoría se escribe en la misma transacción; las notificaciones se derivan del evento |
| PD-05 Adapter | `turbine/patrones.py` | `PasarelaAdapter` traduce un evento tipo Stripe a `EventoPago`/`EventoRebote` |
| PD-06 Adapter | `turbine/patrones.py` | Canales de correo y WhatsApp simulados tras una interfaz común |
| PD-07 Decorator | `turbine/patrones.py` | PDF: marca de agua BORRADOR, numeración definitiva, cabecera de auditoría |
| PD-08 Facade | `turbine/servicio.py` | `FacturacionFacade` única entrada a los servicios |
| PD-09 Command | `turbine/patrones.py` | Reasignar cliente y activar suplente, ejecutados en lote, cada uno en su transacción |
| PD-10 Protection Proxy | `turbine/proxy.py` | Todo acceso pasa por una tabla de reglas con denegación por defecto: rol, cartera y periodo cerrado; las denegaciones se auditan |

## 2. Código e instrucciones de ejecución

Código en [`implementacion/`](../implementacion/). Las instrucciones completas, los usuarios de demostración y los recorridos sugeridos están en [`implementacion/README.md`](../implementacion/README.md).

```
cd implementacion
pip install -r requirements.txt      # fastapi, uvicorn, fpdf2, python-multipart, pytest, httpx
python -m turbine                    # http://127.0.0.1:8000
python -m pytest -q                  # 70 pruebas
```

Requisitos: Python 3.11 o superior (probado con 3.13). La interfaz va autocontenida (CSS de Tailwind compilado en `static/css/`), sin dependencias de CDN. Usuarios demo (contraseña `Turbine2026!`): `ana.operativa@`, `marta.admin@` y `sergio.super@` `turbine.com`.

## 3. Uso de herramientas de IA

- **Herramienta:** Claude (Anthropic), con acceso a las Entregas 1 y 2, al informe de revisión y a un entorno de ejecución.
- **Tareas delegadas en la IA:** redacción del código, de la interfaz, de los datos de demostración, de las pruebas y de este documento, a partir del diseño existente (ER, clases, secuencias, requisitos, DisenoInterfaz).
- **Decisiones tomadas a partir del diseño, no de la IA:** nombres de tablas y columnas, restricciones, reglas A-14 y A-16, patrones PD-01..PD-10, catálogo de pantallas; la IA no ha añadido funcionalidad nueva al diseño.
- **Decisiones de implementación que introdujo la IA y que el equipo debe aprobar:** SQLite como motor; saldo derivado (no columna); `POR_CONCILIAR` para facturas no emitidas, de otra moneda, desconocidas o con importe superior al saldo; rectificativa como copia en negativo del total emitida al aprobarse; solo ADMIN y SUPERADMIN resuelven aprobaciones; los administradores cierran periodos y solo el superadministrador los reabre; el barrido mensual emite y envía si los datos fiscales están completos y, si no, deja el borrador y notifica; sesiones en memoria; usuario de auditoría «SISTEMA-PASARELA».
- **Datos de demostración:** inventados para el prototipo (NIF, nombres, importes); no proceden del cliente ni del equipo.
- **Revisión humana y verificación:** Pablo Ruiz Valdés (Scrum Master) revisó el **09/12/2026** la primera versión de la implementación (conciliación, tarifa y estados; 19 pruebas) y la aprobó. La versión actual es una ampliación posterior (API, interfaz web, base de datos completa, patrones PD-01..PD-10 y 70 pruebas) que **no ha tenido revisión humana**: el equipo ha decidido que la verifique la propia herramienta de IA. Claude la verificó el **13/12/2026**: ejecutó las 70 pruebas (todas aprobadas), arrancó el servidor, recorrió con un navegador automatizado las pantallas de los tres roles y un flujo completo (alta de cliente, suscripción con prorrateo 287,10 €, factura y emisión) y revisó la vista móvil. Esta verificación no sustituye a una revisión humana independiente.

## 4. Coherencia y validación

Salida de las pruebas guardada en [`implementacion/salida_pruebas.txt`](../implementacion/salida_pruebas.txt) (70 aprobadas) y de la demostración de consola en `implementacion/salida_demo.txt`. Además se recorrieron las pantallas de los tres roles y un flujo completo (alta de cliente → suscripción → factura → emisión) con un navegador automático (Chromium) sin errores de JavaScript; esa comprobación **no** forma parte de las pruebas versionadas.

| Caso de uso | Evidencia de ejecución o prueba | Resultado | Limitaciones |
|---|---|---|---|
| UC-01 acceso | `test_api.py`: login, mensaje genérico, bloqueo, sesión caducada | Dominio y credenciales sin revelar qué falla; bloqueo tras intentos; 401 con aviso de caducidad | Sesiones en memoria; no se prueba la recuperación de contraseña de extremo a extremo |
| UC-02/UC-03, RB-12 roles y cartera | `test_api.py` (roles, ámbito), `test_proxy.py` | Operativo sin acceso a administración; ámbito por titular/suplente; todo método público de la Facade tiene regla o está en la lista de internos | La lista de internos se mantiene a mano |
| PD-10 Proxy | `test_proxy.py` (8 pruebas) | Denegación por defecto, solo superadmin reabre, periodo cerrado → 423, denegación auditada | — |
| UC-06/UC-07/UC-10 clientes | `test_api.py`: alta, duplicado 409, baja con deuda, CSV | NIF validado; duplicado nunca se fusiona; la importación no guarda nada hasta confirmar | La confirmación de importación no tiene prueba propia |
| UC-08 / A-16 (K-02) | `test_suscripcion_preview_a16_validada`, `test_una_suscripcion_por_cliente_k02`, `test_descuento_sobre_umbral_requiere_aprobacion`, 5 en `test_tarifas.py` | 890 × 10 / 31 = 287,10 €; una suscripción por cliente; descuento sobre el umbral → aprobación | Regla A-16 / RB-02 validada oficialmente por el cliente (días naturales exactos, `HALF_UP` a 2 decimales) |
| UC-11..UC-13 facturas | `test_facturacion.py`: numeración, doble emisión, edición tras emitir, concurrencia, IVA decimal, datos fiscales | Correlativo sin huecos; doble emisión → 409 sin consumir número; versión obsoleta → 409 | La concurrencia de versión se prueba de forma secuencial, no con hilos |
| UC-15/UC-16 rectificativa y aprobaciones | `test_facturacion.py` (3 pruebas) | Aprobación por administrador; sin autoaprobación; rechazo con motivo | — |
| UC-27 / RB-08 cierre | `test_facturacion.py` (2 pruebas) | Borrador en periodo cerrado → 423; no se cierra con pendientes; reabrir solo superadmin; queda auditado | Solo trimestres; el cierre mensual no está implementado |
| UC-17 conciliación | `test_conciliacion.py` (9), `test_facturacion.py` (webhook, parcial/sobrante, resolver y revertir, rebote) | Idempotencia por evento, atomicidad, discrepancias, reversión auditada, secreto del webhook | Probado solo con SQLite |
| UC-14/UC-21 barridos | `test_barrido_mensual_es_idempotente`, `test_recordatorios_a_3_y_5_dias` | Segunda ejecución no emite nada | Sin planificador: se lanzan a mano |
| PDF (PD-07) | `test_pdf_borrador_y_definitivo`, `test_decorators_pdf_…` | `%PDF`; marca BORRADOR solo en borrador; numeración solo en definitivo | No se compara el aspecto visual del PDF |
| UC-20 adjuntos / comentarios | `test_api.py` | `.exe` rechazado; `.txt` subido y descargado; comentarios restringidos | — |
| UC-30 API de deuda | `test_api_externa_deuda_requiere_clave` | 401 sin clave; 200 con clave; 404 para NIF desconocido | — |
| AD-09 auditoría | `test_auditoria_es_append_only_ad09` | UPDATE y DELETE rechazados por triggers | No se prueban permisos de BD |
| UC-12, UC-16 estados | `test_estados.py` (5) | Transiciones válidas e inválidas | — |

## 5. Desviaciones del diseño y limitaciones

- **Integraciones simuladas:** Stripe, correo y WhatsApp no se conectan a ningún servicio real; el rebote se simula con direcciones que contienen «rebote».
- **Importes:** SQLite no tiene `DECIMAL`; se guardan como texto y se operan con `Decimal`. En un motor relacional real serían `DECIMAL(12,2)` como en el ER.
- **Autenticación:** PBKDF2 y sesiones en memoria (se pierden al reiniciar); sin HTTPS, sin doble factor y sin renovación de token. No es una solución de seguridad para producción.
- **Segundo plano:** no hay planificador ni cola; los barridos y la generación de informes son síncronos y se lanzan a mano. NFR de rendimiento y disponibilidad: **no medidos**.
- **Interfaz:** UI-03 sin vistas guardadas ni exportación desde el listado; UI-12 sin preferencias de canal; la numeración UI-xx sigue el catálogo de `DisenoInterfaz.md`. Diseño adaptable (menú inferior y tablas en tarjetas bajo 768 px) revisado en anchos de 320, 360 y 390 px. La verificación visual se hizo con Chromium automatizado; no hay pruebas de accesibilidad automáticas ni pruebas en otros navegadores.
- **Pendientes del cliente:** Q-02, Q-03, Q-09 y Q-11 siguen abiertas; el prototipo usa valores configurables por defecto (por ejemplo, intentos de acceso y plazos) y los marca como parámetros.
- **Para producción:** habría que repetir las pruebas de concurrencia en el motor definitivo, sustituir las simulaciones por las integraciones reales y revisar seguridad, copias de seguridad y observabilidad.
