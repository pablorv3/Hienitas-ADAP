// Administración y sistema: UI-15 asignaciones, UI-16 informes, UI-17 dashboard, UI-18 cierres, UI-19 auditoría, UI-20 plantillas, UI-21 usuarios, UI-22 configuración, UI-23 salud.
import { get, post, put, api, qs, esc, eur, fecha, fechaHora, badge, loading, empty, errorBox, toast, modal, confirmar, pedirMotivo, campo, selectHtml, leerForm, paginador, cabecera, rol, S, descargar, debounce } from './core.js';
const on = (el, ev, sel, fn) => el.addEventListener(ev, (e) => { const t = e.target.closest(sel); if (t && el.contains(t)) fn(t, e); });

// ============================================================ UI-15 Asignaciones
export async function asignaciones(el, _p, ctx) {
  const d = await get('/asignaciones'), us = d.usuarios.filter((u) => (u.rol || 'OPERATIVO') === 'OPERATIVO' && u.activo !== 0);
  el.innerHTML = cabecera('Asignación de clientes y acciones masivas', ['Administración']) + `<div class="grid lg:grid-cols-3 gap-4"><section class="card lg:col-span-2 overflow-x-auto"><table class="t"><thead><tr><th><input type="checkbox" id="all" aria-label="Seleccionar todos"></th><th>Cliente</th><th>Estado</th><th>Titular</th><th>Suplente</th></tr></thead><tbody>${d.clientes.map((c) => `<tr><td><input type="checkbox" data-c="${c.id}" aria-label="Seleccionar ${esc(c.razonSocial)}"></td><td>${esc(c.razonSocial)}</td><td>${badge(c.estado)}</td><td>${esc(c.titular || '—')}</td><td>${esc(c.suplente || '—')}</td></tr>`).join('')}</tbody></table></section>
    <section class="card space-y-3"><h2 class="font-bold">Acción sobre los seleccionados</h2><p class="text-sm" id="cnt">0 clientes seleccionados</p>
    ${selectHtml('titular', 'Nuevo titular', us.map((u) => [u.id, u.nombre]))}${selectHtml('suplente', 'Nuevo suplente', us.map((u) => [u.id, u.nombre]), us[1]?.id)}
    <button class="btn btn-p w-full justify-center" data-asignar>Reasignar</button><button class="btn w-full justify-center" data-suplentes>Activar al suplente (ausencia del titular)</button><div id="res" aria-live="polite"></div></section></div>`;
  const sel = () => [...el.querySelectorAll('[data-c]:checked')].map((x) => x.dataset.c);
  el.addEventListener('change', () => { el.querySelector('#cnt').textContent = `${sel().length} clientes seleccionados`; });
  el.querySelector('#all').addEventListener('change', (e) => { el.querySelectorAll('[data-c]').forEach((c) => { c.checked = e.target.checked; }); el.querySelector('#cnt').textContent = `${sel().length} clientes seleccionados`; });
  const mostrar = (r) => { const f = r.errores || []; el.querySelector('#res').innerHTML = `<div class="p-2 rounded border ${f.length ? 'bg-amber-50 border-amber-300' : 'bg-green-50 border-green-300'} text-sm">${badge(f.length ? 'ADVERTENCIA' : 'OK', f.length ? 'Resultado parcial' : 'Resultado correcto')} ${(r.correctos || []).length} de ${r.total} correctos${(r.correctos || []).length ? '<ul class="list-disc ml-5">' + r.correctos.map((x) => `<li>${esc(x.nombre)}</li>`).join('') + '</ul>' : ''}${f.length ? '<b>Con error:</b><ul class="list-disc ml-5">' + f.map((x) => `<li>${esc(x.nombre || x.id || '')}: ${esc(x.motivo || x.error || JSON.stringify(x))}</li>`).join('') + '</ul>' : ''}</div>`; };
  el.querySelector('[data-asignar]').addEventListener('click', async () => {
    const ids = sel(); if (!ids.length) return toast('Selecciona al menos un cliente.', 'warn');
    const t = el.querySelector('#f_titular').value, s = el.querySelector('#f_suplente').value;
    if (t === s) return toast('Titular y suplente deben ser personas distintas.', 'warn');
    if (!(await confirmar('Reasignar clientes', `Se reasignarán <b>${ids.length}</b> cliente(s). Cada uno se procesa por separado y queda auditado.`, 'Reasignar'))) return;
    try { mostrar(await post('/asignaciones/lote', { clienteIds: ids, titularId: t, suplenteId: s })); setTimeout(ctx.recargar, 2500); } catch (e) { toast(e.message, 'err'); }
  });
  el.querySelector('[data-suplentes]').addEventListener('click', async () => {
    const ids = sel(); if (!ids.length) return toast('Selecciona al menos un cliente.', 'warn');
    if (!(await confirmar('Activar suplentes', `El suplente pasará a titular de ${ids.length} cliente(s).`, 'Activar'))) return;
    try { mostrar(await post('/asignaciones/activar-suplentes', { clienteIds: ids })); setTimeout(ctx.recargar, 2500); } catch (e) { toast(e.message, 'err'); }
  });
}

