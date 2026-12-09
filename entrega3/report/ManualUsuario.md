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
