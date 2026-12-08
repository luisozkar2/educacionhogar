import { describe, expect, it } from 'vitest';
import { eq } from 'drizzle-orm';
import { getDb } from '../src/lib/server/db/cliente';
import { grado, materia, nivel, semana, unidad } from '../src/lib/server/db/schema';
import { D1Memoria } from './d1_memoria';

describe('esquema y migraciones', () => {
	it('las migraciones crean todas las tablas', () => {
		const d1 = new D1Memoria();
		const tablas = (
			d1.db.prepare("select name from sqlite_master where type='table'").all() as { name: string }[]
		).map((t) => t.name);
		for (const t of [
			'nivel',
			'grado',
			'materia',
			'unidad',
			'semana',
			'semana_libro',
			'semana_video',
			'libro',
			'descarga',
			'evaluacion',
			'tutora',
			'user',
			'session',
			'account',
			'verification',
			'familia_alumno',
			'alumno_grado',
			'docente_materia',
			'actividad'
		]) {
			expect(tablas).toContain(t);
		}
	});

	it('drizzle escribe y lee con json y claves foráneas', async () => {
		const db = getDb(new D1Memoria().comoD1());
		await db.insert(nivel).values({ id: 'primaria', nombre: 'Primaria', orden: 1 });
		await db
			.insert(grado)
			.values({ id: 'quinto', nivelId: 'primaria', nombre: '5.º grado', orden: 5 });
		await db.insert(materia).values({
			id: 'quinto/sociales',
			gradoId: 'quinto',
			clave: 'sociales',
			orden: 1,
			formato: 'primaria',
			nombre: 'Ciencias Sociales',
			icono: '🌎',
			titulo: 'Ciencias Sociales 5',
			heroH1: 'x',
			heroP: 'y',
			paleta: [['#000', '#fff']]
		});
		await db.insert(unidad).values({
			id: 'quinto/sociales/u1',
			materiaId: 'quinto/sociales',
			n: 1,
			ancla: 'u1',
			color: 'u1',
			titulo: 'U',
			corto: 'U'
		});
		await db.insert(semana).values({
			id: 'quinto/sociales/s1',
			materiaId: 'quinto/sociales',
			unidadId: 'quinto/sociales/u1',
			n: 1,
			orden: 1,
			titulo: 'S',
			leer: ['<strong>a</strong>']
		});
		const [m] = await db.select().from(materia).where(eq(materia.id, 'quinto/sociales'));
		expect(m?.paleta).toEqual([['#000', '#fff']]);
		const [s] = await db.select().from(semana);
		expect(s?.leer).toEqual(['<strong>a</strong>']);
		await expect(
			db.insert(semana).values({ id: 'x', materiaId: 'no-existe', n: 2, orden: 1, titulo: 'S' })
		).rejects.toThrow();
	});
});
