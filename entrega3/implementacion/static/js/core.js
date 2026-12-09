// Núcleo del cliente: estado de sesión, llamadas a la API y utilidades de interfaz.
export const S = { token: sessionStorage.getItem('tk'), user: JSON.parse(sessionStorage.getItem('us') || 'null'), onExpired: null };
export function setSesion(token, user) {
  S.token = token; S.user = user;
  if (token) { sessionStorage.setItem('tk', token); sessionStorage.setItem('us', JSON.stringify(user)); }
  else { sessionStorage.removeItem('tk'); sessionStorage.removeItem('us'); }
}
export class ApiError extends Error { constructor(status, msg, datos) { super(msg); this.status = status; this.datos = datos || {}; } }

export async function api(method, path, body, { raw = false } = {}) {
  const h = {};
  if (S.token) h.Authorization = 'Bearer ' + S.token;
  let b;
  if (body instanceof FormData) b = body;
  else if (body !== undefined) { h['Content-Type'] = 'application/json'; b = JSON.stringify(body); }
  let r;
  try { r = await fetch('/api' + path, { method, headers: h, body: b }); }
  catch { throw new ApiError(0, 'No se puede conectar con el servidor. Inténtalo de nuevo en unos segundos.'); }
  if (!r.ok) {
    let j = {}; try { j = await r.json(); } catch { /* sin cuerpo */ }
    let msg = j.error || 'Se ha producido un error. Si persiste, avisa a un administrador.';
    if (Array.isArray(j.detail)) msg = 'Datos no válidos: revisa el formulario.';
    const e = new ApiError(r.status, msg, j.datos);
    if (r.status === 401 && S.token && S.onExpired) S.onExpired(e);
    throw e;
  }
  return raw ? r : r.json();
}
export const get = (p) => api('GET', p), post = (p, b = {}) => api('POST', p, b), put = (p, b) => api('PUT', p, b), del = (p) => api('DELETE', p);
export const qs = (o) => { const u = new URLSearchParams(); Object.entries(o).forEach(([k, v]) => { if (v !== undefined && v !== null && v !== '' && v !== false) u.set(k, v); }); const s = u.toString(); return s ? '?' + s : ''; };

// ---------- formato
export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const eur = (n, mon = 'EUR') => n === null || n === undefined || n === '' ? '—' : new Intl.NumberFormat('es-ES', { style: 'currency', currency: mon }).format(Number(n));
export const fecha = (s) => s ? new Date(s.length === 10 ? s + 'T00:00:00' : s).toLocaleDateString('es-ES') : '—';
export const fechaHora = (s) => s ? new Date(s).toLocaleString('es-ES') : '—';

const BADGES = {
  // documento
  BORRADOR: ['✎', 'Borrador', 'b-mute'], PENDIENTE_APROBACION: ['⏳', 'Pendiente de aprobación', 'b-warn'], LISTA_EMITIR: ['➜', 'Lista para emitir', 'b-info'],
  EMITIDA: ['✓', 'Emitida', 'b-ok'], RECTIFICADA: ['↺', 'Rectificada', 'b-mute'], ANULADA: ['✕', 'Anulada', 'b-err'],
  // cobro / conciliación
  PENDIENTE: ['⏳', 'Pendiente', 'b-warn'], PARCIAL: ['◐', 'Cobro parcial', 'b-warn'], COBRADA: ['✓', 'Cobrada', 'b-ok'], VENCIDA: ['⚠', 'Vencida', 'b-err'], IMPAGADA: ['⚠', 'Impagada', 'b-err'],
  CONCILIADO: ['✓', 'Conciliado', 'b-ok'], POR_CONCILIAR: ['⚠', 'Por conciliar', 'b-warn'], REVERTIDO: ['↺', 'Revertido', 'b-mute'],
  // entrega
  NO_ENVIADA: ['○', 'No enviada', 'b-mute'], ENVIADA: ['✓', 'Enviada', 'b-ok'], FALLIDA: ['✕', 'Entrega fallida', 'b-err'],
  // cliente / suscripción
  ACTIVO: ['✓', 'Activo', 'b-ok'], PAUSADO: ['⏸', 'Pausado', 'b-warn'], BAJA_SOLICITADA: ['⚠', 'Baja solicitada', 'b-warn'], INACTIVO: ['✕', 'Inactivo', 'b-mute'],
  ACTIVA: ['✓', 'Activa', 'b-ok'], PAUSADA: ['⏸', 'Pausada', 'b-warn'], TERMINADA: ['■', 'Terminada', 'b-mute'], PENDIENTE_ACTIVACION: ['⏳', 'Pendiente de activación', 'b-warn'],
  // aprobaciones / incidencias
  APROBADA: ['✓', 'Aprobada', 'b-ok'], RECHAZADA: ['✕', 'Rechazada', 'b-err'], ABIERTA: ['●', 'Abierta', 'b-warn'], CERRADA: ['✓', 'Cerrada', 'b-ok'],
  OK: ['✓', 'Correcto', 'b-ok'], REVISAR: ['⚠', 'Revisar', 'b-warn'], ERROR: ['✕', 'Error', 'b-err'],
  VALIDA: ['✓', 'Válida', 'b-ok'], ADVERTENCIA: ['⚠', 'Advertencia', 'b-warn'], DUPLICADO: ['⧉', 'Duplicado', 'b-err'],
  OPERATIVO: ['👤', 'Operativo', 'b-info'], ADMIN: ['🛡', 'Administrador', 'b-info'], SUPERADMIN: ['★', 'Superadministrador', 'b-info'],
};
export const badge = (k, extra) => { const b = BADGES[k] || ['•', String(k ?? '—').replaceAll('_', ' '), 'b-mute']; return `<span class="badge ${b[2]}"><span aria-hidden="true">${b[0]}</span>${esc(extra || b[1])}</span>`; };

