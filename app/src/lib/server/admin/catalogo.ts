/** Grados y materias para los formularios del panel. */
import { asc, count, eq } from 'drizzle-orm';
import type { Db } from '../db/cliente';
import * as t from '../db/schema';

export async function gradosYMaterias(db: Db) {
	const [grados, materias] = await Promise.all([
		db
			.select({ id: t.grado.id, nombre: t.grado.nombre, nivelId: t.grado.nivelId })
			.from(t.grado)
			.orderBy(asc(t.grado.orden)),
		db
			.select({
				id: t.materia.id,
				gradoId: t.materia.gradoId,
				nombre: t.materia.nombre,
				disponible: t.materia.disponible
			})
			.from(t.materia)
			.orderBy(asc(t.materia.orden))
	]);
	return grados.map((g) => ({ ...g, materias: materias.filter((m) => m.gradoId === g.id) }));
}

/** Año lectivo en curso (hora de Buenos Aires). */
export function anioActual(ahora = new Date()): number {
	return Number(
		new Intl.DateTimeFormat('es-AR', {
			year: 'numeric',
			timeZone: 'America/Argentina/Buenos_Aires'
		}).format(ahora)
	);
}

/** Conteos por materia para la vista del catálogo (una consulta agrupada por tabla). */
export async function resumenCatalogo(db: Db) {
	const contar = (tabla: typeof t.unidad | typeof t.semana | typeof t.evaluacion) =>
		db.select({ materiaId: tabla.materiaId, n: count() }).from(tabla).groupBy(tabla.materiaId);
	const [grados, unidades, semanas, evaluaciones, videos, descargas] = await Promise.all([
		gradosYMaterias(db),
		contar(t.unidad),
		contar(t.semana),
		contar(t.evaluacion),
		db
			.select({ materiaId: t.semana.materiaId, n: count() })
			.from(t.semanaVideo)
			.innerJoin(t.semana, eq(t.semana.id, t.semanaVideo.semanaId))
			.groupBy(t.semana.materiaId),
		db
			.select({ materiaId: t.descarga.materiaId, gradoId: t.descarga.gradoId, n: count() })
			.from(t.descarga)
			.groupBy(t.descarga.materiaId, t.descarga.gradoId)
	]);
	const de = (filas: { materiaId: string | null; n: number }[], id: string) =>
		filas.find((f) => f.materiaId === id)?.n ?? 0;
	return grados.map((g) => ({
		...g,
		descargasDelGrado: descargas.find((d) => d.gradoId === g.id && d.materiaId === null)?.n ?? 0,
		materias: g.materias.map((m) => ({
			...m,
			unidades: de(unidades, m.id),
			semanas: de(semanas, m.id),
			evaluaciones: de(evaluaciones, m.id),
			videos: de(videos, m.id),
			descargas: de(descargas, m.id)
		}))
	}));
}
