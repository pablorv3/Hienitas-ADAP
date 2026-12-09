# Diseño de la interfaz gráfica

**Equipo:** Hienitas · **Proyecto:** Sistema interno de facturación y cobros de Turbine · **Versión:** 1.0 (Entrega 3, 11/12/2026)

> Este documento describe el **diseño** de la interfaz (bocetos de media fidelidad), no una aplicación ejecutable. Conserva los identificadores de las entregas anteriores: UR, FR, NFR, RB, A y Q (Entrega 1 actualizada), UC-01 a UC-30, DS-01 a DS-08 y AD-01 a AD-14 (Entrega 2). Los cambios de esta entrega sobre los modelos están en [`entrega2_updated/cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md).

## 1. Contexto de uso

**Actores y objetivos.** El sistema es de uso interno (NFR-03, RB-14: solo usuarios con el correo del dominio corporativo). Hay tres roles (A-03) y un actor abstracto «usuario interno»:

| Rol | Qué necesita hacer | Pantallas principales |
|---|---|---|
| Usuario operativo | Trabajar sobre sus clientes (titular o suplente, RB-12): preparar y emitir facturas, seguir envíos y cobros, registrar incidencias y comentarios, pausar recordatorios, proponer descuentos y revisiones | UI-02 a UI-09, UI-11 a UI-14 |
| Administrador | Todo lo anterior sobre cualquier cliente más: aprobar excepciones, reasignar clientes, informes, dashboard, cierre de periodos, auditoría y plantillas | UI-10, UI-15 a UI-20, UI-23 |
| Superadministrador | Usuarios y roles, configuración (tarifas, plazos, umbrales), reapertura excepcional de periodos y soporte técnico | UI-21, UI-22 (y UI-18 para reabrir) |

**Dispositivos y entorno.** Uso principal en ordenador de oficina; la aplicación debe ser compatible con todo tipo de dispositivos (NFR-02) y la interfaz móvil debe ser cómoda y ofrecer las funciones esenciales (NFR-24, UR-32). Por ello se diseñan dos bocetos móviles (UI-M1 y UI-M2) con lo imprescindible en movilidad: ver qué hacer hoy, buscar un cliente, aprobar, consultar el estado de una factura y conciliar un cobro. El resto de pantallas se adapta a una sola columna con el mismo contenido (decisión de diseño; no se dibuja una versión móvil de cada pantalla).

**Tareas que dominan el diseño** (el sistema está pensado para que lo normal sea automático y el trabajo humano se concentre en las excepciones, NFR-09 y RB-11): empezar el día sabiendo qué requiere atención (UC-23), emitir una factura sin errores ni duplicados (UC-12), reaccionar a un rebote o impago (UC-13, UC-18), aprobar o rechazar con criterio (UC-16) y poder explicar cualquier cifra (UC-26).

**Estilo.** Barra lateral oscura con tres bloques (Operación, Administración, Sistema; cada rol solo ve los suyos), barra superior con buscador global y campana, y cabecera de página con migas y acciones principales a la derecha. Colores semánticos con texto siempre (nunca solo color).

## 2. Catálogo de pantallas

| ID | Pantalla | Actor | Caso(s) de uso | Objetivo | Boceto |
|---|---|---|---|---|---|
| UI-01 | Acceso y recuperación de contraseña | Todos los usuarios internos | UC-01 | Entrar con correo corporativo y contraseña, o recuperar la contraseña mediante un enlace temporal. | [UI-01-acceso.png](../prototipos/UI-01-acceso.png) |
| UI-02 | Trabajo diario | Todos los usuarios internos | UC-23 (también UC-22 y UC-24 como accesos) | Ver al entrar lo que requiere atención hoy y resolverlo con pocos clics. | [UI-02-trabajo-diario.png](../prototipos/UI-02-trabajo-diario.png) |
| UI-03 | Búsqueda y listados de clientes y facturas | Todos los usuarios internos | UC-24 (y listado de entrada de UC-06, UC-07 y UC-11) | Localizar un cliente o una factura en pocos segundos, filtrar, guardar vistas y entrar a su ficha. | [UI-03-busqueda-listados.png](../prototipos/UI-03-busqueda-listados.png) |
| UI-04 | Alta y edición de cliente | Usuario operativo | UC-06 | Dar de alta un cliente estándar en menos de un minuto con valores por defecto y con todos los datos necesarios para facturar. | [UI-04-alta-cliente.png](../prototipos/UI-04-alta-cliente.png) |
| UI-05 | Ficha de cliente | Usuario operativo | UC-06 (A2), UC-10, UC-08 y UC-28 (A1: línea temporal), accesos a UC-11, UC-20 y UC-03 | Ver todo lo que importa de un cliente (estado, saldo, suscripción, contactos, historia) y operar sobre él. | [UI-05-ficha-cliente.png](../prototipos/UI-05-ficha-cliente.png) |
| UI-06 | Alta y gestión de la suscripción | Usuario operativo | UC-08 (con UC-14 para la factura inicial y UC-16 para excepciones) | Activar la relación mensual de un cliente con su tarifa, ver el prorrateo antes de confirmar, registrar excepciones comerciales y pausar. | [UI-06-suscripcion.png](../prototipos/UI-06-suscripcion.png) |
| UI-07 | Importar clientes desde CSV | Usuario operativo, administrador y superadministrador | UC-07 | Cargar clientes de forma masiva con control previo: mapear columnas, revisar errores y duplicados y confirmar. | [UI-07-importar-csv.png](../prototipos/UI-07-importar-csv.png) |
| UI-08 | Editor de factura puntual y presupuesto | Usuario operativo | UC-11 y UC-12 (vista previa y emisión; UC-13 y UC-16 como consecuencia) | Preparar una factura puntual (o un presupuesto) con varias líneas, revisarla en vista previa y emitirla sin errores ni duplicados. | [UI-08-editor-factura.png](../prototipos/UI-08-editor-factura.png) |
| UI-09 | Detalle de factura | Usuario operativo | UC-12, UC-13, UC-15, UC-17 (consulta), UC-18 (A1), UC-19 y UC-21 | Conocer el estado completo de una factura (documento, entrega y cobro), operar sobre ella y entender qué pasó. | [UI-09-detalle-factura.png](../prototipos/UI-09-detalle-factura.png) |
| UI-10 | Bandeja de aprobaciones | Usuario operativo | UC-16 (origen en UC-08, UC-09, UC-12, UC-15 y UC-19) | Resolver con criterio (y rapidez, también desde el móvil) las operaciones sensibles pendientes, entendiendo por qué requieren aprobación. | [UI-10-aprobaciones.png](../prototipos/UI-10-aprobaciones.png) |
| UI-11 | Cobros y conciliación | Usuario operativo | UC-17 | Revisar los cobros que el sistema no ha podido asociar con certeza, resolver diferencias y poder deshacer una conciliación errónea con trazabilidad. | [UI-11-conciliacion.png](../prototipos/UI-11-conciliacion.png) |
| UI-12 | Notificaciones y alertas | Todos los usuarios internos | UC-22 | Recibir los eventos relevantes, distinguir los informativos de los que requieren acción y elegir qué recibir y por dónde. | [UI-12-notificaciones.png](../prototipos/UI-12-notificaciones.png) |
| UI-13 | Incidencias de facturación | Usuario operativo | UC-20 y UC-21 | Dar seguimiento interno a un problema de facturación, con comentarios, adjuntos y resolución, sin ser un sistema de tickets para clientes. | [UI-13-incidencias.png](../prototipos/UI-13-incidencias.png) |
| UI-14 | Revisión anual de tarifa | Usuario operativo | UC-09 (con UC-16) | Revisar una vez al año el rango de facturación de cada cliente, con dato y fuente, y aprobar con control el cambio de tarifa sin tocar el pasado. | [UI-14-revision-tarifa.png](../prototipos/UI-14-revision-tarifa.png) |
| UI-15 | Asignación de clientes y acciones masivas | Administrador y superadministrador | UC-03 | Asignar y reasignar titular y suplente de uno o varios clientes, activar al suplente cuando el titular falta y hacerlo con control previo y resultado claro. | [UI-15-asignaciones.png](../prototipos/UI-15-asignaciones.png) |
| UI-16 | Informes y exportaciones | Administrador y superadministrador | UC-25 (con UC-24 para exportar desde listados) | Generar un informe con filtros claros, obtenerlo en segundo plano si es grande y descargarlo sabiendo con qué datos y a qué hora se generó. | [UI-16-informes.png](../prototipos/UI-16-informes.png) |
| UI-17 | Dashboard financiero | Administrador y superadministrador | UC-26 | Ver de un vistazo la salud financiera y poder explicar cada cifra: de dónde sale, con qué criterio y con qué facturas. | [UI-17-dashboard.png](../prototipos/UI-17-dashboard.png) |
| UI-18 | Cierre de periodos | Administrador | UC-27 | Cerrar un periodo contable con comprobaciones previas visibles y, si es imprescindible, reabrirlo con un procedimiento excepcional auditado. | [UI-18-cierre-periodos.png](../prototipos/UI-18-cierre-periodos.png) |
| UI-19 | Auditoría | Administrador y superadministrador | UC-28 | Consultar quién hizo qué, cuándo y con qué antes y después, sin posibilidad de modificar el registro. | [UI-19-auditoria.png](../prototipos/UI-19-auditoria.png) |
| UI-20 | Plantillas de correo y de documento | Administrador y superadministrador | UC-05 | Mantener los textos de facturas y recordatorios con versiones, vista previa y variables controladas, sin alterar lo ya enviado. | [UI-20-plantillas.png](../prototipos/UI-20-plantillas.png) |
| UI-21 | Usuarios y roles | Superadministrador | UC-02 y UC-03 | Crear usuarios, asignar rol y ámbito y dar de baja a alguien sin dejar clientes huérfanos. | [UI-21-usuarios-roles.png](../prototipos/UI-21-usuarios-roles.png) |
| UI-22 | Configuración del sistema | Superadministrador | UC-04 (con UC-09 para la tabla de tarifas) | Ajustar sin tocar código las tarifas, plazos, umbrales de aprobación y recordatorios, dejando constancia de cada cambio. | [UI-22-configuracion.png](../prototipos/UI-22-configuracion.png) |
| UI-23 | Salud del sistema | Administrador y superadministrador | UC-29 (monitorizar) y UC-30 (API) | Saber si los trabajos automáticos, las integraciones simuladas y la API para consultar deuda funcionan, y detectar incoherencias. | [UI-23-salud-sistema.png](../prototipos/UI-23-salud-sistema.png) |
| UI-M1 | Vista móvil: trabajo diario, búsqueda y aprobaciones | Usuario operativo | UC-23, UC-24 y UC-16 | Mostrar que lo imprescindible en movilidad (qué hacer hoy, encontrar un cliente y aprobar) funciona en pantalla pequeña. | [UI-M1-movil-a.png](../prototipos/UI-M1-movil-a.png) |
| UI-M2 | Vista móvil: detalle de factura y conciliación | Usuario operativo y administrador | UC-12, UC-13, UC-17 | Mostrar que se puede consultar el estado de una factura y conciliar un cobro desde el móvil, con los tres estados visibles. | [UI-M2-movil-b.png](../prototipos/UI-M2-movil-b.png) |

## 3. Modelo de navegación

Fuentes PlantUML: [`nav-01-global.puml`](../sources/nav-01-global.puml) y [`nav-02-facturacion.puml`](../sources/nav-02-facturacion.puml). Las imágenes de `diagrams/` se han exportado a partir de una versión equivalente del mismo modelo (véase la nota del README sobre la exportación).

### 3.1. Mapa global

![Modelo de navegación global](../diagrams/nav-01-global.png)

Las pantallas se agrupan en los tres bloques del menú. UI-02 (trabajo diario) es el punto de partida tras el acceso y el destino de «volver» desde un acceso denegado. Desde cualquier pantalla se puede ir a otra del mismo bloque con el menú lateral, a la ficha de cualquier cliente con el buscador global y a las notificaciones con la campana; esas conexiones universales no se dibujan para que el mapa sea legible.

| Desde | Acción o condición | Hasta |
|---|---|---|
| UI-01 | Credenciales válidas | UI-02 |
| Cualquiera | Sesión caducada por inactividad (NFR-15) | UI-01 y regreso a la pantalla en la que se estaba |
| Cualquiera | Acción fuera del rol o del ámbito del usuario | «Acceso denegado» y botón volver a UI-02 |
| UI-03 | Abrir cliente / + cliente / importar | UI-05 / UI-04 / UI-07 |
| UI-04 | Guardar / cancelar | UI-05 / pantalla anterior (el borrador se conserva, FR-119) |
| UI-05 | Suscripción / nueva factura / ver factura / reasignar | UI-06 / UI-08 / UI-09 / UI-15 |
| UI-08 | Emitir sin excepciones / con excepciones | UI-09 / UI-10 |
| UI-09 | Rebote o incidencia / ver cobros | UI-13 / UI-11 |
| UI-10 | Aprobada / rechazada | Vuelve al elemento (UI-09, UI-06, UI-14) / el solicitante ve el motivo |
| UI-12 | Abrir una notificación | El elemento al que se refiere |
| UI-14 | Proponer cambio de rango | UI-10 |
| UI-21 | Desactivar usuario con clientes | UI-15 |
| UI-22 | Cambiar tarifas | Afecta a UI-14 (propuestas futuras) |
| UI-18 | Cerrar o reabrir periodo | UI-19 (queda auditado) |

### 3.2. Flujo de emisión de una factura puntual

![Flujo de emisión](../diagrams/nav-02-facturacion.png)

Este flujo recoge los casos que la interfaz debe resolver sin perder el trabajo del usuario: datos fiscales incompletos (bloqueo, FR-054), periodo cerrado (FR-060), aprobación necesaria y rechazada (FR-079, UC-16), cancelación con conservación del borrador (FR-119), rebote del envío (FR-063) y reintento sin duplicar la factura (FR-064, NFR-10).

## 4. Especificación de pantallas

Cada pantalla tiene su boceto con marcas numeradas; el número de la marca coincide con la primera columna de la tabla de elementos. Las situaciones recogen el éxito, los errores relevantes y las cancelaciones previstas por la especificación de casos de uso (flujos alternativos A y excepciones E).

### UI-01 — Acceso y recuperación de contraseña

- **Actor(es):** Todos los usuarios internos (superadministrador, administrador y usuario operativo)
- **Requisitos y casos de uso:** UC-01 · FR-001, FR-002, FR-005, NFR-03, NFR-15, NFR-19, NFR-29
- **Acceso:** Dirección de la aplicación, sesión caducada por inactividad o enlace de recuperación recibido por correo.
- **Objetivo:** Entrar con correo corporativo y contraseña, o recuperar la contraseña mediante un enlace temporal.

**Boceto:**

![UI-01 Acceso y recuperación de contraseña](../prototipos/UI-01-acceso.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Campo «Correo corporativo» | Correo electrónico | Se valida al salir del campo y al enviar. | Si el dominio no es el autorizado: «Usa tu correo corporativo de Turbine». |
| 2 | Campo «Contraseña» con botón de mostrar/ocultar | Contraseña (nunca se muestra salvo petición) | Enter envía el formulario. | No se indica cuál de los dos datos es incorrecto. |
| 3 | Botón «Entrar» | — | Abre la sesión y navega a UI-02. | Se deshabilita mientras se procesa (NFR-10). |
| 4 | Enlace «He olvidado mi contraseña» | — | Muestra el panel de recuperación (derecha). | — |
| 5 | Aviso de error de acceso | Motivo comprensible (credenciales, dominio, cuenta desactivada) | Permanece hasta el siguiente intento. | Mensaje con `role=alert` para lectores de pantalla. |
| 6 | Aviso de bloqueo temporal | Minutos restantes | Se muestra tras superar los intentos fallidos. | Protección básica contra fuerza bruta (NFR-29); el número de intentos es configurable (Q-09). |
| 7 | Campo «Correo» y botón «Enviar enlace» | Correo corporativo | Envía un enlace temporal; la respuesta es la misma exista o no la cuenta. | Enlace caducado: se explica y se permite pedir otro (UC-01 E4). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Sesión abierta con el rol del usuario. | UI-02 Trabajo diario. |
| Credenciales o dominio no válidos / cuenta desactivada | Aviso (5) sin revelar qué dato falla. | Permanece en UI-01. |
| Demasiados intentos | Aviso (6) y acceso limitado temporalmente. | Reintento tras el periodo indicado. |
| Sesión expirada por inactividad | Se cierra la sesión y se pide autenticarse de nuevo (A2). | UI-01; tras entrar se vuelve a la pantalla que se estaba usando. |

### UI-02 — Trabajo diario

- **Actor(es):** Todos los usuarios internos (cada uno ve solo lo permitido a su rol y a sus clientes)
- **Requisitos y casos de uso:** UC-23 (también UC-22 y UC-24 como accesos) · FR-084, FR-081, FR-089, NFR-04, NFR-32
- **Acceso:** Primera pantalla tras autenticarse (UI-01) y opción «Trabajo diario» del menú.
- **Objetivo:** Ver al entrar lo que requiere atención hoy y resolverlo con pocos clics.

**Boceto:**

![UI-02 Trabajo diario](../prototipos/UI-02-trabajo-diario.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Contadores de bloques (fichas pulsables) | Vencen pronto, vencidas, pagos por conciliar, entregas fallidas, aprobaciones, revisiones anuales | Pulsar filtra la lista inferior por ese bloque. | Cada contador es un enlace con etiqueta de texto, no solo color. |
| 2 | Lista «Requiere acción» | Tipo, elemento, cliente, importe, antigüedad | «Abrir» lleva al elemento (UI-09, UI-10, UI-11, UI-13 o UI-14) para resolverlo allí. | El servidor devuelve solo elementos permitidos al rol y a los clientes asignados. |
| 3 | Panel «Mis tareas» | Tareas heredadas por reasignación y suplencias | Abrir la tarea. | El suplente ve las tareas del titular ausente (UC-03 A3). |
| 4 | Aviso de bloque no cargado | Bloque afectado y código de incidencia | «Reintentar» recarga solo ese bloque. | El resto de bloques sigue disponible (UC-23 E1); sin detalles técnicos (NFR-28). |
| 5 | Buscador global (barra superior) | Nombre comercial, razón social, NIF, contacto, nº de factura, correo | Ctrl K o clic; abre UI-03 con resultados. | — |
| 6 | Campana de notificaciones | Número de pendientes de acción | Abre UI-12. | El número cuenta las que requieren acción, no las informativas. |
| 7 | Panel «Favoritos y recientes» | Clientes marcados y últimos consultados | Abrir la ficha (UI-05). | Comodidad, no autorización: el servidor sigue comprobando permisos (FR-089). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Se muestran los bloques con datos. | Se abre el elemento elegido. |
| Sin pendientes | Mensaje «No tienes nada pendiente hoy» (A1). | — |
| Error en un bloque | Aviso (4) con código de incidencia; resto visible. | Reintentar o continuar. |

### UI-03 — Búsqueda y listados de clientes y facturas

- **Actor(es):** Todos los usuarios internos (el operativo solo ve sus clientes y los de sus suplencias)
- **Requisitos y casos de uso:** UC-24 (y listado de entrada de UC-06, UC-07 y UC-11) · FR-087, FR-088, FR-089, NFR-04, NFR-05, NFR-06
- **Acceso:** Menú «Clientes» o «Facturas», buscador global, o desde UI-02.
- **Objetivo:** Localizar un cliente o una factura en pocos segundos, filtrar, guardar vistas y entrar a su ficha.

**Boceto:**

![UI-03 Búsqueda y listados de clientes y facturas](../prototipos/UI-03-busqueda-listados.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Pestañas «Clientes» / «Facturas» | Tipo de elemento | Cambia el listado conservando búsqueda y filtros comunes. | — |
| 2 | Campo de búsqueda | Texto libre | Busca por nombre comercial, razón social, NIF, contacto, nº de factura o correo. | Sin resultados: mensaje «No hay resultados» con sugerencia de quitar filtros (E1). |
| 3 | Filtros | Estado, país, sector, etiqueta, responsable, tipo de factura | Aplican al instante; se muestran como chips quitables. | Los valores disponibles respetan el ámbito del usuario. |
| 4 | Vistas guardadas | Nombre de la vista y filtros | «Guardar vista» crea una vista personal; el desplegable las aplica. | Nombre obligatorio y único por usuario. |
| 5 | Estrella de favorito | Marca por usuario | Alterna el favorito sin salir del listado. | Estado visible como ★/☆ y con texto accesible. |
| 6 | Fila de resultado | Nombre, NIF, país, sector, estado, responsables, deuda | Clic abre la ficha (UI-05) o la factura (UI-09). | Una URL directa a un elemento no permitido se rechaza en el servidor (E2). |
| 7 | Paginación | Rango y total | Siempre paginado en servidor. | No se carga todo el histórico en el navegador (NFR-06). |
| 8 | Botones «Nuevo cliente» e «Importar CSV» | — | Abren UI-04 y UI-07. | Solo visibles a quien tenga permiso. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Listado paginado con el total. | Abrir ficha o factura. |
| Sin resultados | Mensaje con el criterio aplicado y botón «Quitar filtros». | Permanece en UI-03. |
| Acceso a elemento no permitido por URL | Mensaje «No tienes acceso a este elemento» (403). | UI-02. |

### UI-04 — Alta y edición de cliente

- **Actor(es):** Usuario operativo (solo sus clientes en edición), administrador y superadministrador
- **Requisitos y casos de uso:** UC-06 · FR-009, FR-017, FR-017.1, FR-018 a FR-026, FR-088, FR-119 a FR-121, NFR-04
- **Acceso:** Botón «Nuevo cliente» (UI-03), «Editar» en la ficha (UI-05) o «Continuar borrador».
- **Objetivo:** Dar de alta un cliente estándar en menos de un minuto con valores por defecto y con todos los datos necesarios para facturar.

**Boceto:**

![UI-04 Alta y edición de cliente](../prototipos/UI-04-alta-cliente.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Aviso de posible duplicado | Cliente coincidente por identificador fiscal | «Ver ficha» abre la existente; «Continuar de todas formas» permite seguir. | Nunca se fusionan fichas automáticamente (RB-15, FR-020). |
| 2 | Datos comerciales y fiscales | Nombre comercial, razón social, identificador fiscal, país, moneda, impuesto, domicilio fiscal | País, moneda e impuesto llegan con valores habituales editables. | El formato del identificador depende del país (no se asume NIF español). Error: «Falta el NIF fiscal». |
| 3 | Contactos del cliente | Nombre, correo, teléfono, rol (facturación, impago), idioma, consentimiento de WhatsApp, activo | Añadir, editar o marcar inactivo; al menos un contacto de facturación activo. | Eliminar el único contacto de facturación de un cliente activo avisa (E2). |
| 4 | Asignación: titular y suplente | Dos usuarios operativos distintos | Selectores con búsqueda; ambos obligatorios. | «Elige dos usuarios distintos» si falta uno o coinciden (UC-06 E1; RB-12). |
| 5 | Plazo de pago pactado y etiquetas | Días (opcional), sector, ubicación, etiquetas | El plazo pactado prevalece sobre el general (RB-01). | Valor numérico positivo. |
| 6 | Indicador de borrador | Hora del último guardado automático | Guarda sin pulsar nada; «Guardar borrador» lo fuerza. | Si se cierra por error, se recupera al volver (FR-119). |
| 7 | Botones «Crear cliente» y «Cancelar» | — | Crear valida y abre UI-05; Cancelar conserva el borrador. | Los errores se listan arriba y se marcan en cada campo (FR-120); ningún campo se pierde. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Cliente creado con estado inicial y titular/suplente asignados; mensaje de confirmación. | UI-05 Ficha de cliente (pestaña Suscripción disponible). |
| Datos obligatorios inválidos | Resumen de errores y campos marcados. | Permanece en UI-04 sin perder lo escrito. |
| Posible duplicado | Aviso (1) con decisión del usuario. | Continuar en UI-04 o abrir la ficha existente (UI-05). |
| Cancelación | Se conserva el borrador y se informa. | UI-03. |

### UI-05 — Ficha de cliente

- **Actor(es):** Usuario operativo (clientes asignados), administrador y superadministrador
- **Requisitos y casos de uso:** UC-06 (A2), UC-10, UC-08 y UC-28 (A1: línea temporal), accesos a UC-11, UC-20 y UC-03 · FR-009, FR-016, FR-024, FR-025, FR-113 a FR-118, FR-117, FR-118, RB-09, RB-18
- **Acceso:** Resultado de UI-03, favoritos y recientes de UI-02, o tras crear el cliente en UI-04.
- **Objetivo:** Ver todo lo que importa de un cliente (estado, saldo, suscripción, contactos, historia) y operar sobre él.

**Boceto:**

![UI-05 Ficha de cliente](../prototipos/UI-05-ficha-cliente.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Cabecera del cliente | Nombre, estado, titular y suplente, país y moneda | El menú «⋯» ofrece Editar, Pausar, Solicitar baja, Reactivar y Reasignar. | Las acciones no permitidas por el estado aparecen deshabilitadas con explicación. |
| 2 | Tarjeta de saldo | Facturado, cobrado y pendiente (no se confunden saldo y facturación) | Pulsar una cifra muestra las facturas que la componen. | Cada cifra se puede reconciliar con filas concretas. |
| 3 | Pestañas | Resumen, Contactos, Suscripción, Facturas, Incidencias, Adjuntos, Línea temporal | Cambian el contenido sin recargar la ficha. | La pestaña activa se indica por texto y subrayado. |
| 4 | Línea temporal | Alta, cambios de responsable y de tarifa, facturas, pagos, incidencias, pausas, baja, reactivación | Cada evento enlaza con su elemento. | Es una vista de negocio; la auditoría completa está en UI-19. |
| 5 | Diálogo «Solicitar baja» | Fecha efectiva y motivo; deuda pendiente consultada | Si hay deuda: se detienen las nuevas mensualidades desde la fecha y el recobro continúa. | Texto explícito de las consecuencias antes de confirmar (UC-10, RB-09). |
| 6 | Aviso de deuda en baja | Importe pendiente y facturas afectadas | «Ver facturas» abre UI-03 filtrado. | La baja no borra al cliente ni su deuda (borrado lógico, FR-117). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito (baja sin deuda) | Recurrencia cerrada en la fecha efectiva y cliente inactivo. | Ficha con estado «Inactivo»; opción «Reactivar». |
| Baja con deuda pendiente | Se avisa (6); se registra la baja y continúa el recobro. | Ficha con estado «Baja solicitada». |
| Cancelación del diálogo | No se cambia nada. | Ficha. |
| Estado incompatible o ficha inexistente | Mensaje con el motivo (UC-10 E1). | UI-03. |

### UI-06 — Alta y gestión de la suscripción

- **Actor(es):** Usuario operativo (clientes asignados), administrador y superadministrador
- **Requisitos y casos de uso:** UC-08 (con UC-14 para la factura inicial y UC-16 para excepciones) · FR-031, FR-033, FR-037 a FR-043, FR-042.1, FR-043.1, FR-079, RB-02, RB-05, A-16
- **Acceso:** Pestaña «Suscripción» de la ficha (UI-05) o paso posterior al alta del cliente.
- **Objetivo:** Activar la relación mensual de un cliente con su tarifa, ver el prorrateo antes de confirmar, registrar excepciones comerciales y pausar.

**Boceto:**

![UI-06 Alta y gestión de la suscripción](../prototipos/UI-06-suscripcion.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Rango y tarifa sugeridos | Rango según facturación anual declarada y precio mensual | El rango se propone; el usuario puede cambiarlo. | El precio sale de la tabla de tarifas configurada (UI-22), no está en el código. |
| 2 | Fecha de inicio | Fecha | Fecha futura: el cliente queda «Pendiente de activación» sin facturas ni recordatorios hasta ese día. | No se permite una fecha anterior al cierre de periodo. |
| 3 | Excepciones comerciales | Descuento (%) y duración, mes gratuito, precio pactado, no cobrar prorrateo | Cada excepción se marca expresamente. | Si supera el umbral se avisa «Requiere aprobación» (UC-16). |
| 4 | Previsualización del cálculo | Días, regla de prorrateo, importe, impuesto, total y primera mensualidad completa | Se recalcula al cambiar fecha o excepciones; usa la misma estrategia que la factura real. La regla de prorrateo (A-16) es una propuesta pendiente de validar con el cliente. | Se ve antes de confirmar (FR-042); regla única documentada (A-16, pendiente de validar). |
| 5 | Aviso «Requiere aprobación» | Motivo | Al confirmar se crea la solicitud (UI-10) y la suscripción queda pendiente. | Se explica por qué está pendiente. |
| 6 | Pausar suscripción | Motivo, fecha de inicio, reactivación prevista | Durante la pausa no se generan mensualidades; el cliente y su deuda antigua siguen. | Al llegar la fecha prevista se avisa al responsable (FR-039). |
| 7 | Botón «Confirmar alta» | — | Activa o deja pendiente la suscripción y genera la factura inicial prorrateada. | Bloquea e indica qué falta si el cliente no tiene datos fiscales (E1). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Suscripción activa o pendiente de activación; factura inicial prorrateada generada. | UI-05 (pestaña Suscripción). |
| Faltan datos fiscales | Aviso «No se puede activar: falta el domicilio fiscal» con enlace para completarlo. | UI-04 en edición. |
| Requiere aprobación | Se informa del motivo y de quién resolverá. | UI-10 (solicitud) y seguimiento en UI-02. |
| Cancelación | No se guarda nada. | UI-05. |

### UI-07 — Importar clientes desde CSV

- **Actor(es):** Usuario operativo, administrador y superadministrador
- **Requisitos y casos de uso:** UC-07 · FR-019, FR-027, FR-028, FR-029, FR-030, NFR-11
- **Acceso:** Botón «Importar CSV» de UI-03.
- **Objetivo:** Cargar clientes de forma masiva con control previo: mapear columnas, revisar errores y duplicados y confirmar.

**Boceto:**

![UI-07 Importar clientes desde CSV](../prototipos/UI-07-importar-csv.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Indicador de pasos | 1 Subir · 2 Mapear · 3 Revisar · 4 Resumen | Se puede volver a un paso anterior sin perder el fichero. | Paso actual indicado con texto y color. |
| 2 | Contadores de la revisión | Filas totales, válidas, con error y posibles duplicados | Informativos. | El recuento cuadra con la tabla inferior. |
| 3 | Tabla de previsualización | Fila, nombre, NIF, país y estado de la fila (OK, error con motivo, duplicado) | Filtrable por estado; paginada. | Cada error dice qué columna y qué regla falla («NIF vacío»). |
| 4 | Política de importación | Importar solo filas válidas / cancelar y corregir | Condiciona el botón de confirmación. | Política definida por el equipo (UC-07 A2). |
| 5 | Descargar errores | CSV con las filas rechazadas y el motivo | Permite corregir el fichero y volver a cargarlo. | Codificación UTF-8 sin caracteres rotos (tildes, nombres extranjeros). |
| 6 | Botón «Importar 1.153 filas» | Número de filas que se importarán | Ejecuta la importación en segundo plano y abre el resumen. | La cifra del botón evita sorpresas; sin doble envío (NFR-10). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Resumen: creados, actualizados, rechazados y motivos; la operación queda registrada. | UI-03 con el filtro «Importados». |
| Formato o codificación no válidos | El fichero se rechaza con el motivo (UC-07 E1). | Paso 1. |
| Todas las filas con error | El botón de importar queda deshabilitado y se sugiere descargar errores. | Corregir y volver a cargar. |
| Cancelación | No se crea ningún cliente. | UI-03. |

### UI-08 — Editor de factura puntual y presupuesto

- **Actor(es):** Usuario operativo (clientes asignados con permiso de crear facturas), administrador y superadministrador
- **Requisitos y casos de uso:** UC-11 y UC-12 (vista previa y emisión; UC-13 y UC-16 como consecuencia) · FR-010, FR-044 a FR-047, FR-051 a FR-058, FR-079, FR-119, NFR-04, NFR-10, NFR-12, NFR-17
- **Acceso:** «Nueva factura» en la ficha (UI-05), «Rectificar» en UI-09 (editor en modo rectificativa) o «Convertir en factura» desde un presupuesto aceptado.
- **Objetivo:** Preparar una factura puntual (o un presupuesto) con varias líneas, revisarla en vista previa y emitirla sin errores ni duplicados.

**Boceto:**

![UI-08 Editor de factura puntual y presupuesto](../prototipos/UI-08-editor-factura.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Pestañas «Factura puntual» / «Presupuesto» | Tipo de documento | El presupuesto se envía, se marca aceptado o rechazado y se convierte en factura reutilizando líneas. | El presupuesto y la factura conservan identidad e historial propios. |
| 2 | Cliente, serie y fechas | Cliente, serie (se asigna al emitir), emisión, vencimiento, moneda | El vencimiento propone el plazo del cliente o el general; es editable. | Un vencimiento inusual exigirá aprobación (FR-079). |
| 3 | Líneas de la factura | Concepto, cantidad, precio unitario, descuento, impuesto, subtotal | Añadir, duplicar, ordenar o quitar línea; el subtotal se recalcula. | Cantidad y precio inválidos se marcan en la celda (UC-11 E1). Importes con precisión decimal (NFR-12). |
| 4 | Buscador de conceptos frecuentes | Catálogo ligero con precio orientativo e impuesto por defecto | Rellena una línea; después se pueden ajustar descripción y precio. | Cambiar el catálogo no altera facturas existentes (RB-13). |
| 5 | Totales | Base imponible, impuestos por tipo, total | Calculados en servidor y mostrados tal cual se guardarán y saldrán en el PDF. | Los totales cuadran al céntimo. |
| 6 | Avisos y bloqueos previos a emitir | Datos fiscales que faltan; importe atípico para el cliente | El bloqueo impide emitir e indica qué falta; la advertencia no bloquea. | Una factura emitida no se edita después: se rectifica (UC-15). |
| 7 | Vista previa | PDF con marca de agua «BORRADOR» | Actualiza al editar; incluye logotipo, datos fiscales, líneas, impuestos y datos de soporte. | La marca de agua desaparece solo en el PDF definitivo emitido. |
| 8 | Botones «Guardar borrador», «Vista previa completa» y «Emitir y enviar» | — | Emitir asigna serie y número, genera el PDF y lo envía; si hay excepciones pide aprobación y lo explica. | Se deshabilita al pulsar; un doble clic no duplica ni consume otro número (NFR-10, UC-12 E2). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Factura emitida con número único, PDF conservado y envío en curso. | UI-09 Detalle de factura. |
| Faltan datos fiscales | Bloqueo (6) con el dato que falta y enlace a la ficha. | UI-04 en edición; el borrador se conserva. |
| Requiere aprobación | La factura queda «Pendiente de aprobación» con el motivo visible. | UI-10; se emite al aprobarse. |
| Periodo cerrado | Mensaje «El periodo está cerrado; solo procede el procedimiento excepcional auditado» (E3). | Cambiar la fecha o pedir apoyo. |
| Cierre accidental de la pestaña | El borrador se recupera al volver (FR-119). | UI-08 con lo escrito. |

### UI-09 — Detalle de factura

- **Actor(es):** Usuario operativo (clientes asignados), administrador y superadministrador (rectificar y cancelar deuda: administrador)
- **Requisitos y casos de uso:** UC-12, UC-13, UC-15, UC-17 (consulta), UC-18 (A1), UC-19 y UC-21 · FR-048, FR-049, FR-056, FR-061 a FR-065, FR-066, FR-070, FR-070.1, FR-071 a FR-075, FR-125 a FR-127, A-14, RB-18
- **Acceso:** Desde UI-02, UI-03, UI-05, UI-10 o UI-11, o tras emitir en UI-08.
- **Objetivo:** Conocer el estado completo de una factura (documento, entrega y cobro), operar sobre ella y entender qué pasó.

**Boceto:**

![UI-09 Detalle de factura](../prototipos/UI-09-detalle-factura.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Tres estados independientes | Documento (borrador…rectificada), entrega (cola…rebotada) y cobro (pendiente, vencida, pagada, incobrable) | Solo lectura; cada uno con su texto y color. | «Pagada» solo aparece si hay cobro conciliado; incobrable, anulada y rectificada nunca equivalen a pagada (RB-18). |
| 2 | Barra de acciones | Descargar PDF, Reenviar, Rectificar, Pausar seguimiento, Declarar incobrable | Se habilitan según el estado y el rol (el estado del documento decide qué es posible). | Rectificar y declarar incobrable piden permiso administrativo y aprobación (UI-10). |
| 3 | Resumen económico | Base, impuestos, total, cobrado y pendiente | Pulsar «Pendiente» muestra los movimientos asociados. | Importes con precisión decimal; coinciden con el PDF. |
| 4 | Pestañas | Líneas, Envíos, Cobros, Comentarios, Adjuntos, Historial | Cambian el contenido sin salir de la factura. | El historial recoge quién cambió qué y cuándo (FR-048). |
| 5 | Tabla de envíos | Fecha, canal, destinatario, estado, original o reintento, plantilla y versión usada | «Corregir contacto y reintentar» reenvía el mismo documento. | Un reintento nunca crea otra factura ni otro número (FR-064). |
| 6 | Aviso de rebote | Destinatario e incidencia abierta | Enlace a la incidencia (UI-13). | La factura no se marca como notificada hasta que haya un envío correcto (FR-063). |
| 7 | Seguimiento de cobro | Próximo recordatorio, plazo pactado, pausa con motivo y fecha de revisión | «Pausar seguimiento» exige motivo y fecha de revisión. | Durante la pausa no salen correos, pero internamente sigue pendiente y alguien debe revisarla (FR-075). |
| 8 | Panel de comentarios y adjuntos | Comentarios con menciones y notas restringidas a administradores; adjuntos con tipo y descripción | Menciona con @; descarga según permisos. | Mencionar a quien no tiene acceso se impide (UC-21 E2). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito (reenvío) | Nuevo intento marcado como reintento; estado de entrega actualizado. | UI-09. |
| Rebote o fallo de envío | Aviso (6), incidencia abierta y responsable notificado. | Corregir contacto y reintentar, o UI-13. |
| Factura emitida con error | El botón Rectificar abre el editor en modo rectificativa; no hay edición directa. | UI-08 (rectificativa) y UI-10 si requiere aprobación. |
| Periodo cerrado | Acciones económicas deshabilitadas con explicación. | Procedimiento excepcional auditado (UI-18). |

### UI-10 — Bandeja de aprobaciones

- **Actor(es):** Usuario operativo (solicita y consulta las suyas), administrador (resuelve) y superadministrador (resuelve por encima del umbral)
- **Requisitos y casos de uso:** UC-16 (origen en UC-08, UC-09, UC-12, UC-15 y UC-19) · FR-036, FR-050, FR-070, FR-079, FR-080, FR-080.1, FR-080.2, A-13, RB-11
- **Acceso:** Menú «Aprobaciones», aviso en UI-02 o notificación (UI-12).
- **Objetivo:** Resolver con criterio (y rapidez, también desde el móvil) las operaciones sensibles pendientes, entendiendo por qué requieren aprobación.

**Boceto:**

![UI-10 Bandeja de aprobaciones](../prototipos/UI-10-aprobaciones.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Pestañas | Pendientes de mí, Mis solicitudes, Resueltas | El solicitante ve su estado (pendiente, aprobada, rechazada) y el comentario del aprobador. | Contador de pendientes en la pestaña. |
| 2 | Lista de solicitudes | Tipo, cliente, solicitante, importe, antigüedad | Seleccionar muestra el detalle a la derecha. | Ordenada por antigüedad; las más antiguas resaltadas. |
| 3 | «Por qué requiere aprobación» | Regla que se activó y quién debe resolver | Texto explicativo generado desde la regla configurada. | Permite entender el motivo sin consultar a nadie. |
| 4 | Datos del cambio (antes / después) | Descuento, precio, importe, factura o deuda afectados | Enlace al elemento afectado. | Se ve exactamente qué se aprobará. |
| 5 | Comentario del aprobador | Texto libre | Se guarda y se notifica al solicitante. | Obligatorio al rechazar. |
| 6 | Botones «Aprobar» y «Rechazar» | — | Aprobar continúa la operación original; rechazar la cancela y notifica. | Tras pulsar, se deshabilitan hasta recibir respuesta (NFR-10). |
| 7 | «Reasignar aprobación» | Administrador destino | Cambia el aprobador si el original no está disponible. | La reasignación queda registrada (FR-080.2). |
| 8 | Aviso de separación de funciones | Motivo | Impide aprobar la propia solicitud cuando la regla lo exige. | El botón Aprobar se deshabilita y se explica (UC-16 E1). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito (aprobada) | La operación original continúa y se notifica al solicitante. | Se vuelve al elemento (UI-09, UI-06, UI-14…). |
| Rechazada | La operación se cancela con el comentario visible. | Bandeja; el solicitante ve la decisión. |
| Autoaprobación | Aviso (8) y botón deshabilitado. | Reasignar o esperar a otro aprobador. |
| Importe sobre el umbral del administrador | Se indica que lo resuelve el superadministrador (A1). | Reasignación automática al nivel superior. |

### UI-11 — Cobros y conciliación

- **Actor(es):** Usuario operativo (cobros de sus clientes), administrador y superadministrador
- **Requisitos y casos de uso:** UC-17 · FR-011, FR-066 a FR-069, FR-067.1, FR-067.2, FR-069.1, NFR-10, NFR-17, NFR-27, RB-10, RB-18
- **Acceso:** Menú «Cobros», aviso «Por conciliar» de UI-02 o pestaña Cobros de UI-09.
- **Objetivo:** Revisar los cobros que el sistema no ha podido asociar con certeza, resolver diferencias y poder deshacer una conciliación errónea con trazabilidad.

**Boceto:**

![UI-11 Cobros y conciliación](../prototipos/UI-11-conciliacion.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Pestañas | Por conciliar, Conciliados, Con diferencia | Contador de cada estado. | — |
| 2 | Lista de movimientos | Fecha, fuente (Stripe simulado), referencia, importe, concepto | Seleccionar abre el detalle. | Un evento repetido se ignora y se muestra «duplicado ignorado» (FR-067.1). |
| 3 | Facturas candidatas | Facturas con puntuación y motivo de coincidencia (importe, referencia, cliente) | «Conciliar con esta» asocia el movimiento. | Si hay varias candidatas con el mismo importe nunca se elige sola: la decide una persona. |
| 4 | Diferencia de importe | Esperado, recibido y diferencia (faltante o sobrante) | El movimiento se asocia pero la factura no pasa a pagada. | Se señala la diferencia en rojo (FR-068, RB-10). |
| 5 | Conclusión de la revisión | Texto y decisión (a la espera de cobro, aceptada por dirección…) | Registra quién y cuándo revisó. | Obligatoria para cerrar una diferencia (FR-069). |
| 6 | «Revertir conciliación» | Motivo | Deshace sin borrar el evento; queda quién la hizo, quién la revirtió y por qué. | Motivo obligatorio; confirmación explícita (FR-069.1). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Factura asociada; si el total coincide, pasa a «Pagada» y se notifica al responsable. | UI-09 o siguiente movimiento. |
| Cobro sin referencia clara | Permanece «Por conciliar» con candidatas. | Decisión manual. |
| Importe distinto | Se muestra la diferencia (4) y no se marca como pagada. | Registrar conclusión. |
| Evento duplicado | Se responde «ya procesado»: no se crea un segundo cobro ni se cambia el saldo; queda constancia. | — |
| Fallo al guardar la conciliación | El registro del cobro y el cambio de saldo son una sola operación: si falla, no se guarda ninguna de las dos y se muestra «No se ha podido conciliar; inténtalo de nuevo». | Reintentar; el cobro sigue «Por conciliar». |

### UI-12 — Notificaciones y alertas

- **Actor(es):** Todos los usuarios internos (el administrador además ve la bandeja global)
- **Requisitos y casos de uso:** UC-22 · FR-081, FR-082, FR-083, FR-085, FR-086, RB-16
- **Acceso:** Campana de la barra superior, menú o enlace desde UI-02.
- **Objetivo:** Recibir los eventos relevantes, distinguir los informativos de los que requieren acción y elegir qué recibir y por dónde.

**Boceto:**

![UI-12 Notificaciones y alertas](../prototipos/UI-12-notificaciones.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Pestañas y selector de bandeja | Todas, Requieren acción, Informativas; Mi bandeja / Global (administrador) | Filtran la lista. | La bandeja global solo la ve el administrador. |
| 2 | Notificación que requiere acción | Título, cliente, prioridad, hora y estado «Pendiente» | «Abrir» lleva al elemento; se resuelve atendiendo lo notificado. | No tiene botón «Marcar leída»: leído no es resuelto (RB-16). |
| 3 | Notificación informativa | Título, cliente y hora | «Marcar leída» la archiva. | Solo estas se pueden marcar como leídas. |
| 4 | Aviso al intentar marcar como leída una que requiere acción | Motivo | La notificación sigue pendiente. | UC-22 E1. |
| 5 | Preferencias de recepción | Por tipo de evento: en la aplicación, por correo o resumen diario | Cambios inmediatos. | El superadministrador puede reducir el ruido sin perder alertas obligatorias. |
| 6 | Alertas configurables | Regla, umbral y destinatario (p. ej. «factura vencida más de 15 días») | Añadir, activar o desactivar. | Solo reglas dentro del conjunto cerrado de condiciones y de los permisos del usuario (FR-085). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Estado actualizado (leída) y contador de la campana descontado. | UI-12. |
| Marcar leída una que requiere acción | Aviso (4); permanece pendiente. | Abrir y resolver. |
| Sin notificaciones | Mensaje «Todo al día». | — |

### UI-13 — Incidencias de facturación

- **Actor(es):** Usuario operativo (clientes asignados), administrador y superadministrador (notas restringidas: administrador)
- **Requisitos y casos de uso:** UC-20 y UC-21 · FR-076, FR-077, FR-078, FR-012, FR-125 a FR-127, NFR-16, NFR-25
- **Acceso:** Menú «Incidencias», aviso de rebote en UI-09 o pestaña Incidencias de UI-05.
- **Objetivo:** Dar seguimiento interno a un problema de facturación, con comentarios, adjuntos y resolución, sin ser un sistema de tickets para clientes.

**Boceto:**

![UI-13 Incidencias de facturación](../prototipos/UI-13-incidencias.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Lista de incidencias | Título, cliente, factura, prioridad, estado, responsable | Seleccionar abre el detalle; filtros por estado, prioridad y responsable. | Un operativo solo ve las de sus clientes. |
| 2 | Botón «+ Nueva incidencia» | Cliente, factura (opcional), título, prioridad, responsable | Crea la incidencia; también se crean automáticamente (p. ej. rebote). | Las automáticas indican su origen. |
| 3 | Cabecera de la incidencia | Estado (abierta, en curso, cerrada), prioridad, responsable, cliente y factura | Cambios con registro. | — |
| 4 | Casilla «Pausar recordatorios de la factura» | Sí/No | Mientras la incidencia afecta al cobro, la factura no recibe avisos automáticos. | Se reactivan al cerrar o reanudar; queda visible en UI-09. |
| 5 | Hilo de comentarios | Texto, autor, fecha, menciones | Escribir con @ para mencionar; notifica a la persona mencionada. | No se puede mencionar a quien no tiene acceso al elemento (UC-21 E2). |
| 6 | Comentario restringido | Solo administradores | Casilla «Solo administradores» al comentar. | Un operativo no ve estas notas. |
| 7 | Adjuntos | Nombre, tipo, descripción y tamaño | Subir y descargar según permisos del cliente o factura. | Formatos y tamaños limitados; un archivo ejecutable se rechaza con el motivo (NFR-25). |
| 8 | «Cerrar incidencia» | Resolución (obligatoria) | Cierra y reactiva los recordatorios si estaban pausados. | No deja cerrar sin resolución (UC-20 E1). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito (cierre) | Incidencia cerrada con su resolución y recordatorios reactivados. | Lista; la factura (UI-09) lo refleja. |
| Adjunto no permitido | Mensaje con formatos y tamaño permitidos. | Elegir otro archivo. |
| Cerrar sin resolución | El campo se marca y se explica. | Completar resolución. |
| Incidencia automática por rebote | Aparece ya abierta con el contexto del envío. | Corregir contacto en UI-09 y cerrar. |

### UI-14 — Revisión anual de tarifa

- **Actor(es):** Usuario operativo (sus clientes), administrador y superadministrador (aprueba)
- **Requisitos y casos de uso:** UC-09 (con UC-16) · FR-032, FR-034, FR-035, FR-036, FR-036.1, RB-04
- **Acceso:** Menú «Revisión de tarifas» o aviso «Revisiones anuales» de UI-02.
- **Objetivo:** Revisar una vez al año el rango de facturación de cada cliente, con dato y fuente, y aprobar con control el cambio de tarifa sin tocar el pasado.

**Boceto:**

![UI-14 Revisión anual de tarifa](../prototipos/UI-14-revision-tarifa.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Cabecera de la campaña | Año, pendientes y progreso | Muestra cuántos clientes quedan por revisar. | — |
| 2 | Estado de cada revisión | Pendiente de dato, pendiente de aprobación, aprobada, rechazada | Filtra la tabla. | Si el dato no está disponible la revisión queda pendiente (A1). |
| 3 | Facturación anual verificada | Importe, fuente y fecha del dato | Entrada manual (o fuente simulada) con referencia. | Fuente y fecha son obligatorias. |
| 4 | Rango propuesto | Rango calculado según la tabla de tarifas | Se calcula solo; no se aplica solo. | Siempre hay validación humana (FR-036). |
| 5 | Cambio de precio | Precio actual → precio nuevo y diferencia | Informativo. | Se registra quién aprueba, cuándo y los dos precios (FR-034). |
| 6 | Fecha de efecto | Fecha desde la que aplica | Editable antes de aprobar. | No se emiten facturas retroactivas (FR-036.1). |
| 7 | Botones «Aprobar» y «Rechazar» | Comentario | Aprobar crea la solicitud o la resuelve según el rol; rechazar mantiene la tarifa. | Si hay que aprobar por otro rol, se explica. |
| 8 | Aviso de impacto de una corrección antigua | Meses afectados e importe potencial | El sistema calcula, pero no emite nada. | Cualquier regularización exige una acción explícita y aprobada (UC-09 E1). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito (aprobada) | Nueva tarifa con fecha de efecto; las facturas anteriores no cambian. | UI-14. |
| Dato no disponible | La revisión queda pendiente y avisa al responsable. | Introducir el dato más tarde. |
| Rechazada | Se mantiene la tarifa actual. | UI-14. |
| Corrección de una revisión anterior | Aviso (8) con impacto. | UI-10 para aprobar la regularización. |

### UI-15 — Asignación de clientes y acciones masivas

- **Actor(es):** Administrador y superadministrador
- **Requisitos y casos de uso:** UC-03 · FR-008, FR-013 a FR-016, FR-014.1, FR-026, FR-122 a FR-124, NFR-13, RB-12
- **Acceso:** Menú «Asignaciones» o «Reasignar» en la ficha (UI-05); también al desactivar un usuario con clientes (UI-21).
- **Objetivo:** Asignar y reasignar titular y suplente de uno o varios clientes, activar al suplente cuando el titular falta y hacerlo con control previo y resultado claro.

**Boceto:**

![UI-15 Asignación de clientes y acciones masivas](../prototipos/UI-15-asignaciones.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Selección múltiple | Casillas por fila y «seleccionar todos los filtrados» | Activa la barra de acciones. | Se indica si la selección es de la página o de todos los filtrados. |
| 2 | Barra de acciones masivas | Número de elementos afectados | Reasignar, etiquetar o exportar la selección. | Siempre muestra a cuántos afecta antes de ejecutar (FR-123). No existe acción masiva «marcar como pagadas». |
| 3 | Selector de titular y suplente | Dos usuarios operativos distintos | Búsqueda por nombre. | «Elige dos usuarios distintos» si falta uno o coinciden (UC-03 E1). |
| 4 | Resumen de impacto | Clientes y tareas pendientes que se transferirán al nuevo titular | Solo informativo. | El histórico seguirá indicando quién hizo cada acción (FR-016). |
| 5 | Botón «Confirmar reasignación» | — | Ejecuta en segundo plano y abre el resultado. | Pide confirmación explícita porque es sensible; se deshabilita al pulsar (NFR-10). |
| 6 | Resultado con éxitos y errores | Contadores y detalle por cliente con motivo | Los errores permiten reintentar solo los fallidos. | Un error en un cliente no detiene los demás (UC-03 E2). |
| 7 | «Activar suplente» | Cliente y motivo (baja, vacaciones, fallo) | El suplente asume la gestión sin perder la titularidad. | Queda registrado (FR-014.1). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Resultado «20 correctas»; tareas transferidas. | UI-15 con los clientes actualizados. |
| Éxito parcial | Resultado «18 correctas · 2 con error» y motivo por cliente. | Reintentar los fallidos. |
| Mismo usuario como titular y suplente | No se permite guardar y se explica la regla. | Corregir selección. |
| Cancelación | No se cambia nada. | UI-15. |

### UI-16 — Informes y exportaciones

- **Actor(es):** Administrador y superadministrador (el operativo exporta solo sus clientes desde los listados)
- **Requisitos y casos de uso:** UC-25 (con UC-24 para exportar desde listados) · FR-090 a FR-093, FR-100 a FR-102, FR-111, NFR-11
- **Acceso:** Menú «Informes».
- **Objetivo:** Generar un informe con filtros claros, obtenerlo en segundo plano si es grande y descargarlo sabiendo con qué datos y a qué hora se generó.

**Boceto:**

![UI-16 Informes y exportaciones](../prototipos/UI-16-informes.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Catálogo de informes | Antigüedad de deuda, facturación por periodo, cobros, clientes en riesgo, actividad por usuario | Seleccionar uno abre sus filtros. | Cada administrador solo ve los informes de su ámbito. |
| 2 | Filtros | Periodo, cliente, responsable, estado, rango | Se validan antes de generar. | Un periodo inválido (inicio posterior al fin) se marca en el campo (FR-091). |
| 3 | Vista previa y totales | Primeras filas y total de registros e importes | Indica la hora de generación y los criterios aplicados. | Los totales coinciden con el dashboard (UI-17) para el mismo criterio (AD-11). |
| 4 | Formato de exportación | CSV o PDF | Se elige antes de exportar. | Las exportaciones respetan los permisos del usuario (FR-093). |
| 5 | Botón «Generar y exportar» | — | Si el volumen es grande se genera en segundo plano y se avisa al terminar. | Se deshabilita al pulsar (NFR-10). |
| 6 | Mis exportaciones | Nombre, hora, formato, estado y descarga | Descarga cuando está lista; las caducadas se regeneran. | Las exportaciones masivas de datos sensibles quedan auditadas (FR-101); llevan fecha, filtros y usuario (FR-100). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Archivo listo con marca de hora y criterios. | Descarga desde (6). |
| Informe grande | Mensaje «Te avisaremos cuando esté listo» y fila «En proceso». | Notificación al terminar (UI-12). |
| Filtros inválidos | Campo marcado con el motivo. | Corregir y repetir. |
| Sin resultados | Mensaje «No hay datos para estos filtros». | Ampliar filtros. |

### UI-17 — Dashboard financiero

- **Actor(es):** Administrador y superadministrador
- **Requisitos y casos de uso:** UC-26 · FR-094 a FR-098, NFR-06, NFR-12, AD-11
- **Acceso:** Menú «Dashboard financiero».
- **Objetivo:** Ver de un vistazo la salud financiera y poder explicar cada cifra: de dónde sale, con qué criterio y con qué facturas.

**Boceto:**

![UI-17 Dashboard financiero](../prototipos/UI-17-dashboard.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Selector de periodo | Mes, trimestre, año | Recalcula todas las cifras. | Fecha y hora del último cálculo visibles. |
| 2 | Cifras clave | Facturado, cobrado, pendiente, vencido, % de cobro | Cada cifra es pulsable. | Facturado = cobrado + pendiente: el dashboard avisa si no cuadra. |
| 3 | Gráfico de evolución | Facturado y cobrado por mes | Pasar el ratón muestra el valor exacto. | Misma información en tabla para accesibilidad (NFR-14). |
| 4 | Antigüedad de la deuda | Tramos 0–30, 31–60, más de 60 días | Pulsar un tramo abre el listado de facturas. | Coincide con UI-16 para el mismo periodo. |
| 5 | Clientes con más deuda | Cliente, importe y días de retraso | Pulsar abre la ficha (UI-05). | Solo clientes dentro del ámbito del usuario. |
| 6 | Panel «Cómo se calcula» | Definición, criterio, fecha de corte y facturas incluidas | Se abre al pulsar una cifra. | Permite a un administrador justificar cualquier número (AD-11). |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Cifras y gráficos actualizados con hora de cálculo. | UI-17. |
| Periodo sin datos | Mensaje «No hay facturación en este periodo». | Cambiar periodo. |
| Cálculo en curso | Indicador de carga y última cifra válida marcada como anterior. | Esperar. |
| Cifras que no cuadran | Aviso con enlace a la comprobación de integridad (UI-23). | Revisar. |

### UI-18 — Cierre de periodos

- **Actor(es):** Administrador (cierra el periodo) y superadministrador (permiso superior para reabrirlo)
- **Requisitos y casos de uso:** UC-27 · FR-059, FR-059.1, FR-060, RB-08
- **Acceso:** Menú «Cierre de periodos».
- **Objetivo:** Cerrar un periodo contable con comprobaciones previas visibles y, si es imprescindible, reabrirlo con un procedimiento excepcional auditado.

**Boceto:**

![UI-18 Cierre de periodos](../prototipos/UI-18-cierre-periodos.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Listado de periodos | Periodo, estado (abierto, cerrado) y quién cerró | Seleccionar muestra el detalle. | — |
| 2 | Comprobaciones previas | Facturas en borrador, envíos pendientes, cobros por conciliar, aprobaciones abiertas | Cada punto enlaza con su listado. | No se puede cerrar con comprobaciones bloqueantes en rojo. |
| 3 | Botón «Cerrar periodo» | — | Pide confirmación explícita; efecto no reversible salvo procedimiento excepcional. | Solo administradores (FR-059). |
| 4 | Procedimiento excepcional de reapertura | Motivo, alcance y aprobador | Registra quién, cuándo, por qué y qué cambió. | Exige permiso superior y motivo; queda en la auditoría (FR-059.1, UI-19). |
| 5 | Aviso de periodo cerrado | Mensaje en editor y detalle de factura | Bloquea cambios económicos del periodo. | Coherente con UI-08 y UI-09. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Periodo cerrado y marcado en listados. | UI-18. |
| Comprobación bloqueante | Botón deshabilitado con el motivo. | Resolver pendiente. |
| Reapertura | Periodo abierto de nuevo con rastro completo. | UI-19. |

### UI-19 — Auditoría

- **Actor(es):** Administrador y superadministrador
- **Requisitos y casos de uso:** UC-28 · FR-016, FR-025, FR-101, FR-104, FR-109, AD-09
- **Acceso:** Menú «Auditoría» o enlace desde cualquier historial.
- **Objetivo:** Consultar quién hizo qué, cuándo y con qué antes y después, sin posibilidad de modificar el registro.

**Boceto:**

![UI-19 Auditoría](../prototipos/UI-19-auditoria.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Filtros | Usuario, acción, entidad, cliente y fechas | Combinables; se guardan como vista. | Fechas validadas. |
| 2 | Registro de eventos | Fecha y hora, usuario, acción, entidad, resultado | Seleccionar abre el detalle. | Solo lectura: no existen botones de edición ni borrado (AD-09). |
| 3 | Detalle antes / después | Valores anteriores y nuevos, origen (usuario, proceso automático, API) | Enlace a la entidad afectada. | Los datos sensibles se muestran enmascarados. |
| 4 | Exportar | CSV de los eventos filtrados | La propia exportación queda auditada. | Respeta el ámbito del usuario. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Listado filtrado con totales. | UI-19. |
| Sin resultados | «No hay eventos con estos filtros». | Ampliar filtros. |
| Acceso sin permiso | Mensaje de acceso denegado. | UI-02. |

### UI-20 — Plantillas de correo y de documento

- **Actor(es):** Administrador y superadministrador
- **Requisitos y casos de uso:** UC-05 · FR-106 a FR-108, FR-108.1, NFR-22, AD-07
- **Acceso:** Menú «Plantillas».
- **Objetivo:** Mantener los textos de facturas y recordatorios con versiones, vista previa y variables controladas, sin alterar lo ya enviado.

**Boceto:**

![UI-20 Plantillas de correo y de documento](../prototipos/UI-20-plantillas.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Lista de plantillas | Nombre, tipo (factura, recordatorio, impago), versión activa | Seleccionar abre el editor. | — |
| 2 | Editor | Asunto y cuerpo con variables como {cliente} o {importe} | Insertar variable desde un selector. | Una variable desconocida se marca y no deja guardar. |
| 3 | Vista previa con datos de ejemplo | Texto resultante con un cliente de prueba | Se actualiza al escribir. | Nunca usa datos reales de otros clientes. |
| 4 | Historial de versiones | Versión, autor, fecha | Restaurar crea una versión nueva. | Los envíos ya hechos conservan la versión usada (AD-07). |
| 5 | Botón «Publicar versión» | — | La nueva versión se usa en los próximos envíos. | Requiere permiso de administrador. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Nueva versión activa. | UI-20. |
| Variable desconocida | Error en el editor con la variable señalada. | Corregir. |
| Restaurar versión | Se crea versión nueva a partir de la antigua. | UI-20. |

### UI-21 — Usuarios y roles

- **Actor(es):** Superadministrador
- **Requisitos y casos de uso:** UC-02 y UC-03 · FR-003, FR-004, FR-006, FR-007, FR-013, FR-008, FR-014 a FR-016, NFR-15, RB-12
- **Acceso:** Menú «Usuarios y roles».
- **Objetivo:** Crear usuarios, asignar rol y ámbito y dar de baja a alguien sin dejar clientes huérfanos.

**Boceto:**

![UI-21 Usuarios y roles](../prototipos/UI-21-usuarios-roles.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Lista de usuarios | Nombre, rol, estado, clientes asignados, último acceso | Filtros por rol y estado. | — |
| 2 | Formulario de usuario | Nombre, correo, rol | Crear o editar; el alta envía invitación. | Un correo ya registrado se rechaza con el motivo. |
| 3 | Permisos efectivos | Resumen de lo que puede hacer el rol | Solo lectura. | Los roles son fijos: operativo, administrador, superadministrador. |
| 4 | Desactivar usuario | Clientes que tiene asignados | Si tiene clientes, abre la reasignación (UI-15) antes de desactivar. | Nunca quedan clientes sin titular (UC-03, A-04). |
| 5 | Aviso de último superadministrador | Motivo | Impide desactivar o degradar al único superadministrador. | Evita perder el control del sistema. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Usuario creado o desactivado; invitación enviada. | UI-21. |
| Correo duplicado | Error en el campo. | Corregir. |
| Usuario con clientes | Se pide reasignar primero. | UI-15. |

### UI-22 — Configuración del sistema

- **Actor(es):** Superadministrador
- **Requisitos y casos de uso:** UC-04 (con UC-09 para la tabla de tarifas) · FR-002, FR-022, FR-052, FR-072, FR-086, FR-102 a FR-105, NFR-08, RB-01, RB-04, RB-13
- **Acceso:** Menú «Configuración».
- **Objetivo:** Ajustar sin tocar código las tarifas, plazos, umbrales de aprobación y recordatorios, dejando constancia de cada cambio.

**Boceto:**

![UI-22 Configuración del sistema](../prototipos/UI-22-configuracion.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Pestañas de configuración | Tarifas, Plazos y recordatorios, Umbrales de aprobación, Datos de la empresa | Cambian la sección. | — |
| 2 | Tabla de tarifas por rango | Rango, facturación mínima y máxima, precio mensual | Editar fila; nuevas tarifas aplican hacia delante. | Cambiar una tarifa no modifica facturas existentes. |
| 3 | Plazos y recordatorios | Plazo general de vencimiento, días entre recordatorios y máximo de avisos | Editable con valores válidos. | Los tiempos de los avisos de pago solo los configura el superadministrador (FR-072). |
| 4 | Umbrales de aprobación | Descuento máximo del administrador e importe máximo sin aprobación | Editable. | Un umbral negativo o vacío se rechaza. |
| 5 | Motivo del cambio | Texto | Se guarda en auditoría. | Obligatorio al guardar. |
| 6 | Botón «Guardar cambios» | — | Aplica y registra antes y después. | Pide confirmación porque afecta a toda la operación. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Parámetros guardados y auditados. | UI-22. |
| Valor inválido | Campo marcado con el motivo. | Corregir. |
| Sin motivo | El botón guardar permanece deshabilitado. | Escribir motivo. |

### UI-23 — Salud del sistema

- **Actor(es):** Administrador y superadministrador
- **Requisitos y casos de uso:** UC-29 (monitorizar) y UC-30 (API) · FR-110, FR-112, FR-113, FR-114, FR-114.1, NFR-18, NFR-21, NFR-26, NFR-28, NFR-33, AD-12
- **Acceso:** Menú «Salud del sistema».
- **Objetivo:** Saber si los trabajos automáticos, las integraciones simuladas y la API para consultar deuda funcionan, y detectar incoherencias.

**Boceto:**

![UI-23 Salud del sistema](../prototipos/UI-23-salud-sistema.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | Resumen de estado | Estado general y hora de comprobación | Se actualiza solo. | Un fallo se muestra con texto y color. |
| 2 | Trabajos automáticos | Generación mensual, recordatorios, vencimientos: última ejecución y resultado | «Reintentar» solo si falló. | Un trabajo repetido no duplica facturas ni avisos (NFR-10). |
| 3 | Integraciones | Correo, pasarela de pago simulada, API de consulta de deuda | Estado y última llamada. | El fallo de una no detiene las demás. |
| 4 | Comprobación de integridad | Facturado = cobrado + pendiente; números de factura sin huecos | Se ejecuta bajo demanda y de noche. | Una incoherencia abre una incidencia. |
| 5 | Cola de envíos | Pendientes, fallidos y reintentos | Enlace a las facturas afectadas. | Visible solo para administradores. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Todo en verde con hora de comprobación. | UI-23. |
| Trabajo fallido | Estado en rojo, reintento y aviso. | Reintentar. |
| Incoherencia | Aviso con enlace a la incidencia. | UI-13. |

### UI-M1 — Vista móvil: trabajo diario, búsqueda y aprobaciones

- **Actor(es):** Usuario operativo (UI-02m, UI-03m) y administrador (UI-10m)
- **Requisitos y casos de uso:** UC-23, UC-24 y UC-16 · FR-084, FR-087 a FR-089, FR-036, FR-050, FR-070, FR-079, FR-080, NFR-24, NFR-14, UR-32
- **Acceso:** Navegador del móvil con la misma sesión; menú inferior de cinco accesos.
- **Objetivo:** Mostrar que lo imprescindible en movilidad (qué hacer hoy, encontrar un cliente y aprobar) funciona en pantalla pequeña.

**Boceto:**

![UI-M1 Vista móvil: trabajo diario, búsqueda y aprobaciones](../prototipos/UI-M1-movil-a.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | UI-02m Trabajo diario | Contadores y lista de tareas del día en tarjetas | Pulsar abre la ficha o la factura. | Un solo flujo vertical; botones de 44 px mínimo. |
| 2 | UI-03m Búsqueda | Campo único y resultados en tarjetas | Pulsar abre la ficha. | Misma búsqueda que en escritorio, sin columnas. |
| 3 | UI-10m Aprobación | Antes y después en tarjeta y botones Aprobar o Rechazar a ancho completo | Resolver desde el móvil. | Mismos controles y avisos que UI-10, incluida la separación de funciones. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Misma respuesta que en escritorio. | Misma pantalla. |
| Sesión caducada | Redirige al acceso (UI-01). | Volver tras entrar. |

### UI-M2 — Vista móvil: detalle de factura y conciliación

- **Actor(es):** Usuario operativo y administrador
- **Requisitos y casos de uso:** UC-12, UC-13, UC-17 · FR-061 a FR-065, FR-066 a FR-069, NFR-24, NFR-14, UR-32
- **Acceso:** Desde el listado de trabajo diario o una notificación en el móvil.
- **Objetivo:** Mostrar que se puede consultar el estado de una factura y conciliar un cobro desde el móvil, con los tres estados visibles.

**Boceto:**

![UI-M2 Vista móvil: detalle de factura y conciliación](../prototipos/UI-M2-movil-b.png)

| Nº | Elemento de interfaz | Datos mostrados/introducidos | Acción o comportamiento | Validación / feedback |
|---|---|---|---|---|
| 1 | UI-09m Detalle de factura | Tres estados en insignias, importes y botón de reenvío | Reenviar y pausar seguimiento a ancho completo. | Los estados siguen siendo independientes y con texto, no solo color. |
| 2 | UI-11m Conciliación | Movimiento y candidatas en tarjetas | Elegir factura candidata. | La diferencia de importe se muestra en rojo y con texto. |

| Situación | Respuesta de la interfaz | Destino o recuperación |
|---|---|---|
| Éxito | Misma respuesta que en escritorio. | Misma pantalla. |
| Acción no permitida por rol | El botón no aparece, con texto explicativo. | — |

## 5. Decisiones de usabilidad y accesibilidad

| Principio | Decisión concreta | Pantalla(s) |
|---|---|---|
| Consistencia y estándares (NFR-32) | Misma estructura en todas las pantallas: menú lateral por bloques, buscador y campana arriba, migas, título y acciones principales a la derecha (una sola acción primaria en azul). Los estados usan siempre las mismas insignias (verde correcto, ámbar aviso, rojo error, azul informativo, gris neutro). Los términos son los del negocio (titular, suplente, emitir, rectificar, conciliar). | Todas |
| Visibilidad del estado y feedback | Una factura muestra **tres estados independientes** (documento, entrega, cobro; A-14, RB-18) para que nadie confunda «enviada» con «cobrada». Los envíos distinguen original y reintento. Los procesos largos (importar, informes, reasignar) muestran progreso y resultado con éxitos y errores (FR-124). Cada cifra del dashboard indica fecha y hora de cálculo. | UI-07, UI-09, UI-15, UI-16, UI-17 |
| Prevención de errores | Los botones sensibles se deshabilitan tras pulsar (NFR-10); las acciones masivas muestran a cuántos afectan y piden confirmación (NFR-13, FR-123); se bloquea emitir con datos fiscales incompletos pero un importe atípico solo avisa (FR-054, Q-05); la autoaprobación se impide con explicación (UC-16 E1); no se puede cerrar una incidencia sin resolución (UC-20 E1); un archivo ejecutable se rechaza con los formatos permitidos (NFR-25). | UI-08, UI-10, UI-13, UI-15 |
| Reconocer antes que recordar | Valores por defecto (país, moneda, vencimiento y tarifa sugerida, FR-121); buscador de conceptos frecuentes (FR-046); candidatas de conciliación con el motivo de la coincidencia; explicación «por qué requiere aprobación». | UI-04, UI-06, UI-08, UI-10, UI-11 |
| Eficiencia y simplicidad (NFR-04) | La pantalla de trabajo diario agrupa lo que requiere acción hoy; el buscador global (Ctrl K) lleva a cualquier cliente o factura; el borrador puede guardarse y recuperarse (FR-119); las tareas habituales parten de UI-02 sin pasar por menús intermedios. | UI-02, UI-03, UI-08 |
| Control del usuario y salida de emergencia | Toda acción tiene cancelar sin pérdida de datos; una conciliación errónea se puede revertir con motivo y trazabilidad (FR-069.1); la pausa de recordatorios tiene fecha de revisión (FR-075). | UI-04, UI-08, UI-09, UI-11 |
| Accesibilidad (NFR-14) | Uso completo con teclado (orden de tabulación lógico, foco visible), contraste suficiente, **nunca solo color**: cada estado lleva texto, los errores van junto al campo con descripción y el gráfico del dashboard tiene su tabla equivalente. Campos con etiqueta visible. | Todas |
| Móvil (NFR-24, UR-32) | Menú inferior de cinco accesos, tarjetas en una columna, botones de al menos 44 px y acciones principales a ancho completo. Misma información y mismas reglas que en escritorio. | UI-M1, UI-M2 |
| Idioma y fechas (NFR-22, NFR-23) | Interfaz en español; fechas y horas con zona horaria única y formato dd/mm/aaaa; las plantillas pueden existir en español e inglés. | UI-20 y todas |

## 6. Coherencia con el diseño del sistema

La tabla relaciona cada caso de uso con la pantalla y la acción que lo ejecuta y con la operación o componente del diseño que la soporta. Las referencias a PD-xx son los patrones de la Entrega 3 ([`PatronesDiseno.md`](PatronesDiseno.md)); las marcas «U-xx» son las ampliaciones del modelo que ha exigido la interfaz ([`cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md)).

