import { error } from '@sveltejs/kit';
import type { LayoutServerLoad } from './$types';

// Formularios comunes, sin hidratar: el panel funciona igual sin JS.
export const csr = false;

export const load: LayoutServerLoad = ({ locals }) => {
	if (locals.usuario?.role !== 'admin') error(403, 'Esta sección es solo para administradores.');
	return { admin: locals.usuario };
};
