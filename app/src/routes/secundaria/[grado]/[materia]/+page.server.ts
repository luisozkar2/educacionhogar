import { error } from '@sveltejs/kit';
import { cargarMateria } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { exigirMateria } from '#lib/server/guardas.ts';
import { sanearMateria } from '#lib/server/sanear.ts';
import type { PageServerLoad } from './$types';

// Solo servidor: el comportamiento está en static/js/plataforma.js (ver Plataforma.svelte).
export const csr = false;

export const load: PageServerLoad = async ({ params, locals }) => {
	exigirMateria(locals, params.grado, params.materia);
	const d = await cargarMateria(db(), params.grado, params.materia);
	if (!d || d.grado.nivelId !== 'secundaria') error(404, 'No encontramos esa materia');
	return { d: sanearMateria(d) };
};
