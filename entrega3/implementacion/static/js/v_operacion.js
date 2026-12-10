// Pantallas de operación: UI-02 trabajo diario, UI-03 clientes, UI-04 alta/edición, UI-05 ficha, UI-06 suscripción, UI-07 CSV, UI-12 notificaciones, UI-13 incidencias, UI-14 revisiones.
import { get, post, put, del, api, qs, esc, eur, fecha, fechaHora, badge, loading, empty, errorBox, toast, modal, confirmar, pedirMotivo, campo, selectHtml, leerForm, marcarErrores, paginador, cabecera, destinoRuta, esAdmin, rol, S, debounce, descargar } from './core.js';
import { refrescarCampana } from './shell.js';

const on = (el, ev, sel, fn) => el.addEventListener(ev, (e) => { const t = e.target.closest(sel); if (t && el.contains(t)) fn(t, e); });

// ============================================================ UI-02 Trabajo diario
const BLOQUES = [['vencenPronto', 'Vencen pronto', '⏰'], ['vencidas', 'Vencidas', '⚠'], ['porConciliar', 'Por conciliar', '💶'], ['entregasFallidas', 'Entregas fallidas', '✉'], ['aprobaciones', 'Aprobaciones', '✅'], ['revisiones', 'Revisiones anuales', '📈'], ['borradores', 'Borradores', '✎']];
export async function trabajo(el, _p, ctx) {
  const [d, fav] = await Promise.all([get('/trabajo-diario'), get('/clientes?favoritos=true').catch(() => ({ items: [] }))]);
  let filtro = null;
  const pintar = () => {
    const items = d.items.filter((i) => !filtro || i.bloque === filtro);
    el.innerHTML = cabecera('Trabajo diario', ['Operación'], `<a class="btn btn-p" href="#/clientes/nuevo">+ Nuevo cliente</a><a class="btn" href="#/facturas/nueva">+ Factura puntual</a>`) +
      `<div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-7 gap-2 mb-4">${BLOQUES.map(([k, t, i]) => `<button class="card text-left hover:border-brand-600 ${filtro === k ? 'ring-2 ring-brand-600' : ''}" data-b="${k}" aria-pressed="${filtro === k}"><div class="text-xl" aria-hidden="true">${i}</div><div class="text-2xl font-bold">${d.contadores[k] ?? 0}</div><div class="text-xs text-slate-600">${t}</div></button>`).join('')}</div>
      <div class="grid lg:grid-cols-3 gap-4"><section class="card lg:col-span-2"><h2 class="font-bold mb-2">Requiere acción ${filtro ? `<button class="btn btn-s ml-2" data-b="">Quitar filtro</button>` : ''}</h2>
      ${items.length ? `<div class="overflow-x-auto"><table class="t"><thead><tr><th>Tipo</th><th>Elemento</th><th>Cliente</th><th>Importe</th><th>Antigüedad</th><th></th></tr></thead><tbody>${items.map((i) => `<tr><td>${badge(i.bloque === 'vencidas' ? 'VENCIDA' : i.bloque === 'porConciliar' ? 'POR_CONCILIAR' : i.bloque === 'borradores' ? 'BORRADOR' : i.bloque === 'entregasFallidas' ? 'FALLIDA' : 'PENDIENTE', i.tipo)}</td><td>${esc(i.elemento)}</td><td>${esc(i.cliente || '')}</td><td>${i.importe ? eur(i.importe) : '—'}</td><td>${i.antiguedad ?? 0} d</td><td><a class="btn btn-s" href="${destinoRuta(i.destino)}">Abrir</a></td></tr>`).join('')}</tbody></table></div>` : empty('Todo al día', filtro ? 'No hay elementos en este bloque.' : 'No hay nada que requiera tu atención ahora.')}</section>
      <section class="card"><h2 class="font-bold mb-2">⭐ Favoritos</h2>${fav.items.length ? fav.items.map((c) => `<a class="block py-1 hover:underline" href="#/clientes/${c.id}">${esc(c.razonSocial)}</a>`).join('') : '<p class="text-sm text-slate-500">Marca clientes con ☆ desde su ficha o el listado.</p>'}</section></div>`;
    on(el, 'click', '[data-b]', (b) => { filtro = b.dataset.b || null; pintar(); });
  };
  pintar();
}

