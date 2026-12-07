import { fail } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions } from './$types';

export const csr = false;

export const actions: Actions = {
	default: async ({ request }) => {
		const email = campo(await request.formData(), 'email')
			.trim()
			.toLowerCase();
		if (!email.includes('@')) return fail(400, { email, mensaje: 'Escribí tu email.' });
		try {
			await auth().api.requestPasswordReset({ body: { email, redirectTo: '/restablecer' } });
		} catch {
			// misma respuesta exista o no la cuenta: no se revela quién está registrado
		}
		return { enviado: true };
	}
};
