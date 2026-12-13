# Proyecto de Análisis y Diseño de Aplicaciones (2026-27)

**Asignatura:** Análisis y Diseño de Aplicaciones  
**Titulación:** Graduado/a en Ingeniería Informática y Matemáticas + Ingeniería Informática (Plan 2023)  
**Universidad:** Universidad de Málaga (UMA) - Departamento de Lenguajes y Ciencias de la Computación (LCC)

## 👥 Equipo de Trabajo (Hienitas)

- Pablo Ruiz Valdés
- Adrián Pérez Pacheco
- Pedro Javier Ortega Fernández
- Sergio Cañas Vegas
- Jose Fernández Ocon
- Sergio Maximiliano Rodríguez Donaire

_(Nota: La distribución de roles de Scrum se detalla en los Informes Scrum de cada entrega)._

## 📝 Descripción del Proyecto

Este repositorio contiene el desarrollo del proyecto de la asignatura basado en el Método del Caso. El trabajo consiste en el análisis, diseño y especificación de un sistema software de gestión para la empresa **Turbine**, abarcando desde la toma de requisitos inicial con el cliente hasta el modelado de la arquitectura y la interfaz gráfica de usuario.

El proyecto se divide en tres entregas iterativas, gestionadas mediante una adaptación de la metodología ágil Scrum.

## 📂 Estructura del Repositorio

```
├── entrega1-actualizada/         Entrega 1 actualizada
│   ├── fuentes/                  Requisitos, casos de uso e informe Scrum (.md)
│   └── informe/                  entrega1_actualizada.pdf
├── entrega2/                     Entrega 2 (se conserva intacta)
│   ├── diagramas/                modelo_datos, diagrama_clases, arquitectura y secuencias DS-01 a DS-08 (.puml)
│   ├── documentacion/            Explicación de cada modelo (.md)
│   ├── informe.md, informe_scrum.md, cambios_entrega1.md
│   └── evidencias/               Capturas del tablero
├── entrega3/                     Entrega 3: diseño de la interfaz y documentación (ver entrega3/README.md)
│   ├── report/                   Informe Scrum, diseño de interfaz, patrones de diseño, manual de usuario e implementación con IA (.md y .pdf)
│   ├── diagrams/, sources/       Diagramas de navegación y patrones (PNG/SVG y fuentes .puml)
│   ├── prototipos/               Bocetos de las 23 pantallas de escritorio y 2 tableros móviles
│   ├── entrega2_updated/         ER, clases y arquitectura actualizados + cambios_entrega2.md
│   ├── implementacion/           Prototipo funcional (FastAPI + SQLite + interfaz web) con 70 pruebas
│   └── informe-final/            entrega3.md y entrega3.pdf (informe consolidado)
├── informe-final/
│   ├── entrega2.pdf              Informe consolidado de la Entrega 2
│   └── entrega3.pdf              Informe consolidado de la Entrega 3 (copia de entrega3/informe-final/entrega3.pdf)
├── .gitignore
└── README.md
```

## ✅ Estado de las entregas

| Entrega | Contenido | Dónde |
|---|---|---|
| 1 | Requisitos, casos de uso e informe Scrum | [`entrega1-actualizada/`](entrega1-actualizada/) |
| 2 | Modelo de datos, clases, arquitectura, secuencias e informe | [`entrega2/`](entrega2/), [`informe-final/entrega2.pdf`](informe-final/entrega2.pdf) |
| 3 | Interfaz (23 pantallas + 2 móviles), 10 patrones de diseño, manual de usuario, informe Scrum, cambios sobre la Entrega 2 y prototipo funcional | [`entrega3/`](entrega3/README.md), [`informe-final/entrega3.pdf`](informe-final/entrega3.pdf) |

## ▶️ Probar el prototipo (Entrega 3)

```
cd entrega3/implementacion
pip install -r requirements.txt
python -m turbine            # http://127.0.0.1:8000
python -m pytest -q          # 70 pruebas
```

Usuarios de demostración (contraseña `Turbine2026!`): `ana.operativa@turbine.com` (operativo), `marta.admin@turbine.com` (administrador) y `sergio.super@turbine.com` (superadministrador). Instrucciones completas en [`entrega3/implementacion/README.md`](entrega3/implementacion/README.md).

## 🗂️ Ramas

| Rama | Contenido |
|---|---|
| `main` | Versión actual del repositorio: Entregas 1, 2 y 3 |
| `entrega2` | Copia de seguridad del repositorio tal como estaba antes de la Entrega 3 |
| `entrega3` | Rama de trabajo de la Entrega 3 (fusionada en `main`) |

---

_Repositorio actualizado para la Entrega 3 (Diciembre 2026)._