// ============================================================ UI-03 Clientes
const FC = { q: '', estado: '', etiqueta: '', favoritos: false, pagina: 1 };
export async function clientes(el) {
  const et = await get('/etiquetas');
  const pintar = async () => {
    const lista = el.querySelector('#lista'); lista.innerHTML = loading();
    try {
      const r = await get('/clientes' + qs(FC));
      lista.innerHTML = r.items.length ? `<div class="overflow-x-auto"><table class="t"><thead><tr><th></th><th>Cliente</th><th>NIF</th><th>País</th><th>Estado</th><th>Titular / suplente</th><th class="text-right">Deuda</th></tr></thead><tbody>
        ${r.items.map((c) => `<tr class="row" data-c="${c.id}"><td><button class="text-lg" data-fav="${c.id}" aria-label="${c.favorito ? 'Quitar de favoritos' : 'Marcar favorito'}">${c.favorito ? '★' : '☆'}</button></td><td><b>${esc(c.razonSocial)}</b><div class="text-xs text-slate-500">${esc(c.sector || '')} ${(c.etiquetas || []).map((t) => `<span class="badge b-mute">${esc(t)}</span>`).join(' ')}</div></td><td>${esc(c.nif)}</td><td>${esc(c.pais)}</td><td>${badge(c.estado)}</td><td>${esc(c.titular || '—')}<div class="text-xs text-slate-500">${esc(c.suplente || '—')}</div></td><td class="text-right ${Number(c.deuda) > 0 ? 'text-red-700 font-semibold' : ''}">${eur(c.deuda, c.moneda)}</td></tr>`).join('')}</tbody></table></div>${paginador(r.total, r.pagina, r.tam)}`
        : empty('Sin resultados', 'No hay clientes con este criterio.', '<button class="btn mt-3" data-limpiar>Quitar filtros</button>');
    } catch (e) { lista.innerHTML = errorBox(e); lista.querySelector('[data-reintentar]')?.addEventListener('click', pintar); }
  };
  el.innerHTML = cabecera('Clientes', ['Operación'], `<a class="btn" href="#/clientes/importar">⬆ Importar CSV</a><a class="btn btn-p" href="#/clientes/nuevo">+ Nuevo cliente</a>`) +
    `<div class="card mb-3 grid md:grid-cols-5 gap-2 items-end"><div class="md:col-span-2"><label class="lbl" for="q">Buscar</label><input id="q" class="inp" type="search" value="${esc(FC.q)}" placeholder="Nombre, NIF, correo…"></div>
    ${selectHtml('estado', 'Estado', [['', 'Todos'], ['ACTIVO', 'Activo'], ['PAUSADO', 'Pausado'], ['BAJA_SOLICITADA', 'Baja solicitada'], ['INACTIVO', 'Inactivo']], FC.estado)}
    ${selectHtml('etiqueta', 'Etiqueta', [['', 'Todas'], ...et.map((e) => [e.id, e.nombre])], FC.etiqueta)}
    <label class="flex items-center gap-2 text-sm"><input type="checkbox" id="favs" ${FC.favoritos ? 'checked' : ''}> Solo favoritos</label></div><div class="card" id="lista"></div>`;
  el.querySelector('#q').addEventListener('input', debounce((e) => { FC.q = e.target.value; FC.pagina = 1; pintar(); }));
  el.querySelector('#f_estado').addEventListener('change', (e) => { FC.estado = e.target.value; FC.pagina = 1; pintar(); });
  el.querySelector('#f_etiqueta').addEventListener('change', (e) => { FC.etiqueta = e.target.value; FC.pagina = 1; pintar(); });
  el.querySelector('#favs').addEventListener('change', (e) => { FC.favoritos = e.target.checked; FC.pagina = 1; pintar(); });
  on(el, 'click', '[data-pag]', (b) => { FC.pagina = Number(b.dataset.pag); pintar(); });
  on(el, 'click', '[data-limpiar]', () => { Object.assign(FC, { q: '', estado: '', etiqueta: '', favoritos: false, pagina: 1 }); clientes(el); });
  on(el, 'click', '[data-fav]', async (b, e) => { e.stopPropagation(); await post(`/clientes/${b.dataset.fav}/favorito`); pintar(); });
  on(el, 'click', 'tr[data-c]', (t) => { location.hash = '#/clientes/' + t.dataset.c; });
  await pintar();
}

// ============================================================ UI-04 Alta y edición
const PAISES = [['ES', 'España'], ['PT', 'Portugal'], ['FR', 'Francia'], ['DE', 'Alemania'], ['GB', 'Reino Unido'], ['US', 'Estados Unidos']];
export async function clienteForm(el, [id]) {
  const [et, c] = await Promise.all([get('/etiquetas'), id ? get('/clientes/' + id) : Promise.resolve({ pais: 'ES', moneda: 'EUR', etiquetas: [] })]);
  const sel = new Set((c.etiquetas || []).map((e) => e.id));
  el.innerHTML = cabecera(id ? 'Editar cliente' : 'Nuevo cliente', ['Operación', 'Clientes']) + `<form class="card space-y-4" id="f" novalidate>
    <div class="hidden p-3 rounded bg-red-50 border border-red-300 text-red-900 text-sm" id="resumen" role="alert"></div>
    <div class="grid md:grid-cols-3 gap-3">${campo('nif', 'NIF / identificación fiscal', c.nif, { req: 1 })}${campo('razonSocial', 'Razón social', c.razonSocial, { req: 1, cls: 'md:col-span-2' })}
    ${campo('nombreComercial', 'Nombre comercial', c.nombreComercial)}${selectHtml('pais', 'País', PAISES, c.pais)}${selectHtml('moneda', 'Moneda', [['EUR', 'EUR'], ['GBP', 'GBP'], ['USD', 'USD']], c.moneda)}
    ${campo('domicilio', 'Domicilio fiscal', c.domicilio, { cls: 'md:col-span-3' })}${campo('emailFacturacion', 'Correo de facturación', c.emailFacturacion, { type: 'email' })}${campo('telefono', 'Teléfono', c.telefono)}${campo('sector', 'Sector', c.sector)}</div>
    <label class="flex items-center gap-2 text-sm"><input type="checkbox" name="whatsappConsentimiento" ${c.whatsappConsentimiento ? 'checked' : ''}> El cliente consiente recibir facturas por WhatsApp</label>
    <fieldset><legend class="lbl">Etiquetas</legend><div class="flex flex-wrap gap-3">${et.map((e) => `<label class="text-sm flex items-center gap-1"><input type="checkbox" data-et="${e.id}" ${sel.has(e.id) ? 'checked' : ''}> ${esc(e.nombre)}</label>`).join('') || '<span class="text-sm text-slate-500">No hay etiquetas definidas.</span>'}</div></fieldset>
    ${id ? '' : `<p class="text-sm text-slate-600">Titular: <b>tú</b>. El suplente (obligatorio, RB-12) se asigna automáticamente; un administrador puede cambiarlo en Asignaciones.</p>`}
    <div class="flex gap-2 justify-end"><a class="btn" href="${id ? '#/clientes/' + id : '#/clientes'}">Cancelar</a>${id ? '' : '<button type="button" class="btn" id="bor">Guardar como borrador</button>'}<button class="btn btn-p" id="ok">${id ? 'Guardar cambios' : 'Crear cliente'}</button></div></form>`;
  const f = el.querySelector('#f');
  const enviar = async (borrador) => {
    const d = leerForm(f); delete d['']; d.etiquetas = [...f.querySelectorAll('[data-et]:checked')].map((x) => x.dataset.et);
    const res = el.querySelector('#resumen'); res.classList.add('hidden'); marcarErrores(f, {});
    try { const r = id ? await put('/clientes/' + id, d) : await api('POST', '/clientes' + qs({ borrador }), d); toast(borrador ? 'Borrador guardado.' : id ? 'Cliente actualizado.' : 'Cliente creado.'); location.hash = '#/clientes/' + (r.id || id); }
    catch (e) { marcarErrores(f, e); res.classList.remove('hidden'); res.innerHTML = '⚠ ' + esc(e.message) + (e.datos.duplicadoId ? ` <a class="underline" href="#/clientes/${e.datos.duplicadoId}">Abrir la ficha existente</a>` : '') + (e.datos.campos ? '<ul class="list-disc ml-5">' + Object.values(e.datos.campos).map((m) => `<li>${esc(m)}</li>`).join('') + '</ul>' : ''); }
  };
  f.addEventListener('submit', (e) => { e.preventDefault(); enviar(false); });
  el.querySelector('#bor')?.addEventListener('click', () => enviar(true));
}

