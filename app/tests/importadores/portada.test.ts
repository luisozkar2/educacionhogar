/**
 * Importación de la portada: todas las tarjetas de planificaciones/index.html quedan en nivel y grado,
 * y los números de la portada (niveles, materias) salen iguales desde la base.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { importarOctavo, sqlOctavo } from '../../scripts/importar_octavo';
import { leerPortada, sqlPortada } from '../../scripts/importar_portada';
import { D1Memoria } from '../d1_memoria';

const APP = join(import.meta.dirname, '..', '..');
const html = readFileSync(join(APP, '..', 'planificaciones', 'index.html'), 'utf8');
const p = leerPortada(html);
let d1: D1Memoria;

beforeAll(() => {
	d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(sqlOctavo(importarOctavo()));
	d1.db.exec(sqlPortada(p));
});

describe('importación de la portada', () => {
	it('lee los dos niveles y los seis grados', () => {
		expect(p.niveles.map((n) => n.id)).toEqual(['primaria', 'secundaria']);
		expect(p.grados.map((g) => g.id)).toEqual([
			'segundo',
			'cuarto',
			'quinto',
			'sexto',
			'septimo',
			'octavo'
		]);
		expect(p.grados.find((g) => g.id === 'octavo')?.subnivel).toBe('1.º año NES');
	});

	it('cada tarjeta actualiza un grado que existe y queda completa', () => {
		const filas = d1.db
			.prepare(
				'SELECT id, icono, color, portada_html, materias_portada, dato_portada FROM grado ORDER BY orden'
			)
			.all() as Record<string, string | null>[];
		expect(filas).toHaveLength(p.grados.length);
		for (const f of filas) {
			expect(f.icono && f.color && f.portada_html && f.dato_portada, f.id ?? '').toBeTruthy();
			expect(JSON.parse(f.materias_portada ?? '[]')).not.toHaveLength(0);
		}
	});

	it('los números de la portada coinciden con la base', () => {
		const n = (sql: string) => (d1.db.prepare(sql).get() as { n: number }).n;
		const numeros = [...html.matchAll(/<div><b>(\d+)<\/b><span>([^<]+)<\/span><\/div>/g)].map(
			(m) => [m[2], Number(m[1])]
		);
		expect(Object.fromEntries(numeros)).toMatchObject({
			niveles: n('SELECT count(DISTINCT nivel_id) n FROM grado'),
			materias: n('SELECT count(*) n FROM materia')
		});
	});
});
