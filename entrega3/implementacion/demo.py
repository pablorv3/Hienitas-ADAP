"""Demostración: python3 demo.py  (sin dependencias externas)."""
from decimal import Decimal as D
from datetime import date
from turbine.db import conectar
from turbine.conciliacion import *
from turbine.tarifas import *

con = conectar()
con.execute("INSERT INTO CLIENTE(id,nif,razonSocial) VALUES ('c1','B12345678','Acme SL')")
sus = Suscripcion(D("890"), date(2026, 3, 22))
base = estrategia_para(sus, date(2026, 3, 22)).calcular(sus, date(2026, 3, 22))
iva = (base * D("0.21")).quantize(D("0.01"))
con.execute("INSERT INTO FACTURA(id,clienteId,estadoDocumento,fechaVencimiento,baseImponible,impuestoTotal,total)"
            " VALUES ('f1','c1','EMITIDA','2099-01-31',?,?,?)", (str(base), str(iva), str(base + iva)))
print(f"Factura prorrateada (A-16): base {base} + IVA {iva} = {base + iva}")
s = ServicioConciliacion(con)
ev = EventoPago("STRIPE", "evt_001", "f1", base + iva, "EUR", "2026-12-01T10:00:00Z")
for i in (1, 2):
    r = s.procesar(ev)
    print(f"Entrega {i} del evento evt_001 ->", r.estado, "| saldo:", saldo_pendiente(con, "f1"))
print("Cobros:", con.execute("SELECT COUNT(*) FROM COBRO").fetchone()[0],
      "| auditorías:", con.execute("SELECT COUNT(*) FROM AUDITORIA_LOG").fetchone()[0])