| Caso de uso | Pantalla y acción | Componente / operación del diseño (Entrega 2 y 3) | Requisito |
|---|---|---|---|
| UC-01 Autenticarse | UI-01 · Entrar / recuperar contraseña | `Usuario.autenticar()`, sesión con expiración; la API usa `MiddlewareApiAuth` (DS-08) | FR-001, FR-002, FR-005, NFR-15, NFR-29 |
| UC-02 Gestionar usuarios y roles | UI-21 · Guardar usuario | `Usuario`, `Usuario.tienePermiso()` | FR-003, FR-004, FR-006, FR-007 |
| UC-03 Asignación de clientes | UI-15 · Confirmar reasignación; Activar suplente | `ReasignarClienteComando`, `ActivarSuplenteComando` (PD-09); `Cliente.responsablePrincipal/Suplente`; `DELEGACION_CLIENTE` (U-03) | FR-008, FR-013 a FR-016, FR-014.1, FR-122 a FR-124 |
| UC-04 Configurar el sistema | UI-22 · Guardar cambios | `Configuracion.actualizarValor()`, `TarifaRango`, `SerieFacturacion` | FR-052, FR-072, FR-102 a FR-105 |
| UC-05 Plantillas | UI-20 · Publicar versión | `PlantillaComunicacion.renderizar()` y versión; el envío conserva plantilla y versión (AD-07) | FR-106 a FR-108 |
| UC-06 Gestionar clientes | UI-04 · Guardar; UI-05 · ficha | `Cliente.validarDatosFiscales()`, `ClienteContacto`; borradores en `BORRADOR_FORMULARIO` (U-09) | FR-017 a FR-026, FR-119 a FR-121 |
| UC-07 Importar CSV | UI-07 · Importar | DS-07, `EJECUCION_PROCESO`, ejecución en segundo plano (NFR-11) | FR-027 a FR-030 |
| UC-08 Gestionar suscripción | UI-06 · Guardar / pausar | `Suscripcion.calcularImportePeriodo()` con `IEstrategiaCalculoTarifa` (PD-02) | FR-037 a FR-043 |
| UC-09 Revisar rango anual | UI-14 · Aprobar / rechazar | `RevisionTarifa` (U-04), `SolicitudAprobacion`, `TarifaRango.aplicaA()` | FR-032, FR-034 a FR-036.1 |
| UC-10 Baja y reactivación | UI-05 · Solicitar baja / reactivar | `Cliente.solicitarBaja()`, `Cliente.reactivar()`, `EstadoCliente` | FR-113 a FR-118 |
| UC-11 Facturas puntuales y presupuestos | UI-08 · Guardar borrador / Convertir en factura | `FacturaPuntualFactory`, `FacturaDesdePresupuestoFactory` (PD-03), `Presupuesto` (U-01), `CatalogoConcepto` (U-02), `Factura.agregarLinea()` | FR-010, FR-044 a FR-047, FR-058 |
| UC-12 Emitir factura | UI-08 · Emitir y enviar | DS-01, `IEstadoFactura.emitir()` (PD-01), `SerieFacturacion.asignarSiguienteNumero()`, `IDocumentoPDF` (PD-07), `ServicioFacturacionProxy` → `FacturacionFacade.emitirYEnviarFactura()` (PD-08, PD-10) | FR-051 a FR-057, NFR-10, NFR-12, NFR-17 |
| UC-13 Enviar y gestionar entregas | UI-09 · Reenviar / Corregir contacto | `ICanalMensajeria` (PD-06), `Envio.esReintento()` | FR-061 a FR-065 |
| UC-14 Facturas recurrentes | UI-02 (avisos) y UI-23 (reintento del trabajo) | DS-02, `FacturaRecurrenteFactory`, workers | FR-040, FR-044, NFR-09, NFR-21 |
| UC-15 Rectificar factura | UI-09 · Rectificar → UI-08 en modo rectificativa | `FacturaRectificativaFactory`, `IEstadoFactura.rectificar()`, DS-05 | FR-048 a FR-050, FR-060 |
| UC-16 Aprobaciones | UI-10 · Aprobar / Rechazar / Reasignar | `SolicitudAprobacion.aprobar()/rechazar()`, DS-05 | FR-036, FR-050, FR-070, FR-079, FR-080 a FR-080.2 |
| UC-17 Conciliar cobros | UI-11 · Elegir factura / Revertir | DS-03, `IConsultarCobroExterno` (PD-05), `ConciliarCobroComando` (PD-09), `Cobro.revertir()` | FR-066 a FR-069.1 |
| UC-18 Recordatorios e impagos | UI-09 · Pausar seguimiento | DS-04, `Factura.pausarSeguimiento()` (U-06) | FR-071 a FR-075, FR-077 |
| UC-19 Cancelar deuda incobrable | UI-09 · Declarar incobrable | `Factura.cancelarPorIncobrable()`, aprobación (UC-16) | FR-070, FR-070.1 |
| UC-20 Incidencias | UI-13 · Cerrar incidencia | `Incidencia.cerrar()`, DS-06 | FR-076 a FR-078 |
| UC-21 Comentarios y adjuntos | UI-09 y UI-13 · Comentar / Subir adjunto | `Comentario`, `Adjunto`, DS-06 | FR-125 a FR-127, NFR-16, NFR-25 |
| UC-22 Notificaciones y alertas | UI-12 · Marcar leída / preferencias | `Notificacion`, `RecibeNotificacion.marcarLeida()`, `NotificacionObserver` (PD-04), `PREFERENCIA_NOTIFICACION` y `ALERTA_CONFIGURABLE` (U-08) | FR-081 a FR-083, FR-085 |
| UC-23 Trabajo diario | UI-02 | Consulta agregada de facturas, cobros, aprobaciones y tareas del usuario | FR-084, NFR-04 |
| UC-24 Buscar y filtrar | UI-03 y buscador global | Consultas sobre `Cliente`, `Factura`, `Contacto` | FR-087 a FR-089 |
| UC-25 Informes y exportar | UI-16 · Generar y exportar | `Exportacion` (U-07), `CabeceraAuditoriaDecorator` (PD-07), proceso en segundo plano | FR-090 a FR-093, FR-100 a FR-102 |
| UC-26 Dashboard | UI-17 | Consultas sobre los mismos datos que los informes con detalle por cifra (AD-11) | FR-094 a FR-098 |
| UC-27 Cerrar periodos | UI-18 · Cerrar / reabrir | `PeriodoCierre` (U-05) y comprobación en `ServicioFacturacionProxy` (PD-10) | FR-059, FR-059.1, FR-060 |
| UC-28 Auditoría | UI-19 · Consultar / exportar | `AuditoriaLog` y `AuditoriaObserver` (PD-04), tabla sin UPDATE/DELETE (AD-09) | FR-101, FR-109 |
| UC-29 Monitorizar el sistema | UI-23 | `EJECUCION_PROCESO`, cola de envíos y comprobación de integridad | FR-110, FR-112, NFR-33 |
| UC-30 API | Contrato de interfaz del sistema (abajo) | DS-08, `ServicioFacturacionProxy` (PD-10), `FacturacionFacade` | FR-113, FR-114, FR-114.1 |

