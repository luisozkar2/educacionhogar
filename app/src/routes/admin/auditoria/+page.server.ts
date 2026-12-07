import { exigirAdmin } from '#lib/server/admin/guardia.ts';
import { listarAuditoria } from '#lib/server/auditoria.ts';
import { db } from '#lib/server/db/index.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals }) => {
	exigirAdmin(locals);
	return { eventos: await listarAuditoria(db()) };
};
