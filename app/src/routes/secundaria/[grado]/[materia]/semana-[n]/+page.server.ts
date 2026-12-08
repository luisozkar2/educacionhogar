import { accionHecha, cargarSemana } from '#lib/server/paginas-materia.ts';
import type { Actions, PageServerLoad } from './$types';

// Solo servidor: el comportamiento está en static/js/plataforma.js y seguimiento.js (ver Plataforma.svelte).
export const csr = false;

export const load: PageServerLoad = ({ params, locals }) =>
	cargarSemana('secundaria', params, locals);

export const actions: Actions = {
	hecha: (evento) => accionHecha('secundaria', evento)
};