// ---------- bloques de interfaz
export const loading = (t = 'Cargando…') => `<div class="flex items-center gap-2 p-6 text-slate-500" role="status"><span class="spin"></span>${esc(t)}</div>`;
export const empty = (t, sub = '', accion = '') => `<div class="text-center p-8 text-slate-500"><div class="text-3xl" aria-hidden="true">🗂</div><p class="font-semibold mt-2">${esc(t)}</p><p class="text-sm">${esc(sub)}</p>${accion}</div>`;
export const errorBox = (e, reintentar = true) => `<div class="card border-red-300 bg-red-50 text-red-900" role="alert"><p class="font-semibold">⚠ ${esc(e.message || e)}</p>${e.status === 403 ? '<p class="text-sm mt-1">No tienes acceso a este elemento.</p><a class="btn mt-3" href="#/trabajo">Volver a Trabajo diario</a>' : reintentar ? '<button class="btn mt-3" data-reintentar>↻ Reintentar</button>' : ''}</div>`;
export function toast(msg, tipo = 'ok') {
  const d = document.createElement('div');
  d.className = `px-4 py-2 rounded-lg shadow text-sm font-medium max-w-sm ${tipo === 'ok' ? 'bg-green-700 text-white' : tipo === 'warn' ? 'bg-amber-600 text-white' : 'bg-red-700 text-white'}`;
  d.textContent = (tipo === 'ok' ? '✓ ' : tipo === 'warn' ? '⚠ ' : '✕ ') + msg;
  document.getElementById('toasts').appendChild(d); setTimeout(() => d.remove(), 5000);
}
export const campo = (n, l, v = '', o = {}) => `<div class="${o.cls || ''}"><label class="lbl" for="f_${n}">${esc(l)}${o.req ? ' *' : ''}</label><input class="inp" id="f_${n}" name="${n}" type="${o.type || 'text'}" value="${esc(v)}" ${o.ph ? `placeholder="${esc(o.ph)}"` : ''} ${o.attrs || ''}><div class="err" data-err="${n}"></div></div>`;
export const selectHtml = (n, l, opts, v = '', o = {}) => `<div class="${o.cls || ''}"><label class="lbl" for="f_${n}">${esc(l)}</label><select class="inp" id="f_${n}" name="${n}">${opts.map(([val, t]) => `<option value="${esc(val)}" ${String(val) === String(v) ? 'selected' : ''}>${esc(t)}</option>`).join('')}</select><div class="err" data-err="${n}"></div></div>`;
export function leerForm(f) { const o = {}; new FormData(f).forEach((v, k) => { o[k] = v; }); f.querySelectorAll('input[type=checkbox]').forEach((c) => { o[c.name] = c.checked; }); return o; }
export function marcarErrores(root, e) {
  root.querySelectorAll('[data-err]').forEach((x) => { x.textContent = ''; }); root.querySelectorAll('.bad').forEach((x) => x.classList.remove('bad'));
  const c = (e.datos && e.datos.campos) || {};
  Object.entries(c).forEach(([k, m]) => { const s = root.querySelector(`[data-err="${k}"]`); if (s) s.textContent = m; const i = root.querySelector(`[name="${k}"]`); if (i) i.classList.add('bad'); });
}