### Contrato de interfaz del sistema: API de consulta y solicitudes (UC-30)

No es un artefacto exigido por separado; se documenta porque la interfaz de usuario y la API comparten servicios (AD-12) y la API no puede saltarse las reglas de la interfaz (FR-114.1). Los campos concretos son una propuesta mínima y se cerrarán en la implementación.

**Operación 1 · Consultar estado de deuda de un cliente**
- Proveedor / consumidor: Turbine (`ApiExternaRouter` → `ServicioFacturacionProxy` → `FacturacionFacade.consultarEstadoDeudaCliente`) / sistema externo autorizado (por ejemplo, Brain).
- Entradas: NIF del cliente (texto, formato fiscal, parámetro de consulta); credencial de API en cabecera (origen: clave emitida a ese sistema).
- Salidas: resumen mínimo en JSON con el NIF, el total pendiente y la lista de facturas emitidas, no incobrables, con saldo pendiente (número, vencimiento, saldo) (DS-08, subflujo A). Código 200.
- Precondiciones: credencial válida y dentro del límite de peticiones; el cliente existe y entra en el ámbito de esa credencial. Postcondición: la consulta queda auditada (`CONSULTA_API_EXTERNA`); no se modifica ningún dato.
- Errores: 401 credenciales inválidas; 429 límite excedido (DS-08 E1, E2); 404 cliente inexistente.

