/** Controles de acceso para los load de las páginas (403 con el mensaje que ve la familia). */
import { error } from '@sveltejs/kit';
import { puedeVerGrado, puedeVerMateria, SIN_ACCESO, type Alcance } from './acceso';

export function alcanceDe(locals: App.Locals): Alcance {
	return locals.alcance ?? SIN_ACCESO;
}

export function exigirGrado(locals: App.Locals, gradoId: string): void {
	if (!puedeVerGrado(alcanceDe(locals), gradoId)) error(403, 'No tenés acceso a este grado.');
}

export function exigirMateria(locals: App.Locals, gradoId: string, clave: string): void {
	exigirGrado(locals, gradoId);
	if (!puedeVerMateria(alcanceDe(locals), gradoId, clave))
		error(403, 'No tenés acceso a esta materia.');
}
