// UI-03 facturas, UI-08 editor, UI-09 detalle, UI-10 aprobaciones, UI-11 cobros y conciliación.
import { get, post, put, api, qs, esc, eur, fecha, fechaHora, badge, loading, empty, errorBox, toast, modal, confirmar, pedirMotivo, campo, selectHtml, leerForm, marcarErrores, paginador, cabecera, esAdmin, S, debounce, abrirPdf, descargar } from './core.js';
import { refrescarCampana } from './shell.js';
const on = (el, ev, sel, fn) => el.addEventListener(ev, (e) => { const t = e.target.closest(sel); if (t && el.contains(t)) fn(t, e); });

// ============================================================ Listado de facturas
const FF = { q: '', estado: '', estadoCobro: '', entrega: '', periodo: '', tipo: '', pagina: 1 };
export async function facturas(el) {
  const pintar = async () => {
    const l = el.querySelector('#lista'); l.innerHTML = loading();
    try {
      const r = await get('/facturas' + qs(FF));
      l.innerHTML = r.items.length ? `<div class="overflow-x-auto"><table class="t"><thead><tr><th>Nº</th><th>Cliente</th><th>Tipo</th><th>Documento</th><th>Entrega</th><th>Cobro</th><th>Vence</th><th class="text-right">Total</th><th class="text-right">Saldo</th></tr></thead><tbody>${r.items.map((f) => `<tr class="row" data-f="${f.id}"><td><b>${esc(f.numero || 'Borrador')}</b></td><td>${esc(f.cliente)}</td><td>${esc(f.tipo)}</td><td>${badge(f.estadoDocumento)}</td><td>${badge(f.estadoEntrega)}</td><td>${f.estadoCobro ? badge(f.estadoCobro) : '—'}</td><td>${fecha(f.fechaVencimiento)}</td><td class="text-right">${eur(f.total, f.moneda)}</td><td class="text-right">${f.saldo != null ? eur(f.saldo, f.moneda) : '—'}</td></tr>`).join('')}</tbody></table></div>${paginador(r.total, r.pagina, r.tam)}`
        : empty('Sin resultados', 'No hay facturas con este criterio.', '<button class="btn mt-3" data-limpiar>Quitar filtros</button>');
    } catch (e) { l.innerHTML = errorBox(e); l.querySelector('[data-reintentar]')?.addEventListener('click', pintar); }
  };
  el.innerHTML = cabecera('Facturas', ['Operación'], '<a class="btn btn-p" href="#/facturas/nueva">+ Factura puntual</a>') + `<div class="card mb-3 grid md:grid-cols-6 gap-2 items-end">
    ${campo('q', 'Buscar', FF.q, { cls: 'md:col-span-2', ph: 'Nº o cliente' })}
    ${selectHtml('estado', 'Documento', [['', 'Todos'], ['BORRADOR', 'Borrador'], ['PENDIENTE_APROBACION', 'Pendiente de aprobación'], ['EMITIDA', 'Emitida'], ['RECTIFICADA', 'Rectificada']], FF.estado)}
    ${selectHtml('estadoCobro', 'Cobro', [['', 'Todos'], ['PENDIENTE', 'Pendiente'], ['PARCIAL', 'Parcial'], ['COBRADA', 'Cobrada'], ['VENCIDA', 'Vencida']], FF.estadoCobro)}
    ${selectHtml('entrega', 'Entrega', [['', 'Todas'], ['NO_ENVIADA', 'No enviada'], ['ENVIADA', 'Enviada'], ['FALLIDA', 'Fallida']], FF.entrega)}
    ${selectHtml('tipo', 'Tipo', [['', 'Todos'], ['RECURRENTE', 'Recurrente'], ['PUNTUAL', 'Puntual'], ['RECTIFICATIVA', 'Rectificativa']], FF.tipo)}</div><div class="card" id="lista"></div>`;
  const map = { f_q: 'q', f_estado: 'estado', f_estadoCobro: 'estadoCobro', f_entrega: 'entrega', f_tipo: 'tipo' };
  Object.entries(map).forEach(([id, k]) => { const i = el.querySelector('#' + id); i.addEventListener(i.tagName === 'INPUT' ? 'input' : 'change', debounce((e) => { FF[k] = e.target.value; FF.pagina = 1; pintar(); }, i.tagName === 'INPUT' ? 300 : 0)); });
  on(el, 'click', '[data-pag]', (b) => { FF.pagina = Number(b.dataset.pag); pintar(); });
  on(el, 'click', '[data-limpiar]', () => { Object.assign(FF, { q: '', estado: '', estadoCobro: '', entrega: '', periodo: '', tipo: '', pagina: 1 }); facturas(el); });
  on(el, 'click', 'tr[data-f]', (t) => { location.hash = '#/facturas/' + t.dataset.f; });
  await pintar();
}

