# Entrega 3 — Diseño de la interfaz y documentación

Análisis y Diseño de Aplicaciones · Grupo A · 2026–2027 · Turbine

**Equipo:** Hienitas — Pablo Ruiz Valdés (Scrum Master), Adrián Pérez Pacheco, Pedro Javier Ortega Fernández, Sergio Cañas Vegas, Jose Fernández Ocon y Sergio Maximiliano Rodríguez Donaire  
**Fecha prevista:** 11/12/2026 · **Repositorio:** https://github.com/pablorv3/Hienitas-ADAP

## Organización

- `report/`: documentos Markdown y sus PDF (el PDF del informe Scrum es obligatorio, §4.6 de la guía).
- `diagrams/`: diagramas exportados (PNG y SVG) de navegación y patrones.
- `sources/`: fuentes PlantUML (`.puml`) de esos diagramas.
- `prototipos/`: bocetos exportados (PNG y SVG), su generador (`bocetos_lib.py`, `pantallas_*.py`, `generar_bocetos.py`) y [`README`](prototipos/README.md) con el índice.
- `entrega2_updated/`: modelo ER, diagrama de clases y arquitectura actualizados y [`cambios_entrega2.md`](entrega2_updated/cambios_entrega2.md).
- `informe-final/`: PDF consolidado de los documentos de la entrega.
- `implementacion/`: prototipo funcional con IA (API FastAPI, interfaz web por roles UI-01..UI-23, SQLite con datos de demostración, patrones PD-01..PD-10, PDF de factura) y 70 pruebas. Instrucciones de arranque en [`implementacion/README.md`](implementacion/README.md) y alcance en [`ImplementacionOpcional.md`](report/ImplementacionOpcional.md).

## Documentos

- [Informe Scrum](report/InformeScrum.md) ([PDF](report/InformeScrum.pdf))
- [Diseño de interfaz](report/DisenoInterfaz.md) ([PDF](report/DisenoInterfaz.pdf))
- [Patrones de diseño](report/PatronesDiseno.md) ([PDF](report/PatronesDiseno.pdf))
- [Manual de usuario](report/ManualUsuario.md) ([PDF](report/ManualUsuario.pdf))
- [Implementación opcional](report/ImplementacionOpcional.md)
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

Las fuentes oficiales son los `.puml` de `sources/` y de `entrega2_updated/diagramas/`. Las imágenes de `diagrams/` se han generado a partir de una versión equivalente del mismo modelo en Mermaid porque PlantUML no estaba disponible en el entorno de trabajo; por tanto **los `.puml` no se han compilado** y deben abrirse y exportarse con PlantUML (extensión de VS Code o servidor oficial) antes del cierre. Las imágenes de los bocetos (`prototipos/`) no dependen de PlantUML.

## Comprobación antes de entregar

- [x] Las pantallas principales y su navegación cubren los casos de uso relevantes, incluidos errores y alternativas (UC-14 y UC-30 sin pantalla propia: proceso automático y API, documentados).
- [x] Los patrones responden a problemas reales y se reflejan en los modelos actualizados.
- [x] El manual corresponde a los bocetos y a las funcionalidades especificadas.
- [x] Los documentos enlazan los artefactos y los archivos son legibles.
- [x] Se han registrado los cambios respecto a entregas anteriores.
- [ ] Informe Scrum: completar los campos marcados **⚠ CONFIRMAR** (fechas de reuniones, reparto, capturas del tablero, retrospectiva).
- [ ] Compilar y exportar los `.puml` con PlantUML.
- [ ] Bolas: gestionado por separado.