// ============================================================ UI-05 Ficha de cliente (+ UI-06 suscripción)
let TAB = 'resumen';
export async function ficha(el, [id], ctx) {
  const c = await get('/clientes/' + id), adm = esAdmin();
  const facturasAbiertas = (c.facturas || []).filter((f) => f.estadoDocumento === 'EMITIDA');
  const acciones = `<button class="btn" data-fav>${c.favorito ? '★ Favorito' : '☆ Marcar favorito'}</button><a class="btn" href="#/clientes/${id}/editar">✎ Editar</a><a class="btn" href="#/facturas/nueva" data-nf="${id}">+ Factura</a>
    ${c.estado === 'ACTIVO' ? '<button class="btn" data-baja>Solicitar baja</button>' : ''}${['BAJA_SOLICITADA', 'INACTIVO'].includes(c.estado) ? '<button class="btn" data-react>Reactivar</button>' : ''}${adm ? '<a class="btn" href="#/asignaciones">Reasignar</a>' : ''}`;
  el.innerHTML = cabecera(c.razonSocial, ['Operación', 'Clientes'], acciones) + `
    <div class="flex flex-wrap gap-2 items-center mb-3">${badge(c.estado)} <span class="text-sm text-slate-600">NIF ${esc(c.nif)} · ${esc(c.pais)} · ${esc(c.moneda)} · Titular ${esc(c.titular || '—')} · Suplente ${esc(c.suplente || '—')}</span> ${(c.etiquetas || []).map((t) => `<span class="badge b-mute">${esc(t.nombre)}</span>`).join('')}</div>
    ${c.datosFiscalesFaltan?.length ? `<div class="p-3 mb-3 rounded bg-amber-50 border border-amber-300 text-amber-900 text-sm" role="alert">⚠ Faltan datos fiscales para facturar: <b>${esc(c.datosFiscalesFaltan.join(', '))}</b>. <a class="underline" href="#/clientes/${id}/editar">Completarlos</a></div>` : ''}
    ${['BAJA_SOLICITADA', 'INACTIVO'].includes(c.estado) && Number(c.deuda) > 0 ? `<div class="p-3 mb-3 rounded bg-red-50 border border-red-300 text-red-900 text-sm" role="alert">⚠ Cliente en baja con deuda pendiente de <b>${eur(c.deuda, c.moneda)}</b>. La baja no borra la deuda ni el recobro (RB-09). <a class="underline" href="#/facturas">Ver facturas</a></div>` : ''}
    <div class="flex gap-1 border-b mb-3 overflow-x-auto" role="tablist">${[['resumen', 'Resumen'], ['suscripcion', 'Suscripción'], ['facturas', `Facturas (${(c.facturas || []).length})`], ['incidencias', `Incidencias (${(c.incidencias || []).length})`], ['historial', 'Línea temporal']].map(([k, t]) => `<button role="tab" aria-selected="${TAB === k}" class="px-3 py-2 text-sm font-semibold whitespace-nowrap ${TAB === k ? 'border-b-2 border-brand-600 text-brand-700' : 'text-slate-600'}" data-tab="${k}">${t}</button>`).join('')}</div><div id="tab"></div>`;
  const tab = el.querySelector('#tab');
  const pintarTab = async () => {
    if (TAB === 'resumen') tab.innerHTML = `<div class="grid md:grid-cols-3 gap-3"><div class="card md:col-span-2"><h2 class="font-bold mb-2">Datos</h2><dl class="grid grid-cols-2 gap-y-1 text-sm">${[['Razón social', c.razonSocial], ['Nombre comercial', c.nombreComercial], ['Domicilio fiscal', c.domicilio], ['Correo de facturación', c.emailFacturacion], ['Teléfono', c.telefono], ['Sector', c.sector], ['WhatsApp', c.whatsappConsentimiento ? 'Con consentimiento' : 'Sin consentimiento'], ['Baja efectiva', c.fechaBajaEfectiva && fecha(c.fechaBajaEfectiva)]].map(([k, v]) => `<dt class="text-slate-500">${k}</dt><dd>${esc(v || '—')}</dd>`).join('')}</dl></div>
      <div class="card"><h2 class="font-bold mb-2">Saldo</h2><p class="text-3xl font-bold ${Number(c.deuda) > 0 ? 'text-red-700' : 'text-green-700'}">${eur(c.deuda, c.moneda)}</p><p class="text-sm text-slate-500">${facturasAbiertas.length} facturas emitidas · suscripción ${c.suscripcion ? badge(c.suscripcion.estado) : 'sin suscripción'}</p></div></div>`;
    else if (TAB === 'suscripcion') await panelSuscripcion(tab, c, ctx);
    else if (TAB === 'facturas') tab.innerHTML = `<div class="card overflow-x-auto">${(c.facturas || []).length ? `<table class="t"><thead><tr><th>Nº</th><th>Tipo</th><th>Estado</th><th>Entrega</th><th>Vence</th><th class="text-right">Total</th><th></th></tr></thead><tbody>${c.facturas.map((f) => `<tr class="row" data-f="${f.id}"><td>${esc(f.numero || 'Borrador')}</td><td>${esc(f.tipo)}</td><td>${badge(f.estadoDocumento)}</td><td>${badge(f.estadoEntrega)}</td><td>${fecha(f.fechaVencimiento)}</td><td class="text-right">${eur(f.total, f.moneda)}</td><td><a class="btn btn-s" href="#/facturas/${f.id}">Abrir</a></td></tr>`).join('')}</tbody></table>` : empty('Sin facturas', 'Este cliente aún no tiene facturas.')}</div>`;
    else if (TAB === 'incidencias') tab.innerHTML = `<div class="card">${(c.incidencias || []).length ? c.incidencias.map((i) => `<a class="flex justify-between py-2 border-b hover:bg-slate-50" href="#/incidencias/${i.id}"><span>${esc(i.titulo)}</span>${badge(i.estado)}</a>`).join('') : empty('Sin incidencias', '')}</div>`;
    else tab.innerHTML = `<div class="card">${(c.historial || []).length ? `<ol class="space-y-2 border-l-2 border-slate-200 ml-2">${c.historial.map((h) => `<li class="pl-3"><div class="text-xs text-slate-500">${fechaHora(h.fecha)} · ${esc(h.usuario || h.usuarioId)}</div><div class="text-sm"><b>${esc(h.accion)}</b> · ${esc(h.entidadAfectada)}</div></li>`).join('')}</ol>` : empty('Sin eventos', '')}</div>`;
  };
  on(el, 'click', '[data-tab]', (b) => { TAB = b.dataset.tab; el.querySelectorAll('[data-tab]').forEach((x) => { const a = x.dataset.tab === TAB; x.setAttribute('aria-selected', a); x.className = `px-3 py-2 text-sm font-semibold whitespace-nowrap ${a ? 'border-b-2 border-brand-600 text-brand-700' : 'text-slate-600'}`; }); pintarTab(); });
  on(el, 'click', '[data-fav]', async () => { await post(`/clientes/${id}/favorito`); ctx.recargar(); });
  on(el, 'click', '[data-nf]', () => sessionStorage.setItem('nfCliente', id));
  on(el, 'click', '[data-baja]', () => modal({ titulo: 'Solicitar baja', ok: 'Solicitar baja', peligro: true, cuerpo: `<p class="text-sm text-slate-600">La baja no borra datos ni deuda: el cliente pasa a «baja solicitada» y se sigue reclamando lo pendiente (RB-09).</p>${campo('fecha', 'Fecha efectiva', new Date().toISOString().slice(0, 10), { type: 'date' })}${campo('motivo', 'Motivo')}`, onOk: async (f) => { await post(`/clientes/${id}/baja`, { fechaEfectiva: f.fecha.value, motivo: f.motivo.value }); toast('Baja solicitada.'); ctx.recargar(); } }));
  on(el, 'click', '[data-react]', async () => { if (await confirmar('Reactivar cliente', '¿Reactivar este cliente y reanudar su facturación?')) { await post(`/clientes/${id}/reactivar`); toast('Cliente reactivado.'); ctx.recargar(); } });
  on(el, 'click', 'tr[data-f]', (t, e) => { if (!e.target.closest('a')) location.hash = '#/facturas/' + t.dataset.f; });
  await pintarTab();
}