// ============================================================ UI-08 Editor de factura puntual
export async function editor(el, [id], ctx) {
  const [cl, f] = await Promise.all([get('/clientes'), id ? get('/facturas/' + id) : Promise.resolve(null)]);
  const pre = sessionStorage.getItem('nfCliente'); sessionStorage.removeItem('nfCliente');
  let lineas = f ? f.lineas.map((l) => ({ concepto: l.concepto, cantidad: l.cantidad, precioUnitario: l.precioUnitario, ivaPct: l.ivaPct })) : [{ concepto: '', cantidad: '1', precioUnitario: '', ivaPct: '21' }];
  const pintar = () => {
    el.innerHTML = cabecera(id ? 'Editar borrador' : 'Nueva factura puntual', ['Operación', 'Facturas']) + `<form class="card space-y-4" id="f" novalidate>
      <div class="hidden p-3 rounded bg-red-50 border border-red-300 text-red-900 text-sm" id="resumen" role="alert"></div>
      <div class="grid md:grid-cols-3 gap-3">${id ? `<div><label class="lbl">Cliente</label><p class="py-2 font-semibold">${esc(f.cliente.razonSocial)}</p></div>` : selectHtml('clienteId', 'Cliente', cl.items.map((c) => [c.id, c.razonSocial + (c.estado !== 'ACTIVO' ? ' (' + c.estado.toLowerCase() + ')' : '')]), pre || '')}
      ${campo('fecha', 'Fecha de emisión prevista', f?.fechaEmision?.slice(0, 10) || '', { type: 'date' })}${campo('notas', 'Notas internas', f?.notas || '')}</div>
      <div class="overflow-x-auto"><table class="t"><thead><tr><th>Concepto</th><th class="w-24">Cantidad</th><th class="w-32">Precio unit.</th><th class="w-24">IVA %</th><th class="w-32 text-right">Total línea</th><th></th></tr></thead><tbody>
      ${lineas.map((l, i) => `<tr><td><input class="inp" data-l="${i}" data-k="concepto" value="${esc(l.concepto)}" aria-label="Concepto línea ${i + 1}"></td><td><input class="inp" type="number" min="0" step="0.01" data-l="${i}" data-k="cantidad" value="${esc(l.cantidad)}" aria-label="Cantidad"></td><td><input class="inp" type="number" min="0" step="0.01" data-l="${i}" data-k="precioUnitario" value="${esc(l.precioUnitario)}" aria-label="Precio unitario"></td><td><input class="inp" type="number" min="0" step="1" data-l="${i}" data-k="ivaPct" value="${esc(l.ivaPct)}" aria-label="IVA"></td><td class="text-right" data-tl="${i}"></td><td><button type="button" class="btn btn-s" data-del="${i}" aria-label="Quitar línea" ${lineas.length < 2 ? 'disabled' : ''}>✕</button></td></tr>`).join('')}</tbody></table></div>
      <button type="button" class="btn btn-s" id="add">+ Añadir línea</button><div class="text-right text-sm" id="tot" aria-live="polite"></div>
      <div class="flex justify-end gap-2"><a class="btn" href="${id ? '#/facturas/' + id : '#/facturas'}">Cancelar (se conserva el borrador)</a><button class="btn btn-p" id="ok">Guardar borrador</button></div></form>`;
    totales();
    el.querySelectorAll('[data-l]').forEach((i) => i.addEventListener('input', () => { lineas[i.dataset.l][i.dataset.k] = i.value; totales(); }));
    el.querySelector('#add').addEventListener('click', () => { lineas.push({ concepto: '', cantidad: '1', precioUnitario: '', ivaPct: '21' }); pintar(); });
    on(el, 'click', '[data-del]', (b) => { lineas.splice(Number(b.dataset.del), 1); pintar(); });
    el.querySelector('#f').addEventListener('submit', async (e) => {
      e.preventDefault(); const d = leerForm(e.target), res = el.querySelector('#resumen'); res.classList.add('hidden');
      const body = { clienteId: d.clienteId, fecha: d.fecha || null, notas: d.notas, lineas, version: f?.version };
      try { const r = id ? await put('/facturas/' + id, body) : await post('/facturas', body); toast('Borrador guardado.'); location.hash = '#/facturas/' + r.id; }
      catch (er) { res.classList.remove('hidden'); res.textContent = '⚠ ' + er.message + (er.datos.campos ? ' ' + Object.values(er.datos.campos).join(', ') : ''); }
    });
  };
  const totales = () => {
    let b = 0, i = 0; lineas.forEach((l, n) => { const base = (Number(l.cantidad) || 0) * (Number(l.precioUnitario) || 0), iva = base * (Number(l.ivaPct) || 0) / 100; b += base; i += iva; const c = el.querySelector(`[data-tl="${n}"]`); if (c) c.textContent = eur(base + iva); });
    el.querySelector('#tot').innerHTML = `Base ${eur(b)} · IVA ${eur(i)} · <b class="text-base">Total ${eur(b + i)}</b> <span class="text-slate-500">(orientativo; el servidor calcula el importe definitivo)</span>`;
  };
  pintar();
}

