# Informe Scrum — Entrega 3

**Equipo:** Hienitas  
**Proyecto:** Sistema interno de facturación y cobros de Turbine  
**Asignatura:** Análisis y Diseño de Aplicaciones (2026-27)  
**Entrega:** Diseño de la interfaz y documentación (11/12/2026)  
**Periodo:** 27/11/2026 - 11/12/2026  

## 1. Identificación del equipo

| Nombre y apellidos | Rol |
| :--- | :--- |
| Pablo Ruiz Valdés | Scrum Master |
| Adrián Pérez Pacheco | Miembro del equipo |
| Pedro Javier Ortega Fernández | Miembro del equipo |
| Sergio Cañas Vegas | Miembro del equipo |
| Jose Fernández Ocon | Miembro del equipo |
| Sergio Maximiliano Rodríguez Donaire | Miembro del equipo |

- **Repositorio:** https://github.com/pablorv3/Hienitas-ADAP
- **Tablero:** https://trello.com/b/ksnZ8LEf/hienitas

## 2. Reuniones realizadas

Continúa la numeración de la Entrega 2 (reuniones 1 a 4, la última el 24/11/2026). Para la Entrega 3 se ha realizado un único sprint (**Sprint 7**), concentrado en la sesión presencial del 09/12/2026.

| N.º | Fecha | Inicio | Duración / Fin | Participantes | Temas | Acuerdos |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 5 | 09/12/2026 | 10:45 | 1 h 45 min (hasta las 12:30) | Equipo completo (los 6 miembros: Pablo Ruiz Valdés, Adrián Pérez Pacheco, Pedro Javier Ortega Fernández, Sergio Cañas Vegas, Jose Fernández Ocon y Sergio Maximiliano Rodríguez Donaire) | **Sprint Planning del Sprint 7:** reparto de pantallas (UI-01 a UI-23 y móviles UI-M1/UI-M2), navegación, patrones, manual, actualización de Entrega 2 e implementación opcional con IA.<br>**Revisión técnica y cruzada:** contraste del modelo de Entrega 2 frente a los bocetos, selección de patrones nuevos y verificación de identificadores con requisitos y casos de uso.<br>**Sprint Review y Retrospective** del Sprint 7. | • Reparto en parejas de las 12 tareas del sprint en Trello.<br>• Actualizar ER, clases y arquitectura (`entrega2_updated/` y `cambios_entrega2.md`) añadiendo U-01 a U-09, corrección K-01 (suplente obligatorio), K-02 y los patrones nuevos Command (PD-09) y Protection Proxy (PD-10).<br>• Incorporar mejoras de la revisión de Entrega 2 (atomicidad/idempotencia en PD-05 e impacto A-16 en PD-02) y prototipo opcional con 19 pruebas.<br>• Empaquetado final del PDF para la entrega del 11/12/2026. |

## 3. Estado del Product Backlog y tablero

