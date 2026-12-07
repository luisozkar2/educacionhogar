import { error } from '@sveltejs/kit';
import { listarTutoras } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { exigirGrado } from '#lib/server/guardas.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ params, locals }) => {
	exigirGrado(locals, params.grado);
	if (params.grado !== 'octavo') error(404, 'Este grado no tiene staff de tutoras');
	return { grado: params.grado, ...(await listarTutoras(db())) };
};