// ============================================================ UI-16 Informes
export async function informes(el) {
  const et = await get('/etiquetas'), F = { desde: '', hasta: '', etiqueta: '' };
  el.innerHTML = cabecera('Informes y exportaciones', ['Administración'], '<button class="btn btn-p" data-csv>⬇ Descargar CSV</button>') + `<div class="card mb-3 grid md:grid-cols-4 gap-2 items-end">${campo('desde', 'Desde', '', { type: 'date' })}${campo('hasta', 'Hasta', '', { type: 'date' })}${selectHtml('etiqueta', 'Etiqueta', [['', 'Todas'], ...et.map((e) => [e.nombre, e.nombre])])}<button class="btn" data-ap>Aplicar filtros</button></div><div id="r"></div>`;
  const r = el.querySelector('#r'), leer = () => { F.desde = el.querySelector('#f_desde').value; F.hasta = el.querySelector('#f_hasta').value; F.etiqueta = el.querySelector('#f_etiqueta').value; };
  const pintar = async () => {
    r.innerHTML = loading(); leer();
    try {
      const m = await get('/informes/metricas' + qs(F));
      r.innerHTML = `<p class="text-xs text-slate-500 mb-2">Generado el ${fechaHora(new Date().toISOString())} · criterios: ${F.desde || 'inicio'} → ${F.hasta || 'hoy'}${F.etiqueta ? ' · etiqueta ' + esc(F.etiqueta) : ''}</p><div class="grid grid-cols-2 md:grid-cols-4 gap-2">${[['MRR', m.mrr], ['ARR', m.arr], ['Facturado', m.facturado], ['Cobrado', m.cobrado], ['Pendiente', m.pendiente], ['Impagado', m.impagado], ['Incobrable', m.incobrable]].map(([t, v]) => `<div class="card"><div class="text-xs text-slate-500">${t}</div><div class="text-xl font-bold">${eur(v)}</div></div>`).join('')}</div>
      <div class="card mt-3 overflow-x-auto"><h2 class="font-bold mb-2">Serie mensual</h2><table class="t"><thead><tr><th>Periodo</th><th class="text-right">Facturado</th><th class="text-right">Cobrado</th></tr></thead><tbody>${m.serie.map((s) => `<tr><td>${esc(s.periodo)}</td><td class="text-right">${eur(s.facturado)}</td><td class="text-right">${eur(s.cobrado)}</td></tr>`).join('')}</tbody></table></div>`;
    } catch (e) { r.innerHTML = errorBox(e); r.querySelector('[data-reintentar]')?.addEventListener('click', pintar); }
  };
  el.querySelector('[data-ap]').addEventListener('click', pintar);
  el.querySelector('[data-csv]').addEventListener('click', () => { leer(); descargar('/informes/csv' + qs(F), 'informe-turbine.csv').then(() => toast('Informe descargado.')).catch((e) => toast(e.message, 'err')); });
  await pintar();
}

