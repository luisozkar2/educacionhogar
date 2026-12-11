/**
 * Recorre todo el HTML de una materia. El contenido llega a D1 ya sanitizado (scripts/lib/sql.ts lo limpia al
 * generar los seed), así que en cada pedido solo se aplica mapearHtml con transformaciones baratas, como
 * reescribir los enlaces internos (enlaces.ts). sanearMateria (con el sanitizador) queda para los tests, que
 * comprueban que el contenido cargado ya está limpio: no lo importa ninguna página, así sanitize-html no entra
 * en el Worker.
 */
import { preparar } from '#lib/html.ts';
import type { MateriaCompleta } from './consultas';
import { mapearHtml } from './mapear-html';

/** Sanitiza todo el HTML de la materia (solo tests y scripts: en producción el seed ya viene limpio). */
export function sanearMateria(d: MateriaCompleta): MateriaCompleta {
	return mapearHtml(d, (h) => preparar(h));
}