// Modal accesible: devuelve una promesa con true/false. onOk(root) puede lanzar ApiError (se muestra dentro) o devolver false para no cerrar.
export function modal({ titulo, cuerpo, ok = 'Aceptar', cancelar = 'Cancelar', peligro = false, onOk, ancho = 'max-w-lg', sinBotones = false }) {
  return new Promise((resolve) => {
    const root = document.getElementById('modal-root'), prev = document.activeElement;
    root.innerHTML = `<div class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center p-3" data-fondo>
      <div class="bg-white rounded-xl shadow-xl w-full ${ancho} max-h-[92vh] overflow-auto" role="dialog" aria-modal="true" aria-labelledby="m_t">
        <div class="flex justify-between items-center border-b p-4"><h2 id="m_t" class="font-bold text-lg">${esc(titulo)}</h2><button class="btn btn-s" data-x aria-label="Cerrar">✕</button></div>
        <form class="p-4 space-y-3" novalidate><div data-cuerpo>${cuerpo}</div><div class="text-red-700 text-sm" role="alert" data-aviso></div>
        ${sinBotones ? '' : `<div class="flex justify-end gap-2 pt-2"><button type="button" class="btn" data-x>${esc(cancelar)}</button><button class="btn ${peligro ? 'btn-d' : 'btn-p'}" data-ok>${esc(ok)}</button></div>`}</form></div></div>`;
    const cerrar = (v) => { root.innerHTML = ''; prev?.focus?.(); resolve(v); };
    root.querySelectorAll('[data-x]').forEach((b) => b.addEventListener('click', () => cerrar(false)));
    root.querySelector('[data-fondo]').addEventListener('click', (e) => { if (e.target.dataset.fondo !== undefined) cerrar(false); });
    root.addEventListener('keydown', (e) => { if (e.key === 'Escape') cerrar(false); });
    const f = root.querySelector('form');
    f.addEventListener('submit', async (e) => {
      e.preventDefault(); const b = root.querySelector('[data-ok]'); if (b) b.disabled = true;
      try { const r = onOk ? await onOk(f) : true; if (r !== false) cerrar(true); }
      catch (er) { marcarErrores(f, er); root.querySelector('[data-aviso]').textContent = er.message; }
      finally { if (b) b.disabled = false; }
    });
    (f.querySelector('input,select,textarea,button') || f).focus();
  });
}
export const confirmar = (titulo, texto, ok = 'Confirmar', peligro = false) => modal({ titulo, cuerpo: `<p>${texto}</p>`, ok, peligro });
export const pedirMotivo = (titulo, ayuda, onOk, ok = 'Confirmar') => modal({ titulo, cuerpo: `<p class="text-sm text-slate-600">${ayuda}</p>${campo('motivo', 'Motivo', '', { req: 1 })}`, ok, onOk: (f) => onOk(f.motivo.value.trim()) });

export function paginador(total, pagina, tam, attr = 'pag') {
  const n = Math.max(1, Math.ceil(total / tam)); if (n <= 1) return '';
  return `<div class="flex items-center justify-between mt-3 text-sm"><span>${total} resultados · página ${pagina} de ${n}</span><span class="space-x-1"><button class="btn btn-s" data-${attr}="${pagina - 1}" ${pagina <= 1 ? 'disabled' : ''}>← Anterior</button><button class="btn btn-s" data-${attr}="${pagina + 1}" ${pagina >= n ? 'disabled' : ''}>Siguiente →</button></span></div>`;
}
export const descargar = async (path, nombre) => {
  const r = await api('GET', path, undefined, { raw: true }); const b = await r.blob(); const a = document.createElement('a');
  a.href = URL.createObjectURL(b); a.download = nombre; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
};
export const abrirPdf = async (path) => { const r = await api('GET', path, undefined, { raw: true }); const b = await r.blob(); window.open(URL.createObjectURL(b), '_blank'); };
export const debounce = (fn, ms = 300) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; };
export const rol = () => S.user?.rol;
export const esAdmin = () => ['ADMIN', 'SUPERADMIN'].includes(S.user?.rol);
export const cabecera = (titulo, migas = [], acciones = '') => `<div class="flex flex-wrap items-start justify-between gap-2 mb-4"><div><nav class="text-xs text-slate-500" aria-label="Migas">${['Turbine', ...migas].map(esc).join(' › ')}</nav><h1 class="text-2xl font-bold">${esc(titulo)}</h1></div><div class="flex flex-wrap gap-2">${acciones}</div></div>`;
export const destinoRuta = ([t, id]) => ({ factura: `#/facturas/${id}`, cliente: `#/clientes/${id}`, cobro: '#/cobros', aprobacion: '#/aprobaciones', incidencia: `#/incidencias/${id}`, revision: '#/revisiones', SOLICITUD_APROBACION: '#/aprobaciones', FACTURA: `#/facturas/${id}`, CLIENTE: `#/clientes/${id}`, INCIDENCIA: `#/incidencias/${id}`, COBRO: '#/cobros' }[t] || '#/trabajo');
