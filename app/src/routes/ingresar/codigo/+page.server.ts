import { env } from 'cloudflare:workers';
import { fail, redirect } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import {
	COOKIE_CONFIANZA,
	CONFIANZA_DIAS,
	CONFIANZA_SEGUNDOS,
	valorConfianza
} from '#lib/server/auth/confianza.ts';
import { destinoSeguro, mensajeDeError } from '#lib/server/auth/errores.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

/**
 * Segundo paso del ingreso de una cuenta con verificación en dos pasos: el código de 6 dígitos de la app de
 * autenticación o, si no tiene el celular, uno de los códigos de respaldo. La cookie que dejó el primer paso
 * vale 10 minutos; Better Auth permite 5 intentos por ingreso y bloquea la cuenta un rato si se equivocan muchas
 * veces (además del límite por IP de hooks.server.ts).
 * Con «Confiar en este dispositivo» no se vuelve a pedir el código en CONFIANZA_DIAS días (ver confianza.ts).
 */
export const load: PageServerLoad = ({ locals, url }) => {
	if (locals.usuario) redirect(303, destinoSeguro(url.searchParams.get('volver')));
	return { respaldo: url.searchParams.has('respaldo'), dias: CONFIANZA_DIAS };
};

export const actions: Actions = {
	default: async ({ request, url, cookies }) => {
		const f = await request.formData();
		const respaldo = campo(f, 'tipo') === 'respaldo';
		const confiar = f.get('confiar') === 'on';
		const codigo = respaldo ? campo(f, 'codigo').trim() : campo(f, 'codigo').replace(/\s+/g, '');
		if (!respaldo && !/^\d{6}$/.test(codigo))
			return fail(400, { mensaje: 'Escribí los 6 números que muestra la app.' });
		if (respaldo && !codigo)
			return fail(400, { mensaje: 'Escribí uno de tus códigos de respaldo.' });
		try {
			const body = { code: codigo, trustDevice: confiar };
			if (respaldo) await auth().api.verifyBackupCode({ body, headers: request.headers });
			else await auth().api.verifyTOTP({ body, headers: request.headers });
		} catch (e) {
			const mensaje = mensajeDeError(e);
			if (mensaje) return fail(400, { mensaje });
			throw e;
		}
		const opciones = {
			path: '/',
			httpOnly: true,
			sameSite: 'lax',
			secure: url.protocol === 'https:'
		} as const;
		if (confiar)
			cookies.set(COOKIE_CONFIANZA, await valorConfianza(env.BETTER_AUTH_SECRET), {
				...opciones,
				maxAge: CONFIANZA_SEGUNDOS
			});
		else cookies.delete(COOKIE_CONFIANZA, opciones);
		redirect(303, destinoSeguro(url.searchParams.get('volver')));
	}
};