async function panelSuscripcion(tab, c, ctx) {
  const s = c.suscripcion;
  if (s) {
    tab.innerHTML = `<div class="card space-y-3"><div class="flex items-center gap-2"><h2 class="font-bold">Suscripción</h2>${badge(s.estado)}</div>
      <dl class="grid grid-cols-2 md:grid-cols-4 gap-2 text-sm"><div><dt class="text-slate-500">Rango</dt><dd class="font-semibold">${esc(s.rango)}</dd></div><div><dt class="text-slate-500">Precio mensual</dt><dd class="font-semibold">${eur(s.precioMensual, c.moneda)}</dd></div><div><dt class="text-slate-500">Inicio</dt><dd>${fecha(s.fechaInicio)}</dd></div><div><dt class="text-slate-500">Descuento</dt><dd>${esc(s.descuentoPct)} %</dd></div></dl>
      ${s.estado === 'PAUSADA' ? `<p class="text-sm">Pausada desde ${fecha(s.pausaDesde)} · reanudación prevista ${fecha(s.reanudacionPrevista)} · ${esc(s.motivoPausa || '')}</p>` : ''}
      <div class="flex gap-2">${s.estado === 'ACTIVA' ? '<button class="btn" data-pausar>⏸ Pausar</button>' : ''}${s.estado === 'PAUSADA' ? '<button class="btn btn-p" data-reanudar>▶ Reanudar</button>' : ''}<a class="btn" href="#/revisiones">Revisión anual de tarifa</a></div></div>`;
    tab.querySelector('[data-pausar]')?.addEventListener('click', () => modal({ titulo: 'Pausar suscripción', ok: 'Pausar', cuerpo: `${campo('motivo', 'Motivo', '', { req: 1 })}${campo('desde', 'Desde', new Date().toISOString().slice(0, 10), { type: 'date' })}${campo('reanudacion', 'Reanudación prevista', '', { type: 'date' })}`, onOk: async (f) => { await post(`/suscripciones/${s.id}/pausar`, { motivo: f.motivo.value, desde: f.desde.value, reanudacion: f.reanudacion.value || null }); toast('Suscripción pausada.'); ctx.recargar(); } }));
    tab.querySelector('[data-reanudar]')?.addEventListener('click', async () => { await post(`/suscripciones/${s.id}/reanudar`); toast('Suscripción reanudada.'); ctx.recargar(); });
    return;
  }
  const t = await get('/tarifas');
  tab.innerHTML = `<form class="grid lg:grid-cols-2 gap-4" id="sf" novalidate><div class="card space-y-3"><h2 class="font-bold">Alta de suscripción</h2>
    ${selectHtml('rango', 'Rango y tarifa', Object.entries(t).map(([k, v]) => [k, `${k} · ${v.nombre} · ${eur(v.precio)}/mes`]))}${campo('fechaInicio', 'Fecha de alta', new Date().toISOString().slice(0, 10), { type: 'date' })}
    ${campo('descuentoPct', 'Descuento comercial (%)', '0', { type: 'number', attrs: 'min="0" max="100" step="0.5"' })}<label class="flex items-center gap-2 text-sm"><input type="checkbox" name="noCobrarProrrateo"> No cobrar el prorrateo del primer mes (excepción)</label>
    ${campo('motivo', 'Motivo de la excepción', '', { ph: 'Obligatorio si hay descuento o se condona' })}</div>
    <div class="card" aria-live="polite"><h2 class="font-bold mb-2">Vista previa (A-16, validada por el cliente)</h2><div id="prev">${loading()}</div><button class="btn btn-p mt-3 w-full justify-center" id="alta" disabled>Confirmar alta</button></div></form>`;
  const f = tab.querySelector('#sf'), prev = tab.querySelector('#prev'), alta = tab.querySelector('#alta');
  const cuerpo = () => { const d = leerForm(f); return { clienteId: c.id, fechaInicio: d.fechaInicio, rango: d.rango, descuentoPct: d.descuentoPct || '0', noCobrarProrrateo: !!d.noCobrarProrrateo, motivo: d.motivo }; };
  const recalcular = debounce(async () => {
    try {
      const p = await post('/suscripciones/previsualizar', cuerpo());
      prev.innerHTML = `<dl class="text-sm grid grid-cols-2 gap-y-1"><dt class="text-slate-500">Cálculo</dt><dd class="font-mono">${esc(p.formula)}</dd><dt class="text-slate-500">Primer periodo (base)</dt><dd class="font-semibold">${eur(p.importePrimerPeriodo, c.moneda)}</dd><dt class="text-slate-500">IVA (${esc(p.ivaPct)} %)</dt><dd>${eur(p.iva, c.moneda)}</dd><dt class="text-slate-500">Total primera factura</dt><dd class="font-bold">${eur(p.totalPrimerPeriodo, c.moneda)}</dd><dt class="text-slate-500">Mensualidad completa desde</dt><dd>${fecha(p.primeraMensualidadCompleta)} · ${eur(p.mensualidadCompleta, c.moneda)}</dd></dl>
        ${p.requiereAprobacion ? '<p class="mt-2 p-2 rounded bg-amber-50 border border-amber-300 text-sm">⏳ Requiere aprobación de un administrador: la suscripción quedará pendiente.</p>' : ''}
        ${p.clienteDatosFaltan?.length ? `<p class="mt-2 p-2 rounded bg-red-50 border border-red-300 text-sm">⚠ Faltan datos fiscales: ${esc(p.clienteDatosFaltan.join(', '))}. La factura inicial quedará en borrador.</p>` : ''}`;
      alta.disabled = false;
    } catch (e) { prev.innerHTML = `<p class="text-red-700 text-sm">${esc(e.message)}</p>`; alta.disabled = true; }
  });
  f.addEventListener('input', recalcular); f.addEventListener('change', recalcular); recalcular();
  f.addEventListener('submit', async (e) => { e.preventDefault(); alta.disabled = true; try { const r = await post('/suscripciones', cuerpo()); toast(r.mensaje || 'Suscripción creada.', r.suscripcion?.estado === 'ACTIVA' ? 'ok' : 'warn'); ctx.recargar(); } catch (er) { marcarErrores(f, er); toast(er.message, 'err'); alta.disabled = false; } });
}

