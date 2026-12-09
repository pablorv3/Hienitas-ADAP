# Bocetos de la interfaz

Bocetos de media fidelidad en SVG y PNG, uno por pantalla. Las marcas numeradas de cada boceto coinciden con la columna «Nº» de la tabla de elementos de [`DisenoInterfaz.md`](../report/DisenoInterfaz.md). Los datos son de ejemplo.

| ID | Pantalla | Archivo |
|---|---|---|
| UI-01 | Acceso y recuperación de contraseña | [UI-01-acceso.png](UI-01-acceso.png) · [svg](UI-01-acceso.svg) |
| UI-02 | Trabajo diario | [UI-02-trabajo-diario.png](UI-02-trabajo-diario.png) · [svg](UI-02-trabajo-diario.svg) |
| UI-03 | Búsqueda y listados de clientes y facturas | [UI-03-busqueda-listados.png](UI-03-busqueda-listados.png) · [svg](UI-03-busqueda-listados.svg) |
| UI-04 | Alta y edición de cliente | [UI-04-alta-cliente.png](UI-04-alta-cliente.png) · [svg](UI-04-alta-cliente.svg) |
| UI-05 | Ficha de cliente | [UI-05-ficha-cliente.png](UI-05-ficha-cliente.png) · [svg](UI-05-ficha-cliente.svg) |
| UI-06 | Alta y gestión de la suscripción | [UI-06-suscripcion.png](UI-06-suscripcion.png) · [svg](UI-06-suscripcion.svg) |
| UI-07 | Importar clientes desde CSV | [UI-07-importar-csv.png](UI-07-importar-csv.png) · [svg](UI-07-importar-csv.svg) |
| UI-08 | Editor de factura puntual y presupuesto | [UI-08-editor-factura.png](UI-08-editor-factura.png) · [svg](UI-08-editor-factura.svg) |
| UI-09 | Detalle de factura | [UI-09-detalle-factura.png](UI-09-detalle-factura.png) · [svg](UI-09-detalle-factura.svg) |
| UI-10 | Bandeja de aprobaciones | [UI-10-aprobaciones.png](UI-10-aprobaciones.png) · [svg](UI-10-aprobaciones.svg) |
| UI-11 | Cobros y conciliación | [UI-11-conciliacion.png](UI-11-conciliacion.png) · [svg](UI-11-conciliacion.svg) |
| UI-12 | Notificaciones y alertas | [UI-12-notificaciones.png](UI-12-notificaciones.png) · [svg](UI-12-notificaciones.svg) |
| UI-13 | Incidencias de facturación | [UI-13-incidencias.png](UI-13-incidencias.png) · [svg](UI-13-incidencias.svg) |
| UI-14 | Revisión anual de tarifa | [UI-14-revision-tarifa.png](UI-14-revision-tarifa.png) · [svg](UI-14-revision-tarifa.svg) |
| UI-15 | Asignación de clientes y acciones masivas | [UI-15-asignaciones.png](UI-15-asignaciones.png) · [svg](UI-15-asignaciones.svg) |
| UI-16 | Informes y exportaciones | [UI-16-informes.png](UI-16-informes.png) · [svg](UI-16-informes.svg) |
| UI-17 | Dashboard financiero | [UI-17-dashboard.png](UI-17-dashboard.png) · [svg](UI-17-dashboard.svg) |
| UI-18 | Cierre de periodos | [UI-18-cierre-periodos.png](UI-18-cierre-periodos.png) · [svg](UI-18-cierre-periodos.svg) |
| UI-19 | Auditoría | [UI-19-auditoria.png](UI-19-auditoria.png) · [svg](UI-19-auditoria.svg) |
| UI-20 | Plantillas de correo y de documento | [UI-20-plantillas.png](UI-20-plantillas.png) · [svg](UI-20-plantillas.svg) |
| UI-21 | Usuarios y roles | [UI-21-usuarios-roles.png](UI-21-usuarios-roles.png) · [svg](UI-21-usuarios-roles.svg) |
| UI-22 | Configuración del sistema | [UI-22-configuracion.png](UI-22-configuracion.png) · [svg](UI-22-configuracion.svg) |
| UI-23 | Salud del sistema | [UI-23-salud-sistema.png](UI-23-salud-sistema.png) · [svg](UI-23-salud-sistema.svg) |
| UI-M1 | Vista móvil: trabajo diario, búsqueda y aprobaciones | [UI-M1-movil-a.png](UI-M1-movil-a.png) · [svg](UI-M1-movil-a.svg) |
| UI-M2 | Vista móvil: detalle de factura y conciliación | [UI-M2-movil-b.png](UI-M2-movil-b.png) · [svg](UI-M2-movil-b.svg) |

## Regenerar los bocetos

Los bocetos se generan con Python (sin dependencias salvo `rsvg-convert` para el PNG):

```
python3 generar_bocetos.py
```

- `bocetos_lib.py`: componentes (botones, campos, tablas, insignias, avisos…) y estructura común (menú lateral, barra superior, móvil).
- `pantallas_a.py`, `pantallas_b.py`, `pantallas_c.py`: contenido de cada pantalla y su especificación (elementos y situaciones).
- `pantallas.json`: especificación de todas las pantallas; es la fuente de las tablas de `DisenoInterfaz.md`.

El generador avisa si una marca dibujada no tiene su fila en la tabla de elementos o al revés. Se editan en cualquier editor de SVG, o se modifica el código y se vuelve a generar.