// ============================================================ UI-17 Dashboard financiero
export async function dashboard(el) {
  const m = await get('/informes/metricas'); let sel = null;
  const K = [['mrr', 'MRR', 'Ingresos recurrentes mensuales: suma de las mensualidades de suscripciones activas.'], ['arr', 'ARR', 'MRR × 12.'], ['facturado', 'Facturado', 'Facturas emitidas (sin rectificativas) en el periodo.'], ['cobrado', 'Cobrado', 'Cobros conciliados.'], ['pendiente', 'Pendiente', 'Emitidas no vencidas con saldo.'], ['impagado', 'Impagado', 'Vencidas con saldo (excluye incobrables).'], ['incobrable', 'Incobrable', 'Facturas marcadas como incobrables con aprobación.']];
  const max = Math.max(1, ...m.serie.map((s) => Math.max(Number(s.facturado), Number(s.cobrado))));
  const pintar = () => {
    el.innerHTML = cabecera('Dashboard financiero', ['Administración']) + `<div class="grid grid-cols-2 md:grid-cols-4 gap-2">${K.map(([k, t]) => `<button class="card text-left hover:border-brand-600 ${sel === k ? 'ring-2 ring-brand-600' : ''}" data-k="${k}" aria-pressed="${sel === k}"><div class="text-xs text-slate-500">${t} ${m.detalle[k] ? '· ver detalle' : ''}</div><div class="text-2xl font-bold">${eur(m[k])}</div></button>`).join('')}</div>
      ${sel ? `<section class="card mt-3"><h2 class="font-bold">${esc(K.find((x) => x[0] === sel)[1])}: de dónde sale</h2><p class="text-sm text-slate-600 mb-2">${esc(K.find((x) => x[0] === sel)[2])}</p>${m.detalle[sel]?.length ? `<table class="t"><thead><tr><th>Factura</th><th>Cliente</th><th>Fecha</th><th class="text-right">Importe</th></tr></thead><tbody>${m.detalle[sel].map((x) => `<tr><td><a class="underline" href="#/facturas/${x.id}">${esc(x.factura)}</a></td><td>${esc(x.cliente)}</td><td>${fecha(x.fecha)}</td><td class="text-right">${eur(x.importe)}</td></tr>`).join('')}</tbody></table>` : '<p class="text-sm text-slate-500">MRR y ARR se calculan a partir de las suscripciones activas.</p>'}</section>` : ''}
      <section class="card mt-3"><h2 class="font-bold mb-3">Facturado vs cobrado por mes</h2><div class="flex items-end gap-3 h-48" role="img" aria-label="Gráfico de barras: facturado y cobrado por mes">${m.serie.map((s) => `<div class="flex-1 flex flex-col items-center justify-end h-full"><div class="flex items-end gap-1 h-full w-full justify-center"><div class="w-1/3 bg-blue-600 rounded-t" style="height:${(Number(s.facturado) / max) * 100}%" title="Facturado ${eur(s.facturado)}"></div><div class="w-1/3 bg-emerald-600 rounded-t" style="height:${(Number(s.cobrado) / max) * 100}%" title="Cobrado ${eur(s.cobrado)}"></div></div><div class="text-[10px] mt-1">${esc(s.periodo.slice(2))}</div></div>`).join('')}</div><p class="text-xs mt-2"><span class="inline-block w-3 h-3 bg-blue-600 align-middle"></span> Facturado &nbsp; <span class="inline-block w-3 h-3 bg-emerald-600 align-middle"></span> Cobrado — los valores exactos se ven en la tabla de Informes.</p></section>`;
    on(el, 'click', '[data-k]', (b) => { sel = sel === b.dataset.k ? null : b.dataset.k; pintar(); });
  };
  pintar();
}

