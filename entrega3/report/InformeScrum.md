# Informe Scrum — Entrega 3

**Equipo:** Hienitas · **Proyecto:** Sistema interno de facturación y cobros de Turbine · **Asignatura:** Análisis y Diseño de Aplicaciones (2026-27) · **Entrega:** Diseño de la interfaz y documentación (11/12/2026)
**Periodo:** 27/11/2026 – 11/12/2026

> **Borrador para completar.** Los datos que no constan en el repositorio ni en el diseño (fechas y horas de reuniones, reparto real de tareas, capturas del tablero, retrospectiva) están marcados con **⚠ CONFIRMAR** y deben rellenarse por el equipo con lo que realmente ocurrió antes de exportar el PDF final. No se han inventado datos.

## 1. Identificación del equipo

| Nombre y apellidos | Rol |
|---|---|
| Pablo Ruiz Valdés | Scrum Master |
| Adrián Pérez Pacheco | Miembro del equipo |
| Pedro Javier Ortega Fernández | Miembro del equipo |
| Sergio Cañas Vegas | Miembro del equipo |
| Jose Fernández Ocon | Miembro del equipo |
| Sergio Maximiliano Rodríguez Donaire | Miembro del equipo |

Repositorio: https://github.com/pablorv3/Hienitas-ADAP · Tablero: Trello (⚠ CONFIRMAR enlace del tablero)

## 2. Reuniones realizadas

Continúa la numeración de la Entrega 2 (reuniones 1 a 4, la última el 24/11/2026). El sprint de esta entrega es el **Sprint 7** (⚠ CONFIRMAR si se han hecho dos sprints, 7 y 8, y repartir las filas).

| Fecha | Hora de inicio | Duración o fin | Participantes | Temas | Acuerdos |
|---|---|---|---|---|---|
| ⚠ CONFIRMAR | ⚠ | ⚠ | ⚠ (equipo) | _Sprint Planning_ del Sprint 7: reparto de las pantallas, la navegación, los patrones, el manual y la actualización de la Entrega 2 | ⚠ |
| ⚠ CONFIRMAR | ⚠ | ⚠ | ⚠ | Revisión cruzada del modelo de la Entrega 2 frente a los bocetos (entidades que faltaban); decisión de qué patrones documentar | ⚠ |
| ⚠ CONFIRMAR | ⚠ | ⚠ | ⚠ | Revisión de bocetos, patrones y manual; contraste de identificadores con requisitos y casos de uso; _Sprint Review_ y _Sprint Retrospective_ | ⚠ |

## 3. Estado del Product Backlog y tablero

Tablero en Trello con las listas _Product Backlog_, _Sprint Backlog_, _En progreso_ y _Hecho_ (organización establecida en la Entrega 2). 

**Sprint 7**

- **Objetivo del Sprint:** diseñar la interfaz de Turbine (bocetos y navegación), documentar los patrones de diseño aplicados, redactar el manual de usuario y actualizar los artefactos de la Entrega 2 afectados.
- **Estado del Product Backlog al comienzo:** ver captura del _Sprint Planning_. ⚠ CONFIRMAR e insertar captura legible.

  *Pie de captura (obligatorio): «Sprint 7 · ⚠ fecha · Sprint Planning».*
- **Estado al final:** ver captura de la _Sprint Retrospective_. ⚠ CONFIRMAR e insertar captura legible.

  *Pie de captura (obligatorio): «Sprint 7 · ⚠ fecha · Sprint Retrospective».*

> **Sobre las revisiones cruzadas.** Este informe no afirma que una persona concreta revisara a otra: solo se dan por demostradas las correcciones que dejan rastro en los artefactos (K-01, identificadores corregidos en UI-16 a UI-23, A-16). Cualquier otra revisión cruzada debe constar con autor, fecha y enlace a la evidencia, o se elimina.



## 4. Información de las tareas

Tareas del Sprint 7 correspondientes al trabajo entregado. La columna «Responsable» y el estado final deben contrastarse con el tablero real (⚠ CONFIRMAR). Prioridad y etiqueta de tipo siguen las del tablero de la Entrega 2 (⚠ CONFIRMAR los nombres exactos de las etiquetas).

