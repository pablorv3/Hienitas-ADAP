# -*- coding: utf-8 -*-
from generar_diagramas import class_diagram, seq_diagram, flow_diagram, state_diagram

def all_specs():
    S = []
    # ------------------------------------------------------------------ NAVEGACIÓN
    nodes = [
        ("UI01", "UI-01\\nAcceso", "term"), ("EXP", "Sesión caducada", "note"), ("DEN", "Acceso denegado", "note"),
        ("UI02", "UI-02\\nTrabajo diario", "box"), ("UI03", "UI-03\\nBúsqueda y listados", "box"),
        ("UI04", "UI-04\\nAlta de cliente", "box"), ("UI05", "UI-05\\nFicha de cliente", "box"), ("UI06", "UI-06\\nSuscripción", "box"),
        ("UI07", "UI-07\\nImportar CSV", "box"), ("UI08", "UI-08\\nEditor de factura", "box"), ("UI09", "UI-09\\nDetalle de factura", "box"),
        ("UI10", "UI-10\\nAprobaciones", "box"), ("UI11", "UI-11\\nCobros y conciliación", "box"), ("UI12", "UI-12\\nNotificaciones", "box"),
        ("UI13", "UI-13\\nIncidencias", "box"), ("UI14", "UI-14\\nRevisión de tarifas", "box"),
        ("UI15", "UI-15\\nAsignaciones", "box"), ("UI16", "UI-16\\nInformes", "box"), ("UI17", "UI-17\\nDashboard", "box"),
        ("UI18", "UI-18\\nCierre de periodos", "box"), ("UI19", "UI-19\\nAuditoría", "box"), ("UI20", "UI-20\\nPlantillas", "box"),
        ("UI21", "UI-21\\nUsuarios y roles", "box"), ("UI22", "UI-22\\nConfiguración", "box"), ("UI23", "UI-23\\nSalud del sistema", "box"),
    ]
    edges = [
        ("UI01", "UI02", "credenciales válidas"), ("EXP", "UI01", "volver a entrar"), ("DEN", "UI02", "volver"),
        ("UI02", "UI03", "buscar"), ("UI03", "UI05", "abrir cliente"), ("UI03", "UI04", "+ cliente"), ("UI04", "UI05", "guardar"),
        ("UI03", "UI07", "importar"), ("UI07", "UI03", "resultado"),
        ("UI05", "UI06", "suscripción"), ("UI06", "UI05", "guardar o cancelar"), ("UI05", "UI08", "nueva factura"),
        ("UI05", "UI09", "ver factura"), ("UI08", "UI09", "emitir"), ("UI08", "UI10", "requiere aprobación"), ("UI10", "UI09", "aprobada"),
        ("UI09", "UI13", "rebote o incidencia"), ("UI09", "UI11", "ver cobros"), ("UI11", "UI09", "conciliada"),
        ("UI02", "UI10", "aprobaciones"), ("UI02", "UI11", "cobros"), ("UI02", "UI13", "incidencias"), ("UI02", "UI14", "revisión anual"),
        ("UI02", "UI12", "campana"), ("UI12", "UI09", "abrir elemento"), ("UI14", "UI10", "solicita aprobación"),
        ("UI05", "UI15", "reasignar"), ("UI21", "UI15", "desactivar con clientes"),
        ("UI02", "UI17", "administración"), ("UI17", "UI16", "ver detalle"), ("UI18", "UI19", "queda auditado"),
        ("UI22", "UI14", "tarifas"), ("UI23", "UI13", "incoherencia"),
    ]
    groups = {"Acceso": ["UI01", "EXP", "DEN"],
              "Operación": ["UI02", "UI03", "UI04", "UI05", "UI06", "UI07", "UI08", "UI09", "UI10", "UI11", "UI12", "UI13", "UI14"],
              "Administración": ["UI15", "UI16", "UI17", "UI18", "UI19", "UI20", "UI23"], "Sistema": ["UI21", "UI22"]}
    S.append(("nav-01-global", flow_diagram("nav_global", "Modelo de navegación global (UI-01 a UI-23)", nodes, edges, "LR", groups)))

    nodes2 = [
        ("A", "UI-05\\nFicha del cliente", "box"), ("B", "UI-08\\nEditor de factura", "box"), ("V", "Vista previa\\n(BORRADOR)", "box"),
        ("D1", "¿Datos fiscales\\ncompletos?", "diamond"), ("F", "UI-04\\nCompletar datos", "box"),
        ("D2", "¿Periodo\\nabierto?", "diamond"), ("P", "Periodo cerrado:\\nsolo procedimiento\\nexcepcional", "note"),
        ("D3", "¿Requiere\\naprobación?", "diamond"), ("AP", "UI-10\\nAprobaciones", "box"), ("RJ", "Rechazada:\\nvuelve al borrador", "note"),
        ("E", "Emitir y enviar\\n(serie, número, PDF)", "box"), ("DT", "UI-09\\nDetalle de factura", "box"),
        ("D4", "¿Envío\\ncorrecto?", "diamond"), ("I", "UI-13\\nIncidencia por rebote", "box"), ("C", "Cancelar", "term"),
    ]
    edges2 = [
        ("A", "B", "nueva factura"), ("B", "V", "vista previa"), ("V", "D1", "emitir"), ("D1", "F", "no"), ("F", "B", "datos guardados"),
        ("D1", "D2", "sí"), ("D2", "P", "no"), ("P", "B", "cambiar fecha"), ("D2", "D3", "sí"),
        ("D3", "AP", "sí"), ("AP", "E", "aprobada"), ("AP", "RJ", "rechazada"), ("RJ", "B", ""),
        ("D3", "E", "no"), ("E", "DT", "emitida"), ("DT", "D4", ""), ("D4", "I", "no (rebote)"), ("I", "DT", "contacto corregido y reintento"),
        ("B", "C", "cancelar"), ("C", "A", "borrador conservado"),
    ]
    S.append(("nav-02-facturacion", flow_diagram("nav_facturacion", "Flujo de navegación: emisión de una factura puntual (UC-11, UC-12, UC-13, UC-16)", nodes2, edges2, "TB")))

    # ------------------------------------------------------------------ PD-01 State
    S.append(("pd-01-state-clases", class_diagram("pd01_clases", "PD-01 State: ciclo de vida del documento Factura", [
        ("Factura", "class", None, ["- numero : String", "- total : Decimal", "+ emitir() : void", "+ estadoCobro() : EstadoCobro"]),
        ("IEstadoFactura", "interface", "State", ["+ editarLineas(f : Factura, l : LineaFactura) : void", "+ solicitarAprobacion(f : Factura, motivo : String) : void",
                                                   "+ aprobar(f : Factura, aprobador : Usuario) : void", "+ emitir(f : Factura) : void",
                                                   "+ anular(f : Factura, motivo : String) : void", "+ rectificar(f : Factura) : Factura"]),
        ("EstadoBorrador", "class", "ConcreteState", []), ("EstadoPendienteAprobacion", "class", "ConcreteState", []),
        ("EstadoListaEmitir", "class", "ConcreteState", []), ("EstadoEmitida", "class", "ConcreteState", []),
        ("EstadoAnulada", "class", "ConcreteState", []), ("EstadoRectificada", "class", "ConcreteState", []),
    ], [("Factura", "assoc", "IEstadoFactura", "estadoActual")] +
        [(e, "impl", "IEstadoFactura", None) for e in ["EstadoBorrador", "EstadoPendienteAprobacion", "EstadoListaEmitir", "EstadoEmitida", "EstadoAnulada", "EstadoRectificada"]], "TB")))
    S.append(("pd-01-state-estados", state_diagram("pd01_estados", "PD-01: transiciones permitidas del estado del documento", [
        ("Borrador", "PendienteAprobacion", "solicitarAprobacion"), ("Borrador", "Emitida", "emitir sin excepciones"), ("Borrador", "Anulada", "anular borrador"),
        ("PendienteAprobacion", "ListaEmitir", "aprobar"), ("PendienteAprobacion", "Borrador", "rechazar"),
        ("ListaEmitir", "Emitida", "emitir"), ("Emitida", "Rectificada", "rectificar"), ("Emitida", "Anulada", "anular"),
    ])))
    S.append(("pd-01-state-secuencia", seq_diagram("pd01_seq", "PD-01: emitir una factura que requiere aprobación (UI-08, UI-10)", [
        ("U", "Usuario"), ("F", "Factura"), ("E", "EstadoBorrador"), ("S", "SolicitudAprobacion"), ("L", "EstadoListaEmitir")],
        [("call", "U", "F", "emitir()"), ("call", "F", "E", "emitir(factura)"), ("call", "E", "S", "crear solicitud (descuento atípico)"),
         ("call", "E", "F", "cambiarEstado(EstadoPendienteAprobacion)"), ("ret", "F", "U", "pendiente de aprobación"),
         ("call", "U", "F", "aprobar(admin)  [más tarde]"), ("call", "F", "L", "estadoActual = EstadoListaEmitir"),
         ("call", "U", "F", "emitir()"), ("note", "F", "L", "asigna serie y número, genera PDF, estado Emitida")])))
    # ------------------------------------------------------------------ PD-02 Strategy
    S.append(("pd-02-strategy-clases", class_diagram("pd02_clases", "PD-02 Strategy: cálculo de la cuota", [
        ("Suscripcion", "class", None, ["- precioBase : Decimal", "+ calcularImportePeriodo(fecha : Date) : Decimal"]),
        ("IEstrategiaCalculoTarifa", "interface", "Strategy", ["+ calcular(s : Suscripcion, fecha : Date) : Decimal"]),
        ("CalculoEstandarStrategy", "class", "ConcreteStrategy", []), ("CalculoProrrateoAltaStrategy", "class", "ConcreteStrategy", ["+ calcular(s : Suscripcion, fecha : Date) : Decimal"]),
        ("CalculoExcepcionComercialStrategy", "class", "ConcreteStrategy", []),
    ], [("Suscripcion", "assoc", "IEstrategiaCalculoTarifa", "estrategiaTarifa")] +
        [(e, "impl", "IEstrategiaCalculoTarifa", None) for e in ["CalculoEstandarStrategy", "CalculoProrrateoAltaStrategy", "CalculoExcepcionComercialStrategy"]], "TB",
        notes=[("CalculoProrrateoAltaStrategy", "A-16: mensualidad x días restantes (con el de alta) / días del mes. 890 x 10 / 31 = 287,10 EUR")])))
    # ------------------------------------------------------------------ PD-03 Factory
    S.append(("pd-03-factory-clases", class_diagram("pd03_clases", "PD-03 Factory Method: creación de facturas", [
        ("FacturaFactory", "abstract", "Creator", ["+ crearFactura(c : Cliente) : Factura"]),
        ("FacturaRecurrenteFactory", "class", "ConcreteCreator", []), ("FacturaPuntualFactory", "class", "ConcreteCreator", []),
        ("FacturaRectificativaFactory", "class", "ConcreteCreator", []),
        ("FacturaDesdePresupuestoFactory", "class", "ConcreteCreator", ["+ crearDesde(p : Presupuesto) : Factura"]),
        ("Factura", "class", "Product", ["- tipo : String"]), ("Presupuesto", "class", None, ["+ lineasReutilizables() : List<LineaFactura>"]),
    ], [(e, "ext", "FacturaFactory", None) for e in ["FacturaRecurrenteFactory", "FacturaPuntualFactory", "FacturaRectificativaFactory", "FacturaDesdePresupuestoFactory"]] +
        [("FacturaFactory", "dep", "Factura", "crea"), ("FacturaDesdePresupuestoFactory", "dep", "Presupuesto", "lee líneas")], "TB")))
    # ------------------------------------------------------------------ PD-04 Observer
    S.append(("pd-04-observer-clases", class_diagram("pd04_clases", "PD-04 Observer: eventos de dominio, notificaciones y auditoría", [
        ("GestorEventosDominio", "class", "Subject", ["+ suscribir(o : IObservadorEvento) : void", "+ desuscribir(o : IObservadorEvento) : void", "+ publicarEvento(tipo : String, payload : Map) : void"]),
        ("IObservadorEvento", "interface", "Observer", ["+ actualizar(tipo : String, payload : Map) : void"]),
        ("NotificacionObserver", "class", "ConcreteObserver", []), ("AuditoriaObserver", "class", "ConcreteObserver", []),
        ("Notificacion", "class", None, ["- requiereAccion : Boolean"]), ("AuditoriaLog", "class", None, ["- valoresAnteriores : JSON", "- valoresNuevos : JSON"]),
    ], [("GestorEventosDominio", "agg", "IObservadorEvento", None), ("NotificacionObserver", "impl", "IObservadorEvento", None), ("AuditoriaObserver", "impl", "IObservadorEvento", None),
        ("NotificacionObserver", "dep", "Notificacion", "genera"), ("AuditoriaObserver", "dep", "AuditoriaLog", "registra")], "TB")))
    S.append(("pd-04-observer-secuencia", seq_diagram("pd04_seq", "PD-04: un pago conciliado notifica y se audita (UI-11, UI-12, UI-19)", [
        ("C", "ConciliarCobroComando"), ("G", "GestorEventosDominio"), ("N", "NotificacionObserver"), ("A", "AuditoriaObserver")],
        [("call", "C", "G", "publicarEvento('cobro.conciliado', payload)"), ("call", "G", "N", "actualizar(...)"), ("note", "N", "N", "crea Notificacion informativa para el titular"),
         ("call", "G", "A", "actualizar(...)"), ("note", "A", "A", "añade AuditoriaLog (antes / después), solo inserción")])))
    # ------------------------------------------------------------------ PD-05 / PD-06 Adapter
    S.append(("pd-05-adapter-pagos-clases", class_diagram("pd05_clases", "PD-05 Adapter: pasarela de pagos simulada", [
        ("FacturacionFacade", "class", "Client", ["+ conciliarCobrosConfirmados(desde : Timestamp) : ResumenEjecucion"]),
        ("IConsultarCobroExterno", "interface", "Target", ["+ obtenerCobrosConfirmados(desde : Timestamp) : List<Cobro>", "+ consultarEstadoPago(ref : String) : String"]),
        ("StripeSimuladoAdapter", "class", "Adapter", ["+ obtenerCobrosConfirmados(desde : Timestamp) : List<Cobro>", "+ consultarEstadoPago(ref : String) : String"]),
        ("PasarelaStripeSimulada", "class", "Adaptee", ["+ listarEventos(desde : Timestamp) : List<EventoStripe>"]),
        ("Cobro", "class", None, ["- eventoExternoId : String", "- estadoConciliacion : String"]),
    ], [("FacturacionFacade", "assoc", "IConsultarCobroExterno", None), ("StripeSimuladoAdapter", "impl", "IConsultarCobroExterno", None),
        ("StripeSimuladoAdapter", "assoc", "PasarelaStripeSimulada", "adapta"), ("StripeSimuladoAdapter", "dep", "Cobro", "traduce a")], "TB",
        notes=[("StripeSimuladoAdapter", "Ignora eventos repetidos por eventoExternoId (FR-067.1)")])))
    S.append(("pd-06-adapter-canales-clases", class_diagram("pd06_clases", "PD-06 Adapter: canales de mensajería", [
        ("FacturacionFacade", "class", "Client", ["- registrarEnvio(f : Factura, c : Contacto, estado : String) : Envio"]),
        ("ICanalMensajeria", "interface", "Target", ["+ enviar(dest : String, asunto : String, cuerpo : String, adjunto : byte[]) : Boolean"]),
        ("EmailSimuladoAdapter", "class", "Adapter", []), ("WhatsAppSimuladoAdapter", "class", "Adapter", []),
        ("Envio", "class", None, ["- canal : String", "- estado : String", "+ esReintento() : Boolean"]),
    ], [("FacturacionFacade", "assoc", "ICanalMensajeria", None), ("EmailSimuladoAdapter", "impl", "ICanalMensajeria", None), ("WhatsAppSimuladoAdapter", "impl", "ICanalMensajeria", None),
        ("FacturacionFacade", "dep", "Envio", "registra")], "TB")))
    # ------------------------------------------------------------------ PD-07 Decorator
    S.append(("pd-07-decorator-clases", class_diagram("pd07_clases", "PD-07 Decorator: composición del PDF de factura e informe", [
        ("IDocumentoPDF", "interface", "Component", ["+ generarBytes() : byte[]"]),
        ("FacturaPDFBase", "class", "ConcreteComponent", ["- factura : Factura", "+ generarBytes() : byte[]"]),
        ("DocumentoPDFDecorator", "abstract", "Decorator", ["# envuelto : IDocumentoPDF", "+ generarBytes() : byte[]"]),
        ("MarcaAguaBorradorDecorator", "class", "ConcreteDecorator", ["+ generarBytes() : byte[]"]),
        ("CabeceraAuditoriaDecorator", "class", "ConcreteDecorator", ["- filtros : String", "+ generarBytes() : byte[]"]),
    ], [("FacturaPDFBase", "impl", "IDocumentoPDF", None), ("DocumentoPDFDecorator", "impl", "IDocumentoPDF", None), ("DocumentoPDFDecorator", "agg", "IDocumentoPDF", "envuelve"),
        ("MarcaAguaBorradorDecorator", "ext", "DocumentoPDFDecorator", None), ("CabeceraAuditoriaDecorator", "ext", "DocumentoPDFDecorator", None)], "TB")))
    # ------------------------------------------------------------------ PD-08 Facade
    S.append(("pd-08-facade-clases", class_diagram("pd08_clases", "PD-08 Facade: punto único de entrada de los procesos de facturación", [
        ("FacturacionFacade", "class", "Facade", ["+ generarFacturacionMensual(fecha : Date) : ResumenEjecucion", "+ emitirYEnviarFactura(id : UUID) : void",
                                                    "+ conciliarCobrosConfirmados(desde : Timestamp) : ResumenEjecucion", "+ exportarFacturaPDF(id : UUID, borrador : Boolean) : byte[]",
                                                    "+ consultarEstadoDeudaCliente(nif : String) : ResumenDeuda"]),
        ("FacturaFactory", "abstract", None, []), ("IEstadoFactura", "interface", None, []), ("IConsultarCobroExterno", "interface", None, []),
        ("ICanalMensajeria", "interface", None, []), ("IDocumentoPDF", "interface", None, []), ("GestorEventosDominio", "class", None, []),
    ], [("FacturacionFacade", "dep", e, None) for e in ["FacturaFactory", "IConsultarCobroExterno", "ICanalMensajeria", "IDocumentoPDF"]] + [("FacturacionFacade", "assoc", "GestorEventosDominio", None)], "LR")))
    # ------------------------------------------------------------------ PD-09 Command
    S.append(("pd-09-command-clases", class_diagram("pd09_clases", "PD-09 Command: acciones masivas y reversibles (UI-15, UI-11)", [
        ("IComandoOperacion", "interface", "Command", ["+ ejecutar(ctx : ContextoOperacion) : ResultadoComando", "+ puedeDeshacerse() : Boolean", "+ deshacer(u : Usuario, motivo : String) : ResultadoComando"]),
        ("ReasignarClienteComando", "class", "ConcreteCommand", ["- cliente : Cliente", "- nuevoTitular : Usuario", "- nuevoSuplente : Usuario"]),
        ("ConciliarCobroComando", "class", "ConcreteCommand", ["- cobro : Cobro", "- factura : Factura"]),
        ("ActivarSuplenteComando", "class", "ConcreteCommand", ["- cliente : Cliente", "- motivo : String"]),
        ("EjecutorDeLote", "class", "Invoker", ["+ ejecutarLote(cs : List<IComandoOperacion>, u : Usuario) : ResultadoLote", "+ reintentarFallidos(l : ResultadoLote) : ResultadoLote"]),
        ("ResultadoLote", "class", None, ["- correctos : Integer", "- errores : List<ErrorComando>"]),
        ("Cliente", "class", "Receiver", []), ("Cobro", "class", "Receiver", ["+ revertir(u : Usuario, motivo : String) : void"]),
    ], [("ReasignarClienteComando", "impl", "IComandoOperacion", None), ("ConciliarCobroComando", "impl", "IComandoOperacion", None), ("ActivarSuplenteComando", "impl", "IComandoOperacion", None),
        ("EjecutorDeLote", "agg", "IComandoOperacion", None), ("EjecutorDeLote", "dep", "ResultadoLote", "devuelve"),
        ("ReasignarClienteComando", "dep", "Cliente", None), ("ConciliarCobroComando", "dep", "Cobro", None)], "TB")))
    S.append(("pd-09-command-secuencia", seq_diagram("pd09_seq", "PD-09: reasignar 20 clientes con dos errores (UI-15)", [
        ("UI", "UI-15"), ("X", "EjecutorDeLote"), ("R", "ReasignarClienteComando"), ("G", "GestorEventosDominio")],
        [("call", "UI", "X", "ejecutarLote(20 comandos, admin)"), ("alt", "para cada comando"), ("call", "X", "R", "ejecutar(ctx)"),
         ("alt", "válido"), ("ret", "R", "X", "correcto"), ("else", "suplente igual al titular o asignación en curso"),
         ("ret", "R", "X", "error (motivo)"), ("end",), ("end",),
         ("call", "X", "G", "publicarEvento('lote.reasignacion', 18 ok, 2 errores)"), ("ret", "X", "UI", "ResultadoLote (18 correctas, 2 con error)"),
         ("call", "UI", "X", "reintentarFallidos(lote)")])))
    # ------------------------------------------------------------------ PD-10 Proxy
    S.append(("pd-10-proxy-clases", class_diagram("pd10_clases", "PD-10 Protection Proxy: acceso por rol, ámbito y periodo", [
        ("IServicioFacturacion", "interface", "Subject", ["+ emitirYEnviarFactura(id : UUID) : void", "+ conciliarPagoExterno(ref : String) : void", "+ consultarEstadoDeudaCliente(nif : String) : ResumenDeuda",
                                                          "+ registrarSolicitudBajaExterna(nif : String, motivo : String) : SolicitudAprobacion"]),
        ("ServicioFacturacionProxy", "class", "Proxy", ["- real : IServicioFacturacion", "- sesion : SesionUsuario", "- verificarPermisoYAmbito(accion : String, c : Cliente) : void", "- verificarPeriodoAbierto(fecha : Date) : void"]),
        ("FacturacionFacade", "class", "RealSubject", []), ("SesionUsuario", "class", None, ["- clienteApi : String", "+ esApiExterna() : Boolean"]),
        ("PeriodoCierre", "class", None, ["- estado : String"]),
    ], [("ServicioFacturacionProxy", "impl", "IServicioFacturacion", None), ("FacturacionFacade", "impl", "IServicioFacturacion", None),
        ("ServicioFacturacionProxy", "assoc", "IServicioFacturacion", "real"), ("ServicioFacturacionProxy", "assoc", "SesionUsuario", None), ("ServicioFacturacionProxy", "dep", "PeriodoCierre", "consulta")], "TB")))
    S.append(("pd-10-proxy-secuencia", seq_diagram("pd10_seq", "PD-10: un usuario operativo intenta emitir una factura de un cliente ajeno", [
        ("U", "Usuario operativo"), ("P", "ServicioFacturacionProxy"), ("F", "FacturacionFacade")],
        [("call", "U", "P", "emitirYEnviarFactura(id)"), ("note", "P", "P", "verificarPermisoYAmbito: no es titular ni suplente"), ("ret", "P", "U", "AccesoDenegado (queda auditado)"),
         ("call", "U", "P", "emitirYEnviarFactura(id propia)"), ("note", "P", "P", "permiso y ámbito OK; periodo abierto"), ("call", "P", "F", "emitirYEnviarFactura(id)"), ("ret", "F", "U", "emitida")])))
    return S