// ============================================================ UI-18 Cierre de periodos
export async function cierres(el, _p, ctx) {
  const lista = await get('/cierres'), y = new Date().getFullYear();
  const qs_ = []; for (let a = y; a >= y - 1; a--) for (let q = 4; q >= 1; q--) qs_.push(`${a}-Q${q}`);
  let per = qs_.find((p) => !lista.some((c) => c.periodo === p && c.estado === 'CERRADO')) || qs_[0], comp = null;
  const cargar = async () => { comp = await get(`/cierres/${per}/comprobaciones`); pintar(); };
  const pintar = () => {
    const cerrado = lista.find((c) => c.periodo === per && c.estado === 'CERRADO');
    el.innerHTML = cabecera('Cierre de periodos', ['Administración']) + `<div class="grid lg:grid-cols-2 gap-4"><section class="card space-y-3"><h2 class="font-bold">Cerrar un trimestre</h2>${selectHtml('per', 'Periodo', qs_.map((p) => [p, p + (lista.some((c) => c.periodo === p && c.estado === 'CERRADO') ? ' (cerrado)' : '')]), per)}
      ${comp ? `<ul class="text-sm space-y-1">${[['Borradores pendientes', comp.borradoresPendientes], ['Cobros con discrepancia', comp.cobrosConDiscrepancia], ['Aprobaciones pendientes', comp.aprobacionesPendientes]].map(([t, v]) => `<li>${v === 0 ? badge('OK', 'Correcto') : badge('REVISAR', 'Pendiente')} ${t}: <b>${v}</b></li>`).join('')}<li class="text-slate-500">Facturas emitidas en el periodo: ${comp.facturasEmitidas} (${fecha(comp.desde)} – ${fecha(comp.hasta)})</li></ul>` : loading()}
      ${cerrado ? '<p class="p-2 rounded bg-slate-100 text-sm">🔒 Este periodo ya está cerrado.</p>' : `<button class="btn btn-p" data-cerrar ${comp?.puedeCerrar ? '' : 'disabled'}>🔒 Cerrar periodo</button>${comp && !comp.puedeCerrar ? '<p class="text-xs text-red-700">Resuelve los pendientes para poder cerrar.</p>' : ''}`}</section>
      <section class="card"><h2 class="font-bold mb-2">Historial</h2>${lista.length ? lista.map((c) => `<div class="py-2 border-b text-sm flex justify-between"><div><b>${esc(c.periodo)}</b> ${badge(c.estado === 'CERRADO' ? 'OK' : 'REVISAR', c.estado === 'CERRADO' ? '🔒 Cerrado' : 'Reabierto')}<div class="text-xs text-slate-500">Cerrado por ${esc(c.cerradoPor || '—')} ${fechaHora(c.cerradoEn)}${c.reabiertoPor ? ` · reabierto por ${esc(c.reabiertoPor)}: ${esc(c.motivoReapertura)}` : ''}</div></div>${c.estado === 'CERRADO' && rol() === 'SUPERADMIN' ? `<button class="btn btn-s" data-reabrir="${c.periodo}">Reabrir</button>` : ''}</div>`).join('') : '<p class="text-sm text-slate-500">Aún no se ha cerrado ningún periodo.</p>'}${rol() !== 'SUPERADMIN' ? '<p class="text-xs text-slate-500 mt-2">Solo el superadministrador puede reabrir un periodo, con motivo y de forma auditada.</p>' : ''}</section></div>`;
    el.querySelector('#f_per').addEventListener('change', (e) => { per = e.target.value; comp = null; pintar(); cargar(); });
    el.querySelector('[data-cerrar]')?.addEventListener('click', async () => {
      if (await confirmar('Cerrar periodo ' + per, `Al cerrar <b>${per}</b> no se podrán crear, editar ni cobrar facturas de ese periodo sin reabrirlo. Esta acción queda auditada.`, 'Cerrar periodo', true)) {
        try { await post(`/cierres/${per}/cerrar`); toast('Periodo cerrado.'); ctx.recargar(); } catch (e) { toast(e.message, 'err'); }
      }
    });
    on(el, 'click', '[data-reabrir]', (b) => pedirMotivo('Reabrir periodo ' + b.dataset.reabrir, 'Procedimiento excepcional: queda auditado.', async (m) => { await post(`/cierres/${b.dataset.reabrir}/reabrir`, { motivo: m }); toast('Periodo reabierto.', 'warn'); ctx.recargar(); }, 'Reabrir'));
  };
  pintar(); await cargar();
}

