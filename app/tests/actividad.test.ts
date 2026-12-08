/** «En línea» del panel: qué cuenta como actividad, cada cuánto se escribe, nombres de páginas y listados. */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { sqlUsuariosDev } from '../scripts/seed_usuarios';
import {
	actividadDe,
	anotarActividad,
	cargarCatalogo,
	contarEnLinea,
	cuentaComoActividad,
	describirPagina,
	dispositivo,
	listarActividad,
	olvidarEscrituras,
	sesionesAbiertas
} from '../src/lib/server/actividad';
import { listarUsuarios } from '../src/lib/server/admin/usuarios';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import { haceCuanto } from '../src/lib/tiempo';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
const MIN = 60_000;
let d1: D1Memoria;
let db: Db;

beforeAll(async () => {
	d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
	d1.db.exec(await sqlUsuariosDev());
	db = getDb(d1.comoD1());
});

beforeEach(() => {
	d1.db.exec('DELETE FROM actividad');
	olvidarEscrituras();
});

describe('actividad', () => {
	it.each([
		['GET', '/primaria/quinto/lengua/semana-3', true],
		['GET', '/', true],
		['POST', '/primaria/quinto/lengua/semana-3', false],
		['GET', '/archivos/bibliografia/x.pdf', false],
		['GET', '/_app/immutable/a.js', false],
		['GET', '/api/auth/reset-password/x', false],
		['GET', '/logo-blanco.svg', false],
		['GET', '/salir', false]
	])('%s %s cuenta: %s', (metodo, ruta, si) => {
		expect(cuentaComoActividad(metodo, ruta)).toBe(si);
	});

	it('escribe como mucho cada 2 minutos por cuenta, aunque haya varios isolates', async () => {
		const t0 = Date.UTC(2026, 11, 8, 15);
		expect(await anotarActividad(db, 'dev-familia', '/primaria/quinto', t0)).toBe(true);
		expect(await anotarActividad(db, 'dev-familia', '/primaria/quinto/lengua', t0 + MIN)).toBe(
			false
		);
		olvidarEscrituras(); // otro isolate: no tiene el mapa, la condición del UPSERT frena igual
		await anotarActividad(db, 'dev-familia', '/primaria/quinto/lengua', t0 + MIN);
		expect((await actividadDe(db, 'dev-familia'))?.pagina).toBe('Materias de 5.º grado');
		expect(await anotarActividad(db, 'dev-familia', '/primaria/quinto/lengua', t0 + 3 * MIN)).toBe(
			true
		);
		const a = await actividadDe(db, 'dev-familia');
		expect(a?.en.getTime()).toBe(t0 + 3 * MIN);
		expect(a?.pagina).toMatch(/^Lengua.* · 5\.º grado$/);
	});

	it('nombra las páginas', async () => {
		const c = await cargarCatalogo(db);
		expect(describirPagina('/', c)).toBe('Inicio');
		expect(describirPagina('/admin/usuarios/x', c)).toBe('Panel de administración');
		expect(describirPagina('/secundaria/octavo/historia/semana-4', c)).toMatch(
			/^Historia.* · 8\.º.* · Semana 4$/
		);
		expect(describirPagina('/secundaria/octavo/tutoras', c)).toMatch(/^Tutoras de 8/);
		expect(describirPagina('/otra/cosa', c)).toBe('/otra/cosa');
	});

	it('en línea: actividad de los últimos 5 minutos; el listado muestra las últimas 24 horas', async () => {
		const ahora = Date.now();
		await anotarActividad(db, 'dev-familia', '/', ahora - MIN);
		await anotarActividad(db, 'dev-alumno', '/', ahora - 10 * MIN);
		await anotarActividad(db, 'dev-docente', '/', ahora - 25 * 60 * MIN);
		expect(await contarEnLinea(db, ahora)).toBe(1);
		const l = await listarActividad(db, ahora);
		expect(l.map((x) => [x.id, x.enLinea])).toEqual([
			['dev-familia', true],
			['dev-alumno', false]
		]);
		const u = await listarUsuarios(db, { estado: 'todos' });
		expect(u.find((x) => x.id === 'dev-familia')?.ultimaActividad?.getTime()).toBe(ahora - MIN);
		expect(u.find((x) => x.id === 'dev-admin')?.ultimaActividad).toBeNull();
	});

	it('se borra con la cuenta', async () => {
		d1.db.exec(
			"INSERT INTO user (id, name, email, created_at, updated_at) VALUES ('borrar', 'B', 'b@x.test', 0, 0)"
		);
		await anotarActividad(db, 'borrar', '/');
		d1.db.exec("DELETE FROM user WHERE id = 'borrar'");
		expect(await actividadDe(db, 'borrar')).toBeNull();
	});

	it('sesiones abiertas: solo las vigentes, con el dispositivo legible', async () => {
		const ahora = Date.now();
		d1.db
			.exec(`INSERT INTO session (id, token, user_id, expires_at, created_at, updated_at, user_agent, ip_address) VALUES
			('s1', 't1', 'dev-familia', ${ahora + 86_400_000}, ${ahora}, ${ahora}, 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36', '1.2.3.4'),
			('s2', 't2', 'dev-familia', ${ahora - 1000}, ${ahora - 86_400_000}, ${ahora}, null, null)`);
		const s = await sesionesAbiertas(db, 'dev-familia', ahora);
		expect(s).toHaveLength(1);
		expect(s[0]).toMatchObject({ dispositivo: 'Chrome en Android', ip: '1.2.3.4' });
		expect(Object.keys(s[0])).not.toContain('token');
	});

	it('reconoce navegadores y sistemas', () => {
		expect(
			dispositivo('Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0 Safari/537.36 Edg/131.0')
		).toBe('Edge en Windows');
		expect(
			dispositivo(
				'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) Version/18.0 Safari/604.1'
			)
		).toBe('Safari en iPhone/iPad');
		expect(dispositivo(null)).toBe('Dispositivo desconocido');
	});
});

describe('tiempo relativo', () => {
	const t = Date.UTC(2026, 11, 8, 12);
	it.each([
		[20_000, 'hace menos de un minuto'],
		[MIN, 'hace 1 minuto'],
		[42 * MIN, 'hace 42 minutos'],
		[3 * 60 * MIN, 'hace 3 horas'],
		[30 * 60 * MIN, 'ayer'],
		[5 * 24 * 60 * MIN, 'hace 5 días']
	])('%i ms → %s', (ms, texto) => {
		expect(haceCuanto(new Date(t - ms), t)).toBe(texto);
	});
});
