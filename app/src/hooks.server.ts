import { redirect } from '@sveltejs/kit';
import type { Handle } from '@sveltejs/kit/hooks';
import { cargarAlcance } from '#lib/server/acceso.ts';
import { aIngresar } from '#lib/server/archivos/endpoint.ts';
import { auth } from '#lib/server/auth/index.ts';
import { db } from '#lib/server/db/index.ts';
import { redireccion } from '#lib/server/redirecciones.ts';

/** Rutas que se ven sin sesión. */
const PUBLICAS = ['/ingresar', '/olvide', '/restablecer', '/api/auth/'];
const esPublica = (ruta: string) =>
	PUBLICAS.some((p) => ruta === p || ruta.startsWith(p.endsWith('/') ? p : p + '/'));

export const handle: Handle = async ({ event, resolve }) => {
	const { pathname, search } = event.url;

	// 1. Direcciones del sitio estático → app (301), antes de pedir sesión.
	const nueva = redireccion(pathname);
	if (nueva) redirect(301, nueva + search);

	// 2. Better Auth atiende su propia API (ingreso, salida, reseteo de contraseña).
	if (pathname.startsWith('/api/auth/')) return auth().handler(event.request);

	// 3. Sesión y alcance.
	const sesion = await auth().api.getSession({ headers: event.request.headers });
	if (sesion && !sesion.user.banned) {
		const u = sesion.user;
		event.locals.usuario = { id: u.id, name: u.name, email: u.email, role: u.role ?? 'familia' };
		event.locals.alcance = await cargarAlcance(db(), event.locals.usuario);
	} else {
		event.locals.usuario = null;
		event.locals.alcance = null;
	}

	// 4. Sin sesión, solo las páginas públicas.
	if (!event.locals.usuario && !esPublica(pathname)) {
		if (event.request.method === 'GET' || event.request.method === 'HEAD')
			return aIngresar(event.url);
		return new Response('Necesitás ingresar.', { status: 401 });
	}

	const respuesta = await resolve(event);
	// Todo lo de la app es privado: que ningún proxy comparta páginas entre cuentas.
	if (!respuesta.headers.has('cache-control')) {
		try {
			respuesta.headers.set('cache-control', 'private, no-store');
		} catch {
			// respuesta con encabezados inmutables: se deja como está
		}
	}
	return respuesta;
};
