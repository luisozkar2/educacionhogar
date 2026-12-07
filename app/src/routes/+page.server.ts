import { listarNiveles } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { limpiar } from '#lib/html.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async () => {
	const niveles = (await listarNiveles(db())).map((n) => ({
		...n,
		grados: n.grados.map((g) => ({
			...g,
			portadaHtml: g.portadaHtml ? limpiar(g.portadaHtml) : null
		}))
	}));
	return {
		niveles: niveles.filter((n) => n.grados.length),
		totalMaterias: niveles.reduce(
			(s, n) => s + n.grados.reduce((s2, g) => s2 + g.materias.length, 0),
			0
		)
	};
};
