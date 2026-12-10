// Carcasa: acceso (UI-01), menú por rol, barra superior (buscador, campana), router y sesión.
import { S, setSesion, api, get, post, esc, toast, modal, campo, errorBox, loading, debounce, rol, ApiError, destinoRuta } from './core.js';
import * as op from './v_operacion.js';
import * as fa from './v_facturas.js';
import * as ad from './v_admin.js';

const ADM = ['ADMIN', 'SUPERADMIN'], TODOS = ['OPERATIVO', 'ADMIN', 'SUPERADMIN'];
// ruta -> [vista, roles, titulo]
const RUTAS = [
  [/^#\/trabajo$/, op.trabajo, TODOS], [/^#\/clientes$/, op.clientes, TODOS], [/^#\/clientes\/nuevo$/, op.clienteForm, TODOS],
  [/^#\/clientes\/importar$/, op.importar, TODOS], [/^#\/clientes\/([\w-]+)\/editar$/, op.clienteForm, TODOS], [/^#\/clientes\/([\w-]+)$/, op.ficha, TODOS],
  [/^#\/facturas$/, fa.facturas, TODOS], [/^#\/facturas\/nueva$/, fa.editor, TODOS], [/^#\/facturas\/([\w-]+)\/editar$/, fa.editor, TODOS], [/^#\/facturas\/([\w-]+)$/, fa.detalle, TODOS],
  [/^#\/aprobaciones$/, fa.aprobaciones, TODOS], [/^#\/cobros$/, fa.cobros, TODOS], [/^#\/notificaciones$/, op.notificaciones, TODOS],
  [/^#\/incidencias$/, op.incidencias, TODOS], [/^#\/incidencias\/([\w-]+)$/, op.incidenciaDetalle, TODOS], [/^#\/revisiones$/, op.revisiones, TODOS],
  [/^#\/asignaciones$/, ad.asignaciones, ADM], [/^#\/informes$/, ad.informes, ADM], [/^#\/dashboard$/, ad.dashboard, ADM], [/^#\/cierres$/, ad.cierres, ADM],
  [/^#\/auditoria$/, ad.auditoria, ADM], [/^#\/plantillas$/, ad.plantillas, ADM], [/^#\/usuarios$/, ad.usuarios, ['SUPERADMIN']], [/^#\/configuracion$/, ad.configuracion, ['SUPERADMIN']],
  [/^#\/salud$/, ad.salud, ADM],
];
const MENU = [
  ['Operación', TODOS, [['#/trabajo', '🏠', 'Trabajo diario'], ['#/clientes', '👥', 'Clientes'], ['#/facturas', '🧾', 'Facturas'], ['#/aprobaciones', '✅', 'Aprobaciones'], ['#/cobros', '💶', 'Cobros'], ['#/incidencias', '🛠', 'Incidencias'], ['#/revisiones', '📈', 'Revisión de tarifas']]],
  ['Administración', ADM, [['#/asignaciones', '🔀', 'Asignaciones'], ['#/informes', '📄', 'Informes'], ['#/dashboard', '📊', 'Dashboard'], ['#/cierres', '🔒', 'Cierre de periodos'], ['#/auditoria', '🕵', 'Auditoría'], ['#/plantillas', '✉', 'Plantillas'], ['#/usuarios', '🔑', 'Usuarios y roles', ['SUPERADMIN']], ['#/configuracion', '⚙', 'Configuración', ['SUPERADMIN']]]],
  ['Sistema', ADM, [['#/salud', '🩺', 'Salud del sistema']]],
];
const MOVIL = [['#/trabajo', '🏠', 'Hoy'], ['#/clientes', '👥', 'Clientes'], ['#/aprobaciones', '✅', 'Aprobar'], ['#/facturas', '🧾', 'Facturas'], ['#/cobros', '💶', 'Cobros']];
const app = document.getElementById('app');
let volverA = null;

S.onExpired = () => { volverA = location.hash; setSesion(null, null); pintarLogin('Tu sesión ha caducado por inactividad. Vuelve a acceder y continuarás donde estabas.'); };

// ---------------------------------------------------------------- UI-01 Acceso
async function pintarLogin(aviso = '') {
  let demo = { demo: false, usuarios: [] };
  try { demo = await get('/auth/demo'); } catch { /* sin demo */ }
  const rapidos = [['OPERATIVO', '👤 Entrar como Operativo'], ['ADMIN', '🛡 Entrar como Administrador'], ['SUPERADMIN', '★ Entrar como Superadministrador']]
    .map(([r, t]) => { const u = demo.usuarios.find((x) => x.rol === r); return u ? `<button type="button" class="btn w-full justify-center quick" data-rapido="${esc(u.email)}">${t} <span class="text-xs text-slate-500 ml-1">${esc(u.nombre)}</span></button>` : ''; }).join('');
  app.innerHTML = `<main class="min-h-screen flex items-center justify-center p-4"><div class="card w-full max-w-md shadow-lg">
    <div class="text-center mb-4"><div class="text-3xl">⚡</div><h1 class="text-2xl font-bold">Turbine</h1><p class="text-sm text-slate-500">Facturación y cobros · uso interno</p></div>
    ${aviso ? `<div class="mb-3 p-3 rounded bg-amber-50 border border-amber-300 text-amber-900 text-sm" role="alert">⚠ ${esc(aviso)}</div>` : ''}
    <form id="lg" class="space-y-3" novalidate>${campo('email', 'Correo corporativo', '', { type: 'email', ph: 'nombre@turbine.com', attrs: 'autocomplete="username"' })}
      ${campo('password', 'Contraseña', '', { type: 'password', attrs: 'autocomplete="current-password"' })}
      <div class="text-red-700 text-sm" role="alert" id="lg_e"></div><button class="btn btn-p w-full justify-center" id="lg_b">Entrar</button>
      <button type="button" class="text-sm text-brand-700 underline" id="rec">He olvidado mi contraseña</button></form>
    ${demo.demo ? `<div class="mt-5 pt-4 border-t space-y-2"><p class="text-xs text-slate-500 uppercase font-semibold">Acceso rápido de demostración</p>${rapidos}<p class="text-xs text-slate-500">Contraseña de todos los usuarios demo: <code>${esc(demo.password)}</code></p></div>` : ''}
  </div></main>`;
  const entrar = async (email, password) => {
    const b = document.getElementById('lg_b'), e = document.getElementById('lg_e'); b.disabled = true; e.textContent = '';
    try { const r = await post('/auth/login', { email, password }); setSesion(r.token, r.usuario); const v = volverA; volverA = null; location.hash = v && v !== '#/login' ? v : '#/trabajo'; arrancar(); }
    catch (er) { e.textContent = er.message; } finally { b.disabled = false; }
  };
  document.getElementById('lg').addEventListener('submit', (ev) => { ev.preventDefault(); entrar(ev.target.email.value.trim(), ev.target.password.value); });
  app.querySelectorAll('[data-rapido]').forEach((b) => b.addEventListener('click', () => entrar(b.dataset.rapido, demo.password)));
  document.getElementById('rec').addEventListener('click', recuperar);
}
async function recuperar() {
  let enlace = null;
  await modal({ titulo: 'Recuperar contraseña', ok: 'Enviar enlace', cuerpo: `<p class="text-sm text-slate-600">Te enviaremos un enlace temporal si el correo existe.</p>${campo('email', 'Correo corporativo', '', { type: 'email' })}`,
    onOk: async (f) => { const r = await post('/auth/recuperar', { email: f.email.value }); enlace = r; return true; } });
  if (!enlace) return;
  toast(enlace.mensaje || 'Si el correo existe, recibirás un enlace.');
  if (enlace.enlaceDemo) {
    await modal({ titulo: 'Restablecer contraseña (demo)', ok: 'Cambiar contraseña', cuerpo: `<p class="text-sm text-slate-600">En la demo no se envía correo; este es el enlace temporal.</p>${campo('token', 'Código del enlace', enlace.enlaceDemo.split('token=').pop())}${campo('password', 'Nueva contraseña (mín. 8)', '', { type: 'password' })}`,
      onOk: async (f) => { await post('/auth/restablecer', { token: f.token.value, password: f.password.value }); toast('Contraseña cambiada. Ya puedes entrar.'); return true; } });
  }
}

// ---------------------------------------------------------------- carcasa
const visible = (it) => !it[3] || it[3].includes(rol());
function menuHtml() {
  return MENU.filter(([, roles]) => roles.includes(rol())).map(([t, , items]) => `<div class="mt-4"><p class="px-3 text-[11px] uppercase tracking-wider text-slate-500 font-semibold">${t}</p>${items.filter(visible).map(([h, i, l]) => `<a href="${h}" data-nav="${h}"><span aria-hidden="true">${i}</span>${l}</a>`).join('')}</div>`).join('');
}
function pintarCarcasa() {
  app.innerHTML = `<div class="min-h-screen md:flex">
    <aside class="hidden md:flex md:flex-col w-60 bg-slate-900 text-white p-3 shrink-0 sticky top-0 h-screen overflow-auto" id="side"><div class="px-3 py-3 text-xl font-bold">⚡ Turbine</div><nav class="nav" aria-label="Principal">${menuHtml()}</nav></aside>
    <div class="flex-1 min-w-0 flex flex-col">
      <header class="bg-white border-b px-2 md:px-3 py-2 flex items-center gap-2 md:gap-3 sticky top-0 z-30">
        <button class="md:hidden btn btn-s" id="burger" aria-label="Abrir menú">☰</button>
        <div class="relative flex-1 min-w-0 max-w-xl"><input id="gs" class="inp" type="search" placeholder="Buscar… (Ctrl K)" title="Cliente, NIF o nº de factura" aria-label="Buscador global" autocomplete="off"><div id="gsr" class="hidden absolute left-0 right-0 mt-1 bg-white border rounded-lg shadow-lg z-40 max-h-80 overflow-auto"></div></div>
        <a href="#/notificaciones" class="btn btn-s md:btn relative" aria-label="Notificaciones">🔔 <span id="campana" class="badge b-err hidden">0</span></a>
        <div class="text-right text-xs leading-tight hidden sm:block"><div class="font-semibold">${esc(S.user.nombre)}</div><div class="text-slate-500">${esc(S.user.rol)}</div></div>
        <button class="btn btn-s" id="salir" aria-label="Cerrar sesión"><span class="md:hidden" aria-hidden="true">⎋</span><span class="hidden md:inline">Salir</span></button></header>
      <main id="main" class="p-4 pb-24 md:pb-6 max-w-7xl w-full mx-auto" tabindex="-1"></main></div></div>
    <nav class="md:hidden fixed bottom-0 inset-x-0 bg-white border-t grid grid-cols-5 z-30" aria-label="Móvil">${MOVIL.map(([h, i, l]) => `<a href="${h}" data-nav="${h}" class="flex flex-col items-center py-2 text-[11px]"><span class="text-lg" aria-hidden="true">${i}</span>${l}</a>`).join('')}</nav>`;
  document.getElementById('salir').addEventListener('click', async () => { try { await post('/auth/logout'); } catch { /* ya caducada */ } setSesion(null, null); location.hash = '#/login'; pintarLogin(); });
  document.getElementById('burger').addEventListener('click', () => {
    modal({ titulo: 'Menú', sinBotones: true, cuerpo: `<div class="bg-slate-900 rounded p-2 nav" id="mmenu">${menuHtml()}</div>` });
    document.getElementById('mmenu').addEventListener('click', (e) => { if (e.target.closest('a')) document.getElementById('modal-root').innerHTML = ''; });
  });
  const gs = document.getElementById('gs'), gsr = document.getElementById('gsr');
  const buscar = debounce(async () => {
    const q = gs.value.trim(); if (q.length < 2) { gsr.classList.add('hidden'); return; }
    try {
      const r = await get('/buscar?q=' + encodeURIComponent(q));
      const cl = (r.clientes || []).slice(0, 6).map((c) => `<a class="block px-3 py-2 hover:bg-slate-100" href="#/clientes/${c.id}">👥 <b>${esc(c.razonSocial)}</b> <span class="text-slate-500 text-xs">${esc(c.nif)}</span></a>`);
      const fs = (r.facturas || []).slice(0, 6).map((f) => `<a class="block px-3 py-2 hover:bg-slate-100" href="#/facturas/${f.id}">🧾 <b>${esc(f.numero || 'Borrador')}</b> <span class="text-slate-500 text-xs">${esc(f.cliente || '')}</span></a>`);
      gsr.innerHTML = [...cl, ...fs].join('') || '<p class="p-3 text-sm text-slate-500">Sin resultados para «' + esc(q) + '».</p>'; gsr.classList.remove('hidden');
    } catch (e) { gsr.innerHTML = `<p class="p-3 text-sm text-red-700">${esc(e.message)}</p>`; gsr.classList.remove('hidden'); }
  });
  gs.addEventListener('input', buscar);
  gsr.addEventListener('click', () => { gsr.classList.add('hidden'); gs.value = ''; });
  document.addEventListener('keydown', (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); gs.focus(); } });
  refrescarCampana();
}
export async function refrescarCampana() {
  const c = document.getElementById('campana'); if (!c) return;
  try { const r = await get('/notificaciones'); const n = (r.items || []).filter((x) => x.requiereAccion && !x.resuelta).length; c.textContent = window.innerWidth < 768 ? String(n) : n + ' por resolver'; c.classList.toggle('hidden', n === 0); } catch { /* la campana no bloquea */ }
}

// Rellena data-label en cada celda a partir de la cabecera, para el diseño de tarjetas en móvil.
function etiquetarTablas(root) {
  root.querySelectorAll('table.t').forEach((t) => {
    const cab = [...t.querySelectorAll('thead th')].map((h) => h.textContent.trim());
    if (!cab.length) return;
    t.querySelectorAll('tbody tr').forEach((tr) => [...tr.children].forEach((td, i) => { if (!td.hasAttribute('data-label')) td.setAttribute('data-label', cab[i] || ''); }));
  });
}
let obs = null;
function observarTablas() {
  const el = document.getElementById('main'); if (!el || obs?.el === el) return;
  obs?.o.disconnect();
  const o = new MutationObserver(() => etiquetarTablas(el)); o.observe(el, { childList: true, subtree: true });
  obs = { o, el };
}

// ---------------------------------------------------------------- router
async function navegar() {
  if (!S.token) { if (location.hash !== '#/login') volverA = location.hash && location.hash !== '#/login' ? location.hash : null; pintarLogin(); return; }
  if (!document.getElementById('main')) pintarCarcasa();
  const h = location.hash || '#/trabajo';
  document.querySelectorAll('[data-nav]').forEach((a) => a.classList.toggle('on', h === a.dataset.nav || (a.dataset.nav !== '#/trabajo' && h.startsWith(a.dataset.nav + '/'))));
  const el = document.getElementById('main'); observarTablas();
  const r = RUTAS.find(([re]) => re.test(h));
  if (!r) { el.innerHTML = `<div class="card">${errorBox(new ApiError(404, 'La pantalla no existe.'), false)}<a class="btn mt-3" href="#/trabajo">Volver a Trabajo diario</a></div>`; return; }
  if (!r[2].includes(rol())) { el.innerHTML = `<div class="card text-center"><div class="text-4xl">⛔</div><h1 class="text-xl font-bold mt-2">Acceso denegado</h1><p class="text-slate-600">Tu rol (${esc(rol())}) no permite ver esta pantalla.</p><a class="btn btn-p mt-3" href="#/trabajo">Volver a Trabajo diario</a></div>`; return; }
  const params = h.match(r[0]).slice(1);
  const pintar = async () => {
    el.innerHTML = loading();
    try { await r[1](el, params, { recargar: pintar }); el.querySelector('[data-reintentar]')?.addEventListener('click', pintar); }
    catch (e) { if (e.status === 401) return; el.innerHTML = errorBox(e); el.querySelector('[data-reintentar]')?.addEventListener('click', pintar); }
    el.focus({ preventScroll: true }); window.scrollTo(0, 0);
  };
  await pintar();
}
function arrancar() { document.getElementById('app').innerHTML = ''; if (S.token) pintarCarcasa(); navegar(); }
window.addEventListener('hashchange', navegar);
(async function () {
  if (S.token) { try { const r = await get('/auth/yo'); S.user = r.usuario; } catch { setSesion(null, null); } }
  arrancar();
})();
