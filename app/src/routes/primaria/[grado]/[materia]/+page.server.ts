import { error, fail, redirect } from '@sveltejs/kit';
import { cargarMateria } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import { exigirMateria } from '#lib/server/guardas.ts';
import { sanearMateria } from '#lib/server/sanear.ts';
import { conSeguimiento, marcarSemana, semanasHechas } from '#lib/server/seguimiento.ts';
import type { Actions, PageServerLoad } from './$types';

// Solo servidor: el comportamiento está en static/js/plataforma.js (ver Plataforma.svelte).
export const csr = false;

export const load: PageServerLoad = async ({ params, locals }) => {
	exigirMateria(locals, params.grado, params.materia);
	const d = await cargarMateria(db(), params.grado, params.materia);
	if (!d || d.grado.nivelId !== 'primaria') error(404, 'No encontramos esa materia');
	const hechas =
		conSeguimiento(params.grado) && locals.usuario
			? await semanasHechas(db(), locals.usuario.id, d.materia.id)
			: null;
	return { d: sanearMateria(d), hechas };
};

export const actions: Actions = {
	// Marca o desmarca una semana como hecha. Sin JS vuelve a la semana; con JS (fetch) responde JSON.
	hecha: async ({ params, locals, request }) => {
		exigirMateria(locals, params.grado, params.materia);
		if (!conSeguimiento(params.grado) || !locals.usuario)
			error(404, 'Este grado no tiene seguimiento de semanas.');
		const f = await request.formData();
		const semanaId = campo(f, 'semana');
		const hecha = campo(f, 'hecha') === '1';
		const materiaId = `${params.grado}/${params.materia}`;
		const ok = await marcarSemana(db(), locals.usuario.id, materiaId, semanaId, hecha);
		if (!ok) return fail(400, { error: 'Esa semana no es de esta materia.' });
		const n = semanaId.split('/').pop()?.replace(/^s/, '') ?? '';
		redirect(303, `/primaria/${params.grado}/${params.materia}#s${n}`);
	}
};
