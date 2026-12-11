import { contenido } from '#lib/server/consultas.ts';
import { datosDelServidor } from '#lib/solo-servidor.ts';
import { db } from '#lib/server/db/index.ts';
import { puedeVerGrado } from '#lib/server/acceso.ts';
import { alcanceDe } from '#lib/server/guardas.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ locals }) => {
	const a = alcanceDe(locals);
	// cada familia ve las tarjetas de los grados a los que tiene acceso (el admin, todas)
	const niveles = (await contenido.niveles(db())).map((n) => ({
		...n,
		grados: n.grados
			// portadaHtml ya viene sanitizado del seed (scripts/importar_portada.ts)
			.filter((g) => puedeVerGrado(a, g.id))
	}));
	return datosDelServidor({
		admin: locals.usuario?.role === 'admin',
		niveles: niveles.filter((n) => n.grados.length),
		totalMaterias: niveles.reduce(
			(s, n) => s + n.grados.reduce((s2, g) => s2 + g.materias.length, 0),
			0
		)
	});
};
