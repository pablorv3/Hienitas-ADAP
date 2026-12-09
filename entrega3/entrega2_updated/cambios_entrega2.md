# Cambios respecto a la Entrega 2

**Equipo:** Hienitas · **Entrega 3 (11/12/2026)** · Se compara `entrega2/` (27/11/2026) con los artefactos de esta carpeta.

No se elimina ni renombra ningún identificador de las entregas anteriores (UR, FR, NFR, RB, A, Q, UC, DS, AD). Los cambios proceden de tres fuentes: una corrección de una incoherencia ya señalada (K), las ampliaciones del modelo que exige el diseño de la interfaz al contrastarlo con el modelo de la Entrega 2 (U) y los patrones nuevos (P).

## 1. Corrección de incoherencias conocidas (K)

| ID   | Elemento                                                                  | Cambio                                                           | Motivo                                                                                                                            | Archivos                                    |
| ---- | ------------------------------------------------------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| K-01 | `CLIENTE.responsableSuplenteId` y relación `Usuario`–`Cliente` (suplente) | De opcional (`NULL`, `0..1`) a **obligatorio** (`NOT NULL`, `1`) | A-04 y RB-12 exigen titular y suplente; UI-04, UI-05 y UI-15 los piden siempre. Incoherencia ya señalada en `cambios_entrega1.md` | `modelo_datos.puml`, `diagrama_clases.puml` |

Consecuencia pendiente: la política `ON DELETE SET NULL` de `responsableSuplenteId` descrita en `modelo_datos.md` (Entrega 2) deja de ser aplicable y debe pasar a `RESTRICT` (no se puede borrar un usuario que sea suplente; se desactiva y se reasigna, UC-03). Ese texto no se ha reescrito en esta entrega (véase §5).

**K-02 · Cliente–Suscripción pasa de 1:N a 1:1.** Decisión del equipo: un cliente solo puede tener asociada una única suscripción. En el ER, `CLIENTE ||--o| SUSCRIPCION` y `SUSCRIPCION.clienteId` pasa a ser único (UK); en el diagrama de clases, la multiplicidad `Cliente "1" *-- "0..1" Suscripcion`. Una suscripción pausada o terminada sigue siendo la misma del cliente (se reactiva o se modifica, no se crea otra). `SUSCRIPCION |o--o{ FACTURA` se mantiene (una suscripción genera muchas facturas). Consecuencia pendiente: `documentacion/modelo_datos.md` y `diagrama_clases.md` de la Entrega 2 describen aún la relación 1:N y no se han reescrito; si el cliente pidiera históricos de tarifa o varios planes, habría que volver a 1:N.

## 2. Ampliaciones del modelo exigidas por la interfaz (U)

Se detectaron al dibujar las pantallas y contrastarlas con el ER y el diagrama de clases. Ninguna introduce funcionalidad nueva: todas responden a requisitos vigentes que la Entrega 2 había pospuesto o no había modelado.