// ============================================================ UI-19 Auditoría
const FAU = { q: '', entidad: '', accion: '', desde: '', hasta: '', pagina: 1 };
export async function auditoria(el) {
  const pintar = async () => {
    const l = el.querySelector('#lista'); l.innerHTML = loading();
    try {
      const r = await get('/auditoria' + qs(FAU));
      const diff = (a, n) => { const keys = [...new Set([...Object.keys(a || {}), ...Object.keys(n || {})])]; return keys.length ? `<table class="t text-xs"><thead><tr><th>Campo</th><th>Antes</th><th>Después</th></tr></thead><tbody>${keys.map((k) => { const x = a?.[k], y = n?.[k], ch = JSON.stringify(x) !== JSON.stringify(y); return `<tr class="${ch ? 'bg-amber-50' : ''}"><td>${esc(k)}${ch ? ' ✎' : ''}</td><td>${esc(x === undefined ? '—' : JSON.stringify(x))}</td><td>${esc(y === undefined ? '—' : JSON.stringify(y))}</td></tr>`; }).join('')}</tbody></table>` : '<p class="text-xs text-slate-500">Sin valores asociados.</p>'; };
      l.innerHTML = r.items.length ? `<table class="t"><thead><tr><th>Fecha</th><th>Usuario</th><th>Entidad</th><th>Acción</th><th></th></tr></thead><tbody>${r.items.map((a, i) => `<tr><td class="whitespace-nowrap">${fechaHora(a.fecha)}</td><td>${esc(a.usuario)}</td><td>${esc(a.entidadAfectada)}</td><td><b>${esc(a.accion)}</b></td><td><details><summary class="cursor-pointer text-brand-700">Ver cambio</summary>${diff(a.valoresAnteriores, a.valoresNuevos)}<div class="text-[11px] text-slate-500 mt-1">ID ${esc(a.entidadId)}</div></details></td></tr>`).join('')}</tbody></table>${paginador(r.total, r.pagina, r.tam)}` : empty('Sin registros', 'Ningún evento coincide con los filtros.');
    } catch (e) { l.innerHTML = errorBox(e); l.querySelector('[data-reintentar]')?.addEventListener('click', pintar); }
  };
  el.innerHTML = cabecera('Auditoría', ['Administración']) + `<p class="text-sm text-slate-600 mb-2">Registro de solo lectura: no se puede modificar ni borrar (AD-09; lo garantiza la base de datos).</p><div class="card mb-3 grid md:grid-cols-5 gap-2 items-end">${campo('q', 'Buscar', FAU.q)}${selectHtml('entidad', 'Entidad', [['', 'Todas'], ...['CLIENTE', 'FACTURA', 'COBRO', 'SUSCRIPCION', 'SOLICITUD_APROBACION', 'USUARIO', 'PERIODO_CIERRE', 'CONFIGURACION', 'INCIDENCIA'].map((x) => [x, x])], FAU.entidad)}${campo('accion', 'Acción', FAU.accion)}${campo('desde', 'Desde', FAU.desde, { type: 'date' })}${campo('hasta', 'Hasta', FAU.hasta, { type: 'date' })}</div><div class="card overflow-x-auto" id="lista"></div>`;
  ['q', 'entidad', 'accion', 'desde', 'hasta'].forEach((k) => el.querySelector('#f_' + k).addEventListener('input', debounce((e) => { FAU[k] = e.target.value; FAU.pagina = 1; pintar(); })));
  on(el, 'click', '[data-pag]', (b) => { FAU.pagina = Number(b.dataset.pag); pintar(); });
  await pintar();
}

