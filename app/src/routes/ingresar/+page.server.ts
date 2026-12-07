import { fail, redirect } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import { destinoSeguro, mensajeDeError } from '#lib/server/auth/errores.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = ({ locals, url }) => {
	if (locals.usuario) redirect(303, destinoSeguro(url.searchParams.get('volver')));
	return {};
};

export const actions: Actions = {
	default: async ({ request, url }) => {
		const f = await request.formData();
		const email = campo(f, 'email').trim().toLowerCase();
		const password = campo(f, 'password');
		const recordar = f.get('recordar') === 'on';
		if (!email || !password)
			return fail(400, { email, mensaje: 'Escribí tu email y tu contraseña.' });
		try {
			await auth().api.signInEmail({
				body: { email, password, rememberMe: recordar },
				headers: request.headers
			});
		} catch (e) {
			const mensaje = mensajeDeError(e);
			if (mensaje) return fail(400, { email, mensaje });
			throw e;
		}
		redirect(303, destinoSeguro(url.searchParams.get('volver')));
	}
};
