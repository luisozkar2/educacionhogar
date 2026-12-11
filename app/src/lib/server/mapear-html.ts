/**
 * Aplica una función a cada campo HTML de una materia (los mismos que limpia scripts/lib/sql.ts al generar los
 * seed). Sin dependencias: lo usa cada página de materia para reescribir los enlaces internos.
 */
import type { MateriaCompleta } from './consultas';

export function mapearHtml(d: MateriaCompleta, f: (html: string) => string): MateriaCompleta {
	const p = (h: string | null | undefined) => (h == null ? null : f(h));
	const lista = (l: string[] | null) => (l ? l.map((x) => f(x)) : l);
	const m = d.materia;
	return {
		...d,
		grado: { ...d.grado, notasHtml: p(d.grado.notasHtml) },
		materia: {
			...m,
			introHtml: p(m.introHtml),
			rutinaHtml: p(m.rutinaHtml),
			notasHtml: p(m.notasHtml),
			descargasTexto: p(m.descargasTexto),
			clavesHtml: p(m.clavesHtml),
			anteojos: lista(m.anteojos),
			anexo: m.anexo ? { ...m.anexo, html: f(m.anexo.html) } : null
		},
		unidades: d.unidades.map((u) => ({ ...u, resumenHtml: p(u.resumenHtml) })),
		semanas: d.semanas.map((s) => ({
			...s,
			leer: lista(s.leer),
			recordar: lista(s.recordar),
			actividades: lista(s.actividades),
			carpeta: lista(s.carpeta),
			bibliaTexto: lista(s.bibliaTexto),
			bibliaPregunta: p(s.bibliaPregunta),
			imagen: s.imagen ? { ...s.imagen, pie: f(s.imagen.pie) } : null,
			datos: s.datos.map((x) => ({ etiquetaHtml: f(x.etiquetaHtml), valorHtml: f(x.valorHtml) })),
			secciones: s.secciones.map((x) => ({ ...x, html: f(x.html) }))
		})),
		evaluaciones: d.evaluaciones.map((e) => ({
			...e,
			consignas: lista(e.consignas),
			claves: lista(e.claves),
			html: p(e.html)
		})),
		descargas: d.descargas.map((x) => ({ ...x, tituloHtml: f(x.tituloHtml) }))
	};
}