// ============================================================ UI-20 Plantillas
export async function plantillas(el, _p, ctx) {
  const d = await get('/plantillas');
  el.innerHTML = cabecera('Plantillas de correo y documento', ['Administración']) + `<div class="space-y-3">${d.plantillas.map((p) => `<article class="card"><div class="flex justify-between flex-wrap gap-2"><div><b>${esc(p.codigo)}</b> · ${esc(p.canal)} · ${esc(p.idioma)} ${badge(p.activa ? 'OK' : 'REVISAR', 'v' + p.version + (p.activa ? ' activa' : ' anterior'))}</div>${p.activa ? `<button class="btn btn-s" data-e="${p.id}">✎ Nueva versión</button>` : ''}</div>${p.asunto ? `<div class="text-sm mt-1"><b>Asunto:</b> ${esc(p.asunto)}</div>` : ''}<pre class="text-xs bg-slate-50 rounded p-2 mt-1 whitespace-pre-wrap">${esc(p.cuerpo)}</pre></article>`).join('')}</div>`;
  on(el, 'click', '[data-e]', (b) => {
    const p = d.plantillas.find((x) => x.id === b.dataset.e);
    modal({ titulo: `Nueva versión · ${p.codigo} (${p.canal})`, ancho: 'max-w-2xl', ok: 'Publicar versión', cuerpo: `<p class="text-xs text-slate-500">Variables permitidas: ${(d.variables || []).map((v) => `<code>{{${esc(v)}}}</code>`).join(' ')}. Lo ya enviado no cambia.</p>${p.canal === 'CORREO' ? campo('asunto', 'Asunto', p.asunto || '') : ''}<div><label class="lbl" for="f_cuerpo">Cuerpo</label><textarea class="inp" id="f_cuerpo" name="cuerpo" rows="6">${esc(p.cuerpo)}</textarea></div><button type="button" class="btn btn-s" id="vp">👁 Vista previa con datos de ejemplo</button><pre class="text-xs bg-slate-50 rounded p-2 whitespace-pre-wrap" id="vpr"></pre>`,
      onOk: async (f) => { await post('/plantillas', { codigo: p.codigo, canal: p.canal, asunto: f.asunto?.value, cuerpo: f.cuerpo.value, idioma: p.idioma }); toast('Nueva versión publicada.'); ctx.recargar(); } });
    document.getElementById('vp').addEventListener('click', async () => { try { const f = document.querySelector('#modal-root form'); const r = await post('/plantillas/vista-previa', { asunto: f.asunto?.value || '', cuerpo: f.cuerpo.value }); document.getElementById('vpr').textContent = (r.asunto ? r.asunto + '\n\n' : '') + r.cuerpo; } catch (e) { document.getElementById('vpr').textContent = '⚠ ' + e.message; } });
  });
}

