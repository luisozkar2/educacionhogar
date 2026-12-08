import { cargarIndice } from '#lib/server/paginas-materia.ts';
import type { PageServerLoad } from './$types';

// Solo servidor: el comportamiento está en static/js/plataforma.js (ver Plataforma.svelte).
// Índice de la materia: introducción, una tarjeta por semana y las claves.
// Cada semana tiene su página (semana-[n]), donde además se marca como hecha.
export const csr = false;

export const load: PageServerLoad = ({ params, locals }) =>
	cargarIndice('secundaria', params, locals);
