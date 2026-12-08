import { env } from 'cloudflare:workers';
import { fail, redirect } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import {
	COOKIE_CONFIANZA,
	confianzaVigente,
	sinCookieDeConfianza
} from '#lib/server/auth/confianza.ts';
import { destinoSeguro, mensajeDeError } from '#lib/server/auth/errores.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = ({ locals, url }) => {
	if (locals.usuario) redirect(303, destinoSeguro(url.searchParams.get('volver')));
	return {};
};

export const actions: Actions = {
	default: async ({ request, url, cookies }) => {
		const f = await request.formData();
		const email = campo(f, 'email').trim().toLowerCase();
		const password = campo(f, 'password');
		const recordar = f.get('recordar') === 'on';
		if (!email || !password)
			return fail(400, { email, mensaje: 'Escribí tu email y tu contraseña.' });
		// el dispositivo de confianza vale CONFIANZA_DIAS desde el último código, aunque Better Auth lo renueve
		const confia = await confianzaVigente(env.BETTER_AUTH_SECRET, cookies.get(COOKIE_CONFIANZA));
		let r: unknown;
		try {
			r = await auth().api.signInEmail({
				body: { email, password, rememberMe: recordar },
				headers: confia ? request.headers : sinCookieDeConfianza(request.headers)
			});
		} catch (e) {
			const mensaje = mensajeDeError(e);
			if (mensaje) return fail(400, { email, mensaje });
			throw e;
		}
		const volver = destinoSeguro(url.searchParams.get('volver'));
		// Con verificación en dos pasos, Better Auth no abre la sesión: deja una cookie de 10 minutos y espera el
		// código de la app de autenticación.
		if (r && typeof r === 'object' && 'twoFactorRedirect' in r)
			redirect(303, `/ingresar/codigo?volver=${encodeURIComponent(volver)}`);
		redirect(303, volver);
	}
};
