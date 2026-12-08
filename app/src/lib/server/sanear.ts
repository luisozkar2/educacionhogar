/**
 * Sanitiza todo el HTML de una materia antes de mandarlo a los componentes (que lo muestran con {@html}).
 * Se hace en el servidor para no mandar el sanitizador al navegador.
 * `despues` se aplica a cada HTML ya saneado (por ejemplo, para reescribir los enlaces internos).
 */
import { preparar as prepararHtml } from '#lib/html.ts';
import type { MateriaCompleta } from './consultas';

export function sanearMateria(
	d: MateriaCompleta,
	despues: (html: string) => string = (h) => h
): MateriaCompleta {
	const preparar = (h: string) => despues(prepararHtml(h));
	const p = (h: string | null | undefined) => (h == null ? h : preparar(h));
	const lista = (l: string[] | null) => (l ? l.map((x) => preparar(x)) : l);
	const m = d.materia;
	return {
		...d,
		grado: { ...d.grado, notasHtml: p(d.grado.notasHtml) ?? null },
		materia: {
			...m,
			introHtml: p(m.introHtml) ?? null,
			rutinaHtml: p(m.rutinaHtml) ?? null,
			notasHtml: p(m.notasHtml) ?? null,
			descargasTexto: p(m.descargasTexto) ?? null,
			clavesHtml: p(m.clavesHtml) ?? null,
			anteojos: lista(m.anteojos),
			anexo: m.anexo ? { ...m.anexo, html: preparar(m.anexo.html) } : null
		},
		unidades: d.unidades.map((u) => ({ ...u, resumenHtml: p(u.resumenHtml) ?? null })),
		semanas: d.semanas.map((s) => ({
			...s,
			leer: lista(s.leer),
			recordar: lista(s.recordar),
			actividades: lista(s.actividades),
			carpeta: lista(s.carpeta),
			bibliaTexto: lista(s.bibliaTexto),
			bibliaPregunta: p(s.bibliaPregunta) ?? null,
			imagen: s.imagen ? { ...s.imagen, pie: preparar(s.imagen.pie) } : null,
			datos: s.datos.map((x) => ({
				etiquetaHtml: preparar(x.etiquetaHtml),
				valorHtml: preparar(x.valorHtml)
			})),
			secciones: s.secciones.map((x) => ({ ...x, html: preparar(x.html) }))
		})),
		evaluaciones: d.evaluaciones.map((e) => ({
			...e,
			consignas: lista(e.consignas),
			claves: lista(e.claves),
			html: p(e.html) ?? null
		})),
		descargas: d.descargas.map((x) => ({ ...x, tituloHtml: preparar(x.tituloHtml) }))
	};
}
