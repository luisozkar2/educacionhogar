import { listarNiveles } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { limpiar } from '#lib/html.ts';
import { puedeVerGrado } from '#lib/server/acceso.ts';
import { alcanceDe } from '#lib/server/guardas.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ locals }) => {
	const a = alcanceDe(locals);
	// cada familia ve las tarjetas de los grados a los que tiene acceso (el admin, todas)
	const niveles = (await listarNiveles(db())).map((n) => ({
		...n,
		grados: n.grados
			.filter((g) => puedeVerGrado(a, g.id))
			.map((g) => ({
				...g,
				portadaHtml: g.portadaHtml ? limpiar(g.portadaHtml) : null
			}))
	}));
	return {
		admin: locals.usuario?.role === 'admin',
		niveles: niveles.filter((n) => n.grados.length),
		totalMaterias: niveles.reduce(
			(s, n) => s + n.grados.reduce((s2, g) => s2 + g.materias.length, 0),
			0
		)
	};
};