// ============================================================ UI-09 Detalle de factura
export async function detalle(el, [id], ctx) {
  const f = await get('/facturas/' + id), adm = esAdmin(), emitida = f.estadoDocumento === 'EMITIDA', borr = ['BORRADOR'].includes(f.estadoDocumento);
  const jp = (v) => { try { return typeof v === 'string' ? JSON.parse(v) : v; } catch { return v; } };
  const acc = [
    borr ? `<a class="btn" href="#/facturas/${id}/editar">✎ Editar</a><button class="btn btn-p" data-vp>👁 Vista previa y emitir</button>` : '',
    `<button class="btn" data-pdf>📄 ${emitida || f.estadoDocumento === 'RECTIFICADA' ? 'PDF definitivo' : 'PDF borrador'}</button>`,
    emitida && f.tipo !== 'RECTIFICATIVA' ? '<button class="btn" data-env="CORREO">✉ Enviar por correo</button><button class="btn" data-env="WHATSAPP">💬 WhatsApp</button><button class="btn" data-rect>↺ Rectificar</button>' : '',
    emitida && !f.incobrable && f.tipo !== 'RECTIFICATIVA' ? '<button class="btn" data-inc>Marcar incobrable</button>' : '',
  ].join('');
  el.innerHTML = cabecera(f.numero || 'Factura en borrador', ['Operación', 'Facturas'], acc) + `
    <div class="flex flex-wrap gap-2 items-center mb-3">${badge(f.estadoDocumento)} ${badge(f.estadoEntrega)} ${f.estadoCobro ? badge(f.estadoCobro) : ''} ${f.incobrable ? badge('ERROR', 'Incobrable') : ''} <span class="badge b-mute">${esc(f.tipo)}</span>${f.pausaSeguimientoHasta ? ` <span class="badge b-warn">⏸ Seguimiento pausado hasta ${fecha(f.pausaSeguimientoHasta)}</span>` : ''}</div>
    ${f.estadoEntrega === 'FALLIDA' ? `<div class="p-3 mb-3 rounded bg-red-50 border border-red-300 text-sm" role="alert">✕ La última entrega falló. Corrige el correo del cliente y reenvía; la factura no se duplica. <button class="btn btn-s ml-2" data-contacto>Corregir correo</button></div>` : ''}
    ${f.trimestreCerrado ? '<div class="p-3 mb-3 rounded bg-slate-100 border text-sm">🔒 Esta factura pertenece a un periodo cerrado: solo se puede rectificar con aprobación.</div>' : ''}
    <div class="grid lg:grid-cols-3 gap-4"><section class="card lg:col-span-2"><div class="flex justify-between flex-wrap gap-2 mb-3"><div><div class="text-xs text-slate-500">Cliente</div><a class="font-bold underline" href="#/clientes/${f.clienteId}">${esc(f.cliente.razonSocial)}</a><div class="text-sm text-slate-600">${esc(f.cliente.nif)} · ${esc(f.cliente.domicilio || 'Sin domicilio fiscal')}</div></div><div class="text-sm text-right"><div>Emisión: <b>${fecha(f.fechaEmision)}</b></div><div>Vencimiento: <b>${fecha(f.fechaVencimiento)}</b></div>${f.facturaOriginalId ? `<div>Rectifica: <a class="underline" href="#/facturas/${f.facturaOriginalId}">ver original</a></div>` : ''}</div></div>
      <div class="overflow-x-auto"><table class="t"><thead><tr><th>Concepto</th><th class="text-right">Cant.</th><th class="text-right">Precio</th><th class="text-right">IVA %</th><th class="text-right">Base</th></tr></thead><tbody>${f.lineas.map((l) => `<tr><td>${esc(l.concepto)}</td><td class="text-right">${esc(l.cantidad)}</td><td class="text-right">${eur(l.precioUnitario, f.moneda)}</td><td class="text-right">${esc(l.ivaPct)}</td><td class="text-right">${eur(l.base, f.moneda)}</td></tr>`).join('')}</tbody></table></div>
      <div class="text-right mt-3 text-sm">Base ${eur(f.baseImponible, f.moneda)} · IVA ${eur(f.impuestoTotal, f.moneda)}<div class="text-xl font-bold">Total ${eur(f.total, f.moneda)}</div>${f.saldo != null ? `<div class="${Number(f.saldo) > 0 ? 'text-red-700' : 'text-green-700'} font-semibold">Saldo pendiente ${eur(f.saldo, f.moneda)}</div>` : ''}</div></section>
    <aside class="space-y-3"><div class="card"><h2 class="font-bold mb-2">Cobros</h2>${f.cobros.length ? f.cobros.map((c) => `<div class="text-sm flex justify-between py-1 border-b"><span>${fecha(c.fechaPago)} · ${badge(c.estadoConciliacion)}</span><b>${eur(c.importe, c.moneda)}</b></div>`).join('') : '<p class="text-sm text-slate-500">Sin cobros registrados.</p>'}<a class="btn btn-s mt-2" href="#/cobros">Ver conciliación</a></div>
      <div class="card"><h2 class="font-bold mb-2">Envíos</h2>${f.envios.length ? f.envios.map((e) => `<div class="text-sm py-1 border-b"><div>${esc(e.canal)} → ${esc(e.destino)} ${e.esReintento ? '(reintento)' : ''}</div><div class="text-xs text-slate-500">${fechaHora(e.fecha)} · ${badge(e.estado === 'FALLIDO' ? 'FALLIDA' : 'ENVIADA', e.estado)}${e.motivo ? ' · ' + esc(e.motivo) : ''}</div></div>`).join('') : '<p class="text-sm text-slate-500">Todavía no enviada.</p>'}</div>
      ${f.rectificativas.length ? `<div class="card"><h2 class="font-bold mb-2">Rectificativas</h2>${f.rectificativas.map((r) => `<a class="block text-sm underline" href="#/facturas/${r.id}">${esc(r.numero || 'Borrador')} · ${eur(r.total)}</a>`).join('')}</div>` : ''}
      ${f.solicitudes.length ? `<div class="card"><h2 class="font-bold mb-2">Aprobaciones</h2>${f.solicitudes.map((s) => `<div class="text-sm py-1">${badge(s.estado === 'PENDIENTE' ? 'PENDIENTE' : s.estado)} ${esc(s.tipo)} · ${esc(s.motivo)}${s.motivoResolucion ? `<div class="text-xs text-slate-500">Resolución: ${esc(s.motivoResolucion)}</div>` : ''}</div>`).join('')}</div>` : ''}
      ${f.incidencias.length ? `<div class="card"><h2 class="font-bold mb-2">Incidencias</h2>${f.incidencias.map((i) => `<a class="block text-sm underline" href="#/incidencias/${i.id}">${esc(i.titulo)}</a>`).join('')}</div>` : ''}
      ${emitida ? `<div class="card"><h2 class="font-bold mb-2">Seguimiento</h2>${f.pausaSeguimientoHasta ? '<button class="btn btn-s" data-rean>Reanudar recordatorios</button>' : '<button class="btn btn-s" data-pausa>Pausar recordatorios</button>'}</div>` : ''}</aside></div>
    <section class="card mt-4"><h2 class="font-bold mb-2">Historial</h2>${f.historial.length ? `<ol class="space-y-1 text-sm">${f.historial.map((h) => `<li><span class="text-xs text-slate-500">${fechaHora(h.fecha)} · ${esc(h.usuario)}</span> — <b>${esc(h.accion)}</b> <code class="text-xs">${esc(JSON.stringify(jp(h.valoresNuevos) || ''))}</code></li>`).join('')}</ol>` : '<p class="text-sm text-slate-500">Sin eventos.</p>'}</section>`;
  const guard = (fn) => async (...a) => { try { await fn(...a); } catch (e) { toast(e.message, e.status === 423 ? 'warn' : 'err'); } };
  el.querySelector('[data-pdf]')?.addEventListener('click', guard(() => abrirPdf(`/facturas/${id}/pdf`)));
  el.querySelector('[data-vp]')?.addEventListener('click', guard(async () => {
    const p = await get(`/facturas/${id}/vista-previa`), fc = p.factura;
    await modal({ titulo: 'Vista previa de la factura', ancho: 'max-w-3xl', ok: p.puedeEmitir ? 'Emitir factura' : 'No se puede emitir', peligro: false, cuerpo: `
      ${p.bloqueos.map((b) => `<p class="p-2 rounded bg-red-50 border border-red-300 text-sm" role="alert">⛔ ${esc(b)}</p>`).join('')}${p.avisos.map((b) => `<p class="p-2 rounded bg-amber-50 border border-amber-300 text-sm">⚠ ${esc(b)}</p>`).join('')}
      <div class="wm border rounded p-4 bg-white"><div class="flex justify-between"><div><b>Turbine</b><div class="text-xs text-slate-500">Documento ${esc(p.estadoDocumento)} (sin número hasta emitir)</div></div><div class="text-sm text-right">Vence ${fecha(fc.fechaVencimiento)}</div></div>
      <div class="mt-3 text-sm"><b>${esc(fc.cliente.razonSocial)}</b><br>${esc(fc.cliente.nif)} · ${esc(fc.cliente.domicilio || '⚠ sin domicilio fiscal')}<br>${esc(fc.cliente.emailFacturacion || '⚠ sin correo')}</div>
      <table class="t mt-3"><tbody>${fc.lineas.map((l) => `<tr><td>${esc(l.concepto)}</td><td class="text-right">${esc(l.cantidad)} × ${eur(l.precioUnitario, fc.moneda)}</td><td class="text-right">${eur(l.base, fc.moneda)}</td></tr>`).join('')}</tbody></table>
      <div class="text-right mt-2 text-sm">Base ${eur(fc.baseImponible, fc.moneda)} · IVA ${eur(fc.impuestoTotal, fc.moneda)}<div class="font-bold text-lg">Total ${eur(fc.total, fc.moneda)}</div></div></div>
      <button type="button" class="btn btn-s" id="pdfb">📄 Abrir PDF con marca BORRADOR</button><p class="text-xs text-slate-500">Al emitir se asigna el número correlativo y el documento ya no se edita: se corrige con una rectificativa.</p>`,
      onOk: async () => { if (!p.puedeEmitir) return false; const r = await post(`/facturas/${id}/emitir`); toast(r.estadoDocumento === 'PENDIENTE_APROBACION' || r.requiereAprobacion ? 'Enviada a aprobación.' : 'Factura emitida: ' + (r.numero || ''), 'ok'); ctx.recargar(); } });
  }));
  document.addEventListener('click', function h(e) { if (e.target.id === 'pdfb') abrirPdf(`/facturas/${id}/pdf`); if (!document.getElementById('main')?.contains(el)) document.removeEventListener('click', h); });
  on(el, 'click', '[data-env]', guard(async (b) => { const r = await post(`/facturas/${id}/enviar`, { canal: b.dataset.env }); toast(r.estado === 'ENVIADO' || r.ok ? 'Factura enviada.' : 'El envío ha fallado: ' + (r.motivo || 'revisa el contacto'), r.estado === 'FALLIDO' ? 'warn' : 'ok'); ctx.recargar(); }));
  el.querySelector('[data-contacto]')?.addEventListener('click', () => modal({ titulo: 'Corregir correo de facturación', ok: 'Guardar y reenviar', cuerpo: campo('email', 'Nuevo correo', f.cliente.emailFacturacion || '', { type: 'email' }), onOk: async (x) => { await post(`/facturas/${id}/corregir-contacto`, { email: x.email.value }); toast('Correo corregido y factura reenviada.'); ctx.recargar(); } }));
  el.querySelector('[data-rect]')?.addEventListener('click', () => pedirMotivo('Rectificar factura', 'Se solicitará aprobación a un administrador. La factura original no se modifica: se emite una rectificativa con importe negativo.', async (m) => { const r = await post(`/facturas/${id}/rectificar`, { motivo: m }); toast(r.mensaje || 'Solicitud de rectificación enviada a aprobación.'); ctx.recargar(); }, 'Solicitar rectificación'));
  el.querySelector('[data-inc]')?.addEventListener('click', () => pedirMotivo('Marcar como incobrable', 'Requiere aprobación; deja constancia y detiene los recordatorios.', async (m) => { await post(`/facturas/${id}/incobrable`, { motivo: m }); toast('Solicitud enviada a aprobación.'); ctx.recargar(); }));
  el.querySelector('[data-pausa]')?.addEventListener('click', () => modal({ titulo: 'Pausar recordatorios', ok: 'Pausar', cuerpo: `${campo('hasta', 'Hasta', '', { type: 'date', req: 1 })}${campo('motivo', 'Motivo', '', { req: 1 })}`, onOk: async (x) => { await post(`/facturas/${id}/pausar-seguimiento`, { hasta: x.hasta.value, motivo: x.motivo.value }); ctx.recargar(); } }));
  el.querySelector('[data-rean]')?.addEventListener('click', guard(async () => { await post(`/facturas/${id}/reanudar-seguimiento`); ctx.recargar(); }));
}

