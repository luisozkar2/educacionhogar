import { fail } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import { mensajeDeError } from '#lib/server/auth/errores.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = ({ locals }) => ({ usuario: locals.usuario });

export const actions: Actions = {
	default: async ({ request }) => {
		const f = await request.formData();
		const actual = campo(f, 'actual');
		const nueva = campo(f, 'nueva');
		if (nueva !== campo(f, 'repetida'))
			return fail(400, { mensaje: 'Las dos contraseñas nuevas no coinciden.' });
		try {
			await auth().api.changePassword({
				body: { currentPassword: actual, newPassword: nueva, revokeOtherSessions: true },
				headers: request.headers
			});
		} catch (e) {
			const m = mensajeDeError(e);
			return fail(400, {
				mensaje:
					m === 'Email o contraseña incorrectos.' ? 'La contraseña actual no es correcta.' : m
			});
		}
		return { listo: true };
	}
};