Tablero en Trello (https://trello.com/b/ksnZ8LEf/hienitas) con las listas *Product Backlog*, *Sprint Backlog*, *En progreso*, *Hecho (Entrega 3)* y *Hecho (Entrega 1 y 2)*.

### Sprint 7 (09/12/2026)

**Objetivo del Sprint:** diseñar la interfaz de Turbine (bocetos y navegación), documentar los patrones de diseño aplicados, redactar el manual de usuario, actualizar los artefactos de la Entrega 2 afectados y validar el prototipo opcional con pruebas automáticas.

**Estado del Product Backlog al comienzo:** las 12 tareas planificadas en la lista *Sprint Backlog*.

![Sprint 7 · 09/12/2026 · Sprint Planning](../report/Sprint7-Planning.jpg)  
*Sprint 7 · 09/12/2026 · Sprint Planning*

**Estado al final:** las 12 tareas completadas en la lista *Hecho (Entrega 3)*.

![Sprint 7 · 09/12/2026 · Sprint Retrospective](../report/Sprint7-Retrospective.jpg)  
*Sprint 7 · 09/12/2026 · Sprint Retrospective*

**Sobre las revisiones cruzadas.** Las correcciones contrastadas en el sprint dejan rastro directo en los artefactos entregados: corrección K-01 en `cambios_entrega2.md`, identificadores corregidos en UI-16 a UI-23 en `DisenoInterfaz.md`, impacto de A-16 en `PatronesDiseno.md` y validación del prototipo en `ImplementacionOpcional.md`.

## 4. Información de las tareas

Tareas del Sprint 7 correspondientes al trabajo entregado, repartidas en parejas por artefacto entre los seis miembros del equipo.

| Tarea | Responsable | Milestone | Prioridad | Etiqueta | Descripción | Estado | Artefacto entregado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Revisar la Entrega 2 y listar qué necesita la interfaz que el modelo no tiene | Adrián Pérez Pacheco, Jose Fernández Ocon | Entrega 3 | Alta | Análisis | Contrastar bocetos con ER y clases; resultado: K-01 y U-01 a U-09 | Hecho | `cambios_entrega2.md` |
| Catálogo de pantallas y especificación (UI-01 a UI-23) | Pedro Javier Ortega Fernández, Sergio Cañas Vegas | Entrega 3 | Alta | Diseño | Elementos, validaciones y situaciones por pantalla, con trazabilidad a UC y FR | Hecho | `DisenoInterfaz.md` §3-§7 |
| Bocetos de las pantallas operativas (UI-01 a UI-15) | Pedro Javier Ortega Fernández, Jose Fernández Ocon | Entrega 3 | Alta | Diseño | Bocetos con marcas numeradas | Hecho | `prototipos/ui-01` a `ui-15` (PNG/SVG) y `pantallas.json` |
| Bocetos de administración y móvil (UI-16 a UI-23, UI-M1, UI-M2) | Sergio Cañas Vegas, Sergio Maximiliano Rodríguez Donaire | Entrega 3 | Alta | Diseño | Bocetos con marcas numeradas | Hecho | `prototipos/ui-16` a `ui-23`, `ui-m1`, `ui-m2` |
| Modelo de navegación (global y flujo de emisión) | Adrián Pérez Pacheco, Pedro Javier Ortega Fernández | Entrega 3 | Alta | Diseño | Diagramas con errores, cancelaciones y acceso denegado | Hecho | `diagrams/nav-*.png`, `sources/*.puml` |
| Patrones de diseño PD-01 a PD-10 | Adrián Pérez Pacheco, Sergio Maximiliano Rodríguez Donaire | Entrega 3 | Alta | Diseño | Fichas, diagramas de clases y secuencias | Hecho | `PatronesDiseno.md`, `sources/pd-*.puml` |
| Actualizar ER, clases y arquitectura de la Entrega 2 | Sergio Maximiliano Rodríguez Donaire, Jose Fernández Ocon | Entrega 3 | Alta | Diseño | Entidades U-01 a U-09, K-01, Command y Proxy; `cambios_entrega2.md` | Hecho | `entrega2_updated/diagramas/*.puml`, `cambios_entrega2.md` |
| Manual de usuario | Sergio Cañas Vegas, Jose Fernández Ocon | Entrega 3 | Media | Documentación | 26 operaciones por perfil | Hecho | `ManualUsuario.md` |
| Revisión cruzada de coherencia (identificadores, bocetos y tablas) | Pablo Ruiz Valdés, Sergio Cañas Vegas | Entrega 3 | Alta | Calidad | Contraste con `requisitos.md` y la especificación de casos de uso | Hecho | Correcciones en §5 y `cambios_entrega2.md` (K-01, UI-16 a UI-23) |
| Aplicar el informe de revisión de la Entrega 2 (atomicidad del cobro, justificación de patrones, A-16 visible) | Adrián Pérez Pacheco, Sergio Maximiliano Rodríguez Donaire | Entrega 3 | Alta | Calidad | Secuencia `pd-05-conciliacion-secuencia`, tablas «necesidad» e «impacto A-16», garantías y escenarios de calidad | Hecho | `PatronesDiseno.md` PD-02/PD-05, `cambios_entrega2.md` §5 |
| Implementación opcional con IA (prototipo web funcional: API, interfaz por roles, conciliación idempotente, prorrateo A-16, patrones PD-01 a PD-10)x pruebas automáticas; documento según la plantilla | Hecho | `ImplementacionOpcional.md`, `implementacion/` |
| Informe Scrum de la Entrega 3 y empaquetado | Pablo Ruiz Valdés | Entrega 3 | Media | Gestión | Informe, PDF y estructura de carpetas | Hecho | `InformeScrum.md`, `informe-final/entrega3.pdf` |

## 5. Problemas y riesgos

| Sprint | Problema o riesgo | Impacto | Solución aplicada | Estado |
| :--- | :--- | :--- | :--- | :--- |
| Sprint 7 | El modelo de la Entrega 2 no cubría datos que la interfaz necesita (presupuestos, catálogo, delegación del suplente, revisión de tarifas, periodos de cierre, pausa por factura, exportaciones, preferencias de notificación) | Pantallas sin respaldo en el diseño; incoherencia entre entregas | Se ampliaron ER, clases y arquitectura (U-01 a U-09) y se documentó cada cambio | Resuelto (pendiente validar los `.puml` en PlantUML) |
| Sprint 7 | Incoherencia previa: suplente opcional en el modelo pese a A-04 y RB-12 | Interfaz y modelo en desacuerdo | Corrección K-01 | Resuelto |
| Sprint 7 | Algunos identificadores de requisitos y casos de uso estaban mal asociados en los primeros borradores de las pantallas de administración | Trazabilidad errónea | Revisión cruzada contra los documentos fuente y corrección | Resuelto |
| Sprint 7 | A-16 (regla de prorrateo) estaba sin validar con el cliente; Q-02, Q-03, Q-09 y Q-11 siguen abiertas | Cálculo y valores por defecto de sesión podían cambiar | La estrategia de cálculo está aislada (PD-02) y los valores de sesión son configurables. A-16 / RB-02 ya está validada oficialmente por el cliente (prorrateo por días naturales exactos, `HALF_UP` a 2 decimales); Q-02, Q-03, Q-09 y Q-11 se preguntarán en la próxima revisión con el cliente | A-16 resuelto; Q-02, Q-03, Q-09 y Q-11 abiertos |

## 6. Revisión y retrospectiva

- **Resultados conseguidos:** 23 pantallas y 2 tableros móviles especificados y dibujados; modelo de navegación con errores y cancelaciones; 10 aplicaciones de patrones (2 nuevos: Command y Protection Proxy); manual de usuario con 26 operaciones; ER, clases y arquitectura actualizados con registro de cambios; prototipo opcional (aplicación web funcional con API, interfaz por roles y patrones PD-01 a PD-10) validado con 70 pruebas automáticas.
- **Problemas encontrados:** véase el apartado 5 (sin incidencias organizativas ni de coordinación adicionales en el equipo).
- **Qué ha funcionado bien:** el trabajo en parejas por artefacto, la coordinación mediante el tablero de Trello y la revisión cruzada sistemática entre los bocetos, el modelo de datos de la Entrega 2 y los documentos de requisitos y casos de uso, lo que permitió detectar y corregir a tiempo carencias del modelo (U-01 a U-09, K-01) e identificadores erróneos.
- **Qué debería mejorarse:** compilar y revisar visualmente todos los diagramas PlantUML antes de cerrar el sprint, realizar pruebas de usabilidad con usuarios reales y adoptar ramas con *Pull Requests* en GitHub en lugar de trabajar directamente sobre `main`.
- **Acciones de mejora y trabajo pendiente:** compilar y exportar los `.puml` con PlantUML; reescribir `documentacion/*.md` de la Entrega 2 con los cambios; redibujar DS-01 y DS-08 con el proxy; validar Q-02, Q-03, Q-09 y Q-11 con el cliente (A-16 ya está validada); y definir el plan de implementación para la siguiente fase.

---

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
| 4 | Previsualización del cálculo | Días, regla de prorrateo, importe, impuesto, total y primera mensualidad completa | Se recalcula al cambiar fecha o excepciones; usa la misma estrategia que la factura real. La regla de prorrateo (A-16 / RB-02) está validada oficialmente por el cliente: días naturales exactos del mes de alta, redondeo `HALF_UP` a 2 decimales (890,00 € × 10 / 31 = 287,10 €). | Se ve antes de confirmar (FR-042); regla única documentada (A-16, validada por el cliente). |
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

La tabla relaciona cada caso de uso con la pantalla y la acción que lo ejecuta y con la operación o componente del diseño que la soporta. Las referencias a PD-xx son los patrones de la Entrega 3 ([`PatronesDiseno.md`](../report/PatronesDiseno.md)); las marcas «U-xx» son las ampliaciones del modelo que ha exigido la interfaz ([`cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md)).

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

**Cuestiones abiertas que afectan a la interfaz** (no se han resuelto con el cliente): Q-02, Q-03, Q-09 y Q-11 de la Entrega 1 (por ejemplo, tiempo de inactividad de sesión y número de intentos fallidos, que UI-01 muestra con valores configurables pero sin cifra fija).

---

# Patrones de diseño

**Equipo:** Hienitas · **Proyecto:** Sistema interno de facturación y cobros de Turbine · **Versión:** 1.0 (Entrega 3, 11/12/2026)

## 1. Resumen

Se documentan diez aplicaciones de patrones GoF (nueve patrones; Adapter se aplica en dos lugares). Siete ya estaban en el diagrama de clases de la Entrega 2 y aquí se **justifican, detallan y se ponen a prueba con la interfaz**; dos son nuevos (Command y Protection Proxy) porque el diseño de la interfaz los ha hecho necesarios; y Factory Method se amplía con un creador nuevo. No se ha usado ningún patrón por cumplir una cuota: los que no resolvían un problema de este sistema (Singleton, Builder, Composite, Mediator…) se han descartado.

| ID | Patrón | Categoría | Problema concreto | Elemento afectado | Estado | ¿Indispensable para las reglas actuales? |
|---|---|---|---|---|---|---|
| PD-01 | State | Comportamiento | El ciclo de vida del documento de factura (borrador a rectificada) cambia lo que se puede hacer sobre ella | `Factura`, `IEstadoFactura` | Entrega 2, detallado | **Indispensable.** Seis estados con operaciones permitidas distintas (A-14, aprobación y rectificación). |
| PD-02 | Strategy | Comportamiento | Las reglas de cálculo de la cuota (estándar, prorrateo de alta, excepción comercial) son reglas económicas críticas con ciclo de vida distinto (A-16 validada por el cliente) | `Suscripcion`, `IEstrategiaCalculoTarifa` | Entrega 2, detallado | **Indispensable.** Aísla y hace comprobables las reglas económicas críticas (NFR-30, NFR-12) y permite añadir modalidades tarifarias sin modificar `Suscripcion` (véase PD-02). |
| PD-03 | Factory Method | Creacional | Hay varios tipos de factura con reglas de creación distintas, y ahora se crean también desde un presupuesto aceptado | `FacturaFactory` y creadores | Entrega 2, **ampliado** | **Indispensable.** Cuatro orígenes de factura con reglas de creación distintas (recurrente, puntual, rectificativa, desde presupuesto). |
| PD-04 | Observer | Comportamiento | Un mismo hecho (pago conciliado, factura emitida) debe notificar y auditarse sin acoplar el negocio a ambas funciones | `GestorEventosDominio` | Entrega 2, detallado | **Indispensable para notificar;** la auditoría NO depende del Observer: se escribe en la misma transacción (AD-09). Extensión: resumen semanal. |
| PD-05 | Adapter | Estructural | La pasarela de pagos es externa (simulada hoy, real mañana) y no debe condicionar el dominio | `IConsultarCobroExterno`, `StripeSimuladoAdapter` | Entrega 2, detallado | **Indispensable.** Stripe es simulado por requisito (A-11, NFR-27) y debe poder sustituirse. |
| PD-06 | Adapter | Estructural | Correo y WhatsApp tienen protocolos distintos y se pueden sustituir | `ICanalMensajeria` | Entrega 2, detallado | **Indispensable.** Correo y WhatsApp (FR-062) son canales con protocolo distinto; ambos son requisito. |
| PD-07 | Decorator | Estructural | El PDF se compone con añadidos opcionales (marca de agua de borrador, cabecera de auditoría) según el contexto | `IDocumentoPDF` | Entrega 2, detallado | **Extensión prevista / simplificable.** Solo hay dos añadidos opcionales; un indicador en la generación bastaría hoy (véase PD-07). |
| PD-08 | Facade | Estructural | La interfaz web, los trabajos automáticos y la API necesitan operaciones de negocio coherentes sin conocer los subsistemas | `FacturacionFacade` | Entrega 2, detallado | **Indispensable.** Tres clientes (interfaz, trabajos, API) necesitan las mismas operaciones. |
| PD-09 | Command | Comportamiento | Acciones masivas y reversibles (reasignar 20 clientes, revertir una conciliación) con resultado parcial y reintento | `IComandoOperacion`, `EjecutorDeLote` | **Nuevo en Entrega 3** | **Indispensable para el lote con resultado parcial** (UC-03 E2); la reversión solo aplica a la conciliación (FR-069.1). |
| PD-10 | Protection Proxy | Estructural | El acceso por rol, ámbito y periodo cerrado debe aplicarse igual desde la interfaz y la API | `ServicioFacturacionProxy` | **Nuevo en Entrega 3** | **Indispensable.** RB-12, FR-060 y FR-114.1 exigen la misma comprobación en interfaz y API. |

**Criterio de lectura de la última columna.** *Indispensable* = sin el patrón, una regla vigente (requisito o suposición del Anexo) quedaría duplicada o sin un responsable claro. *Justificado por incertidumbre* y *Extensión prevista* = el patrón es opcional con las reglas de hoy; se conserva porque reduce el coste de un cambio probable, y se indica la alternativa más simple si el equipo prefiere evitar la complejidad. Ninguna de las dos categorías se presenta como garantía ya demostrada.

Descartados tras analizarlos: *Singleton* (la numeración segura de facturas se resuelve con la base de datos y la concurrencia optimista, AD-10, no con una instancia única), *Builder* (las facturas se crean por pasos desde la interfaz, no con un constructor complejo), *Template Method* (los trabajos automáticos solo comparten el registro de ejecución, que cubre `EJECUCION_PROCESO`) y *Composite* (no hay estructuras jerárquicas en el dominio).

## 2. Documentación de cada aplicación

### PD-01 — State: ciclo de vida del documento de factura

**Contexto y trazabilidad:** `Factura`, `IEstadoFactura` y seis estados concretos. UC-11, UC-12, UC-15, UC-16 y UC-19; FR-047, FR-050, FR-054, FR-060, FR-066, A-14, RB-06 y RB-18. Pantallas UI-08 y UI-09.

**Problema de diseño:** Lo que se puede hacer con una factura depende de su estado: un borrador se edita, una pendiente de aprobación no, una emitida solo se rectifica o anula (RB-06). Sin el patrón, `Factura` tendría `if estado == …` repetido en `editarLineas`, `emitir`, `anular` y `rectificar`, y cada estado nuevo obligaría a revisar todos los métodos. Además A-14 separa el ciclo del documento del estado de cobro, de forma que el estado de cobro no puede mezclarse en la misma variable.

**Intención y justificación:** State convierte cada estado en una clase que sabe qué operaciones permite y a qué estado pasa. Favorece el principio abierto/cerrado y la corrección: una operación no permitida (editar una factura emitida) falla en un solo lugar, con un mensaje que la interfaz puede mostrar (UC-11 E2). Una alternativa sencilla (una enumeración y condicionales) es válida para dos o tres estados, pero aquí hay seis estados, cuatro operaciones y reglas de aprobación que se prevé ajustar en cada revisión del cliente.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Context | `Factura` | Mantiene `estadoActual` y delega las operaciones; guarda los datos económicos |
| State | `IEstadoFactura` | Declara `editarLineas`, `solicitarAprobacion`, `aprobar`, `emitir`, `anular`, `rectificar` |
| ConcreteState | `EstadoBorrador`, `EstadoPendienteAprobacion`, `EstadoListaEmitir`, `EstadoEmitida`, `EstadoAnulada`, `EstadoRectificada` | Implementan solo lo permitido en su estado y fijan el siguiente |

**Estructura:**

![PD-01](../diagrams/pd-01-state-clases.png)

Fuente: [`pd-01-state-clases.puml`](../sources/pd-01-state-clases.puml), [`pd-01-state-estados.puml`](../sources/pd-01-state-estados.puml) y [`pd-01-state-secuencia.puml`](../sources/pd-01-state-secuencia.puml).

**Comportamiento:** Escenario (UI-08, UI-10): una factura con un descuento atípico está en `EstadoBorrador`. Al pulsar «Emitir y enviar», `Factura.emitir()` delega en el estado, que detecta la excepción (FR-079), crea una `SolicitudAprobacion` y cambia a `EstadoPendienteAprobacion`; la interfaz informa del motivo. Cuando un administrador aprueba (UI-10), la factura pasa a `EstadoListaEmitir` y la siguiente emisión asigna serie y número, genera el PDF y pasa a `EstadoEmitida`.

![Transiciones](../diagrams/pd-01-state-estados.png)

![Secuencia](../diagrams/pd-01-state-secuencia.png)

**Consecuencias:** **Beneficios:** las transiciones válidas están en un único sitio; la interfaz puede habilitar o deshabilitar botones preguntando al estado. **Costes:** seis clases pequeñas y un diagrama de estados que mantener. **Cambio futuro que facilita:** si el cliente exige un paso «revisada por contabilidad» antes de emitir, se añade un estado y se modifican solo las transiciones adyacentes.

**Integración:** Ya existía en el diagrama de clases de la Entrega 2 (paquete `negocio.reglas`). En la Entrega 3 se mantiene sin cambios de estructura; se añade a `Factura` la pausa del seguimiento de cobro (U-06), que **no** forma parte del estado del documento sino de la gestión de cobro. Véase `entrega2_updated/diagramas/diagrama_clases.puml`.

### PD-02 — Strategy: cálculo de la cuota y del prorrateo

**Contexto y trazabilidad:** `Suscripcion`, `IEstrategiaCalculoTarifa` y tres estrategias. UC-08, UC-14; FR-041, FR-042, FR-042.1, FR-079, RB-02, A-16, NFR-30. Pantalla UI-06.

**Problema de diseño:** La cuota del primer mes (prorrateo de alta), la mensualidad estándar y los descuentos o excepciones comerciales se calculan de forma distinta. A-16 / RB-02 es una regla **validada oficialmente por el cliente**: prorrateo diario proporcional a los días naturales exactos del mes de alta, `Importe = precioBase × días restantes (incluido el de alta) / días naturales del mes`, con redondeo comercial estándar a 2 decimales (`HALF_UP`); por ejemplo, 890,00 € × 10 / 31 = 287,10 €. A partir del día 1 del mes siguiente se factura la mensualidad completa, y el no cobro del prorrateo o los descuentos se aplican solo mediante excepción comercial explícita. Con los cálculos dentro de `Suscripcion`, cada regla económica quedaría mezclada con el resto de la clase y sería más difícil de aislar y probar.

**Intención y justificación:** Strategy encapsula cada regla tras una interfaz común y permite cambiarla sin tocar a quien la usa. Favorece la mantenibilidad de las reglas económicas, que NFR-30 pide mantener en un solo lugar y con pruebas. La alternativa (un método con condicionales) mezclaría tres reglas en un único método con precisión decimal crítica (NFR-12).

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Context | `Suscripcion` | Tiene `estrategiaTarifa` y expone `calcularImportePeriodo` |
| Strategy | `IEstrategiaCalculoTarifa` | `calcular(suscripcion, fecha) : Decimal` |
| ConcreteStrategy | `CalculoEstandarStrategy`, `CalculoProrrateoAltaStrategy`, `CalculoExcepcionComercialStrategy` | Una regla cada una; el prorrateo implementa A-16 |

**Estructura:**

![PD-02](../diagrams/pd-02-strategy-clases.png)

Fuente: [`pd-02-strategy-clases.puml`](../sources/pd-02-strategy-clases.puml).

**Comportamiento:** Escenario (UI-06): un cliente se da de alta el día 22 con tarifa de 890 €. La suscripción elige `CalculoProrrateoAltaStrategy`; el cálculo se muestra **antes de confirmar** (FR-042): 890,00 € × 10 días / 31 días = 287,10 €. En el mes siguiente se usa `CalculoEstandarStrategy`.

**Consecuencias:** **Strategy frente a una operación parametrizada.** Las variaciones reales son tres: (1) tarifa estándar, igual al precio base; (2) prorrateo del primer periodo (A-16, validada); (3) excepciones comerciales (descuento acordado, que requiere aprobación, UC-16). Una sola función `calcular(precio, fechaAlta, descuento)` con condicionales también las cubriría, pero mezclaría tres reglas económicas críticas en un único método con aritmética decimal sensible (NFR-12). Se opta por Strategy por tres razones concretas: (a) **aislamiento**: cada regla vive en una clase con una responsabilidad, y NFR-30 exige mantenerlas en un solo lugar; (b) **testabilidad**: cada estrategia se prueba por separado con casos fijos (por ejemplo, 890,00 € × 10 / 31 = 287,10 €) sin construir una suscripción completa; (c) **extensibilidad**: una futura modalidad tarifaria (por ejemplo, un plan trimestral) se añade como una estrategia nueva sin modificar `Suscripcion`. La estrategia de excepción comercial **decora** a otra (aplica el descuento al importe que devuelva la que corresponda), de modo que no se multiplican las combinaciones.

**Criterio cerrado (A-16 / RB-02).** El cliente ha validado oficialmente la regla de prorrateo: días naturales exactos del mes de alta, redondeo `HALF_UP` a 2 decimales y mensualidad completa desde el día 1 del mes siguiente. Por tanto, no hay hipótesis abiertas sobre ella: `CalculoProrrateoAltaStrategy` la implementa tal cual, `CalculoEstandarStrategy` cubre la mensualidad completa y `CalculoExcepcionComercialStrategy` es el único camino para no cobrar el prorrateo o aplicar descuentos. El modelo de datos no almacena la regla, solo el resultado en `LINEA_FACTURA`.

**Beneficios:** reglas económicas aisladas, con pruebas propias y sin tocar `Suscripcion` al añadir modalidades. **Costes:** una pequeña indirección; hay que decidir qué estrategia corresponde a cada suscripción. **Cambio futuro:** un plan trimestral sería otra estrategia.

**Integración:** Ya estaba en la Entrega 2; no cambia el modelo. La Entrega 3 solo añade en UI-06 la visualización previa del cálculo, que aplica la regla A-16 validada por el cliente.

### PD-03 — Factory Method: creación de los distintos tipos de factura

**Contexto y trazabilidad:** `FacturaFactory` y cuatro creadores. UC-11, UC-14, UC-15; FR-044, FR-058; RB-06. Pantallas UI-08 y UI-09.

**Problema de diseño:** Una factura recurrente se crea desde una suscripción y su periodo, una puntual desde líneas libres, una rectificativa parte de una factura original y mantiene el vínculo con ella (UC-15), y desde la Entrega 3 una factura puede crearse **desde un presupuesto aceptado reutilizando sus líneas** (UC-11 A1, FR-058) sin que presupuesto y factura sean el mismo documento. Si cada llamante construye la factura con su propia secuencia de pasos, las reglas de creación se duplican en workers, interfaz y API.

**Intención y justificación:** Factory Method deja a cada creador decidir cómo se inicializa su producto manteniendo una operación común. Favorece que los trabajos automáticos y la interfaz creen facturas sin conocer los detalles. Un constructor único con muchos parámetros opcionales mezclaría los casos.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Creator | `FacturaFactory` | Declara `crearFactura(cliente)` |
| ConcreteCreator | `FacturaRecurrenteFactory`, `FacturaPuntualFactory`, `FacturaRectificativaFactory`, `FacturaDesdePresupuestoFactory` (nuevo) | Crean el producto con su tipo, líneas y vínculos propios |
| Product | `Factura` | Documento creado en estado `EstadoBorrador` |

**Estructura:**

![PD-03](../diagrams/pd-03-factory-clases.png)

Fuente: [`pd-03-factory-clases.puml`](../sources/pd-03-factory-clases.puml).

**Comportamiento:** Escenario (UI-08): el cliente acepta un presupuesto de 2.130 € de base. El usuario pulsa «Convertir en factura»; `FacturaDesdePresupuestoFactory.crearDesde(presupuesto)` copia las líneas (instantánea), enlaza `presupuestoOrigenId` (U-01) y devuelve una `Factura` en borrador. El presupuesto conserva su identidad e histórico.

**Consecuencias:** **Beneficios:** un solo lugar para las reglas de creación de cada tipo; los trabajos del día 1 (DS-02) y la interfaz usan la misma vía. **Costes:** una clase por tipo. **Cambio futuro:** las notas de crédito parciales o una segunda sociedad emisora serían nuevos creadores.

**Integración:** La jerarquía existía en la Entrega 2. Se añade `FacturaDesdePresupuestoFactory`, `Presupuesto` y el campo `presupuestoOrigenId` (U-01). Véase `cambios_entrega2.md`.

### PD-04 — Observer: eventos de dominio, notificaciones y auditoría

**Contexto y trazabilidad:** `GestorEventosDominio`, `NotificacionObserver`, `AuditoriaObserver`. UC-22, UC-28; FR-081, FR-109; AD-09. Pantallas UI-12 y UI-19; DS-01 a DS-08.

**Problema de diseño:** Casi todas las operaciones importantes (emitir, conciliar, aprobar, rebotar un envío) deben generar notificaciones para quien corresponda y un registro de auditoría con antes y después. Si cada servicio llamara a ambos, el negocio quedaría acoplado a las notificaciones y a la auditoría, y olvidar una llamada rompería la trazabilidad.

**Intención y justificación:** Observer desacopla quien produce un hecho de quienes reaccionan. Favorece la extensibilidad: añadir un tercer receptor (por ejemplo, métricas de rendimiento, NFR-33) no modifica a los emisores. Una llamada directa sería más simple con dos receptores, pero la auditoría debe poder garantizarse de forma uniforme (AD-09).

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Subject | `GestorEventosDominio` | Mantiene los observadores y publica eventos |
| Observer | `IObservadorEvento` | `actualizar(tipo, payload)` |
| ConcreteObserver | `NotificacionObserver`, `AuditoriaObserver` | Crean `Notificacion` (con `requiereAccion`) y `AuditoriaLog` (solo inserción) |

**Estructura:**

![PD-04](../diagrams/pd-04-observer-clases.png)

Fuente: [`pd-04-observer-clases.puml`](../sources/pd-04-observer-clases.puml) y [`pd-04-observer-secuencia.puml`](../sources/pd-04-observer-secuencia.puml).

**Comportamiento:** Escenario (UI-11): al conciliar un cobro, el comando publica `cobro.conciliado`. `NotificacionObserver` crea una notificación informativa para el titular (que podrá marcar como leída, RB-16) y `AuditoriaObserver` añade el registro de auditoría.

![Secuencia](../diagrams/pd-04-observer-secuencia.png)

**Consecuencias:** **Beneficios:** emisores sin dependencias de receptores; un solo sitio por tipo de reacción. **Costes:** el flujo es menos visible leyendo el código; el orden entre observadores no está garantizado, por lo que la auditoría se escribe en la misma transacción que el cambio (AD-09). **Cambio futuro:** el resumen semanal por correo (FR-111) sería un observador más.

**Integración:** Ya existía en la Entrega 2. En la Entrega 3 `EjecutorDeLote` (PD-09) publica también eventos de resultado de lote.

### PD-05 — Adapter: pasarela de pagos simulada

**Contexto y trazabilidad:** `IConsultarCobroExterno`, `StripeSimuladoAdapter`. UC-17; FR-067, FR-067.1, FR-067.2; A-11, RB-17, NFR-27. Pantalla UI-11; DS-03.

**Problema de diseño:** Turbine no es una pasarela de pago (RB-17): solo comprueba y registra los cobros que refleja Stripe. En esta fase Stripe es simulado, pero el dominio no debe depender de su API ni de sus nombres de campos, y los eventos pueden llegar duplicados (FR-067.1).

**Intención y justificación:** Adapter traduce la API del proveedor a la interfaz que el dominio necesita. Favorece NFR-27 (integraciones encapsuladas y reemplazables): pasar de la simulación a Stripe real, o a otra pasarela, es cambiar el adaptador. Llamar directamente al SDK extendería ese conocimiento por todo el código.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Target | `IConsultarCobroExterno` | Contrato del dominio: `obtenerCobrosConfirmados`, `consultarEstadoPago` |
| Adapter | `StripeSimuladoAdapter` | Traduce eventos de pago a `Cobro` y descarta los repetidos por `eventoExternoId` |
| Adaptee | `PasarelaStripeSimulada` | Origen de eventos simulados |
| Client | `FacturacionFacade` | Pide los cobros confirmados desde el último proceso |

**Estructura:**

![PD-05](../diagrams/pd-05-adapter-pagos-clases.png)

Fuente: [`pd-05-adapter-pagos-clases.puml`](../sources/pd-05-adapter-pagos-clases.puml).

**Comportamiento:** Escenario (UI-11): llega dos veces el evento `pi_0003`. Se aplica la secuencia siguiente (ver «Atomicidad e idempotencia»): comprobar la unicidad `(fuente, eventoExternoId)`; si ya existe, responder «ya procesado» sin duplicar; si no, registrar el `Cobro`, cambiar el saldo y escribir la auditoría **en una sola transacción**. Un pago de 900 € contra una factura de 1.000 € se registra y aparece con diferencia (FR-068).

**Atomicidad e idempotencia (corrige la lectura de DS-03).** La idempotencia no la «garantiza la arquitectura»: la garantiza la restricción UNIQUE `(fuente, eventoExternoId)` de la tabla `COBRO` (FR-067.1) más una transacción única:

1. *Comprobación previa:* si `(fuente, eventoExternoId)` ya existe → resultado **YA_PROCESADO**; no se inserta nada ni cambia el saldo.
2. *Transacción única* (BEGIN IMMEDIATE … COMMIT): `INSERT COBRO` + incremento de `FACTURA.version` (AD-10) + `INSERT AUDITORIA_LOG` (AD-09). El saldo es **derivado** (total menos cobros conciliados), por lo que insertar el cobro *es* el cambio de saldo y no pueden quedar desalineados.
3. *Fallo en cualquier punto:* ROLLBACK completo; no queda cobro, ni auditoría, ni cambio de versión; se muestra «No se ha podido conciliar; inténtalo de nuevo» y el evento puede reintentarse.
4. *Carrera entre dos entregas simultáneas:* la segunda viola la UK en el INSERT; se interpreta como YA_PROCESADO.

![Secuencia de conciliación](../diagrams/pd-05-conciliacion-secuencia.png)

| Mecanismo | Responsable | Estado |
|---|---|---|
| UNIQUE `(fuente, eventoExternoId)` en `COBRO` | Base de datos | **Diseñado** (E2, `modelo_datos.puml`) y ejecutado en el prototipo opcional |
| Registro + saldo + auditoría en una transacción | Servicio de conciliación | **Diseñado**; verificado en el prototipo (`test_fallo_en_escritura_revierte_todo…`) |
| Control de versión de `FACTURA` (AD-10) | Servicio + BD | **Diseñado**; en el prototipo solo se incrementa, no se simula un editor concurrente |
| Auditoría de solo inserción (AD-09) | Triggers BD | **Diseñado**; verificado en el prototipo |
| Reintento automático de eventos fallidos por el worker | Planificador | **Solo planteado** (no demostrado) |
| Bloqueo por periodo cerrado al conciliar (RB-08) | Proxy (PD-10) | **Solo planteado**; no implementado en el prototipo |

El diagrama DS-03 de la Entrega 2 no se ha redibujado; esta secuencia lo completa para el caso de evento duplicado y de fallo de escritura.

**Consecuencias:** **Beneficios:** sustitución de proveedor sin tocar el dominio; pruebas con datos simulados. **Costes:** el contrato debe cubrir lo que necesite cualquier pasarela. **Cambio futuro:** un nuevo canal de cobro (transferencia bancaria) sería otro adaptador.

**Integración:** Sin cambios respecto a la Entrega 2; la interfaz de conciliación (UI-11) se apoya en `Cobro.estadoConciliacion` y `Cobro.revertir()`.

### PD-06 — Adapter: canales de mensajería (correo y WhatsApp)

**Contexto y trazabilidad:** `ICanalMensajeria`, `EmailSimuladoAdapter`, `WhatsAppSimuladoAdapter`. UC-13; FR-061, FR-062, FR-064, FR-065; A-11, NFR-27. Pantalla UI-09; DS-01.

**Problema de diseño:** El correo es el canal por defecto y WhatsApp un complemento con consentimiento (FR-062); ambos están simulados y tienen formatos, límites y estados distintos. El envío debe registrar destinatario, canal, plantilla y versión (FR-065) con independencia del canal.

**Intención y justificación:** Adapter ofrece una única forma de enviar y deja el detalle del canal fuera del negocio. Favorece la extensibilidad (un canal nuevo sin tocar la facturación) y la sustitución de la simulación por un proveedor real.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Target | `ICanalMensajeria` | `enviar(destinatario, asunto, cuerpo, adjunto) : Boolean` |
| Adapter | `EmailSimuladoAdapter`, `WhatsAppSimuladoAdapter` | Adaptan la API de cada canal |
| Client | `FacturacionFacade` | Envía y registra un `Envio` por intento |

**Estructura:**

![PD-06](../diagrams/pd-06-adapter-canales-clases.png)

Fuente: [`pd-06-adapter-canales-clases.puml`](../sources/pd-06-adapter-canales-clases.puml).

**Comportamiento:** Escenario (UI-09): el correo a un contacto rebota. El adaptador devuelve fallo, se registra un `Envio` rebotado y se abre una incidencia (FR-063). El usuario corrige el contacto y reintenta; se crea un `Envio` marcado como reintento (`esReintento()`) con el mismo documento, sin duplicar la factura (FR-064).

**Consecuencias:** **Beneficios:** el reintento y el estado de entrega no dependen del canal. **Costes:** el contrato común no expone capacidades propias de un canal (por ejemplo, confirmación de lectura). **Cambio futuro:** SMS o un portal para clientes serían nuevos adaptadores.

**Integración:** Sin cambios estructurales respecto a la Entrega 2.

### PD-07 — Decorator: composición del PDF de factura e informes

**Contexto y trazabilidad:** `IDocumentoPDF`, `FacturaPDFBase`, `DocumentoPDFDecorator` y dos decoradores. UC-12, UC-25; FR-056, FR-057, FR-100; NFR-01. Pantallas UI-08 (vista previa) y UI-16.

**Problema de diseño:** El mismo PDF se usa en situaciones distintas: la **vista previa** lleva marca de agua «BORRADOR», el **definitivo** no, y los informes llevan una cabecera con usuario, fecha y filtros (FR-100). Combinar variantes por herencia o con banderas (`conMarca`, `conCabecera`) produce una explosión de clases o un método lleno de condicionales.

**Intención y justificación:** Decorator añade responsabilidades a un objeto de forma dinámica y combinable. Favorece el principio abierto/cerrado: un nuevo añadido (por ejemplo, la leyenda de rectificativa) es otro decorador. Es preferible a las banderas porque cada añadido se prueba por separado.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Component | `IDocumentoPDF` | `generarBytes() : byte[]` |
| ConcreteComponent | `FacturaPDFBase` | Genera el PDF con la imagen corporativa (NFR-01) |
| Decorator | `DocumentoPDFDecorator` | Envuelve otro `IDocumentoPDF` |
| ConcreteDecorator | `MarcaAguaBorradorDecorator`, `CabeceraAuditoriaDecorator` | Añaden marca de agua o cabecera |

**Estructura:**

![PD-07](../diagrams/pd-07-decorator-clases.png)

Fuente: [`pd-07-decorator-clases.puml`](../sources/pd-07-decorator-clases.puml).

**Comportamiento:** Escenario (UI-08): la vista previa se construye como `MarcaAguaBorradorDecorator(FacturaPDFBase(factura))`; al emitir, se usa solo `FacturaPDFBase`. Un informe exportado en PDF (UI-16) se envuelve con `CabeceraAuditoriaDecorator`.

**Consecuencias:** **Simplificación posible:** con solo dos añadidos, un parámetro de generación bastaría hoy; Decorator es una extensión prevista (leyenda de rectificativa, firma) y el primer candidato a retirarse si se prioriza la simplicidad. **Beneficios:** variantes combinables sin nuevas clases. **Costes:** el orden de los decoradores importa. **Cambio futuro:** un informe en inglés (NFR-22) sería otro componente base.

**Integración:** Sin cambios respecto a la Entrega 2; UI-08 y UI-16 son los puntos donde el usuario ve el efecto.

### PD-08 — Facade: punto único de entrada a los procesos de facturación

**Contexto y trazabilidad:** `FacturacionFacade`. UC-12, UC-13, UC-14, UC-17, UC-30; AD-12. Todas las pantallas operativas, los workers y la API.

**Problema de diseño:** La interfaz web, los trabajos automáticos (día 1, vencimientos) y la API externa necesitan las mismas operaciones (emitir y enviar, conciliar, exportar, consultar deuda), que implican varios subsistemas: factorías, estados, adaptadores, PDF y eventos. Si cada cliente los orquestara por su cuenta, las reglas divergirían entre canales y la API podría saltarse comprobaciones.

**Intención y justificación:** Facade ofrece operaciones de alto nivel y oculta la coordinación. Favorece AD-12 (una única API con acceso interno y externo sobre los mismos servicios) y baja el acoplamiento con los clientes.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Facade | `FacturacionFacade` | Orquesta las operaciones de negocio y devuelve resúmenes |
| Subsistemas | `FacturaFactory`, `IConsultarCobroExterno`, `ICanalMensajeria`, `IDocumentoPDF`, `GestorEventosDominio` | Realizan el trabajo especializado |

**Estructura:**

![PD-08](../diagrams/pd-08-facade-clases.png)

Fuente: [`pd-08-facade-clases.puml`](../sources/pd-08-facade-clases.puml).

**Comportamiento:** Escenario (UI-08, DS-01): «Emitir y enviar» llama a `emitirYEnviarFactura(id)`; la fachada obtiene el estado de la factura, la emite, genera el PDF, envía por el canal y publica el evento. La interfaz solo conoce esa operación y su resultado.

**Consecuencias:** **Beneficios:** un solo punto para auditar y proteger (véase PD-10). **Costes:** riesgo de convertirse en un «dios» con demasiadas operaciones; por eso la Entrega 3 añade el Proxy delante en lugar de más responsabilidades. **Cambio futuro:** una segunda sociedad emisora solo cambiaría la orquestación.

**Integración:** En la Entrega 3 `FacturacionFacade` implementa la interfaz `IServicioFacturacion`, de modo que el Proxy (PD-10) pueda interponerse sin modificar a la fachada.

### PD-09 — Command: acciones masivas y reversibles

**Contexto y trazabilidad:** `IComandoOperacion`, `ReasignarClienteComando`, `ConciliarCobroComando`, `ActivarSuplenteComando`, `EjecutorDeLote`. UC-03, UC-17; FR-014.1, FR-069.1, FR-122 a FR-124; NFR-10, NFR-11, NFR-13. Pantallas UI-15 y UI-11.

**Problema de diseño:** El diseño de la interfaz exige que acciones como reasignar 20 clientes, activar al suplente o conciliar un cobro: se confirmen, se ejecuten en segundo plano, informen de cuántas salieron bien y cuántas fallaron (sin que un error detenga las demás, UC-03 E2), permitan reintentar solo las fallidas y, en el caso de la conciliación, puedan **deshacerse** con motivo sin borrar el evento (FR-069.1). Si cada pantalla implementara esa lógica a su manera, habría tres variantes de confirmación, resultado parcial y reversión.

**Intención y justificación:** Command convierte cada operación en un objeto que sabe ejecutarse y, si procede, deshacerse. El invocador (`EjecutorDeLote`) las ejecuta en lote, recoge resultados, reintenta y publica el resultado, sin conocer qué hace cada una. Una función por acción bastaría para una sola operación, pero el comportamiento común (lote, resultado parcial, reintento, reversión, auditoría) se repite en al menos tres casos de uso.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Command | `IComandoOperacion` | `ejecutar`, `puedeDeshacerse`, `deshacer` |
| ConcreteCommand | `ReasignarClienteComando`, `ConciliarCobroComando`, `ActivarSuplenteComando` | Encapsulan una operación y sus datos |
| Invoker | `EjecutorDeLote` | Ejecuta una lista de comandos, recoge `ResultadoLote` y reintenta los fallidos |
| Receiver | `Cliente`, `Cobro` | Realizan el cambio real (`Cobro.revertir`) |

**Estructura:**

![PD-09](../diagrams/pd-09-command-clases.png)

Fuente: [`pd-09-command-clases.puml`](../sources/pd-09-command-clases.puml) y [`pd-09-command-secuencia.puml`](../sources/pd-09-command-secuencia.puml).

**Comportamiento:** Escenario (UI-15): un administrador selecciona 20 clientes de un empleado que se marcha y pulsa «Confirmar reasignación». `EjecutorDeLote` ejecuta 20 `ReasignarClienteComando`; dos fallan (suplente igual al titular; asignación en curso). El resultado «18 correctas, 2 con error» se muestra con el motivo de cada una y permite reintentar solo las dos fallidas.

![Secuencia](../diagrams/pd-09-command-secuencia.png)

**Consecuencias:** **Transacciones, fallos parciales y reintento.** Cada comando se ejecuta en **su propia transacción**; el lote *no* es atómico por diseño (UC-03 E2: un error no detiene a los demás). Un comando fallido deja el dato como estaba (ROLLBACK de ese comando) y se contabiliza con su motivo. `reintentarFallidos` solo reenvía los fallidos y es seguro repetirlo porque cada comando comprueba su precondición (por ejemplo, que el cliente aún no esté asignado al destino) antes de actuar; `ConciliarCobroComando` es idempotente por la UK de PD-05. Si se acumulan lotes, el worker los procesa en cola de uno en uno (**solo planteado**: no se ha medido el tiempo de un lote de 20 ni de 500 clientes; no se aporta ninguna cifra de rendimiento).

**Beneficios:** comportamiento de lote, resultado parcial y reversión en un único sitio; fácil de ejecutar en segundo plano (NFR-11). **Costes:** objetos adicionales; no todas las operaciones son reversibles (`puedeDeshacerse()` lo indica) y el diseño evita ofrecer acciones masivas peligrosas (no existe «marcar como pagadas» masivo). **Cambio futuro:** exportar o etiquetar una selección serían nuevos comandos.

**Integración:** Nuevo en la Entrega 3: paquete `negocio.comandos` en el diagrama de clases actualizado, componente «Ejecutor de Comandos» en la arquitectura y entidad `DELEGACION_CLIENTE` (U-03).

### PD-10 — Protection Proxy: control de acceso por rol, ámbito y periodo

**Contexto y trazabilidad:** `IServicioFacturacion`, `ServicioFacturacionProxy`, `FacturacionFacade`. UC-01, UC-27, UC-30; RB-12, RB-08; FR-060, FR-114.1; NFR-15. Todas las pantallas operativas y la API.

**Problema de diseño:** Tres reglas se aplican a casi toda operación: el usuario operativo solo actúa sobre sus clientes como titular o suplente (RB-12), un periodo cerrado no admite cambios ordinarios (FR-060) y la API externa no puede saltarse las reglas de la interfaz (FR-114.1). Comprobarlas en cada servicio, y de nuevo en la API, es repetitivo y deja huecos si alguien olvida una.

**Intención y justificación:** Un Protection Proxy ofrece la misma interfaz que el servicio real y controla el acceso antes de delegar. Favorece la seguridad (un único punto de decisión, auditable) y el principio de responsabilidad única: la fachada se concentra en orquestar. Una anotación o un filtro por endpoint cubriría solo la API, no los trabajos internos.

**Participantes:**

| Rol del patrón | Clase/interfaz concreta | Responsabilidad |
|---|---|---|
| Subject | `IServicioFacturacion` | Operaciones de facturación expuestas a la interfaz y a la API |
| RealSubject | `FacturacionFacade` | Ejecuta la operación |
| Proxy | `ServicioFacturacionProxy` | Verifica permiso, ámbito y periodo abierto; audita el acceso denegado |

**Estructura:**

![PD-10](../diagrams/pd-10-proxy-clases.png)

Fuente: [`pd-10-proxy-clases.puml`](../sources/pd-10-proxy-clases.puml) y [`pd-10-proxy-secuencia.puml`](../sources/pd-10-proxy-secuencia.puml).

**Comportamiento:** Escenario: un usuario operativo intenta emitir una factura de un cliente del que no es titular ni suplente. El proxy lo rechaza («Acceso denegado», UI) y lo audita; con una factura propia, comprueba permiso, ámbito y periodo abierto y delega en la fachada.

![Secuencia](../diagrams/pd-10-proxy-secuencia.png)

**Consecuencias:** **Consistencia y fallos.** El proxy decide **antes** de abrir la transacción de negocio: un acceso denegado no modifica datos. La constancia del acceso denegado se escribe en su propia transacción de auditoría (AD-09), de modo que un rechazo queda registrado aunque la operación nunca haya empezado. Si la auditoría del rechazo fallara, la operación sigue denegada (se falla cerrado). La comprobación del periodo cerrado debe repetirse dentro de la transacción de negocio para evitar que un cierre concurrente la deje obsoleta (**solo planteado**; en la Entrega 2 es la restricción `PERIODO_CIERRE` leída por el servicio).

**Beneficios:** reglas de acceso en un solo lugar y comunes a interfaz y API. **Costes:** una indirección más y la necesidad de que toda entrada pase por el proxy. **Cambio futuro:** si cambia la política de ámbito (por ejemplo, equipos), solo cambia el proxy.

**Integración:** Nuevo en la Entrega 3: paquete `seguridad` en el diagrama de clases, componente «Proxy de Acceso» en la arquitectura y relación con `PeriodoCierre` (U-05). Los diagramas de secuencia DS-01 y DS-08 de la Entrega 2 no se han redibujado; el paso por el proxy se documenta en la secuencia de PD-10 (véase `cambios_entrega2.md`, pendientes).

## 3. Evolución del diseño

| Artefacto anterior | Cambio | Motivo / patrón | Versión o enlace actualizado |
|---|---|---|---|
| `entrega2/diagramas/diagrama_clases.puml` | Añade paquete `negocio.comandos` (Command) y paquete `seguridad` (Proxy); `FacturacionFacade` implementa `IServicioFacturacion`; `FacturaDesdePresupuestoFactory` | PD-09, PD-10, PD-03 | `entrega2_updated/diagramas/diagrama_clases.puml` |
| `entrega2/diagramas/diagrama_clases.puml` | Nuevas clases `Presupuesto`, `CatalogoConcepto`, `DelegacionCliente`, `RevisionTarifa`, `PeriodoCierre`, `Exportacion`; `Factura.pausarSeguimiento()` | Exigidas por la interfaz (U-01 a U-09); apoyan PD-03, PD-09, PD-10 | idem |
| `entrega2/diagramas/diagrama_clases.puml` | `Usuario` 1 – `Cliente` como suplente obligatorio | Corrección K-01 (A-04, RB-12) | idem |
| `entrega2/diagramas/modelo_datos.puml` y `diagrama_clases.puml` | Relación `Cliente`–`Suscripcion` de 1:N a 1:1 (`SUSCRIPCION.clienteId` único) | K-02 (decisión del equipo: un cliente, una suscripción) | `entrega2_updated/diagramas/modelo_datos.puml` |
| `entrega2/diagramas/modelo_datos.puml` | Entidades `PRESUPUESTO`, `LINEA_PRESUPUESTO`, `CATALOGO_CONCEPTO`, `DELEGACION_CLIENTE`, `REVISION_TARIFA`, `PERIODO_CIERRE`, `EXPORTACION`, `PREFERENCIA_NOTIFICACION`, `ALERTA_CONFIGURABLE`, `BORRADOR_FORMULARIO`; campos de pausa en `FACTURA`; suplente obligatorio | U-01 a U-09, K-01 (respaldan PD-03, PD-09) | `entrega2_updated/diagramas/modelo_datos.puml` |
| `entrega2/diagramas/arquitectura.puml` | Componentes «Proxy de Acceso» y «Ejecutor de Comandos» | PD-10, PD-09 | `entrega2_updated/diagramas/arquitectura.puml` |
| `entrega2/diagramas/secuencias/ds-01 … ds-08` | Sin cambios; el paso por el proxy (PD-10) y la ejecución por lote (PD-09) se documentan en secuencias nuevas de esta entrega | PD-09, PD-10 | `sources/pd-09-command-secuencia.puml`, `sources/pd-10-proxy-secuencia.puml` |

Todos los cambios, con su motivación y los puntos aún pendientes, están en [`cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md).

---

# Manual de usuario

**Aplicación:** Turbine, sistema interno de facturación y cobros · **Equipo:** Hienitas · **Versión:** 1.0 (Entrega 3, 11/12/2026)

## 1. Introducción

Turbine permite al personal interno de la empresa gestionar sus clientes y suscripciones, preparar, emitir y enviar facturas, seguir los cobros y los impagos, resolver incidencias y aprobar excepciones, y obtener informes y cifras financieras que se pueden explicar hasta el detalle. Se dirige a tres perfiles: **usuario operativo**, **administrador** y **superadministrador**. No es una pasarela de pago ni un portal para los clientes de Turbine.

> **Importante:** esta aplicación todavía no existe como programa ejecutable. Este manual describe el **diseño** de la interfaz y sus bocetos (`prototipos/`): los textos, botones y mensajes son los previstos en el diseño y podrán ajustarse al implementarlo. Las operaciones que dependen de valores aún sin decidir con el cliente (tiempo de inactividad de la sesión, número de intentos fallidos) se indican como tales. La regla de prorrateo del alta (A-16 / RB-02) está validada oficialmente por el cliente.

## 2. Primer acceso

Se accede con el **correo corporativo** y la contraseña que corresponde a la cuenta que ha creado el superadministrador (la aplicación solo está disponible para usuarios internos con el correo del dominio de la empresa). Quien no recuerde su contraseña puede pedir un enlace temporal de recuperación. No se describen aquí instrucciones de instalación ni credenciales: no forman parte del diseño.

Según el rol, el menú lateral mostrará unas secciones u otras: **Operación** (todos), **Administración** (administradores) y **Sistema** (superadministrador).

## 3. Visión general de la interfaz

![Pantalla inicial: trabajo diario](../prototipos/UI-02-trabajo-diario.png)

- **Menú lateral (izquierda):** secciones de trabajo. La activa aparece resaltada.
- **Buscador global (arriba):** escribe un nombre, NIF, número de factura o correo y pulsa Ctrl K desde cualquier pantalla.
- **Campana (arriba a la derecha):** notificaciones; el número indica las pendientes.
- **Cabecera de página:** migas de pan (dónde estás), el título y, a la derecha, la acción principal (por ejemplo, «Emitir y enviar»).
- **Insignias de color con texto:** verde = correcto, ámbar = aviso, rojo = error o urgente, azul = informativo, gris = neutro. Siempre llevan texto: no hace falta distinguir colores.
- **Avisos en recuadros:** los rojos impiden continuar; los ámbar avisan pero permiten seguir.

La pantalla inicial, **Trabajo diario**, reúne lo que requiere acción hoy: facturas que vencen pronto o vencidas, pagos por conciliar, incidencias, aprobaciones y revisiones anuales pendientes.

## 4. Operaciones principales

Las operaciones se agrupan por perfil. Un administrador puede hacer también todo lo del usuario operativo, y un superadministrador lo del administrador.

## A. Todos los usuarios

### 4.1. Acceder a la aplicación y recuperar la contraseña

**Quién puede realizarla:** Cualquier usuario interno

**Antes de empezar:** Tener una cuenta activa con correo corporativo.

**Pasos:**
1. Abre la pantalla de acceso e introduce tu **correo corporativo** y tu **contraseña** (puedes mostrarla con el icono del ojo).
2. Pulsa **Entrar** (o Enter). Verás la pantalla Trabajo diario.
3. Si no recuerdas la contraseña, pulsa **«He olvidado mi contraseña»**, escribe tu correo y pulsa **Enviar enlace**. Recibirás un enlace temporal, tanto si la cuenta existe como si no (por seguridad el mensaje es el mismo).

![UI-01-acceso](../prototipos/UI-01-acceso.png)

**Resultado esperado:** Sesión abierta con las secciones de tu rol.

**Si algo sale mal:** Si los datos no son válidos, la cuenta está desactivada o el correo no es del dominio corporativo, aparece un aviso que no dice qué dato falla. Tras varios intentos fallidos el acceso se limita temporalmente. Si el enlace de recuperación ha caducado, pide otro. Si la sesión se cierra por inactividad, vuelve a entrar y la aplicación te devuelve a lo que estabas haciendo.

### 4.2. Empezar el día con el trabajo diario

**Quién puede realizarla:** Cualquier usuario interno

**Antes de empezar:** Haber accedido.

**Pasos:**
1. En **Trabajo diario**, mira los contadores de arriba (vencidas, pagos por conciliar, aprobaciones, incidencias…). Pulsa uno para filtrar la lista.
2. En **Requiere acción**, pulsa **Abrir** en un elemento para resolverlo en su pantalla (factura, aprobación, cobro, incidencia o revisión).
3. Consulta **Mis tareas** y **Favoritos y recientes** para volver rápido a tus clientes.

![UI-02-trabajo-diario](../prototipos/UI-02-trabajo-diario.png)

**Resultado esperado:** Sabes qué requiere tu atención hoy y has abierto lo más urgente.

**Si algo sale mal:** Si un bloque no carga, verás un aviso con un código de incidencia en ese bloque y el resto sigue disponible: pulsa **Reintentar**. Si no tienes nada pendiente, aparece «No tienes nada pendiente hoy».

### 4.3. Buscar un cliente o una factura

**Quién puede realizarla:** Cualquier usuario interno (un operativo solo ve sus clientes)

**Antes de empezar:** Ninguna.

**Pasos:**
1. Pulsa Ctrl K o haz clic en el buscador superior y escribe nombre comercial, razón social, NIF, contacto, número de factura o correo.
2. Elige la pestaña **Clientes** o **Facturas** y ajusta los **filtros** (aparecen como etiquetas que puedes quitar).
3. Si vas a repetir la búsqueda, pulsa **Guardar vista**. Marca con la **estrella** los clientes favoritos.
4. Pulsa una fila para abrir la ficha del cliente o el detalle de la factura.

![UI-03-busqueda-listados](../prototipos/UI-03-busqueda-listados.png)

**Resultado esperado:** Listado paginado con el total de resultados.

**Si algo sale mal:** Si no hay resultados, la pantalla indica el criterio aplicado y ofrece **Quitar filtros**. Si abres un enlace a un cliente que no es tuyo, verás «No tienes acceso a este elemento».

### 4.4. Gestionar las notificaciones y las alertas

**Quién puede realizarla:** Cualquier usuario interno

**Antes de empezar:** Ninguna.

**Pasos:**
1. Pulsa la **campana** para abrir las notificaciones.
2. En **Requieren acción**, pulsa **Abrir** y resuelve lo que se te pide; la notificación desaparece cuando se resuelve el asunto, no al leerla.
3. En **Informativas**, pulsa **Marcar leída** cuando las hayas visto.
4. A la derecha, elige por cada tipo de evento si quieres recibirlo en la aplicación, por correo o en el resumen diario, y configura alertas (por ejemplo, «facturas vencidas más de 15 días»).

![UI-12-notificaciones](../prototipos/UI-12-notificaciones.png)

**Resultado esperado:** Solo ves lo que necesitas y como prefieres.

**Si algo sale mal:** Las notificaciones que requieren acción no tienen botón «Marcar leída»: si intentas descartarlas, la aplicación explica que siguen pendientes. Los administradores pueden cambiar entre su bandeja y la global.

### 4.5. Usar la aplicación desde el móvil

**Quién puede realizarla:** Cualquier usuario interno

**Antes de empezar:** Abrir la aplicación desde el navegador del móvil con tu cuenta.

**Pasos:**
1. Usa el menú inferior (**Inicio, Clientes, Facturas, Avisos, Más**).
2. En Inicio verás tus tareas del día en tarjetas; pulsa **Abrir** en la que quieras.
3. Usa el buscador para encontrar clientes y abre su tarjeta.
4. Un administrador puede **aprobar** o **rechazar** una solicitud desde la tarjeta de aprobación; desde una factura puede **corregir el contacto y reintentar** o **pausar el seguimiento**, y desde Conciliación **elegir** la factura que corresponde a un cobro.

![UI-M1-movil-a](../prototipos/UI-M1-movil-a.png)
![UI-M2-movil-b](../prototipos/UI-M2-movil-b.png)

**Resultado esperado:** Las funciones esenciales con los mismos avisos y reglas que en el ordenador.

**Si algo sale mal:** Las acciones menos habituales (informes, configuración, importaciones) se hacen desde el ordenador.

## B. Usuario operativo

### 4.6. Dar de alta un cliente

**Quién puede realizarla:** Usuario operativo, administrador

**Antes de empezar:** Conocer los datos fiscales y de contacto y quién será el titular y el suplente.

**Pasos:**
1. En **Clientes**, pulsa **Nuevo cliente**.
2. Rellena los **datos comerciales y fiscales** (país, moneda e impuesto vienen con valores habituales que puedes cambiar).
3. Añade al menos un **contacto de facturación** activo.
4. Elige el **responsable titular** y el **suplente**: son obligatorios y deben ser dos personas distintas.
5. Si hay un **plazo de pago pactado**, indícalo (prevalece sobre el general). Puedes añadir etiquetas.
6. Pulsa **Crear cliente**. Mientras escribes, la aplicación guarda un borrador.

![UI-04-alta-cliente](../prototipos/UI-04-alta-cliente.png)

**Resultado esperado:** Se abre la ficha del cliente con su titular y suplente asignados.

**Si algo sale mal:** Los campos erróneos se marcan con un resumen de errores. Si ya existe un cliente con el mismo identificador fiscal, aparece un aviso: pulsa **Ver ficha** o **Continuar de todas formas**; la aplicación nunca fusiona empresas por sí sola. Si cancelas, el borrador se conserva.

### 4.7. Importar clientes desde un fichero CSV

**Quién puede realizarla:** Usuario operativo, administrador

**Antes de empezar:** Tener el fichero CSV con las columnas esperadas.

**Pasos:**
1. En el listado de clientes pulsa **Importar CSV** y selecciona el fichero.
2. Revisa los contadores (válidas, con aviso, con error) y la tabla de previsualización; puedes filtrarla por estado.
3. Elige la **política de importación** (por ejemplo, importar solo las filas válidas).
4. Si hay errores, pulsa **Descargar errores**, corrígelos y vuelve a cargar el fichero.
5. Pulsa **Importar** (el botón indica cuántas filas). El proceso se ejecuta en segundo plano.

![UI-07-importar-csv](../prototipos/UI-07-importar-csv.png)

**Resultado esperado:** Resumen con filas creadas, actualizadas y rechazadas, y el motivo de cada rechazo.

**Si algo sale mal:** Un fichero con formato o codificación no válidos se rechaza con el motivo. Si todas las filas tienen error, el botón de importar se deshabilita. Si cancelas, no se crea ningún cliente.

### 4.8. Consultar la ficha de un cliente y solicitar su baja

**Quién puede realizarla:** Usuario operativo (sus clientes), administrador

**Antes de empezar:** El cliente debe ser tuyo (titular o suplente).

**Pasos:**
1. Abre la ficha desde la búsqueda o desde Favoritos.
2. Consulta el saldo (pulsa una cifra para ver las facturas que la componen), las pestañas y la línea temporal.
3. Para dar de baja, abre el menú **⋯** y elige **Solicitar baja**; indica la fecha efectiva y confirma.
4. Para volver a contratar, usa **Reactivar** en lugar de crear un cliente nuevo.

![UI-05-ficha-cliente](../prototipos/UI-05-ficha-cliente.png)

**Resultado esperado:** El cliente deja de generar nuevas mensualidades desde la fecha de baja; sus datos se conservan.

**Si algo sale mal:** Si tiene deuda pendiente, la baja se registra igualmente, aparece un aviso y el recobro continúa (**Ver facturas** abre las pendientes). Si el estado del cliente no permite la acción, se explica el motivo.

### 4.9. Contratar o modificar una suscripción

**Quién puede realizarla:** Usuario operativo, administrador

**Antes de empezar:** El cliente tiene datos fiscales completos.

**Pasos:**
1. Desde la ficha, abre **Suscripción**.
2. Revisa el **rango y la tarifa sugeridos** (puedes cambiarlos) y elige la **fecha de inicio**.
3. Marca expresamente las **excepciones comerciales**, si las hay.
4. Comprueba la **previsualización del cálculo**: por ejemplo, 890 € con alta con 10 días restantes en un mes de 31 días se muestra como 287,10 € (prorrateo diario por días naturales exactos del mes de alta, con redondeo a 2 decimales; regla validada oficialmente por el cliente). A partir del día 1 del mes siguiente se factura la mensualidad completa.
5. Pulsa **Confirmar alta**. Con **Pausar suscripción** detienes las mensualidades sin dar de baja al cliente.

![UI-06-suscripcion](../prototipos/UI-06-suscripcion.png)

**Resultado esperado:** Suscripción activa (o pendiente de activación si la fecha es futura) y factura inicial prorrateada.

**Si algo sale mal:** Si faltan datos fiscales, aparece «No se puede activar» con un enlace para completarlos. Si hay descuentos u otras excepciones, se crea una solicitud de aprobación y la suscripción queda pendiente.

### 4.10. Preparar y emitir una factura puntual

**Quién puede realizarla:** Usuario operativo (sus clientes), administrador

**Antes de empezar:** Cliente con datos fiscales completos; el periodo no debe estar cerrado.

**Pasos:**
1. Desde la ficha, pulsa **Nueva factura**.
2. Comprueba cliente, fechas (el vencimiento propone el plazo del cliente o el general) y moneda.
3. Añade **líneas** con concepto, cantidad, precio, descuento e IVA; usa el buscador del catálogo para conceptos frecuentes.
4. Revisa los **totales** y la **vista previa** (lleva marca «BORRADOR»).
5. Pulsa **Guardar borrador** si quieres seguir más tarde, o **Emitir y enviar**.

![UI-08-editor-factura](../prototipos/UI-08-editor-factura.png)

**Resultado esperado:** La factura recibe serie y número únicos, se genera el PDF definitivo y se envía; verás su detalle.

**Si algo sale mal:** Un recuadro rojo (por ejemplo, falta el domicilio fiscal) impide emitir y enlaza con la ficha. Un aviso ámbar (importe muy superior a la media) permite continuar. Si se necesita aprobación, la factura queda **Pendiente de aprobación** con el motivo. Si el periodo está cerrado, solo procede el procedimiento excepcional. El doble clic no duplica la factura.

### 4.11. Crear un presupuesto y convertirlo en factura

**Quién puede realizarla:** Usuario operativo, administrador

**Antes de empezar:** Cliente existente.

**Pasos:**
1. En el editor, elige la pestaña **Presupuesto** y añade las líneas.
2. Envíalo y registra si el cliente lo **acepta** o **rechaza** (puedes adjuntar la evidencia).
3. Si se acepta, pulsa **Convertir en factura**: se copian las líneas a una factura en borrador y continúas como en la operación anterior.

![UI-08-editor-factura](../prototipos/UI-08-editor-factura.png)

**Resultado esperado:** Presupuesto y factura quedan enlazados, cada uno con su historial.

**Si algo sale mal:** Los cambios en el catálogo de conceptos no alteran presupuestos ni facturas ya creados.

### 4.12. Seguir el estado de una factura y gestionar un envío fallido

**Quién puede realizarla:** Usuario operativo (sus clientes), administrador

**Antes de empezar:** Factura emitida.

**Pasos:**
1. Abre la factura. Arriba ves tres estados: **documento**, **entrega** y **cobro**.
2. En la pestaña **Envíos** consulta cada intento (original o reintento).
3. Si aparece el aviso de rebote, pulsa **Corregir contacto** (o **Ver incidencia**), corrige el destinatario y reintenta.
4. Con **Descargar PDF** o **Reenviar** obtienes o repites el envío del mismo documento.

![UI-09-detalle-factura](../prototipos/UI-09-detalle-factura.png)

**Resultado esperado:** El envío correcto queda registrado como reintento; la factura ya consta como notificada.

**Si algo sale mal:** La factura no se marca como notificada hasta que haya un envío correcto. Reintentar nunca crea otra factura ni otro número. Si la factura tiene un error, usa **Rectificar** (no se edita una factura emitida).

### 4.13. Pausar el seguimiento de cobro de una factura

**Quién puede realizarla:** Usuario operativo (sus clientes), administrador

**Antes de empezar:** Factura emitida con cobro pendiente.

**Pasos:**
1. En el detalle de la factura, pulsa **Pausar seguimiento**.
2. Indica el **motivo** y la **fecha de revisión**.
3. Para reactivar antes, pulsa **Reanudar recordatorios**.

![UI-09-detalle-factura](../prototipos/UI-09-detalle-factura.png)

**Resultado esperado:** No se envían recordatorios durante la pausa, pero la factura sigue pendiente y debe revisarse en la fecha indicada.

**Si algo sale mal:** Sin motivo y fecha el botón no confirma. Si la factura ya está pagada, anulada o incobrable, la acción no está disponible.

### 4.14. Conciliar un cobro

**Quién puede realizarla:** Usuario operativo (cobros de sus clientes), administrador

**Antes de empezar:** Hay movimientos en **Por conciliar**.

**Pasos:**
1. En **Cobros**, selecciona un movimiento.
2. Revisa las **facturas candidatas** y el motivo de la coincidencia; pulsa **Elegir** en la correcta.
3. Si el importe recibido es distinto del esperado, se muestra la **diferencia**: escribe la **conclusión de la revisión** y pulsa **Registrar conclusión**.
4. Para deshacer una conciliación equivocada, pulsa **Revertir conciliación…** e indica el motivo.

![UI-11-conciliacion](../prototipos/UI-11-conciliacion.png)

**Resultado esperado:** Si el total coincide, la factura pasa a «Pagada» y se avisa al responsable.

**Si algo sale mal:** Si hay varias candidatas con el mismo importe, el sistema no elige por ti. Si el importe no coincide, la factura no se marca como pagada. Un evento repetido se ignora y se indica. Al revertir no se borra el evento: queda quién lo hizo, quién lo revirtió y por qué.

### 4.15. Registrar y cerrar una incidencia, comentar y adjuntar

**Quién puede realizarla:** Usuario operativo (sus clientes), administrador

**Antes de empezar:** Ninguna (algunas incidencias se crean solas, por ejemplo, ante un rebote).

**Pasos:**
1. En **Incidencias** pulsa **+ Nueva incidencia** (cliente, factura opcional, título, prioridad y responsable) o abre una existente.
2. Si afecta al cobro, marca **Pausar recordatorios de la factura**.
3. Escribe comentarios y menciona a otra persona con **@** (solo a quien tenga acceso al elemento). Marca **Solo administradores** para una nota restringida.
4. Pulsa **Subir adjunto** para añadir un archivo (PDF, PNG o JPG con tamaño razonable).
5. Al resolverla, escribe la **resolución** y pulsa **Cerrar incidencia**.

![UI-13-incidencias](../prototipos/UI-13-incidencias.png)

**Resultado esperado:** Incidencia cerrada con su resolución; los recordatorios pausados se reactivan.

**Si algo sale mal:** No se puede cerrar sin resolución. Un archivo no permitido se rechaza con los formatos válidos. Mencionar a alguien sin acceso se impide.

### 4.16. Proponer o revisar la revisión anual de tarifa

**Quién puede realizarla:** Usuario operativo, administrador (aprueba el administrador o superior)

**Antes de empezar:** Existe una campaña de revisión abierta.

**Pasos:**
1. En **Revisión de tarifas**, filtra por estado y selecciona un cliente.
2. Introduce la **facturación anual verificada**, su **fuente** y la **fecha del dato** (obligatorias).
3. Comprueba el **rango propuesto** y el cambio de precio; revisa la **fecha de efecto**.
4. Pulsa **Aprobar** o **Rechazar** (según tu rol, se crea una solicitud de aprobación).

![UI-14-revision-tarifa](../prototipos/UI-14-revision-tarifa.png)

**Resultado esperado:** El nuevo precio se aplica solo desde la fecha de efecto; las facturas anteriores no cambian.

**Si algo sale mal:** Si el dato no está disponible, la revisión queda pendiente. Si corriges una revisión antigua, la aplicación calcula el impacto potencial pero **no emite facturas retroactivas**: cualquier regularización es una acción explícita que pasa por aprobación.

## C. Administrador

### 4.17. Aprobar o rechazar una solicitud

**Quién puede realizarla:** Administrador (y superadministrador para importes o descuentos superiores)

**Antes de empezar:** Hay solicitudes en **Pendientes de mí**.

**Pasos:**
1. En **Aprobaciones**, selecciona una solicitud y lee **por qué requiere aprobación**.
2. Revisa el cambio **antes / después**.
3. Escribe un comentario (obligatorio si rechazas).
4. Pulsa **Aprobar** o **Rechazar**. Si no estás disponible, usa **Reasignar aprobación**.

![UI-10-aprobaciones](../prototipos/UI-10-aprobaciones.png)

**Resultado esperado:** La operación original continúa (o se cancela) y se notifica a quien la solicitó.

**Si algo sale mal:** No puedes aprobar tu propia solicitud cuando la regla lo prohíbe: el botón se deshabilita y se explica. Si el importe supera tu umbral, lo resuelve el nivel superior.

### 4.18. Reasignar clientes y activar al suplente

**Quién puede realizarla:** Administrador, superadministrador

**Antes de empezar:** Conocer el nuevo titular y suplente.

**Pasos:**
1. En **Asignaciones**, filtra por responsable y marca los clientes (o «todos los filtrados»).
2. Pulsa **Reasignar…**, elige **nuevo titular** y **suplente** (distintos) y revisa el resumen de impacto.
3. Pulsa **Confirmar reasignación** y confirma el diálogo.
4. Para que el suplente asuma un cliente concreto, pulsa **Activar suplente**.

![UI-15-asignaciones](../prototipos/UI-15-asignaciones.png)

**Resultado esperado:** Resultado con las reasignaciones correctas y las que fallaron, con su motivo; el histórico conserva quién hizo cada acción.

**Si algo sale mal:** Si eliges la misma persona como titular y suplente, no se permite guardar. Un error en un cliente no detiene los demás: usa **Reintentar los fallidos**.

### 4.19. Generar un informe y exportarlo

**Quién puede realizarla:** Administrador, superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Informes**, elige el informe y los **filtros** (periodo, responsable, estado…).
2. Elige el formato (CSV o PDF) y pulsa **Generar y exportar**.
3. Descarga el archivo desde **Mis exportaciones** cuando esté listo.

![UI-16-informes](../prototipos/UI-16-informes.png)

**Resultado esperado:** Archivo con fecha, filtros y usuario que lo generó; los totales coinciden con el dashboard.

**Si algo sale mal:** Si el periodo es inválido, el campo se marca. Los informes grandes se preparan en segundo plano y se avisa al terminar. Si ha caducado, usa **Regenerar**.

### 4.20. Consultar el dashboard y explicar una cifra

**Quién puede realizarla:** Administrador, superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Dashboard financiero**, elige el periodo.
2. Mira las cifras clave (facturado, cobrado, pendiente, vencido, % de cobro) y la evolución.
3. Pulsa una cifra para abrir **Cómo se calcula** y **Ver facturas incluidas**.

![UI-17-dashboard](../prototipos/UI-17-dashboard.png)

**Resultado esperado:** Puedes justificar cualquier cifra con las facturas que la componen.

**Si algo sale mal:** Si no hay datos en el periodo, se indica. Si las cifras no cuadran, se avisa con un enlace a la comprobación de integridad.

### 4.21. Cerrar un periodo

**Quién puede realizarla:** Administrador (cierra); superadministrador (reapertura excepcional)

**Antes de empezar:** Revisar el mes o trimestre.

**Pasos:**
1. En **Cierre de periodos**, selecciona el periodo.
2. Revisa las comprobaciones previas; cada una tiene **Ver**.
3. Pulsa **Cerrar periodo** y confirma.
4. Para una corrección excepcional en un periodo cerrado: indica motivo y aprobador y pulsa **Reabrir con auditoría**.

![UI-18-cierre-periodos](../prototipos/UI-18-cierre-periodos.png)

**Resultado esperado:** Los cambios ordinarios en las facturas del periodo quedan bloqueados.

**Si algo sale mal:** Con una comprobación bloqueante, el botón de cierre está deshabilitado y se explica el motivo. La reapertura exige permiso superior, motivo y queda auditada.

### 4.22. Consultar la auditoría

**Quién puede realizarla:** Administrador, superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Auditoría**, filtra por usuario, acción, entidad o fechas.
2. Selecciona un evento para ver los valores **antes y después**.
3. Pulsa **Exportar** si necesitas una copia (la exportación también queda auditada).

![UI-19-auditoria](../prototipos/UI-19-auditoria.png)

**Resultado esperado:** Sabes quién hizo qué y cuándo. El registro es de solo lectura.

**Si algo sale mal:** Si no hay eventos con esos filtros, amplía el rango.

### 4.23. Editar una plantilla de comunicación

**Quién puede realizarla:** Administrador, superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Plantillas**, elige la plantilla (factura, recordatorio, impago…).
2. Edita asunto y cuerpo; inserta **variables** como {cliente} o {importe}.
3. Comprueba la **vista previa** con datos de ejemplo.
4. Pulsa **Publicar versión**. Con **Restaurar** recuperas una versión anterior como nueva versión.

![UI-20-plantillas](../prototipos/UI-20-plantillas.png)

**Resultado esperado:** La nueva versión se usa en los próximos envíos; los ya enviados conservan la versión que se usó.

**Si algo sale mal:** Una variable desconocida se marca en rojo y no permite guardar.

### 4.24. Comprobar la salud del sistema

**Quién puede realizarla:** Administrador, superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Salud del sistema**, revisa el estado general.
2. Si un trabajo automático ha fallado, pulsa **Reintentar**.
3. Comprueba las integraciones y ejecuta **Ejecutar ahora** en la comprobación de integridad si lo necesitas.

![UI-23-salud-sistema](../prototipos/UI-23-salud-sistema.png)

**Resultado esperado:** Sabes si los procesos automáticos y las integraciones funcionan.

**Si algo sale mal:** Una incoherencia (por ejemplo, un hueco en la numeración) abre una incidencia.

## D. Superadministrador

### 4.25. Gestionar usuarios y roles

**Quién puede realizarla:** Superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Usuarios y roles**, pulsa **+ Nuevo usuario** o selecciona uno.
2. Indica nombre, correo corporativo y rol. Revisa los permisos efectivos del rol.
3. Para desactivar a alguien, pulsa **Desactivar usuario…**.

![UI-21-usuarios-roles](../prototipos/UI-21-usuarios-roles.png)

**Resultado esperado:** El usuario recibe su invitación; los roles son fijos (operativo, administrador, superadministrador).

**Si algo sale mal:** Si el usuario tiene clientes asignados, se te pide reasignarlos antes (Asignaciones). No se puede desactivar al único superadministrador. Un correo ya registrado se rechaza.

### 4.26. Configurar el sistema

**Quién puede realizarla:** Superadministrador

**Antes de empezar:** Ninguna.

**Pasos:**
1. En **Configuración**, elige la pestaña (tarifas, plazos y recordatorios, umbrales de aprobación, empresa).
2. Cambia los valores necesarios.
3. Escribe el **motivo del cambio** y pulsa **Guardar cambios**.

![UI-22-configuracion](../prototipos/UI-22-configuracion.png)

**Resultado esperado:** Los cambios se aplican hacia delante y no modifican facturas ya emitidas.

**Si algo sale mal:** Un valor inválido (por ejemplo, un importe negativo) se marca en su campo. Sin motivo no se puede guardar.

## 5. Problemas frecuentes y ayuda

| Problema | Qué puede hacer el usuario |
|---|---|
| No puedo entrar | Comprueba que usas el correo corporativo; si no lo recuerdas, usa «He olvidado mi contraseña». Si ves el aviso de bloqueo temporal, espera. Si tu cuenta está desactivada, contacta con un superadministrador. |
| «No tienes acceso a este elemento» | El cliente o la factura no es de tu ámbito (no eres titular ni suplente). Pide a un administrador que te lo asigne o que active al suplente. |
| No puedo emitir una factura | Lee el recuadro rojo: falta un dato fiscal o el periodo está cerrado. Completa el dato desde la ficha del cliente. |
| Mi factura está «Pendiente de aprobación» | Requiere la aprobación de un administrador por una excepción; el motivo se muestra en la factura. |
| El correo de una factura rebotó | Abre la factura, corrige el contacto y reintenta; el reintento no crea otra factura. |
| Un cobro no se concilia solo | Hay varias candidatas o falta la referencia: elígela tú en Cobros. |
| Una notificación no se deja marcar como leída | Requiere acción; se resuelve atendiendo lo que se pide. |
| Me equivoqué al conciliar | Usa «Revertir conciliación…» con un motivo; el evento no se borra. |
| Veo un código de incidencia en un bloque | Avisa al equipo técnico (superadministrador) indicando ese código. |

## 6. Cobertura (anexo técnico breve)

| Apartado del manual | Caso de uso | Pantallas |
|---|---|---|
| 4.1 | UC-01 | UI-01 |
| 4.2 | UC-23 | UI-02 |
| 4.3 | UC-24 | UI-03 |
| 4.4 | UC-22 | UI-12 |
| 4.5 | UC-23, UC-24, UC-16, UC-13, UC-17 | UI-M1, UI-M2 |
| 4.6 | UC-06 | UI-04 |
| 4.7 | UC-07 | UI-07 |
| 4.8 | UC-06, UC-10 | UI-05 |
| 4.9 | UC-08 | UI-06 |
| 4.10 | UC-11, UC-12 | UI-08 |
| 4.11 | UC-11 | UI-08 |
| 4.12 | UC-13, UC-15, UC-19 | UI-09 |
| 4.13 | UC-18 | UI-09 |
| 4.14 | UC-17 | UI-11 |
| 4.15 | UC-20, UC-21 | UI-13 |
| 4.16 | UC-09 | UI-14 |
| 4.17 | UC-16 | UI-10 |
| 4.18 | UC-03 | UI-15 |
| 4.19 | UC-25 | UI-16 |
| 4.20 | UC-26 | UI-17 |
| 4.21 | UC-27 | UI-18 |
| 4.22 | UC-28 | UI-19 |
| 4.23 | UC-05 | UI-20 |
| 4.24 | UC-29 | UI-23 |
| 4.25 | UC-02, UC-03 | UI-21 |
| 4.26 | UC-04, UC-09 | UI-22 |

Quedan sin apartado propio, por tratarse de funciones sin pantalla de usuario: UC-14 (generación automática de facturas recurrentes, visible en Trabajo diario y Salud del sistema) y UC-30 (API para sistemas externos, documentada en el contrato de interfaz de `DisenoInterfaz.md`). Declarar una factura incobrable (UC-19) y rectificar (UC-15) se inician desde el detalle de la factura (4.12), con aprobación cuando corresponde (4.17).

---

# Implementación opcional con IA

**Equipo:** Hienitas · **Entrega 3 (11/12/2026)** · Se presenta conforme a las condiciones del profesorado; no sustituye a ningún artefacto obligatorio.

## 1. Alcance

La primera versión de esta implementación fue un prototipo vertical acotado (conciliación, tarifa y estados). Se ha evolucionado a un **prototipo funcional autocontenido**: una aplicación web con API REST, base de datos SQLite, datos de demostración, tres roles y una interfaz que cubre las pantallas UI-01 a UI-23 y las vistas móviles UI-M1/UI-M2 de [`DisenoInterfaz.md`](../report/DisenoInterfaz.md). Sigue siendo un **prototipo académico**: no es un producto desplegable.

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