// ============================================================ UI-07 Importar CSV
export async function importar(el) {
  const CAMPOS = [['nif', 'NIF'], ['razonSocial', 'Razón social'], ['nombreComercial', 'Nombre comercial'], ['pais', 'País'], ['domicilio', 'Domicilio fiscal'], ['emailFacturacion', 'Correo de facturación'], ['telefono', 'Teléfono'], ['sector', 'Sector']];
  el.innerHTML = cabecera('Importar clientes desde CSV', ['Operación', 'Clientes']) + `<div class="card space-y-3"><p class="text-sm text-slate-600">Sube un CSV en UTF-8 con cabecera. Verás una vista previa con errores y duplicados antes de importar; nada se guarda hasta confirmar y los duplicados nunca se fusionan solos (RB-15).</p>
    <input type="file" accept=".csv,text/csv" id="file" class="inp" aria-label="Fichero CSV"><div id="res"></div></div>`;
  let archivo = null, prev = null, mapeo = null;
  const res = el.querySelector('#res');
  const cargar = async () => {
    res.innerHTML = loading('Analizando…');
    const fd = new FormData(); fd.append('archivo', archivo); if (mapeo) fd.append('mapeo', JSON.stringify(mapeo));
    try { prev = await api('POST', '/clientes/importar/previsualizar', fd); mapeo = prev.mapeo; pintar(); } catch (e) { res.innerHTML = errorBox(e, false); }
  };
  const pintar = () => {
    const r = prev.resumen, ok = r.VALIDA + r.ADVERTENCIA;
    res.innerHTML = `<h2 class="font-bold">1. Mapeo de columnas</h2><div class="grid md:grid-cols-4 gap-2">${CAMPOS.map(([k, t]) => `<div><label class="lbl">${t}</label><select class="inp" data-map="${k}"><option value="">— no importar —</option>${prev.cabeceras.map((h, i) => `<option value="${i}" ${mapeo[k] === i ? 'selected' : ''}>${esc(h)}</option>`).join('')}</select></div>`).join('')}</div>
      <h2 class="font-bold mt-3">2. Vista previa</h2><p class="text-sm">${badge('VALIDA', `${r.VALIDA} válidas`)} ${badge('ADVERTENCIA', `${r.ADVERTENCIA} con advertencia`)} ${badge('DUPLICADO', `${r.DUPLICADO} duplicadas`)} ${badge('ERROR', `${r.ERROR} con error`)}</p>
      <div class="overflow-x-auto"><table class="t"><thead><tr><th>Fila</th><th>NIF</th><th>Razón social</th><th>Estado</th><th>Detalle</th></tr></thead><tbody>${prev.filas.map((f) => `<tr><td>${f.fila}</td><td>${esc(f.datos.nif)}</td><td>${esc(f.datos.razonSocial)}</td><td>${badge(f.estado)}</td><td class="text-xs">${esc((f.mensajes || []).join(' · '))}</td></tr>`).join('')}</tbody></table></div>
      <div class="flex justify-end gap-2 mt-3"><a class="btn" href="#/clientes">Cancelar</a><button class="btn btn-p" id="conf" ${ok ? '' : 'disabled'}>Importar ${ok} cliente(s) válidos</button></div>`;
    res.querySelectorAll('[data-map]').forEach((s) => s.addEventListener('change', () => { mapeo = { ...mapeo }; if (s.value === '') delete mapeo[s.dataset.map]; else mapeo[s.dataset.map] = Number(s.value); cargar(); }));
    res.querySelector('#conf').addEventListener('click', async (e) => { e.target.disabled = true; try { const x = await post('/clientes/importar/confirmar', { filas: prev.filas, soloValidas: true }); res.innerHTML = `<div class="p-4 rounded bg-green-50 border border-green-300"><p class="font-bold">✓ Importación terminada</p><p class="text-sm">${esc(JSON.stringify(x.resumen || x))}</p><a class="btn btn-p mt-2" href="#/clientes">Ver clientes</a></div>`; } catch (er) { toast(er.message, 'err'); e.target.disabled = false; } });
  };
  el.querySelector('#file').addEventListener('change', (e) => { archivo = e.target.files[0]; mapeo = null; if (archivo) cargar(); });
}

