/** Seguimiento de semanas hechas (todos los grados): marcar, desmarcar, validación y que una recarga del catálogo no lo borre. */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { sqlUsuariosDev } from '../scripts/seed_usuarios';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import {
	avancePorMateria,
	conSeguimiento,
	marcarSemana,
	semanasHechas
} from '../src/lib/server/seguimiento';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
const PRIMARIA = readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8');
let d1: D1Memoria;
let db: Db;

beforeAll(async () => {
	d1 = new D1Memoria();
	d1.db.exec(PRIMARIA);
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
	d1.db.exec(await sqlUsuariosDev());
	db = getDb(d1.comoD1());
});

describe('seguimiento de semanas', () => {
	it('tienen seguimiento todos los grados con contenido', () => {
		expect(conSeguimiento('segundo')).toBe(true);
		for (const g of ['cuarto', 'quinto', 'sexto', 'septimo']) expect(conSeguimiento(g)).toBe(true);
		expect(conSeguimiento('octavo')).toBe(true);
		expect(conSeguimiento('noveno')).toBe(false);
	});

	it('marca, es idempotente y desmarca', async () => {
		const u = 'dev-familia';
		expect(await semanasHechas(db, u, 'segundo/lengua')).toEqual([]);
		expect(await marcarSemana(db, u, 'segundo/lengua', 'segundo/lengua/s1', true)).toBe(true);
		expect(await marcarSemana(db, u, 'segundo/lengua', 'segundo/lengua/s1', true)).toBe(true);
		expect(await marcarSemana(db, u, 'segundo/lengua', 'segundo/lengua/s2', true)).toBe(true);
		expect((await semanasHechas(db, u, 'segundo/lengua')).sort()).toEqual([
			'segundo/lengua/s1',
			'segundo/lengua/s2'
		]);
		expect(await marcarSemana(db, u, 'segundo/lengua', 'segundo/lengua/s2', false)).toBe(true);
		expect(await semanasHechas(db, u, 'segundo/lengua')).toEqual(['segundo/lengua/s1']);
	});

	it('las marcas son de cada cuenta y de cada materia', async () => {
		expect(await semanasHechas(db, 'dev-alumno', 'segundo/lengua')).toEqual([]);
		expect(await semanasHechas(db, 'dev-familia', 'segundo/matematica')).toEqual([]);
	});

	it('rechaza una semana de otra materia o inexistente', async () => {
		const u = 'dev-familia';
		expect(await marcarSemana(db, u, 'segundo/lengua', 'segundo/matematica/s1', true)).toBe(false);
		expect(await marcarSemana(db, u, 'segundo/lengua', 'segundo/lengua/s999', true)).toBe(false);
		expect(await semanasHechas(db, u, 'segundo/matematica')).toEqual([]);
	});

	it('avance por materia', async () => {
		const a = await avancePorMateria(db, 'dev-familia', ['segundo/lengua', 'segundo/matematica']);
		expect(a['segundo/lengua'].hechas).toBe(1);
		expect(a['segundo/lengua'].total).toBeGreaterThan(1);
		expect(a['segundo/matematica'].hechas).toBe(0);
		expect(await avancePorMateria(db, 'dev-familia', [])).toEqual({});
	});

	it('volver a cargar el catálogo no borra las marcas', async () => {
		d1.db.exec(PRIMARIA);
		expect(await semanasHechas(db, 'dev-familia', 'segundo/lengua')).toEqual(['segundo/lengua/s1']);
	});
});
