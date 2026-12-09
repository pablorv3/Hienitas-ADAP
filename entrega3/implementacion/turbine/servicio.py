"""PD-08 Facade: punto único de entrada a las operaciones de negocio para la interfaz, los trabajos y la API."""
from .patrones import EventBus
from .svc_admin import AdminMixin
from .svc_clientes import ClientesMixin
from .svc_cobros import CobrosMixin
from .svc_facturas import FacturasMixin


class FacturacionFacade(ClientesMixin, FacturasMixin, CobrosMixin, AdminMixin):
    """Orquesta clientes, suscripciones, facturación, cobros y administración sin exponer los servicios internos."""

    def __init__(self, con, bus: EventBus | None = None):
        super().__init__(con, bus or EventBus())
