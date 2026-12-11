/**
 * Consultas de lectura del catálogo. Una materia completa se arma con una consulta por tabla
 * (filtrando por materia), sin consultas por semana.
 */
import { and, asc, eq, inArray, isNull } from 'drizzle-orm';
import type { Libro } from '#lib/libros.ts';
import type { Db } from './db/cliente';
import * as t from './db/schema';
import { enMemoria } from './memoria';

export type Nivel = typeof t.nivel.$inferSelect;
export type Grado = typeof t.grado.$inferSelect;
export type Materia = typeof t.materia.$inferSelect;
export type Unidad = typeof t.unidad.$inferSelect;
export type Evaluacion = typeof t.evaluacion.$inferSelect;
export type Descarga = typeof t.descarga.$inferSelect;
export type Tutora = typeof t.tutora.$inferSelect;

export interface SemanaCompleta extends Omit<typeof t.semana.$inferSelect, 'materiaId'> {
	datos: { etiquetaHtml: string; valorHtml: string }[];
	secciones: { id: string; ancla: string | null; tipo: string; titulo: string; html: string }[];
	libros: { libro: Libro; desde: number; hasta: number }[];
	videos: {
		youtubeId: string | null;
		url: string;
		titulo: string;
		canal: string | null;
		seccionId: string | null;
	}[];
	audios: { titulo: string; url: string; detalle: string | null }[];
}

export interface MateriaCompleta {
	grado: Grado;
	materia: Materia;
	unidades: Unidad[];
	semanas: SemanaCompleta[];
	evaluaciones: Evaluacion[];
	descargas: Descarga[];
	tutoras: Tutora[];
}

export async function listarNiveles(db: Db) {
	const [niveles, grados, materias] = await Promise.all([
		db.select().from(t.nivel).orderBy(asc(t.nivel.orden)),
		db.select().from(t.grado).orderBy(asc(t.grado.orden)),
		db
			.select({
				id: t.materia.id,
				gradoId: t.materia.gradoId,
				clave: t.materia.clave,
				nombre: t.materia.nombre
			})
			.from(t.materia)
			.orderBy(asc(t.materia.orden))
	]);
	return niveles.map((n) => ({
		...n,
		grados: grados
			.filter((g) => g.nivelId === n.id)
			.map((g) => ({ ...g, materias: materias.filter((m) => m.gradoId === g.id) }))
	}));
}

export async function cargarGrado(db: Db, nivelId: string, gradoId: string) {
	const [grado] = await db
		.select()
		.from(t.grado)
		.where(and(eq(t.grado.id, gradoId), eq(t.grado.nivelId, nivelId)));
	if (!grado) return null;
	const materias = await db
		.select()
		.from(t.materia)
		.where(eq(t.materia.gradoId, gradoId))
		.orderBy(asc(t.materia.orden));
	const tutorasPorMateria = materias.length
		? await db
				.select({ materiaId: t.tutoraMateria.materiaId, tutora: t.tutora })
				.from(t.tutoraMateria)
				.innerJoin(t.tutora, eq(t.tutora.id, t.tutoraMateria.tutoraId))
				.where(
					inArray(
						t.tutoraMateria.materiaId,
						materias.map((m) => m.id)
					)
				)
				.orderBy(asc(t.tutoraMateria.orden))
		: [];
	return {
		grado,
		materias: materias.map((m) => ({
			...m,
			tutoras: tutorasPorMateria.filter((x) => x.materiaId === m.id).map((x) => x.tutora)
		}))
	};
}

