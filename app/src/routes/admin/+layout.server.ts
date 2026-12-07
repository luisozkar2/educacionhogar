import { exigirAdmin } from '#lib/server/admin/guardia.ts';
import { db } from '#lib/server/db/index.ts';
import { contarSolicitudes } from '#lib/server/registro.ts';
import type { LayoutServerLoad } from './$types';

// Formularios comunes, sin hidratar: el panel funciona igual sin JS.
export const csr = false;

export const load: LayoutServerLoad = async ({ locals }) => {
	exigirAdmin(locals);
	return { admin: locals.usuario, pendientes: await contarSolicitudes(db()) };
};