// ============================================================ UI-12 Notificaciones
let FN = 'todas';
export async function notificaciones(el, _p, ctx) {
  const r = await get('/notificaciones' + qs({ filtro: FN }));
  const tipos = { APROBACION: '✅', ENVIO_FALLIDO: '✉', VENCIDA: '⚠', RECORDATORIO: '⏰', COBRO: '💶' };
  el.innerHTML = cabecera('Notificaciones y alertas', ['Operación'], '<button class="btn" data-todas>Marcar todas como leídas</button>') +
    `<div class="flex flex-wrap gap-2 mb-3">${[['todas', 'Todas'], ['accion', 'Requieren acción'], ['sinleer', 'Sin leer']].map(([k, t]) => `<button class="btn btn-s ${FN === k ? 'btn-p' : ''}" data-f="${k}">${t}</button>`).join('')}</div>
    <div class="card divide-y">${r.items.length ? r.items.map((n) => `<div class="py-3 flex gap-3 items-start ${n.leida ? 'opacity-70' : ''}"><div class="text-xl" aria-hidden="true">${tipos[n.tipo] || '🔔'}</div><div class="flex-1"><div class="font-semibold">${esc(n.titulo)} ${n.requiereAccion && !n.resuelta ? badge('PENDIENTE', 'Requiere acción') : badge('OK', n.resuelta ? 'Resuelta' : 'Informativa')} ${n.leida ? '' : '<span class="badge b-info">● Nueva</span>'}</div><div class="text-sm text-slate-600">${esc(n.cuerpo)}</div><div class="text-xs text-slate-500">${fechaHora(n.creadaEn)}</div></div><div class="flex flex-col gap-1"><a class="btn btn-s" href="${destinoRuta([n.entidadTipo, n.entidadId])}" data-leer="${n.id}">Abrir</a>${n.leida ? '' : `<button class="btn btn-s" data-m="${n.id}/leida">Leída</button>`}${n.requiereAccion && !n.resuelta ? `<button class="btn btn-s" data-m="${n.id}/resuelta">Resuelta</button>` : ''}</div></div>`).join('') : empty('Sin notificaciones', 'No hay avisos con este filtro.')}</div>`;
  on(el, 'click', '[data-f]', (b) => { FN = b.dataset.f; ctx.recargar(); });
  on(el, 'click', '[data-m]', async (b) => { await post('/notificaciones/' + b.dataset.m); refrescarCampana(); ctx.recargar(); });
  on(el, 'click', '[data-leer]', (b) => { post(`/notificaciones/${b.dataset.leer}/leida`).then(refrescarCampana); });
  el.querySelector('[data-todas]').addEventListener('click', async () => { await post('/notificaciones/leer-todas'); refrescarCampana(); ctx.recargar(); });
}

