import { fail, redirect } from '@sveltejs/kit';
import { env } from 'cloudflare:workers';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import { crearMailer, mailsActivos } from '#lib/server/mail/index.ts';
import {
	avisarCuentaExistente,
	avisarSolicitudNueva,
	emailsDeAdmins,
	registrarSolicitud
} from '#lib/server/registro.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = ({ locals }) => {
	if (locals.usuario) redirect(303, '/');
	return { mails: mailsActivos(env) };
};

export const actions: Actions = {
	default: async ({ request, url }) => {
		const f = await request.formData();
		const valores = {
			nombre: campo(f, 'nombre'),
			apellido: campo(f, 'apellido'),
			celular: campo(f, 'celular'),
			email: campo(f, 'email'),
			mensaje: campo(f, 'mensaje')
		};
		// Trampa para robots: un campo oculto que una persona no completa.
		if (campo(f, 'sitio_web')) return { enviada: true };

		const r = await registrarSolicitud(db(), {
			...valores,
			password: campo(f, 'password'),
			repetida: campo(f, 'repetida'),
			acepta: f.get('acepta') === 'on'
		});
		if (!r.ok) return fail(400, { valores, mensaje: r.error });

		// Con mails, a un email ya registrado se le avisa por mail y la página responde como a cualquier
		// pedido (no revela quién tiene cuenta). Sin mails ese aviso no llegaría nunca: se dice acá.
		if ('existente' in r && !mailsActivos(env)) return { existente: true };

		// El aviso no puede frenar la solicitud: si el mail falla, queda en el panel igual.
		try {
			if ('existente' in r) await avisarCuentaExistente(crearMailer(env), r, url.origin);
			else
				await avisarSolicitudNueva(
					crearMailer(env),
					await emailsDeAdmins(db()),
					{ nombre: r.nombre, email: r.email },
					url.origin
				);
		} catch (e) {
			console.error('No se pudo avisar de la solicitud nueva:', e);
		}
		return { enviada: true };
	}
};
