import { redirect } from '@sveltejs/kit';
import type { Handle } from '@sveltejs/kit/hooks';
import { cargarAlcance } from '#lib/server/acceso.ts';
import { anotarActividad, cuentaComoActividad } from '#lib/server/actividad.ts';
import { aIngresar } from '#lib/server/archivos/endpoint.ts';
import { env } from 'cloudflare:workers';
import {
	accesoAdmin,
	esRutaAdmin,
	MENSAJE_ACTIVAR_DOS_PASOS,
	RUTA_ACTIVAR_DOS_PASOS
} from '#lib/server/admin/guardia.ts';
import { camposAuditables, nombreAccion, registrarAuditoria } from '#lib/server/auditoria.ts';
import { apiAuthPermitida } from '#lib/server/auth/api_publica.ts';
import { auth } from '#lib/server/auth/index.ts';
import { db } from '#lib/server/db/index.ts';
import { dentroDelLimite, PAGINA_DEMASIADOS } from '#lib/server/limites.ts';
import { redireccion } from '#lib/server/redirecciones.ts';

const PAGINA_PROHIBIDA = `<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Solo para administradores · Educación Libre</title><body style="font-family:system-ui,sans-serif;max-width:560px;margin:15vh auto;padding:0 20px;color:#1d2233"><h1>🔒 Solo para administradores</h1><p>Esta sección es solo para quienes administran Educación Libre.</p><p><a href="/">Volver al inicio</a></p></body></html>`;

/** En todas las respuestas (la CSP la agrega SvelteKit en las páginas: ver `csp` en vite.config.ts). */
const CABECERAS_SEGURIDAD = {
	'x-content-type-options': 'nosniff',
	'x-frame-options': 'DENY',
	'referrer-policy': 'strict-origin-when-cross-origin',
	'permissions-policy': 'camera=(), microphone=(), geolocation=(), payment=()'
};

/** Rutas que se ven sin sesión. */
const PUBLICAS = ['/ingresar', '/registrarse', '/olvide', '/restablecer', '/api/auth/'];
const esPublica = (ruta: string) =>
	PUBLICAS.some((p) => ruta === p || ruta.startsWith(p.endsWith('/') ? p : p + '/'));

export const handle: Handle = async ({ event, resolve }) => {
	const { pathname, search } = event.url;

	// 0. El dominio sin www lleva a www (la sesión y BETTER_AUTH_URL son de www).
	// (SvelteKit no deja usar redirect() hacia otro dominio: se arma la respuesta a mano)
	if (event.url.hostname === 'educacionhogar.com.ar')
		return new Response(null, {
			status: 301,
			headers: { location: `https://www.educacionhogar.com.ar${pathname}${search}` }
		});

	// 1. Direcciones del sitio estático → app (301), antes de pedir sesión.
	const nueva = redireccion(pathname);
	if (nueva) redirect(301, nueva + search);

	// 2. Límite de intentos en los formularios públicos y de cuenta.
	if (!(await dentroDelLimite(event.request, pathname, env)))
		return new Response(PAGINA_DEMASIADOS, {
			status: 429,
			headers: {
				...CABECERAS_SEGURIDAD,
				'content-type': 'text/html; charset=utf-8',
				'retry-after': '60'
			}
		});

	// 3. De la API HTTP de Better Auth solo queda abierto el enlace del mail de reseteo: los formularios
	//    llaman a `auth().api` desde el servidor, y el resto (ingreso, plugin admin…) no tiene por qué
	//    quedar expuesto.
	if (pathname.startsWith('/api/auth/')) {
		if (apiAuthPermitida(event.request.method, pathname)) return auth().handler(event.request);
		return new Response('No encontrado.', { status: 404 });
	}

	// 4. Sesión y alcance.
	const sesion = await auth().api.getSession({ headers: event.request.headers });
	// (una sesión de una cuenta deshabilitada o pendiente no cuenta, por si quedó alguna abierta)
	if (sesion && !sesion.user.banned && sesion.user.estado !== 'pendiente') {
		const u = sesion.user;
		event.locals.usuario = {
			id: u.id,
			name: u.name,
			apellido: u.apellido ?? null,
			email: u.email,
			role: u.role ?? 'familia',
			dosFactores: Boolean(u.twoFactorEnabled)
		};
		event.locals.alcance = await cargarAlcance(db(), event.locals.usuario);
	} else {
		event.locals.usuario = null;
		event.locals.alcance = null;
	}

	// 5. Sin sesión, solo las páginas públicas.
	if (!event.locals.usuario && !esPublica(pathname)) {
		if (event.request.method === 'GET' || event.request.method === 'HEAD')
			return aIngresar(event.url);
		return new Response('Necesitás ingresar.', { status: 401 });
	}

	// 6. El panel, solo para admins, con cualquier método: las form actions no pasan por el `load` del layout.
	const admin = accesoAdmin(pathname, event.locals.usuario);
	if (admin === 'ingresar') return aIngresar(event.url);
	if (admin === 'activar') {
		if (event.request.method === 'GET' || event.request.method === 'HEAD')
			redirect(303, RUTA_ACTIVAR_DOS_PASOS);
		return new Response(MENSAJE_ACTIVAR_DOS_PASOS, {
			status: 403,
			headers: { ...CABECERAS_SEGURIDAD, 'content-type': 'text/plain; charset=utf-8' }
		});
	}
	if (admin === 'prohibido')
		return new Response(PAGINA_PROHIBIDA, {
			status: 403,
			headers: {
				...CABECERAS_SEGURIDAD,
				'content-type': 'text/html; charset=utf-8',
				'cache-control': 'private, no-store'
			}
		});

	// 7. Auditoría: todo formulario del panel queda anotado (después de ejecutarse, con su resultado).
	const auditar =
		event.request.method === 'POST' && admin === 'sigue' && esRutaAdmin(pathname)
			? await camposAuditables(event.request.clone())
			: null;

	const respuesta = await resolve(event);

	if (auditar) {
		try {
			const objetivo = event.params.id ?? auditar.id ?? null;
			await registrarAuditoria(db(), {
				actorId: event.locals.usuario?.id ?? null,
				actorEmail: event.locals.usuario?.email ?? null,
				accion: nombreAccion(pathname, search, event.params.id),
				objetivo,
				detalle: auditar,
				resultado: respuesta.status,
				ip: event.request.headers.get('cf-connecting-ip')
			});
		} catch (e) {
			console.error('No se pudo grabar la auditoría:', e);
		}
	}
	// 8. «En línea» del panel: hora y página de la última visita (como mucho cada 2 minutos por cuenta).
	if (event.locals.usuario && cuentaComoActividad(event.request.method, pathname)) {
		try {
			await anotarActividad(db(), event.locals.usuario.id, pathname);
		} catch (e) {
			console.error('No se pudo anotar la actividad:', e);
		}
	}
	try {
		// Todo lo de la app es privado: que ningún proxy comparta páginas entre cuentas.
		if (!respuesta.headers.has('cache-control'))
			respuesta.headers.set('cache-control', 'private, no-store');
		for (const [k, v] of Object.entries(CABECERAS_SEGURIDAD))
			if (!respuesta.headers.has(k)) respuesta.headers.set(k, v);
	} catch {
		// respuesta con encabezados inmutables: se deja como está
	}
	return respuesta;
};