**Operación 2 · Notificar una solicitud de baja de un cliente**
- Proveedor / consumidor: igual que la anterior, mediante `registrarSolicitudBajaExterna`.
- Entradas: NIF del cliente y motivo (texto); credencial de API.
- Salidas: identificador de la solicitud creada en estado pendiente (código 201).
- Precondiciones: credencial con permiso de crear solicitudes; el cliente existe y su estado admite la baja. Postcondición: se crea una `SolicitudAprobacion` de tipo baja y un usuario interno la resuelve en UI-10 (la API no puede dar de baja directamente).
- Errores: 401, 429 y 409 si el estado del cliente no es compatible.

## 7. Revisión del diseño

**Método.** Revisión interna del equipo en tres pasadas sobre los bocetos: (1) contraste con la especificación (casos de uso y sus flujos alternativos y excepciones, requisitos y reglas de negocio); (2) contraste con el modelo de datos y de clases de la Entrega 2; (3) inspección con una lista de comprobación basada en las heurísticas de usabilidad de Nielsen y en NFR-14. **No se han realizado pruebas con usuarios ni evaluación con personas externas**; los hallazgos siguientes proceden de esas inspecciones.

| Nº | Problema detectado | Cambio realizado | Dónde |
|---|---|---|---|
| H-01 | **El modelo de la Entrega 2 no soportaba lo que la interfaz necesita.** Al dibujar UI-05, UI-08, UI-09, UI-12, UI-14, UI-16 y UI-18 aparecían datos sin entidad: presupuestos, catálogo de conceptos, activación del suplente con registro, campaña de revisión de tarifas, periodos de cierre, pausa del seguimiento de cobro por factura, exportaciones y preferencias y alertas de notificación. | Se añaden las entidades y clases U-01 a U-09 al modelo ER y al diagrama de clases actualizados. Los presupuestos, el catálogo y la delegación estaban explícitamente pospuestos en la Entrega 2 (`modelo_datos.md`, «Alcance y exclusiones»); su requisito (FR-058, FR-046, FR-014.1) sigue vigente y la interfaz los exige. | `entrega2_updated/` |
| H-02 | La Entrega 2 modelaba el suplente como opcional, contra A-04 y RB-12 (incoherencia ya señalada en `cambios_entrega1.md`). En UI-04, UI-05 y UI-15 el suplente es obligatorio. | `responsableSuplenteId` pasa a obligatorio (`NOT NULL`, cardinalidad 1) en ER y clases (K-01). | `entrega2_updated/` |
| H-03 | Una factura con un único estado confundía «enviada», «vencida» y «pagada». | UI-09 muestra tres estados independientes con texto; «pagada» solo con cobro conciliado. | UI-09, UI-02 |
| H-04 | Las operaciones sensibles (reasignar 20 clientes, revertir una conciliación) no tenían una forma común de ejecutarse con confirmación, resultado parcial y reintento. | Se aplica el patrón Command (PD-09) y se diseñan los resultados con éxitos y errores. | UI-11, UI-15 |
| H-05 | El control de acceso estaba repartido entre la interfaz y la API; riesgo de que la API se saltase las reglas. | Se centraliza en un Protection Proxy (PD-10) común a ambas. | Arquitectura |
| H-06 | Primera versión de los bocetos con elementos solapados, textos truncados, marcas que no coincidían con la tabla de elementos y estados indicados solo por color. | Se rehicieron los bocetos; un verificador automático comprueba que cada marca dibujada tiene su fila en la tabla; todos los estados llevan texto. | Todos los bocetos |
| H-07 | Durante la redacción se detectaron identificadores de requisitos y casos de uso mal asociados en algunas pantallas de administración. | Se contrastaron todas las referencias con `requisitos.md` y `casos-uso-especificación.md` y se corrigieron. | UI-16 a UI-23 |
| H-08 | La aprobación desde el móvil podía parecer un flujo distinto. | UI-M1 conserva el mismo contenido, avisos y separación de funciones que UI-10. | UI-M1 |

**Cuestiones abiertas que afectan a la interfaz** (no se han resuelto con el cliente): A-16 (regla de prorrateo, propuesta pendiente de validar; UI-06 muestra el cálculo antes de confirmar, FR-042, de modo que un cambio de regla solo afecta a la estrategia PD-02) y Q-02, Q-03, Q-09 y Q-11 de la Entrega 1 (por ejemplo, tiempo de inactividad de sesión y número de intentos fallidos, que UI-01 muestra con valores configurables pero sin cifra fija).