// ============================================================ UI-13 Incidencias
let FI = '';
export async function incidencias(el, _p, ctx) {
  const lista = await get('/incidencias' + qs({ estado: FI }));
  el.innerHTML = cabecera('Incidencias de facturación', ['Operación'], '<button class="btn btn-p" data-nueva>+ Nueva incidencia</button>') +
    `<div class="mb-3 max-w-xs">${selectHtml('estado', 'Estado', [['', 'Todas'], ['ABIERTA', 'Abiertas'], ['CERRADA', 'Cerradas']], FI)}</div><div class="card overflow-x-auto">${lista.length ? `<table class="t"><thead><tr><th>Incidencia</th><th>Cliente</th><th>Factura</th><th>Estado</th><th>Creada</th></tr></thead><tbody>${lista.map((i) => `<tr class="row" data-i="${i.id}"><td><b>${esc(i.titulo)}</b></td><td>${esc(i.cliente)}</td><td>${esc(i.factura || '—')}</td><td>${badge(i.estado)}</td><td>${fechaHora(i.creadaEn)}</td></tr>`).join('')}</tbody></table>` : empty('Sin incidencias', 'No hay incidencias con este filtro.')}</div>`;
  el.querySelector('#f_estado').addEventListener('change', (e) => { FI = e.target.value; ctx.recargar(); });
  on(el, 'click', 'tr[data-i]', (t) => { location.hash = '#/incidencias/' + t.dataset.i; });
  el.querySelector('[data-nueva]').addEventListener('click', async () => {
    const cl = await get('/clientes');
    modal({ titulo: 'Nueva incidencia', ok: 'Crear', cuerpo: `${selectHtml('clienteId', 'Cliente', cl.items.map((c) => [c.id, c.razonSocial]))}${campo('titulo', 'Título', '', { req: 1 })}<div><label class="lbl" for="f_descripcion">Descripción</label><textarea class="inp" id="f_descripcion" name="descripcion" rows="3"></textarea></div>`,
      onOk: async (f) => { const r = await post('/incidencias', { clienteId: f.clienteId.value, titulo: f.titulo.value, descripcion: f.descripcion.value }); toast('Incidencia creada.'); location.hash = '#/incidencias/' + r.id; } });
  });
}
export async function incidenciaDetalle(el, [id], ctx) {
  const i = await get('/incidencias/' + id), adj = await get(`/adjuntos?entidadTipo=INCIDENCIA&entidadId=${id}`).catch(() => []);
  el.innerHTML = cabecera(i.titulo, ['Operación', 'Incidencias'], i.estado === 'ABIERTA' ? '<button class="btn btn-p" data-cerrar>Cerrar incidencia</button>' : '') + `<div class="grid lg:grid-cols-3 gap-4">
    <section class="card lg:col-span-2 space-y-3"><div>${badge(i.estado)} <a class="underline text-sm" href="#/clientes/${i.clienteId}">${esc(i.cliente)}</a> ${i.facturaId ? `· <a class="underline text-sm" href="#/facturas/${i.facturaId}">Ver factura</a>` : ''}</div><p>${esc(i.descripcion)}</p>${i.resolucion ? `<p class="p-2 bg-green-50 border border-green-300 rounded text-sm"><b>Resolución:</b> ${esc(i.resolucion)}</p>` : ''}
    <h2 class="font-bold">Comentarios</h2><div class="space-y-2">${(i.comentarios || []).map((c) => `<div class="p-2 rounded ${c.restringido ? 'bg-amber-50 border border-amber-300' : 'bg-slate-50'}"><div class="text-xs text-slate-500">${esc(c.autor)} · ${fechaHora(c.creadoEn)} ${c.restringido ? '· 🔒 restringido' : ''}</div><div class="text-sm whitespace-pre-wrap">${esc(c.texto).replace(/@([\w.]+)/g, '<b class="text-brand-700">@$1</b>')}</div></div>`).join('') || '<p class="text-sm text-slate-500">Aún no hay comentarios.</p>'}</div>
    <form id="cf" class="space-y-2"><textarea class="inp" name="texto" rows="2" placeholder="Escribe un comentario… usa @ana.operativa para mencionar" aria-label="Comentario"></textarea><div class="flex justify-between items-center"><label class="text-sm flex gap-1"><input type="checkbox" name="restringido"> Restringido (solo administradores y autor)</label><button class="btn btn-p btn-s">Comentar</button></div></form></section>
    <section class="card space-y-2"><h2 class="font-bold">Adjuntos</h2>${adj.length ? adj.map((a) => `<div class="flex justify-between text-sm"><span>📎 ${esc(a.nombre || a.nombreArchivo)}</span><button class="btn btn-s" data-d="${a.id}" data-n="${esc(a.nombre || a.nombreArchivo)}">Descargar</button></div>`).join('') : '<p class="text-sm text-slate-500">Sin adjuntos.</p>'}
    <input type="file" class="inp" id="up" aria-label="Subir adjunto"><p class="text-xs text-slate-500">PDF, imágenes, CSV, texto u Office · máx. 5 MB.</p></section></div>`;
  el.querySelector('#cf').addEventListener('submit', async (e) => { e.preventDefault(); const d = leerForm(e.target); if (!d.texto.trim()) return; try { await post('/comentarios', { entidadTipo: 'INCIDENCIA', entidadId: id, texto: d.texto, restringido: !!d.restringido }); ctx.recargar(); } catch (er) { toast(er.message, 'err'); } });
  el.querySelector('#up').addEventListener('change', async (e) => { const fd = new FormData(); fd.append('entidadTipo', 'INCIDENCIA'); fd.append('entidadId', id); fd.append('archivo', e.target.files[0]); try { await api('POST', '/adjuntos', fd); toast('Adjunto subido.'); ctx.recargar(); } catch (er) { toast(er.message, 'err'); e.target.value = ''; } });
  on(el, 'click', '[data-d]', (b) => descargar(`/adjuntos/${b.dataset.d}/descargar`, b.dataset.n).catch((e) => toast(e.message, 'err')));
  el.querySelector('[data-cerrar]')?.addEventListener('click', () => modal({ titulo: 'Cerrar incidencia', ok: 'Cerrar', cuerpo: campo('resolucion', 'Resolución', '', { req: 1 }), onOk: async (f) => { await post(`/incidencias/${id}/cerrar`, { resolucion: f.resolucion.value }); toast('Incidencia cerrada.'); ctx.recargar(); } }));
}

