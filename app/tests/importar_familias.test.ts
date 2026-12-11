/**
 * Importación de familias desde la PC (scripts/importar_familias.ts): el SQL generado crea las mismas cuentas y
 * vínculos que el panel, y las contraseñas generadas sirven para ingresar.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { sqlDeImportacion } from '../scripts/lib/importacion_sql';
import { analizarCsv } from '../src/lib/server/admin/csv';
import { planDeImportacion } from '../src/lib/server/admin/importacion';
import { crearAuth } from '../src/lib/server/auth/crear';
import { getDb } from '../src/lib/server/db/cliente';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
let d1: D1Memoria;

beforeAll(() => {
	d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
});

const contar = (sql: string) => (d1.db.prepare(sql).get() as { n: number }).n;

describe('importar familias desde la PC', () => {
	it('crea las cuentas, los vínculos y todas las materias; las contraseñas sirven', async () => {
		const grados = d1.db.prepare('SELECT id, nombre FROM grado').all() as {
			id: string;
			nombre: string;
		}[];
		const csv = readFileSync(join(APP, 'seed', 'ejemplo_familias.csv'), 'utf8');
		const a = analizarCsv(csv, grados, new Map(), 2027);
		expect(a.valido).toBe(true);
		const plan = planDeImportacion(a);
		d1.db.exec(await sqlDeImportacion(plan));

		const familias = plan.altas.filter((x) => x.rol === 'familia').length;
		expect(contar("SELECT count(*) n FROM user WHERE role = 'familia'")).toBe(familias);
		expect(contar("SELECT count(*) n FROM user WHERE role = 'alumno'")).toBe(a.filas.length);
		expect(contar('SELECT count(*) n FROM familia_alumno')).toBe(a.filas.length);
		expect(contar('SELECT count(*) n FROM alumno_grado')).toBe(a.filas.length);
		const materias = contar('SELECT count(*) n FROM materia');
		expect(contar('SELECT count(*) n FROM docente_materia')).toBe(plan.altas.length * materias);

		const auth = crearAuth({
			db: getDb(d1.comoD1()),
			secreto: 'secreto-de-prueba-de-al-menos-32-caracteres!!',
			url: 'http://localhost:5173',
			mailer: { enviar: () => Promise.resolve() }
		});
		const c = plan.claves[0];
		const r = await auth.api.signInEmail({ body: { email: c.email, password: c.clave } });
		expect(r.user.email).toBe(c.email);
	});
});