// ============================================================ UI-21 Usuarios y roles
export async function usuarios(el, _p, ctx) {
  const l = await get('/usuarios');
  el.innerHTML = cabecera('Usuarios y roles', ['Administración'], '<button class="btn btn-p" data-n>+ Nuevo usuario</button>') + `<div class="card overflow-x-auto"><table class="t"><thead><tr><th>Nombre</th><th>Correo</th><th>Rol</th><th>Clientes</th><th>Estado</th><th></th></tr></thead><tbody>${l.map((u) => `<tr><td>${esc(u.nombre)}</td><td>${esc(u.email)}</td><td>${badge(u.rol)}</td><td>${u.clientes}</td><td>${u.activo ? badge('ACTIVO') : badge('INACTIVO')}${u.bloqueadoHasta ? ' ' + badge('ERROR', 'Bloqueado') : ''}</td><td><button class="btn btn-s" data-e="${u.id}">Editar</button></td></tr>`).join('')}</tbody></table></div>`;
  const form = (u) => `${campo('nombre', 'Nombre', u?.nombre, { req: 1 })}${u ? '' : campo('email', 'Correo corporativo (@turbine.com)', '', { type: 'email', req: 1 })}${selectHtml('rol', 'Rol', [['OPERATIVO', 'Operativo'], ['ADMIN', 'Administrador'], ['SUPERADMIN', 'Superadministrador']], u?.rol)}${u ? `<label class="flex gap-2 text-sm"><input type="checkbox" name="activo" ${u.activo ? 'checked' : ''}> Cuenta activa</label>` : campo('password', 'Contraseña inicial (mín. 8)', '', { type: 'password', req: 1 })}`;
  el.querySelector('[data-n]').addEventListener('click', () => modal({ titulo: 'Nuevo usuario', ok: 'Crear', cuerpo: form(null), onOk: async (f) => { await post('/usuarios', leerForm(f)); toast('Usuario creado.'); ctx.recargar(); } }));
  on(el, 'click', '[data-e]', (b) => { const u = l.find((x) => x.id === b.dataset.e); modal({ titulo: 'Editar usuario', ok: 'Guardar', cuerpo: form(u) + (u.clientes ? `<p class="text-xs text-amber-700">Tiene ${u.clientes} clientes: antes de desactivarlo reasígnalos en <a class="underline" href="#/asignaciones">Asignaciones</a>.</p>` : ''), onOk: async (f) => { const d = leerForm(f); await put('/usuarios/' + u.id, { nombre: d.nombre, rol: d.rol, activo: !!d.activo }); toast('Usuario actualizado.'); ctx.recargar(); } }); });
}

// ============================================================ UI-22 Configuración
export async function configuracion(el, _p, ctx) {
  const c = await get('/configuracion'), t = c.tarifas || await get('/tarifas');
  el.innerHTML = cabecera('Configuración del sistema', ['Administración']) + `<form class="space-y-4" id="f" novalidate><section class="card"><h2 class="font-bold mb-2">Parámetros</h2><div class="grid md:grid-cols-2 gap-3">${c.parametros.map((p) => campo(p.clave, p.etiqueta, p.valor)).join('')}</div></section>
    <section class="card"><h2 class="font-bold mb-1">Tabla de tarifas</h2><p class="text-xs text-slate-500 mb-2">Los cambios afectan a nuevas suscripciones y revisiones; el pasado no se recalcula.</p><div class="grid md:grid-cols-3 gap-3">${Object.entries(t).map(([k, v]) => `<div class="border rounded p-2"><b>${k}</b><div class="text-xs text-slate-500">${esc(v.nombre)}</div>${campo('t_' + k, 'Precio mensual (€)', v.precio, { type: 'number', attrs: 'step="0.01" min="0"' })}</div>`).join('')}</div></section><div class="flex justify-end"><button class="btn btn-p">Guardar cambios</button></div></form>`;
  el.querySelector('#f').addEventListener('submit', async (e) => {
    e.preventDefault(); const d = leerForm(e.target), cambios = {}, tarifas = JSON.parse(JSON.stringify(t));
    c.parametros.forEach((p) => { if (String(d[p.clave]) !== String(p.valor)) cambios[p.clave] = d[p.clave]; });
    Object.keys(tarifas).forEach((k) => { tarifas[k].precio = d['t_' + k]; });
    try { await put('/configuracion', { parametros: cambios, tarifas }); toast(Object.keys(cambios).length ? 'Configuración guardada y auditada.' : 'Tarifas guardadas.'); ctx.recargar(); }
    catch (er) { Object.entries(er.datos.campos || {}).forEach(([k, m]) => { const s = el.querySelector(`[data-err="${k}"]`); if (s) s.textContent = m; }); toast(er.message, 'err'); }
  });
}

