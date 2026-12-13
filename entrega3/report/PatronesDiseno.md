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
