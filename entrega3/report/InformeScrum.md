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