// ============================================================ UI-23 Salud del sistema (+ simulador / monitor de API)
export async function salud(el, _p, ctx) {
  const s = await get('/salud');
  el.innerHTML = cabecera('Salud del sistema', ['Sistema'], '<button class="btn" data-p="FACTURACION_MENSUAL">▶ Barrido de facturación mensual</button><button class="btn" data-p="RECORDATORIOS">▶ Barrido de recordatorios</button>') + `<p class="text-xs text-slate-500 mb-2">Generado ${fechaHora(s.generado)}</p>
    <div class="grid lg:grid-cols-2 gap-4"><section class="card"><h2 class="font-bold mb-2">Comprobaciones de coherencia</h2>${s.comprobaciones.map((c) => `<div class="flex justify-between py-1 border-b text-sm"><span>${esc(c.nombre)}</span><span>${c.valor} ${badge(c.estado)}</span></div>`).join('')}</section>
    <section class="card"><h2 class="font-bold mb-2">Integraciones simuladas</h2>${s.integraciones.map((i) => `<div class="py-1 border-b text-sm"><b>${esc(i.nombre)}</b> ${badge('OK', i.estado)}<div class="text-xs text-slate-500">${esc(i.detalle)}</div></div>`).join('')}</section>
    <section class="card overflow-x-auto"><h2 class="font-bold mb-2">Trabajos automáticos</h2>${s.procesos.length ? `<table class="t"><thead><tr><th>Proceso</th><th>Estado</th><th>Inicio</th><th>Detalle</th></tr></thead><tbody>${s.procesos.map((p) => `<tr><td>${esc(p.proceso)}</td><td>${badge(p.estado)}</td><td>${fechaHora(p.inicio)}</td><td class="text-xs">${esc(p.detalle)}</td></tr>`).join('')}</tbody></table>` : '<p class="text-sm text-slate-500">Aún no se ha ejecutado ningún trabajo.</p>'}</section>
    <section class="card"><h2 class="font-bold mb-2">API de consulta de deuda (UC-30)</h2><form id="api" class="flex flex-wrap gap-2 items-end">${campo('nif', 'NIF', 'B12345678', { cls: 'w-40' })}${campo('key', 'X-API-Key', 'demo-api-key', { cls: 'w-44' })}<button class="btn btn-p">Consultar</button></form><pre class="text-xs bg-slate-50 rounded p-2 mt-2 overflow-auto max-h-40" id="apir">Sin consultas.</pre>
    <h3 class="font-semibold mt-2 text-sm">Últimas llamadas</h3>${s.api.length ? s.api.map((a) => `<div class="text-xs py-0.5">${fechaHora(a.fecha)} · ${esc(a.ruta)} · ${a.estado}</div>`).join('') : '<p class="text-xs text-slate-500">Sin llamadas registradas.</p>'}</section></div>`;
  on(el, 'click', '[data-p]', async (b) => { b.disabled = true; try { const r = await post('/procesos/' + b.dataset.p.toLowerCase()); toast(r.emitidas ? `Barrido ${r.periodo}: ${r.emitidas.length} emitidas, ${r.borradores.length} en borrador, ${r.omitidas.length} omitidas.` : `Recordatorios: ${(r.enviados || []).length} enviados, ${(r.pausados || []).length} pausados.`); ctx.recargar(); } catch (e) { toast(e.message, 'err'); b.disabled = false; } });
  el.querySelector('#api').addEventListener('submit', async (e) => { e.preventDefault(); const d = leerForm(e.target); const r = await fetch('/api/externa/deuda/' + encodeURIComponent(d.nif), { headers: { 'X-API-Key': d.key } }); el.querySelector('#apir').textContent = `HTTP ${r.status}\n` + JSON.stringify(await r.json(), null, 2); });
}
