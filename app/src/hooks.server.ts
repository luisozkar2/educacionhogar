import { redirect } from '@sveltejs/kit';
import type { Handle } from '@sveltejs/kit/hooks';
import { redireccion } from '#lib/server/redirecciones.ts';

export const handle: Handle = async ({ event, resolve }) => {
	// Direcciones del sitio estático → app (301), antes de cualquier otra cosa.
	const nueva = redireccion(event.url.pathname);
	if (nueva) redirect(301, nueva + event.url.search);

	return resolve(event);
};
