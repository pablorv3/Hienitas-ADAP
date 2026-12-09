"""Base común de los servicios internos (detrás de la Facade PD-08)."""
from decimal import Decimal

from .conciliacion import saldo_pendiente, estado_cobro
from .nucleo import D, ErrorNegocio, NoEncontrado, fila, filas

ESTADOS_COBRO_ABIERTOS = ("PENDIENTE", "VENCIDA")


def validar_datos_fiscales(c: dict) -> list[str]:
    faltan = []
    if not (c.get("nif") or "").strip():
        faltan.append("NIF / identificador fiscal")
    if not (c.get("razonSocial") or "").strip():
        faltan.append("Razón social")
    if not (c.get("domicilio") or "").strip():
        faltan.append("Domicilio fiscal")
    if not (c.get("pais") or "").strip():
        faltan.append("País")
    if not (c.get("emailFacturacion") or "").strip():
        faltan.append("Correo de facturación")
    return faltan


class Base:
    def __init__(self, con, bus):
        self.con, self.bus = con, bus

    # ---- lectura
    def cliente(self, cid) -> dict:
        r = self.con.execute("SELECT * FROM CLIENTE WHERE id=?", (cid,)).fetchone()
        if not r:
            raise NoEncontrado("Cliente no encontrado")
        return dict(r)

    def factura(self, fid) -> dict:
        r = self.con.execute("SELECT * FROM FACTURA WHERE id=?", (fid,)).fetchone()
        if not r:
            raise NoEncontrado("Factura no encontrada")
        return dict(r)

    def lineas(self, fid) -> list[dict]:
        return filas(self.con.execute("SELECT * FROM LINEA_FACTURA WHERE facturaId=? ORDER BY rowid", (fid,)))

    def usuario(self, uid):
        r = self.con.execute("SELECT id,email,nombre,rol,activo FROM USUARIO WHERE id=?", (uid,)).fetchone()
        return dict(r) if r else None

    def nombres_usuarios(self) -> dict:
        return {r["id"]: r["nombre"] for r in self.con.execute("SELECT id,nombre FROM USUARIO")}

    def destinatarios_cliente(self, cliente_id) -> list[str]:
        c = self.cliente(cliente_id)
        ids = [c["responsablePrincipalId"], c["responsableSuplenteId"]]
        ids += [r["id"] for r in self.con.execute("SELECT id FROM USUARIO WHERE rol IN ('ADMIN','SUPERADMIN') AND activo=1")]
        return [i for i in ids if i]

    def ambito(self, u, alias="c") -> tuple[str, list]:
        """Cláusula SQL de ámbito de cartera (RB-12): el operativo solo ve titular o suplente."""
        if u["rol"] == "OPERATIVO":
            return f"({alias}.responsablePrincipalId=? OR {alias}.responsableSuplenteId=?)", [u["id"], u["id"]]
        return "1=1", []

    def enriquecer_factura(self, f: dict) -> dict:
        f = dict(f)
        f["saldo"] = str(saldo_pendiente(self.con, f["id"])) if f["estadoDocumento"] in ("EMITIDA", "RECTIFICADA") else None
        f["estadoCobro"] = estado_cobro(self.con, f["id"]) if f["estadoDocumento"] == "EMITIDA" else None
        if f["tipo"] == "RECTIFICATIVA":
            f["estadoCobro"], f["saldo"] = "ABONO", None
        return f
