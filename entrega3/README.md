# Entrega 3 — Diseño de la interfaz y documentación

Análisis y Diseño de Aplicaciones · Grupo A · 2026–2027 · Turbine

**Equipo:** Hienitas — Pablo Ruiz Valdés (Scrum Master), Adrián Pérez Pacheco, Pedro Javier Ortega Fernández, Sergio Cañas Vegas, Jose Fernández Ocon y Sergio Maximiliano Rodríguez Donaire  
**Fecha prevista:** 14/12/2026 · **Repositorio:** https://github.com/pablorv3/Hienitas-ADAP

## Organización

- `report/`: documentos Markdown y sus PDF (el PDF del informe Scrum es obligatorio, §4.6 de la guía).
- `diagrams/`: diagramas exportados (PNG y SVG) de navegación y patrones.
- `sources/`: fuentes PlantUML (`.puml`) de esos diagramas.
- `prototipos/`: bocetos exportados (PNG y SVG), su generador (`bocetos_lib.py`, `pantallas_*.py`, `generar_bocetos.py`) y [`README`](prototipos/README.md) con el índice.
- `entrega2_updated/`: modelo ER, diagrama de clases y arquitectura actualizados y [`cambios_entrega2.md`](entrega2_updated/cambios_entrega2.md).
- `informe-final/`: informe consolidado (el PDF también está en `../informe-final/entrega3.pdf`, junto al de la Entrega 2) de la entrega (`entrega3.md` y `entrega3.pdf`; `entrega3_outdated.pdf` es la versión anterior).
- `implementacion/`: prototipo funcional con IA (API FastAPI, interfaz web por roles UI-01..UI-23, SQLite con datos de demostración, patrones PD-01..PD-10, PDF de factura) y 70 pruebas. Instrucciones de arranque en [`implementacion/README.md`](implementacion/README.md) y alcance en [`ImplementacionOpcional.md`](report/ImplementacionOpcional.md).

## Documentos

- [Informe Scrum](report/InformeScrum.md) ([PDF](report/InformeScrum.pdf))
- [Diseño de interfaz](report/DisenoInterfaz.md) ([PDF](report/DisenoInterfaz.pdf))
- [Patrones de diseño](report/PatronesDiseno.md) ([PDF](report/PatronesDiseno.pdf))
- [Manual de usuario](report/ManualUsuario.md) ([PDF](report/ManualUsuario.pdf))
- [Implementación opcional con IA](report/ImplementacionOpcional.md) ([PDF](report/ImplementacionOpcional.pdf))
- [Cambios respecto a la Entrega 2](entrega2_updated/cambios_entrega2.md) (incluye §5, garantías y escenarios de calidad)

El método de las bolas se gestiona por separado mediante el procedimiento establecido.

## Resumen del contenido

| Elemento | Cantidad / detalle |
|---|---|
| Pantallas | 23 de escritorio (UI-01 a UI-23) y 2 tableros móviles (UI-M1, UI-M2) |
| Modelo de navegación | Mapa global y flujo de emisión de factura, con errores, cancelaciones y acceso denegado |
| Patrones | 10 aplicaciones (State, Strategy, Factory Method, Observer, Adapter ×2, Decorator, Facade, Command, Protection Proxy) |
| Manual | 26 operaciones agrupadas por perfil |
| Cambios sobre la Entrega 2 | K-01, K-02, U-01 a U-09, P-01 a P-04 |

## Nota sobre la exportación de los diagramas

Las imágenes (.png y .svg) contenidas en `diagrams/` han sido generados con un motor de renderizado alternativo a partir de las especificaciones en `sources/` y `entrega2_updated/diagramas/`, debido a un fallo en el compilador local de PlantUML en nuestro equipo personal. Cabe notar que si bien su disposición y estilo visual pueden diferir de su salida en PlantUML, mantienen el mismo contenido (participantes, clases, relaciones, mensajes y estados) que los ficheros `.puml`

## Comprobación antes de entregar

- [x] Las pantallas principales y su navegación cubren los casos de uso relevantes, incluidos errores y alternativas (UC-14 y UC-30 sin pantalla propia: proceso automático y API, documentados).
- [x] Los patrones responden a problemas reales y se reflejan en los modelos actualizados.
- [x] El manual corresponde a los bocetos y a las funcionalidades especificadas.
- [x] Los documentos enlazan los artefactos y los archivos son legibles.
- [x] Se han registrado los cambios respecto a entregas anteriores.
- [X] Informe Scrum: completar las fechas de reuniones, el reparto, las capturas del tablero y la retrospectiva.
- [ ] Bolas: gestionado por separado.
