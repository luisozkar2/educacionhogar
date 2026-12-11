import { error, fail } from '@sveltejs/kit';
import { env } from 'cloudflare:workers';
import { auth } from '#lib/server/auth/index.ts';
import { campo } from '#lib/server/formularios.ts';
import { mailsActivos } from '#lib/server/mail/index.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

// Sin mails (todavía no está configurado Resend) no hay enlace que mandar: la página explica a quién pedirle
// una contraseña nueva (el admin la genera desde la ficha de la cuenta).
export const load: PageServerLoad = () => ({ mails: mailsActivos(env) });

export const actions: Actions = {
	default: async ({ request }) => {
		if (!mailsActivos(env)) error(404, 'Pedile una contraseña nueva a quien administra el sitio.');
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
