import { error } from '@sveltejs/kit';
import { contenido } from '#lib/server/consultas.ts';
import { datosDelServidor } from '#lib/solo-servidor.ts';
import { db } from '#lib/server/db/index.ts';
import { puedeVerMateria } from '#lib/server/acceso.ts';
import { alcanceDe, exigirGrado } from '#lib/server/guardas.ts';
import { avancePorMateria, conSeguimiento } from '#lib/server/seguimiento.ts';
import type { PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ params, locals }) => {
	exigirGrado(locals, params.grado);
	const r = await contenido.grado(db(), 'secundaria', params.grado);
	if (!r) error(404, 'No encontramos ese grado');
	// un docente ve solo las tarjetas de sus materias
	const a = alcanceDe(locals);
	const materias = r.materias.filter((m) => puedeVerMateria(a, m.gradoId, m.clave));
	// semanas hechas por materia, en los grados con seguimiento
	const avance =
		conSeguimiento(params.grado) && locals.usuario
			? await avancePorMateria(
					db(),
					locals.usuario.id,
					materias.map((m) => m.id)
				)
			: null;
	return datosDelServidor({ ...r, materias, avance });
};
