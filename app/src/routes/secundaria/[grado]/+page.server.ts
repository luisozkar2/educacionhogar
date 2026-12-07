import { error } from '@sveltejs/kit';
import { cargarGrado } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { puedeVerMateria } from '#lib/server/acceso.ts';
import { alcanceDe, exigirGrado } from '#lib/server/guardas.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ params, locals }) => {
	exigirGrado(locals, params.grado);
	const r = await cargarGrado(db(), 'secundaria', params.grado);
	if (!r) error(404, 'No encontramos ese grado');
	// un docente ve solo las tarjetas de sus materias
	const a = alcanceDe(locals);
	return { ...r, materias: r.materias.filter((m) => puedeVerMateria(a, m.gradoId, m.clave)) };
};
