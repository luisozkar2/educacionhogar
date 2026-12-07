import { fail } from '@sveltejs/kit';
import { auth } from '#lib/server/auth/index.ts';
import { mensajeDeError } from '#lib/server/auth/errores.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

/** Better Auth manda acá con ?token=… (o ?error=INVALID_TOKEN si el enlace venció). */
export const load: PageServerLoad = ({ url }) => ({
	token: url.searchParams.get('token') ?? '',
	vencido: url.searchParams.has('error')
});

export const actions: Actions = {
	default: async ({ request }) => {
		const f = await request.formData();
		const token = campo(f, 'token');
		const nueva = campo(f, 'nueva');
		if (nueva !== campo(f, 'repetida'))
			return fail(400, { mensaje: 'Las dos contraseñas no coinciden.' });
		try {
			await auth().api.resetPassword({ body: { token, newPassword: nueva } });
		} catch (e) {
			return fail(400, { mensaje: mensajeDeError(e) ?? 'No se pudo cambiar la contraseña.' });
		}
		return { listo: true };
	}
};
