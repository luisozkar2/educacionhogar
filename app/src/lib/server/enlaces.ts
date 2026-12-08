/**
 * Enlaces internos del contenido cuando cada semana tiene su propia página.
 * El HTML importado del sitio original enlaza anclas de la misma página («#s5», «#teoria-s3», «#p1»).
 * Con una página por semana, esas anclas quedan en otra página: acá se reescriben.
 */
import { urlSemana } from '#lib/rutas.ts';
import type { MateriaCompleta } from './consultas';

/** Semana en la que queda cada ancla: la semana (s3), sus secciones y las evaluaciones que van después. */
export function anclasPorSemana(d: MateriaCompleta): Map<string, number> {
	const r = new Map<string, number>();
	for (const s of d.semanas) {
		r.set(`s${s.n}`, s.n);
		for (const x of s.secciones) if (x.ancla) r.set(x.ancla, s.n);
	}
	for (const e of d.evaluaciones) if (e.despuesDeSemana !== null) r.set(e.ancla, e.despuesDeSemana);
	return r;
}

/**
 * Devuelve una función que reescribe los href="#ancla" de un HTML ya saneado.
 * - Ancla de otra semana: a su página (sin «#» si es la semana misma).
 * - Ancla del índice (intro, unidades, claves…) vista desde una semana: al índice.
 * - Ancla de la misma página: queda igual.
 * base: URL del índice de la materia; actual: semana de la página (null en el índice).
 */
export function reescribirEnlaces(
	d: MateriaCompleta,
	base: string,
	actual: number | null
): (html: string) => string {
	const anclas = anclasPorSemana(d);
	return (html) =>
		html.replace(/href="#([^"]+)"/g, (todo, ancla: string) => {
			const n = anclas.get(decodeURIComponent(ancla));
			if (n === undefined) return actual === null ? todo : `href="${base}#${ancla}"`;
			if (n === actual) return todo;
			return `href="${urlSemana(base, n)}${ancla === `s${n}` ? '' : `#${ancla}`}"`;
		});
}
