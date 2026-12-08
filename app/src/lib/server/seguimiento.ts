/**
 * Seguimiento de semanas hechas: cada cuenta marca las semanas que ya terminó. El estado es por cuenta
 * (la familia ve sus marcas en cualquier dispositivo). Está en todos los grados (GRADOS_CON_SEGUIMIENTO).
 */
import { and, eq, inArray } from 'drizzle-orm';
import type { Db } from './db/cliente';
import { semana, semanaHecha } from './db/schema';

export const GRADOS_CON_SEGUIMIENTO: ReadonlySet<string> = new Set([
	'segundo',
	'cuarto',
	'quinto',
	'sexto',
	'septimo',
	'octavo'
]);

export function conSeguimiento(gradoId: string): boolean {
	return GRADOS_CON_SEGUIMIENTO.has(gradoId);
}

/** Ids de las semanas de la materia que la cuenta marcó como hechas. */
export async function semanasHechas(
	db: Db,
	usuarioId: string,
	materiaId: string
): Promise<string[]> {
	const filas = await db
		.select({ id: semanaHecha.semanaId })
		.from(semanaHecha)
		.innerJoin(semana, eq(semana.id, semanaHecha.semanaId))
		.where(and(eq(semanaHecha.usuarioId, usuarioId), eq(semana.materiaId, materiaId)));
	return filas.map((f) => f.id);
}

/** Cantidad de semanas hechas y totales por materia (para la página del grado). */
export async function avancePorMateria(
	db: Db,
	usuarioId: string,
	materiaIds: string[]
): Promise<Record<string, { hechas: number; total: number }>> {
	const r: Record<string, { hechas: number; total: number }> = {};
	if (!materiaIds.length) return r;
	const [todas, hechas] = await Promise.all([
		db
			.select({ id: semana.id, materiaId: semana.materiaId })
			.from(semana)
			.where(inArray(semana.materiaId, materiaIds)),
		db
			.select({ id: semanaHecha.semanaId })
			.from(semanaHecha)
			.where(eq(semanaHecha.usuarioId, usuarioId))
	]);
	const marcadas = new Set(hechas.map((h) => h.id));
	for (const s of todas) {
		const a = (r[s.materiaId] ??= { hechas: 0, total: 0 });
		a.total++;
		if (marcadas.has(s.id)) a.hechas++;
	}
	return r;
}

/**
 * Marca o desmarca una semana. Devuelve false si la semana no es de esa materia (no se graba nada).
 * Es idempotente: marcar dos veces deja una sola fila.
 */
export async function marcarSemana(
	db: Db,
	usuarioId: string,
	materiaId: string,
	semanaId: string,
	hecha: boolean
): Promise<boolean> {
	const [s] = await db
		.select({ id: semana.id })
		.from(semana)
		.where(and(eq(semana.id, semanaId), eq(semana.materiaId, materiaId)));
	if (!s) return false;
	if (hecha) {
		await db.insert(semanaHecha).values({ usuarioId, semanaId }).onConflictDoNothing();
	} else {
		await db
			.delete(semanaHecha)
			.where(and(eq(semanaHecha.usuarioId, usuarioId), eq(semanaHecha.semanaId, semanaId)));
	}
	return true;
}