| Tarea | Responsable | Milestone | Prioridad | Etiqueta de tipo | Descripción | Estado | Artefacto entregado |
|---|---|---|---|---|---|---|---|
| Revisar la Entrega 2 y listar qué necesita la interfaz que el modelo no tiene | ⚠ | Entrega 3 | Alta | Análisis | Contrastar bocetos con ER y clases; resultado: K-01 y U-01 a U-09 | ⚠ | [`cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md) |
| Catálogo de pantallas y especificación (UI-01 a UI-23) | ⚠ | Entrega 3 | Alta | Diseño | Elementos, validaciones y situaciones por pantalla, con trazabilidad a UC y FR | ⚠ | [`DisenoInterfaz.md`](DisenoInterfaz.md) §3-§7 |
| Bocetos de las pantallas operativas (UI-01 a UI-15) | ⚠ | Entrega 3 | Alta | Diseño | Bocetos con marcas numeradas | ⚠ | `prototipos/ui-01` a `ui-15` (PNG/SVG) y [`pantallas.json`](../prototipos/pantallas.json) |
| Bocetos de administración y móvil (UI-16 a UI-23, UI-M1, UI-M2) | ⚠ | Entrega 3 | Alta | Diseño | Bocetos con marcas numeradas | ⚠ | `prototipos/ui-16` a `ui-23`, `ui-m1`, `ui-m2` |
| Modelo de navegación (global y flujo de emisión) | ⚠ | Entrega 3 | Alta | Diseño | Diagramas con errores, cancelaciones y acceso denegado | ⚠ | `diagrams/nav-*.png`, `sources/*.puml` |
| Patrones de diseño PD-01 a PD-10 | ⚠ | Entrega 3 | Alta | Diseño | Fichas, diagramas de clases y secuencias | ⚠ | [`PatronesDiseno.md`](PatronesDiseno.md), `sources/pd-*.puml` |
| Actualizar ER, clases y arquitectura de la Entrega 2 | ⚠ | Entrega 3 | Alta | Diseño | Entidades U-01 a U-09, K-01, Command y Proxy; `cambios_entrega2.md` | ⚠ | `entrega2_updated/diagramas/*.puml`, [`cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md) |
| Manual de usuario | ⚠ | Entrega 3 | Media | Documentación | 26 operaciones por perfil | ⚠ | [`ManualUsuario.md`](ManualUsuario.md) |
| Revisión cruzada de coherencia (identificadores, bocetos y tablas) | ⚠ | Entrega 3 | Alta | Calidad | Contraste con `requisitos.md` y la especificación de casos de uso | ⚠ | Correcciones recogidas en la fila de problemas del §5 y en `cambios_entrega2.md` (K-01); ⚠ CONFIRMAR quién revisó qué y enlazar la evidencia (comentarios del tablero o de la revisión de código) |
| Aplicar el informe de revisión de la Entrega 2 (atomicidad del cobro, justificación de patrones, A-16 visible) | ⚠ | Entrega 3 | Alta | Calidad | Secuencia `pd-05-conciliacion-secuencia`, tablas «necesidad» e «impacto A-16», garantías y escenarios de calidad | ⚠ | [`PatronesDiseno.md`](PatronesDiseno.md) PD-02/PD-05, [`cambios_entrega2.md`](../entrega2_updated/cambios_entrega2.md) §5 |
| Implementación opcional con IA (prototipo web funcional: API, interfaz por roles, conciliación idempotente, prorrateo A-16, patrones PD-01..PD-10) | ⚠ | Entrega 3 | Media | Desarrollo | 70 pruebas automáticas; documento según la plantilla | ⚠ | [`ImplementacionOpcional.md`](ImplementacionOpcional.md), `implementacion/` |
| Informe Scrum de la Entrega 3 y empaquetado | Pablo Ruiz Valdés (⚠) | Entrega 3 | Media | Gestión | Informe, PDF y estructura de carpetas | ⚠ | [`InformeScrum.md`](InformeScrum.md), `informe-final/entrega3.pdf` |

## 5. Problemas y riesgos

| Sprint | Problema o riesgo | Impacto | Solución aplicada | Estado |
|---|---|---|---|---|
| Sprint 7 | El modelo de la Entrega 2 no cubría datos que la interfaz necesita (presupuestos, catálogo, delegación del suplente, revisión de tarifas, periodos de cierre, pausa por factura, exportaciones, preferencias de notificación) | Pantallas sin respaldo en el diseño; incoherencia entre entregas | Se ampliaron ER, clases y arquitectura (U-01 a U-09) y se documentó cada cambio | Resuelto (pendiente validar los `.puml` en PlantUML) |
| Sprint 7 | Incoherencia previa: suplente opcional en el modelo pese a A-04 y RB-12 | Interfaz y modelo en desacuerdo | Corrección K-01 | Resuelto |
| Sprint 7 | Algunos identificadores de requisitos y casos de uso estaban mal asociados en los primeros borradores de las pantallas de administración | Trazabilidad errónea | Revisión cruzada contra los documentos fuente y corrección | Resuelto |
| Sprint 7 | Riesgo A-16 (regla de prorrateo) | El cálculo de la cuota inicial podía cambiar | El cliente ha validado oficialmente la regla (A-16 / RB-02); la estrategia de cálculo está aislada (PD-02) | **Resuelto** |
| Sprint 7 | Q-02, Q-03, Q-09 y Q-11 abiertas | Los valores por defecto de sesión pueden cambiar | Los valores de sesión son configurables; se preguntará en la próxima revisión con el cliente | Abierto |
| ⚠ CONFIRMAR | ⚠ Otros problemas reales del equipo (reparto de tareas, conflictos en `main`, tiempos…) | ⚠ | ⚠ | ⚠ |

## 6. Revisión y retrospectiva

- **Resultados conseguidos:** 23 pantallas y 2 tableros móviles especificados y dibujados; modelo de navegación con errores y cancelaciones; 10 aplicaciones de patrones (2 nuevos: Command y Protection Proxy); manual de usuario con 26 operaciones; ER, clases y arquitectura actualizados con registro de cambios.
- **Problemas encontrados:** véase el apartado 5.
- **Qué ha funcionado bien:** ⚠ CONFIRMAR (por ejemplo, la revisión cruzada de identificadores y el contraste de los bocetos con el modelo).
- **Qué debería mejorarse:** ⚠ CONFIRMAR. Observación del propio trabajo: los diagramas en PlantUML deberían compilarse y revisarse antes de cerrar, y las pruebas con usuarios reales no se han hecho.
- **Acciones de mejora y trabajo pendiente:** compilar y exportar los `.puml` con PlantUML; reescribir `documentacion/*.md` de la Entrega 2 con los cambios; redibujar DS-01 y DS-08 con el proxy; validar Q-02, Q-03, Q-09 y Q-11 con el cliente; plan de implementación para la siguiente fase.
