import { error } from '@sveltejs/kit';
import { listarTutoras } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ params }) => {
	if (params.grado !== 'octavo') error(404, 'Este grado no tiene staff de tutoras');
	return { grado: params.grado, ...(await listarTutoras(db())) };
};