export async function cargarMateria(
	db: Db,
	gradoId: string,
	clave: string
): Promise<MateriaCompleta | null> {
	const [fila] = await db
		.select({ materia: t.materia, grado: t.grado })
		.from(t.materia)
		.innerJoin(t.grado, eq(t.grado.id, t.materia.gradoId))
		.where(and(eq(t.materia.gradoId, gradoId), eq(t.materia.clave, clave)));
	if (!fila) return null;
	const mid = fila.materia.id;
	const deSemana = eq(t.semana.materiaId, mid);

	const [
		unidades,
		semanas,
		datos,
		secciones,
		libros,
		videos,
		audios,
		evaluaciones,
		descargasMateria,
		tutoras
	] = await Promise.all([
		db.select().from(t.unidad).where(eq(t.unidad.materiaId, mid)).orderBy(asc(t.unidad.n)),
		db.select().from(t.semana).where(eq(t.semana.materiaId, mid)).orderBy(asc(t.semana.n)),
		db
			.select({
				semanaId: t.semanaDato.semanaId,
				etiquetaHtml: t.semanaDato.etiquetaHtml,
				valorHtml: t.semanaDato.valorHtml
			})
			.from(t.semanaDato)
			.innerJoin(t.semana, eq(t.semana.id, t.semanaDato.semanaId))
			.where(deSemana)
			.orderBy(asc(t.semanaDato.orden)),
		db
			.select({
				semanaId: t.semanaSeccion.semanaId,
				id: t.semanaSeccion.id,
				ancla: t.semanaSeccion.ancla,
				tipo: t.semanaSeccion.tipo,
				titulo: t.semanaSeccion.titulo,
				html: t.semanaSeccion.html
			})
			.from(t.semanaSeccion)
			.innerJoin(t.semana, eq(t.semana.id, t.semanaSeccion.semanaId))
			.where(deSemana)
			.orderBy(asc(t.semanaSeccion.orden)),
		db
			.select({
				semanaId: t.semanaLibro.semanaId,
				desde: t.semanaLibro.desde,
				hasta: t.semanaLibro.hasta,
				libro: t.libro
			})
			.from(t.semanaLibro)
			.innerJoin(t.semana, eq(t.semana.id, t.semanaLibro.semanaId))
			.innerJoin(t.libro, eq(t.libro.id, t.semanaLibro.libroId))
			.where(deSemana)
			.orderBy(asc(t.semanaLibro.orden)),
		db
			.select({
				semanaId: t.semanaVideo.semanaId,
				youtubeId: t.semanaVideo.youtubeId,
				url: t.semanaVideo.url,
				titulo: t.semanaVideo.titulo,
				canal: t.semanaVideo.canal,
				seccionId: t.semanaVideo.seccionId
			})
			.from(t.semanaVideo)
			.innerJoin(t.semana, eq(t.semana.id, t.semanaVideo.semanaId))
			.where(deSemana)
			.orderBy(asc(t.semanaVideo.orden)),
		db
			.select({
				semanaId: t.semanaAudio.semanaId,
				titulo: t.semanaAudio.titulo,
				url: t.semanaAudio.url,
				detalle: t.semanaAudio.detalle
			})
			.from(t.semanaAudio)
			.innerJoin(t.semana, eq(t.semana.id, t.semanaAudio.semanaId))
			.where(deSemana)
			.orderBy(asc(t.semanaAudio.orden)),
		db
			.select()
			.from(t.evaluacion)
			.where(eq(t.evaluacion.materiaId, mid))
			.orderBy(asc(t.evaluacion.n)),
		db
			.select()
			.from(t.descarga)
			.where(eq(t.descarga.materiaId, mid))
			.orderBy(asc(t.descarga.orden)),
		db
			.select({ tutora: t.tutora })
			.from(t.tutoraMateria)
			.innerJoin(t.tutora, eq(t.tutora.id, t.tutoraMateria.tutoraId))
			.where(eq(t.tutoraMateria.materiaId, mid))
			.orderBy(asc(t.tutoraMateria.orden))
	]);

	// Sin lista propia, la materia usa la bibliografía del grado (DESCARGAS de grado.py).
	const descargas = descargasMateria.length
		? descargasMateria
		: await db
				.select()
				.from(t.descarga)
				.where(and(eq(t.descarga.gradoId, gradoId), isNull(t.descarga.materiaId)))
				.orderBy(asc(t.descarga.orden));

	const agrupar = <T extends { semanaId: string }>(filas: T[]) => {
		const m = new Map<string, Omit<T, 'semanaId'>[]>();
		for (const { semanaId, ...resto } of filas) {
			const lista = m.get(semanaId) ?? [];
			lista.push(resto);
			m.set(semanaId, lista);
		}
		return (id: string) => m.get(id) ?? [];
	};
	const datosDe = agrupar(datos);
	const seccionesDe = agrupar(secciones);
	const librosDe = agrupar(libros);
	const videosDe = agrupar(videos);
	const audiosDe = agrupar(audios);

	return {
		grado: fila.grado,
		materia: fila.materia,
		unidades,
		semanas: semanas.map(({ materiaId: _m, ...s }) => ({
			...s,
			datos: datosDe(s.id),
			secciones: seccionesDe(s.id),
			libros: librosDe(s.id).map((l) => ({ libro: l.libro, desde: l.desde, hasta: l.hasta })),
			videos: videosDe(s.id),
			audios: audiosDe(s.id)
		})),
		evaluaciones,
		descargas,
		tutoras: tutoras.map((x) => x.tutora)
	};
}

export async function listarTutoras(db: Db) {
	const [tutoras, ajuste] = await Promise.all([
		db.select().from(t.tutora).orderBy(asc(t.tutora.orden)),
		db.select().from(t.ajuste).where(eq(t.ajuste.clave, 'whatsapp_tutoras'))
	]);
	return { tutoras, whatsappGeneral: ajuste[0]?.valor ?? null };
}

/**
 * Las mismas lecturas con el caché del isolate (ver memoria.ts): las usan las páginas. El panel lee
 * directo de la base y, después de editar, vacía el caché (`olvidarContenido`).
 */
export const contenido = {
	niveles: (db: Db) => enMemoria(db, 'niveles', () => listarNiveles(db)),
	grado: (db: Db, nivelId: string, gradoId: string) =>
		enMemoria(db, `grado:${nivelId}/${gradoId}`, () => cargarGrado(db, nivelId, gradoId)),
	materia: (db: Db, gradoId: string, clave: string) =>
		enMemoria(db, `materia:${gradoId}/${clave}`, () => cargarMateria(db, gradoId, clave)),
	tutoras: (db: Db) => enMemoria(db, 'tutoras', () => listarTutoras(db))
};
