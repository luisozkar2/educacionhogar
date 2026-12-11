/**
 * Carga de las páginas de materia, igual para primaria y secundaria: el índice (/<nivel>/<grado>/<materia>)
 * y la página de cada semana (…/semana-N), con su acción para marcarla como hecha.
 */
import { error, fail, redirect, type RequestEvent } from '@sveltejs/kit';
import { numeroDeSemana, urlMateria, urlSemana } from '#lib/rutas.ts';
import { soloServidor } from '#lib/solo-servidor.ts';
import { contenido } from './consultas';
import { db } from './db/index';
import { reescribirEnlaces } from './enlaces';
import { campo } from './formularios';
import { exigirMateria } from './guardas';
import { mapearHtml } from './mapear-html';
import { conSeguimiento, marcarSemana, semanasHechas } from './seguimiento';

type Params = { grado: string; materia: string; n?: string };

async function cargar(nivelId: string, params: Params, locals: App.Locals, n: number | null) {
	exigirMateria(locals, params.grado, params.materia);
	const d = await contenido.materia(db(), params.grado, params.materia);
	if (!d || d.grado.nivelId !== nivelId) error(404, 'No encontramos esa materia');
	if (n !== null && !d.semanas.some((s) => s.n === n)) error(404, 'No encontramos esa semana');
	const base = urlMateria(nivelId, params.grado, params.materia);
	const hechas =
		conSeguimiento(params.grado) && locals.usuario
			? await semanasHechas(db(), locals.usuario.id, d.materia.id)
			: null;
	// el HTML ya viene sanitizado del seed: solo se reescriben los enlaces internos
	return { d: soloServidor(mapearHtml(d, reescribirEnlaces(d, base, n))), hechas };
}

/** Índice de la materia: introducción, una tarjeta por semana y las claves. */
export function cargarIndice(nivelId: string, params: Params, locals: App.Locals) {
	return cargar(nivelId, params, locals, null);
}

/** Página de una semana (404 si el número no es válido o la semana no existe). */
export async function cargarSemana(nivelId: string, params: Params, locals: App.Locals) {
	const n = numeroDeSemana(params.n ?? '');
	if (n === null) error(404, 'No encontramos esa semana');
	return { ...(await cargar(nivelId, params, locals, n)), n };
}

/** Acción ?/hecha: marca o desmarca la semana. Sin JS vuelve a la semana; con JS (fetch) responde JSON. */
export async function accionHecha(
	nivelId: string,
	{ params, locals, request }: Pick<RequestEvent<Params>, 'params' | 'locals' | 'request'>
) {
	exigirMateria(locals, params.grado, params.materia);
	if (!conSeguimiento(params.grado) || !locals.usuario)
		error(404, 'Este grado no tiene seguimiento de semanas.');
	const n = numeroDeSemana(params.n ?? '');
	if (n === null) error(404, 'No encontramos esa semana');
	const hecha = campo(await request.formData(), 'hecha') === '1';
	const materiaId = `${params.grado}/${params.materia}`;
	const ok = await marcarSemana(db(), locals.usuario.id, materiaId, `${materiaId}/s${n}`, hecha);
	if (!ok) return fail(400, { error: 'Esa semana no es de esta materia.' });
	redirect(303, `${urlSemana(urlMateria(nivelId, params.grado, params.materia), n)}#marcar`);
}
