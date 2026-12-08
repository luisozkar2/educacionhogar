import { EN_LINEA_MS, listarActividad } from '#lib/server/actividad.ts';
import { exigirAdmin } from '#lib/server/admin/guardia.ts';
import { db } from '#lib/server/db/index.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals }) => {
	exigirAdmin(locals);
	const ahora = Date.now();
	return {
		ahora,
		minutos: EN_LINEA_MS / 60_000,
		cuentas: await listarActividad(db(), ahora)
	};
};
