import { redirect } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import type { RequestHandler } from './$types';

/** Cierra la sesión (los enlaces «🔒 Cerrar sesión» son GET, como en el sitio viejo) y vuelve al ingreso. */
const salir: RequestHandler = async ({ request }) => {
	try {
		await auth().api.signOut({ headers: request.headers });
	} catch {
		// sin sesión: nada que cerrar
	}
	redirect(303, '/ingresar');
};

export const GET = salir;
export const POST = salir;