| ID   | Cambio                                                                                                                              | Pantalla que lo exige                               | Requisito / caso de uso                                                                                    | Archivos   |
| ---- | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------- |
| U-01 | Entidades `PRESUPUESTO` y `LINEA_PRESUPUESTO`; `FACTURA.presupuestoOrigenId`; clase `Presupuesto`; `FacturaDesdePresupuestoFactory` | UI-08 (pestaña Presupuesto, «Convertir en factura») | FR-058, UC-11 A1. La Entrega 2 lo pospuso («Alcance y exclusiones» de `modelo_datos.md`)                   | ER, clases |
| U-02 | Entidad `CATALOGO_CONCEPTO`; clase `CatalogoConcepto`                                                                               | UI-08 (buscador de conceptos)                       | FR-046, RB-13. Pospuesto en la Entrega 2; las líneas siguen guardando el concepto como instantánea         | ER, clases |
| U-03 | Entidad `DELEGACION_CLIENTE`; clase `DelegacionCliente`                                                                             | UI-15 («Activar suplente»)                          | FR-014.1, UC-03 A3. La Entrega 2 solo cubría la continuidad con el suplente, sin registro de la activación | ER, clases |
| U-04 | Entidad `REVISION_TARIFA`; clase `RevisionTarifa`                                                                                   | UI-14                                               | UC-09, FR-032 a FR-036.1                                                                                   | ER, clases |
| U-05 | Entidad `PERIODO_CIERRE`; clase `PeriodoCierre` (`FACTURA.trimestreCerrado` se mantiene como dato derivado)                         | UI-18                                               | UC-27, FR-059, FR-059.1, FR-060, RB-08                                                                     | ER, clases |
| U-06 | `FACTURA.pausaMotivo`, `pausaRevisionFecha`, `pausadaPorId`; `Factura.pausarSeguimiento()` y `reanudarSeguimiento()`                | UI-09, UI-13                                        | UC-18 A1, FR-075                                                                                           | ER, clases |
| U-07 | Entidad `EXPORTACION`; clase `Exportacion`                                                                                          | UI-16 («Mis exportaciones»)                         | UC-25, FR-100 a FR-102                                                                                     | ER, clases |
| U-08 | Entidades `PREFERENCIA_NOTIFICACION` y `ALERTA_CONFIGURABLE`                                                                        | UI-12                                               | UC-22, FR-083, FR-085                                                                                      | ER         |
| U-09 | Entidad `BORRADOR_FORMULARIO`                                                                                                       | UI-04, UI-08                                        | FR-119                                                                                                     | ER         |

Todas las entidades añadidas y los campos nuevos están marcados con comentarios «E3» (o «ENTREGA 3») en `modelo_datos.puml`.

## 3. Patrones y arquitectura (P)

| ID   | Cambio                                                                                                                                          | Patrón                 | Archivos                                    |
| ---- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- | ------------------------------------------- |
| P-01 | Paquete `negocio.comandos`: `IComandoOperacion`, tres comandos concretos, `EjecutorDeLote`, `ResultadoLote`                                     | PD-09 Command          | `diagrama_clases.puml`, `arquitectura.puml` |
| P-02 | Paquete `seguridad`: `IServicioFacturacion`, `ServicioFacturacionProxy`, `SesionUsuario`; `FacturacionFacade` implementa `IServicioFacturacion` | PD-10 Protection Proxy | idem                                        |
| P-03 | `FacturaDesdePresupuestoFactory`                                                                                                                | PD-03 Factory Method   | `diagrama_clases.puml`                      |
| P-04 | Arquitectura: componentes «Proxy de Acceso» (entre la API y la lógica) y «Ejecutor de Comandos»                                                 | PD-10, PD-09           | `arquitectura.puml`                         |

Detalle y justificación en [`PatronesDiseno.md`](../report/PatronesDiseno.md).

## 4. Garantías y escenarios de calidad de los componentes añadidos (G)

Respuesta al informe de revisión de la Entrega 2. Cada medida se clasifica: **Diseñado** (consta en ER, clases o arquitectura), **Verificado en prototipo** (ejecutado en `implementacion/`, véase [`ImplementacionOpcional.md`](../report/ImplementacionOpcional.md)) o **Solo planteado** (propuesta sin demostrar). No se aportan métricas de rendimiento medidas.