// ============================================================ UI-10 Aprobaciones
let FA = 'PENDIENTE';
export async function aprobaciones(el, _p, ctx) {
  const l = await get('/aprobaciones' + qs({ estado: FA })), adm = esAdmin();
  el.innerHTML = cabecera('Bandeja de aprobaciones', ['Operación']) + `<div class="flex flex-wrap gap-2 mb-3">${[['PENDIENTE', 'Pendientes'], ['APROBADA', 'Aprobadas'], ['RECHAZADA', 'Rechazadas']].map(([k, t]) => `<button class="btn btn-s ${FA === k ? 'btn-p' : ''}" data-f="${k}">${t}</button>`).join('')}</div>
    ${!adm ? '<p class="p-3 mb-3 rounded bg-blue-50 border border-blue-200 text-sm">ℹ Puedes ver el estado de tus solicitudes. Solo un administrador puede resolverlas (y nadie aprueba las suyas, RB-05).</p>' : ''}
    <div class="space-y-3">${l.length ? l.map((s) => `<article class="card"><div class="flex flex-wrap justify-between gap-2"><div><div class="font-bold">${badge(s.estado)} ${esc(s.tipo.replaceAll('_', ' '))} · ${esc(s.cliente)}</div><p class="text-sm mt-1">${esc(s.motivo)}</p><p class="text-xs text-slate-500 mt-1">Solicita ${esc(s.solicitante)} · ${fechaHora(s.creadaEn)}</p><p class="text-xs text-slate-600 mt-1">ℹ ${esc(s.porQue || '')}</p>${s.motivoResolucion ? `<p class="text-sm mt-1"><b>Resolución (${esc(s.resueltoPor || '')}):</b> ${esc(s.motivoResolucion)}</p>` : ''}</div>
      <div class="flex flex-col gap-1">${s.entidadTipo === 'FACTURA' ? `<a class="btn btn-s" href="#/facturas/${s.entidadId}">Ver factura</a>` : `<a class="btn btn-s" href="#/clientes/${s.clienteId}">Ver cliente</a>`}${s.estado === 'PENDIENTE' && adm ? `<button class="btn btn-s btn-p" data-ap="${s.id}" data-d="APROBADA">✓ Aprobar</button><button class="btn btn-s" data-ap="${s.id}" data-d="RECHAZADA">✕ Rechazar</button>` : ''}</div></div></article>`).join('') : empty('Bandeja vacía', 'No hay solicitudes en este estado.')}</div>`;
  on(el, 'click', '[data-f]', (b) => { FA = b.dataset.f; ctx.recargar(); });
  on(el, 'click', '[data-ap]', (b) => { const rechazo = b.dataset.d === 'RECHAZADA'; modal({ titulo: rechazo ? 'Rechazar solicitud' : 'Aprobar solicitud', ok: rechazo ? 'Rechazar' : 'Aprobar', peligro: rechazo, cuerpo: campo('motivo', rechazo ? 'Motivo del rechazo (obligatorio)' : 'Comentario (opcional)', '', { req: rechazo }), onOk: async (f) => { await post(`/aprobaciones/${b.dataset.ap}/resolver`, { decision: b.dataset.d, motivo: f.motivo.value }); toast(rechazo ? 'Solicitud rechazada.' : 'Solicitud aprobada y aplicada.'); refrescarCampana(); ctx.recargar(); } }); });
}