// ============================================================ UI-14 Revisión anual de tarifa
export async function revisiones(el, _p, ctx) {
  const r = await get('/revisiones');
  el.innerHTML = cabecera('Revisión anual de tarifa', ['Operación']) + `<div class="card overflow-x-auto mb-4"><h2 class="font-bold mb-2">Pendientes de revisar</h2>${r.pendientes.length ? `<table class="t"><thead><tr><th>Cliente</th><th>Rango actual</th><th>Precio</th><th>Desde</th><th></th></tr></thead><tbody>${r.pendientes.map((p) => `<tr><td>${esc(p.razonSocial)}</td><td>${esc(p.rango)}</td><td>${eur(p.precioMensual)}</td><td>${fecha(p.fechaInicio)}</td><td><button class="btn btn-s btn-p" data-r="${p.id}" data-n="${esc(p.razonSocial)}">Proponer revisión</button></td></tr>`).join('')}</tbody></table>` : empty('Todo revisado', 'No hay revisiones pendientes este año.')}</div>
    <div class="card overflow-x-auto"><h2 class="font-bold mb-2">Historial</h2>${(r.historial || []).length ? `<table class="t"><thead><tr><th>Cliente</th><th>Rango</th><th>Facturación</th><th>Fuente</th><th>Estado</th></tr></thead><tbody>${r.historial.map((h) => `<tr><td>${esc(h.cliente || h.clienteId)}</td><td>${esc(h.rangoAnterior || '')} → ${esc(h.rangoNuevo || '')}</td><td>${eur(h.facturacionAnual)}</td><td>${esc(h.fuente)}</td><td>${badge(h.estado || 'OK')}</td></tr>`).join('')}</tbody></table>` : '<p class="text-sm text-slate-500">Sin revisiones registradas.</p>'}</div>`;
  on(el, 'click', '[data-r]', (b) => modal({ titulo: 'Proponer revisión · ' + b.dataset.n, ok: 'Proponer', cuerpo: `<p class="text-sm text-slate-600">Indica el dato y su fuente. Si cambia el rango, se crea una solicitud de aprobación y el pasado no se toca.</p>${campo('fa', 'Facturación anual (€)', '', { type: 'number', req: 1, attrs: 'min="0"' })}${campo('fuente', 'Fuente del dato', '', { req: 1 })}${campo('fd', 'Fecha del dato', new Date().toISOString().slice(0, 10), { type: 'date' })}`,
    onOk: async (f) => { const x = await post('/revisiones', { clienteId: b.dataset.r, facturacionAnual: f.fa.value, fuente: f.fuente.value, fechaDato: f.fd.value }); toast(x.mensaje || 'Revisión registrada.'); ctx.recargar(); } }));
}
