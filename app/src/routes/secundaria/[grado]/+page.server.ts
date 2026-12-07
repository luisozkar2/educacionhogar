import { error } from '@sveltejs/kit';
import { cargarGrado } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ params }) => {
	const r = await cargarGrado(db(), 'secundaria', params.grado);
	if (!r) error(404, 'No encontramos ese grado');
	return r;
};
