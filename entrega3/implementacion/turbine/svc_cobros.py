"""Cobros y conciliación (UC-17): eventos de pasarela vía Adapter (PD-05), discrepancias, resolución y reversión."""
from decimal import Decimal

from .conciliacion import EventoPago, ServicioConciliacion, saldo_pendiente, ErrorConciliacion
from .nucleo import D, ErrorNegocio, NoEncontrado, ahora, dinero, filas, hoy, nuevo_id, transaccion
from .patrones import EventoRebote, Evento, PasarelaAdapter
from .svc_base import Base


class CobrosMixin(Base):
    adaptador = PasarelaAdapter()

    def cobros_listar(self, u, estado=None, pagina=1, tam=15):
        w, p = ["1=1"], []
        if u["rol"] == "OPERATIVO":
            w.append("(c.facturaId IS NULL OR cl.responsablePrincipalId=? OR cl.responsableSuplenteId=?)")
            p += [u["id"], u["id"]]
        if estado == "DISCREPANCIA":
            w.append("c.discrepancia IS NOT NULL AND c.estadoConciliacion!='REVERTIDO'")
        elif estado:
            w.append("c.estadoConciliacion=?"); p.append(estado)
        base = ("FROM COBRO c LEFT JOIN FACTURA f ON f.id=c.facturaId LEFT JOIN CLIENTE cl ON cl.id=f.clienteId WHERE " + " AND ".join(w))
        rows = filas(self.con.execute(f"SELECT c.*, f.numero AS factura, cl.razonSocial AS cliente {base} ORDER BY c.fechaPago DESC", p))
        for r in rows:
            r["candidatas"] = self._candidatas(r) if r["estadoConciliacion"] == "POR_CONCILIAR" else []
        return {"total": len(rows), "items": rows[(pagina - 1) * tam: pagina * tam]}

    def _candidatas(self, cobro) -> list[dict]:
        imp, out = D(cobro["importe"]), []
        for f in filas(self.con.execute("SELECT f.id,f.numero,f.total,c.razonSocial AS cliente FROM FACTURA f JOIN CLIENTE c ON c.id=f.clienteId "
                                        "WHERE f.estadoDocumento='EMITIDA' AND f.incobrable=0 AND f.tipo!='RECTIFICATIVA'")):
            saldo = saldo_pendiente(self.con, f["id"])
            if saldo <= 0:
                continue
            motivo = "Importe exacto del saldo" if saldo == imp else ("Importe menor que el saldo" if imp < saldo else None)
            if motivo:
                out.append({**f, "saldo": dinero(saldo), "motivo": motivo})
        return sorted(out, key=lambda x: x["motivo"] != "Importe exacto del saldo")[:5]

    # ------------------------------------------------------------------ eventos externos
    def evento_externo(self, usuario_id, payload: dict) -> dict:
        """Punto de entrada común del webhook y del simulador."""
        ev = self.adaptador.traducir(payload)
        if isinstance(ev, EventoRebote):
            return self._rebote(usuario_id, ev)
        return self._pago(usuario_id, ev)

    def _pago(self, usuario_id, ev: EventoPago) -> dict:
        saldo_antes = None
        fac = None
        if ev.factura_id:
            r = self.con.execute("SELECT * FROM FACTURA WHERE id=?", (ev.factura_id,)).fetchone()
            if r:
                fac = dict(r)
                saldo_antes = saldo_pendiente(self.con, fac["id"])
        try:
            res = ServicioConciliacion(self.con).procesar(ev)
        except ErrorConciliacion as e:
            raise ErrorNegocio(str(e), {"reintentable": True}, 503)
        out = {"estado": res.estado, "cobroId": res.cobro_id, "motivo": res.motivo}
        if res.estado == "YA_PROCESADO":
            out["mensaje"] = "Evento ya procesado: no se ha duplicado el cobro (idempotencia)."
            return out
        disc = diff = None
        if res.estado == "CONCILIADO" and saldo_antes is not None and ev.importe < saldo_antes:
            disc, diff = "FALTANTE", saldo_antes - ev.importe
        elif res.estado == "POR_CONCILIAR" and "superior" in res.motivo and saldo_antes is not None:
            disc, diff = "SOBRANTE", ev.importe - saldo_antes
        elif res.estado == "POR_CONCILIAR":
            disc, diff = "SIN_ASOCIAR", ev.importe
        cli_dest = self.destinatarios_cliente(fac["clienteId"]) if fac else [r["id"] for r in self.con.execute("SELECT id FROM USUARIO WHERE rol IN ('ADMIN','SUPERADMIN') AND activo=1")]
        with transaccion(self.con):
            if disc:
                self.con.execute("UPDATE COBRO SET discrepancia=?, importeDiferencia=? WHERE id=?", (disc, dinero(diff), res.cobro_id))
            self.bus.publicar(self.con, Evento("COBRO", "COBRO", res.cobro_id, "EVENTO_PAGO", usuario_id, auditar=False,
                                               notificacion=(None if not disc else {
                                                   "titulo": f"Cobro con discrepancia ({disc.lower()}): {dinero(ev.importe)} €",
                                                   "cuerpo": f"Diferencia {dinero(diff)} €. Revísalo en Cobros y conciliación.",
                                                   "requiereAccion": 1, "destinatarios": cli_dest})))
        out["discrepancia"] = disc
        out["diferencia"] = dinero(diff) if diff is not None else None
        out["mensaje"] = ("Cobro conciliado." if not disc else
                          f"Cobro registrado con discrepancia ({disc}): diferencia de {dinero(diff)} €."
                          if res.estado == "CONCILIADO" else f"Cobro por conciliar: {res.motivo}.")
        return out

    def _rebote(self, usuario_id, ev: EventoRebote) -> dict:
        f = self.con.execute("SELECT * FROM FACTURA WHERE id=?", (ev.factura_id,)).fetchone() if ev.factura_id else None
        if not f:
            raise ErrorNegocio("El rebote no identifica una factura conocida.", codigo=422)
        with transaccion(self.con):
            self.con.execute("UPDATE FACTURA SET estadoEntrega='FALLIDA' WHERE id=?", (f["id"],))
            self.con.execute("INSERT INTO ENVIO VALUES (?,?,?,?,?,?,?,?,?,?)",
                             (nuevo_id(), f["id"], "FACTURA", "CORREO", None, "FALLIDO", 0, ev.motivo, None, ahora()))
            self.bus.publicar(self.con, Evento("ENVIO", "FACTURA", f["id"], "REBOTE", usuario_id, None, {"motivo": ev.motivo},
                                               notificacion={"titulo": f"Rebote del correo de {f['numero']}", "cuerpo": ev.motivo,
                                                             "requiereAccion": 1, "destinatarios": self.destinatarios_cliente(f["clienteId"])}))
        return {"estado": "REBOTE_REGISTRADO", "mensaje": "Rebote registrado: la entrega queda como fallida."}

    def simular_evento(self, u, tipo, factura_id=None, importe=None, evento_id=None):
        """Panel «Simular evento externo»: construye un payload tipo Stripe y lo procesa como un webhook real."""
        eid = evento_id or "evt_sim_" + nuevo_id()[:8]
        if tipo == "REBOTE":
            return self.evento_externo(u["id"], {"id": eid, "type": "email.bounced", "data": {"object": {"reason": "Buzón inexistente (simulado)", "metadata": {"factura_id": factura_id}}}})
        if tipo not in ("EXACTO", "PARCIAL", "SOBRANTE", "DUPLICADO", "SIN_FACTURA"):
            raise ErrorNegocio("Tipo de evento no válido.", codigo=422)
        f = self.factura(factura_id) if factura_id else None
        saldo = saldo_pendiente(self.con, f["id"]) if f else D(importe or 100)
        if tipo == "PARCIAL":
            imp = (saldo / 2).quantize(Decimal("0.01"))
        elif tipo == "SOBRANTE":
            imp = saldo + D("50")
        elif tipo == "SIN_FACTURA":
            imp, factura_id = D(importe or 123.45), None
        else:
            imp = saldo
        if importe and tipo in ("EXACTO", "PARCIAL", "SOBRANTE"):
            imp = D(importe)
        payload = {"id": eid, "type": "payment_intent.succeeded", "data": {"object": {
            "id": "pi_" + eid[-8:], "amount": int((imp * 100).to_integral_value()), "currency": (f or {"moneda": "EUR"})["moneda"].lower(),
            "metadata": {"factura_id": factura_id}}}}
        r = self.evento_externo(u["id"], payload)
        if tipo == "DUPLICADO":                      # reenvía exactamente el mismo evento
            r2 = self.evento_externo(u["id"], payload)
            r["segundaEntrega"] = r2
            r["mensaje"] = "Primera entrega: " + r["mensaje"] + " Segunda entrega: " + r2["mensaje"]
        r["payload"] = payload
        return r

    # ------------------------------------------------------------------ resolución manual y reversión
    def cobro_resolver(self, u, cobro_id, factura_id, motivo=""):
        c = self.con.execute("SELECT * FROM COBRO WHERE id=?", (cobro_id,)).fetchone()
        if not c:
            raise NoEncontrado("Cobro no encontrado")
        if c["estadoConciliacion"] != "POR_CONCILIAR":
            raise ErrorNegocio("Solo se resuelven cobros pendientes de conciliar.", codigo=409)
        f = self.factura(factura_id)
        if f["estadoDocumento"] != "EMITIDA":
            raise ErrorNegocio("La factura elegida no está emitida.", codigo=409)
        saldo = saldo_pendiente(self.con, factura_id)
        if D(c["importe"]) > saldo:
            raise ErrorNegocio(f"El importe ({c['importe']}) supera el saldo pendiente ({dinero(saldo)}). Elige otra factura.", codigo=409)
        with transaccion(self.con):
            falt = saldo - D(c["importe"])
            self.con.execute("UPDATE COBRO SET facturaId=?, estadoConciliacion='CONCILIADO', fechaConciliacion=?, resueltoPorId=?, motivoResolucion=?, "
                             "discrepancia=?, importeDiferencia=? WHERE id=?",
                             (factura_id, ahora(), u["id"], motivo or "Conciliación manual",
                              "FALTANTE" if falt > 0 else None, dinero(falt) if falt > 0 else None, cobro_id))
            self.con.execute("UPDATE FACTURA SET version=version+1 WHERE id=?", (factura_id,))
            self.bus.publicar(self.con, Evento("COBRO", "COBRO", cobro_id, "CONCILIAR_MANUAL", u["id"], {"facturaId": None},
                                               {"facturaId": factura_id, "importe": c["importe"], "motivo": motivo}))
        return {"mensaje": f"Cobro conciliado con {f['numero']}."}

    def cobro_revertir(self, u, cobro_id, motivo):
        c = self.con.execute("SELECT * FROM COBRO WHERE id=?", (cobro_id,)).fetchone()
        if not c:
            raise NoEncontrado("Cobro no encontrado")
        if c["estadoConciliacion"] != "CONCILIADO":
            raise ErrorNegocio("Solo se revierten conciliaciones activas.", codigo=409)
        if not (motivo or "").strip():
            raise ErrorNegocio("Indica el motivo de la reversión (FR-069.1).", {"campos": {"motivo": "Obligatorio"}}, 422)
        with transaccion(self.con):
            self.con.execute("UPDATE COBRO SET estadoConciliacion='REVERTIDO', revertidoEn=?, motivoResolucion=?, resueltoPorId=? WHERE id=?",
                             (ahora(), motivo, u["id"], cobro_id))
            if c["facturaId"]:
                self.con.execute("UPDATE FACTURA SET version=version+1 WHERE id=?", (c["facturaId"],))
            self.bus.publicar(self.con, Evento("COBRO", "COBRO", cobro_id, "REVERTIR", u["id"], {"estado": "CONCILIADO", "facturaId": c["facturaId"]},
                                               {"estado": "REVERTIDO", "motivo": motivo}))
        return {"mensaje": "Conciliación revertida: la factura recupera su saldo."}