| ID   | Componente                 | Escenario verificable                                               | Medida                                                                                                                                                             | Estado                                                                                                           |
| ---- | -------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| G-S1 | Proxy (PD-10)              | Un usuario operativo intenta emitir una factura de un cliente ajeno | Rechazo previo a la transacción de negocio; el rechazo se audita en transacción propia; si falla la auditoría, la operación sigue denegada                         | Diseñado; no implementado en el prototipo                                                                        |
| G-S2 | Proxy (PD-10)              | La API externa llama a una operación reservada a la interfaz        | La misma interfaz `IServicioFacturacion` y la misma comprobación (FR-114.1)                                                                                        | Diseñado                                                                                                         |
| G-S3 | Proxy (PD-10)              | Se cierra el periodo mientras se emite una factura                  | Repetir la comprobación del periodo dentro de la transacción de negocio                                                                                            | Solo planteado                                                                                                   |
| G-C1 | Conciliación (PD-05)       | Mismo evento de pago recibido dos veces                             | UNIQUE `(fuente, eventoExternoId)` + comprobación previa → «ya procesado»                                                                                          | Diseñado; **verificado en prototipo**                                                                            |
| G-C2 | Conciliación (PD-05)       | Falla la escritura entre el cobro y la auditoría                    | Una transacción: ROLLBACK total, sin cobro ni saldo ni auditoría; reintento posible                                                                                | Diseñado; **verificado en prototipo**                                                                            |
| G-C3 | Conciliación (PD-05)       | Seis entregas simultáneas del mismo evento                          | La UK deja pasar una sola; el resto responde «ya procesado»                                                                                                        | **Verificado en prototipo** (SQLite; no se asegura el mismo comportamiento con otro motor sin repetir la prueba) |
| G-R1 | Command (PD-09)            | 20 reasignaciones, 2 fallan                                         | Cada comando en su transacción; resultado parcial; `reintentarFallidos` solo reenvía las fallidas                                                                  | Diseñado; no implementado                                                                                        |
| G-R2 | Workers y `EjecutorDeLote` | Se acumulan lotes o trabajos                                        | Cola de uno en uno por worker; el límite de un único backend es el de una sola instancia (sin escalado horizontal en esta fase, coherente con el monolito modular) | **Solo planteado**; no se han medido tiempos ni cargas                                                           |
| G-R3 | Recuperación               | Falla un trabajo asíncrono (p. ej., envío de factura)               | Estado `FALLIDO` con motivo en `ENVIO`/`EJECUCION_PROCESO`; reintento manual o planificado; la factura emitida no se vuelve a numerar                              | Diseñado en Entrega 2; no demostrado                                                                             |

**Límites reconocidos.** Un único backend limita el volumen y la disponibilidad al de esa instancia; no se prometen cifras. El reintento automático por el planificador y el bloqueo por periodo cerrado en la conciliación están planteados pero no verificados.

**Diagramas.** DS-03 (Entrega 2) no se ha redibujado; el complemento para evento duplicado y fallo de escritura se detalla en `sources/pd-05-conciliacion-secuencia.puml`. DS-01 y DS-08 siguen sin reflejar el proxy (véase §5).

**Prorrateo A-16 / RB-02.** Regla **validada oficialmente por el cliente**: prorrateo diario proporcional a los días naturales exactos del mes de alta (`precioBase × días restantes incluido el de alta / días naturales del mes`), redondeo `HALF_UP` a 2 decimales (890,00 € × 10 / 31 = 287,10 €); desde el día 1 del mes siguiente, mensualidad completa; el no cobro del prorrateo o los descuentos solo mediante excepción comercial explícita (`CalculoExcepcionComercialStrategy`). La implementa `CalculoProrrateoAltaStrategy` (PD-02) y UI-06 la muestra antes de confirmar.

## 5. Pendientes y limitaciones

- **Validación de la sintaxis:** los `.puml` de esta carpeta se han editado como texto a partir de los de la Entrega 2 y **no se han compilado con PlantUML** en el entorno de trabajo. Se han respetado la sintaxis y las convenciones de los originales.
- **Documentación de la Entrega 2 no reescrita:** `documentacion/modelo_datos.md` (diccionario de datos y políticas `ON DELETE`), `diagrama_clases.md` y `arquitectura.md` siguen siendo los de la Entrega 2; este archivo y los `.puml` actualizados son la referencia vigente de los cambios.
- **Diagramas de secuencia DS-01 a DS-08:** no se han redibujado. Los cambios (paso por el proxy, ejecución por lote) se muestran en las secuencias nuevas `pd-09-command-secuencia` y `pd-10-proxy-secuencia`.
- **Matriz de trazabilidad** de `arquitectura.md`: no se ha ampliado con U-01 a U-09.
- Q-02, Q-03, Q-09 y Q-11 de la Entrega 1 siguen abiertas. La regla de prorrateo A-16 / RB-02 ya no es un pendiente: está validada oficialmente por el cliente.