// ============================================================ UI-11 Cobros y conciliación
let FCB = '';
export async function cobros(el, _p, ctx) {
  const r = await get('/cobros' + qs({ estado: FCB })), adm = esAdmin();
  const motivoDisc = { SOBRANTE: 'Importe superior al saldo', FALTANTE: 'Importe inferior al saldo', SIN_ASOCIAR: 'Sin factura asociada', DUPLICADO: 'Posible duplicado' };
  el.innerHTML = cabecera('Cobros y conciliación', ['Operación'], '<button class="btn btn-p" data-sim>⚡ Simular evento externo</button>') + `<div class="flex flex-wrap gap-2 mb-3">${[['', 'Todos'], ['POR_CONCILIAR', 'Por conciliar'], ['CONCILIADO', 'Conciliados'], ['REVERTIDO', 'Revertidos']].map(([k, t]) => `<button class="btn btn-s ${FCB === k ? 'btn-p' : ''}" data-f="${k}">${t}</button>`).join('')}</div>
    <div class="space-y-3">${r.items.length ? r.items.map((c) => `<article class="card"><div class="flex flex-wrap justify-between gap-2"><div><div class="font-bold">${eur(c.importe, c.moneda)} ${badge(c.estadoConciliacion)} ${c.discrepancia ? `<span class="badge b-warn">⚠ ${esc(motivoDisc[c.discrepancia] || c.discrepancia)}${c.importeDiferencia ? ' · ' + eur(c.importeDiferencia) : ''}</span>` : ''}</div>
      <div class="text-xs text-slate-500">${esc(c.fuente)} · ${esc(c.referenciaExterna)} · ${fechaHora(c.fechaPago)}</div>${c.factura ? `<div class="text-sm">Factura <a class="underline" href="#/facturas/${c.facturaId}">${esc(c.factura.numero || c.factura)}</a>${c.cliente ? ' · ' + esc(c.cliente.razonSocial || c.cliente) : ''}</div>` : ''}${c.motivoResolucion ? `<div class="text-sm">Resolución: ${esc(c.motivoResolucion)}</div>` : ''}</div>
      <div class="flex flex-col gap-1">${c.estadoConciliacion === 'POR_CONCILIAR' ? '<button class="btn btn-s btn-p" data-res="' + c.id + '">Resolver manualmente</button>' : ''}${c.estadoConciliacion === 'CONCILIADO' && adm ? `<button class="btn btn-s" data-rev="${c.id}">↺ Revertir</button>` : ''}</div></div>
      ${c.estadoConciliacion === 'POR_CONCILIAR' && c.candidatas?.length ? `<details class="mt-2 text-sm"><summary class="cursor-pointer">Facturas candidatas (${c.candidatas.length})</summary><ul class="mt-1 space-y-1">${c.candidatas.map((k) => `<li>${esc(k.numero)} · ${esc(k.cliente)} · saldo ${eur(k.saldo)} — <span class="text-slate-500">${esc(k.motivo)}</span></li>`).join('')}</ul></details>` : ''}</article>`).join('') : empty('Sin cobros', 'No hay cobros con este filtro.')}</div>`;
  on(el, 'click', '[data-f]', (b) => { FCB = b.dataset.f; ctx.recargar(); });
  on(el, 'click', '[data-res]', async (b) => {
    const c = r.items.find((x) => x.id === b.dataset.res);
    modal({ titulo: 'Resolver cobro', ok: 'Conciliar', cuerpo: `<p class="text-sm">Cobro de <b>${eur(c.importe)}</b>. Elige la factura a la que corresponde.</p>${selectHtml('facturaId', 'Factura', (c.candidatas || []).map((k) => [k.id, `${k.numero} · ${k.cliente} · saldo ${eur(k.saldo)}`]))}${campo('motivo', 'Motivo de la decisión', '', { req: 1 })}`,
      onOk: async (f) => { await post(`/cobros/${c.id}/resolver`, { facturaId: f.facturaId.value, motivo: f.motivo.value }); toast('Cobro conciliado.'); refrescarCampana(); ctx.recargar(); } });
  });
  on(el, 'click', '[data-rev]', (b) => pedirMotivo('Revertir conciliación', 'Queda auditado quién lo revierte y por qué; la factura recupera su saldo.', async (m) => { await post(`/cobros/${b.dataset.rev}/revertir`, { motivo: m }); toast('Conciliación revertida.'); ctx.recargar(); }, 'Revertir'));
  el.querySelector('[data-sim]').addEventListener('click', async () => {
    const fs = await get('/facturas?estado=EMITIDA');
    modal({ titulo: 'Simular evento externo (pasarela / correo)', ok: 'Enviar evento', ancho: 'max-w-xl', cuerpo: `<p class="text-sm text-slate-600">Genera un evento como los de Stripe o un rebote de correo y lo pasa por el adaptador (PD-05), con idempotencia por identificador del evento.</p>
      ${selectHtml('tipo', 'Tipo de evento', [['EXACTO', 'Pago exacto'], ['PARCIAL', 'Pago parcial (50 %)'], ['SOBRANTE', 'Pago superior al saldo'], ['DUPLICADO', 'Evento duplicado (mismo id dos veces)'], ['SIN_FACTURA', 'Pago sin factura asociada'], ['REBOTE', 'Rebote de correo']])}
      ${selectHtml('facturaId', 'Factura', fs.items.filter((x) => x.tipo !== 'RECTIFICATIVA').map((x) => [x.id, `${x.numero} · ${x.cliente} · ${eur(x.total)}`]))}<div id="sim_r"></div>`,
      onOk: async (f) => { const x = await post('/cobros/simular', { tipo: f.tipo.value, facturaId: f.facturaId.value }); toast(x.mensaje || x.estado, x.estado === 'CONCILIADO' ? 'ok' : 'warn'); ctx.recargar(); } });
  });
}
