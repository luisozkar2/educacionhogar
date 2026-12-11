import { fail } from '@sveltejs/kit';
import { env } from 'cloudflare:workers';
import { db } from '#lib/server/db/index.ts';
import { ROLES, type Rol } from '#lib/server/db/schema.ts';
import { campo } from '#lib/server/formularios.ts';
import { crearMailer, mailsActivos } from '#lib/server/mail/index.ts';
import {
	aprobarSolicitud,
	avisarAprobacion,
	listarSolicitudes,
	rechazarSolicitud
} from '#lib/server/registro.ts';
import { soloAdmin } from '#lib/server/admin/guardia.ts';
import type { Actions, PageServerLoad } from './$types';

const SIN_MAILS = 'Los mails todavía no están activados: avisale vos (por WhatsApp, por ejemplo).';

export const load: PageServerLoad = async () => ({ solicitudes: await listarSolicitudes(db()) });

export const actions: Actions = soloAdmin({
	aprobar: async ({ request, url }) => {
		const f = await request.formData();
		const id = campo(f, 'id');
		const rol = campo(f, 'rol');
		if (!(ROLES as readonly string[]).includes(rol)) return fail(400, { error: 'Elegí un rol.' });
		const u = await aprobarSolicitud(db(), id, rol as Rol);
		if (!u) return fail(400, { error: 'Esa solicitud ya no está pendiente.' });
		let aviso = SIN_MAILS;
		if (mailsActivos(env)) {
			aviso = `Le mandamos un mail a ${u.email}.`;
			try {
				await avisarAprobacion(crearMailer(env), u, url.origin);
			} catch (e) {
				console.error('No se pudo avisar la aprobación:', e);
				aviso = 'No se pudo mandar el mail de aviso: avisale vos.';
			}
		}
		const materias =
			rol === 'admin'
				? ''
				: ' Tiene todas las materias marcadas: en la ficha podés quitarle las que no correspondan.';
		return {
			ok: `Aprobaste la cuenta de ${u.name} ${u.apellido ?? ''} (${rol}). ${aviso}${materias}`,
			id
		};
	},

	rechazar: async ({ request }) => {
		const id = campo(await request.formData(), 'id');
		if (!(await rechazarSolicitud(db(), id)))
			return fail(400, { error: 'Esa solicitud ya no está pendiente.' });
		return { ok: 'Solicitud rechazada y borrada.' };
	}
});
