import { nombreCompleto } from '#lib/personas.ts';
import { db } from '#lib/server/db/index.ts';
import { contarSolicitudes } from '#lib/server/registro.ts';
import type { LayoutServerLoad } from './$types';

// Quién está conectado, para mostrarlo arriba a la derecha en todas las páginas. A un administrador
// se le suma el acceso al panel con la cantidad de solicitudes de cuenta pendientes.
export const load: LayoutServerLoad = async ({ locals }) => {
	const u = locals.usuario;
	if (!u) return { conectado: null };
	return {
		conectado: {
			nombre: nombreCompleto(u),
			corto: u.name,
			panel: u.role === 'admin' ? await contarSolicitudes(db()) : null
		}
	};
};
