/**
 * Panel de administración: claves generadas, CSV de familias (vista previa con errores por fila)
 * y altas atómicas en D1 que después pueden ingresar con Better Auth.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { sqlUsuariosDev } from '../scripts/seed_usuarios';
import { cargarAlcance, puedeVerGrado } from '../src/lib/server/acceso';
import {
	DOMINIO_SIN_EMAIL,
	emailDeAlumno,
	generarClave,
	sinEmailReal
} from '../src/lib/server/admin/claves';
import { analizarCsv, csvDeClaves, leerCsv, resolverGrado } from '../src/lib/server/admin/csv';
import {
	buscarPorEmails,
	cargarUsuario,
	crearUsuarios,
	fijarMaterias,
	listarUsuarios
} from '../src/lib/server/admin/usuarios';
import { crearAuth } from '../src/lib/server/auth/crear';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
const GRADOS = [
	{ id: 'segundo', nombre: '2.º grado' },
	{ id: 'quinto', nombre: '5.º grado' },
	{ id: 'octavo', nombre: '8.º grado' }
];
let db: Db;

beforeAll(async () => {
	const d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
	d1.db.exec(await sqlUsuariosDev());
	db = getDb(d1.comoD1());
});

describe('claves y emails', () => {
	it('genera contraseñas legibles y distintas', () => {
		const c = generarClave();
		expect(c).toMatch(/^[A-Z][a-z]{3}-[a-z]{4}-[2-9]{4}$/);
		expect(c).not.toMatch(/[01lIoO]/);
		expect(new Set(Array.from({ length: 50 }, generarClave)).size).toBe(50);
	});

	it('email de alumno sin correo', () => {
		const e = emailDeAlumno('Juana Pérez Núñez');
		expect(e).toMatch(new RegExp(`^juana\\.perez\\.nunez\\.[a-z2-9]{4}@${DOMINIO_SIN_EMAIL}$`));
		expect(sinEmailReal(e)).toBe(true);
		expect(sinEmailReal('juana@mail.com')).toBe(false);
	});
});

describe('CSV de familias', () => {
	it('lee comas, punto y coma, comillas y BOM', () => {
		expect(leerCsv('﻿a,b\n"x, y","con ""comillas"""\n')).toEqual([
			['a', 'b'],
			['x, y', 'con "comillas"']
		]);
		expect(leerCsv('a;b\r\n1;2\r\n\r\n')).toEqual([
			['a', 'b'],
			['1', '2']
		]);
	});

	it('resuelve el grado por id, nombre o número', () => {
		expect(resolverGrado('quinto', GRADOS)).toBe('quinto');
		expect(resolverGrado('5.º grado', GRADOS)).toBe('quinto');
		expect(resolverGrado('5', GRADOS)).toBe('quinto');
		expect(resolverGrado('8º', GRADOS)).toBe('octavo');
		expect(resolverGrado('tercero', GRADOS)).toBeNull();
	});

	const ENCABEZADO = 'familia_email,familia_nombre,alumno_nombre,alumno_email,grado,ciclo';

	it('vista previa válida: dos hermanos, una familia nueva', () => {
		const a = analizarCsv(
			`${ENCABEZADO}\nlopez@mail.com,Familia López,Ana López,,quinto,2027\nlopez@mail.com,Familia López,Beto López,beto@mail.com,2,`,
			GRADOS,
			new Map(),
			2026
		);
		expect(a.valido).toBe(true);
		expect(a.filas.map((f) => [f.alumnoNombre, f.gradoId, f.ciclo])).toEqual([
			['Ana López', 'quinto', 2027],
			['Beto López', 'segundo', 2026]
		]);
		expect([...a.familiasNuevas]).toEqual([['lopez@mail.com', 'Familia López']]);
	});

	it('errores por fila', () => {
		const existentes = new Map([
			['docente@local.test', { id: 'dev-docente', role: 'docente' }],
			['alumno@local.test', { id: 'dev-alumno', role: 'alumno' }],
			['familia@local.test', { id: 'dev-familia', role: 'familia' }]
		]);
		const a = analizarCsv(
			[
				ENCABEZADO,
				'mal-email,Familia X,Pepe,,quinto,2026',
				'x@mail.com,Familia X,Pepa,,tercero,2026',
				'docente@local.test,Familia Y,Hijo,,quinto,2026',
				'z@mail.com,Familia Z,Hijo,alumno@local.test,quinto,2026',
				'w@mail.com,Familia W,,,quinto,dosmil',
				'familia@local.test,Familia Pérez,Tomás Pérez,,octavo,2026'
			].join('\n'),
			GRADOS,
			existentes,
			2026
		);
		expect(a.valido).toBe(false);
		const errores = a.filas.map((f) => f.errores.join(' | '));
		expect(errores[0]).toMatch(/Email de la familia/);
		expect(errores[1]).toMatch(/No existe el grado «tercero»/);
		expect(errores[2]).toMatch(/ya es una cuenta de docente/);
		expect(errores[3]).toMatch(/Ya existe una cuenta con el email alumno@local.test/);
		expect(errores[4]).toMatch(/Falta el nombre del alumno.*Ciclo lectivo inválido/);
		// familia existente: se le suma el hijo, sin error
		expect(errores[5]).toBe('');
		expect(a.filas[5].familiaExistente).toBe('dev-familia');
		expect(a.familiasNuevas.has('familia@local.test')).toBe(false);
	});

	it('encabezado incompleto', () => {
		const a = analizarCsv('email,nombre\nx@mail.com,X', GRADOS, new Map(), 2026);
		expect(a.valido).toBe(false);
		expect(a.errores[0]).toMatch(/Faltan columnas/);
	});

	it('CSV de contraseñas para descargar', () => {
		expect(
			csvDeClaves([
				{ nombre: 'Familia, López', email: 'l@m.com', rol: 'familia', clave: 'Abcd-efgh-2345' }
			])
		).toBe('nombre,email,rol,clave\n"Familia, López",l@m.com,familia,Abcd-efgh-2345');
	});
});

describe('altas y vínculos en D1', () => {
	it('crea familia y alumno juntos, y pueden ingresar con su clave', async () => {
		const claveFamilia = generarClave();
		const claveAlumno = generarClave();
		const [familiaId, alumnoId] = await crearUsuarios(
			db,
			[
				{ nombre: 'Familia Gómez', email: 'gomez@mail.com', rol: 'familia', clave: claveFamilia },
				{
					nombre: 'Lucas Gómez',
					email: emailDeAlumno('Lucas Gómez'),
					rol: 'alumno',
					clave: claveAlumno
				}
			],
			[]
		);
		await crearUsuarios(
			db,
			[],
			[{ familia: { familiaId, alumnoId } }, { grado: { alumnoId, gradoId: 'sexto', ciclo: 2026 } }]
		);

		const auth = crearAuth({
			db,
			secreto: 'secreto-de-prueba-de-al-menos-32-caracteres!!',
			url: 'http://localhost',
			mailer: { enviar: () => Promise.resolve() }
		});
		const r = await auth.api.signInEmail({
			body: { email: 'gomez@mail.com', password: claveFamilia },
			asResponse: true
		});
		expect(r.status).toBe(200);
		const a = await cargarAlcance(db, { id: familiaId, role: 'familia' });
		expect(puedeVerGrado(a, 'sexto')).toBe(true);
		expect(puedeVerGrado(a, 'quinto')).toBe(false);

		const u = await cargarUsuario(db, familiaId);
		expect(u?.hijos.map((h) => h.name)).toEqual(['Lucas Gómez']);
		const lista = await listarUsuarios(db, { texto: 'gómez' });
		expect(lista.map((x) => [x.name, x.vinculos])).toEqual([
			['Familia Gómez', ['hijos: Lucas Gómez']],
			['Lucas Gómez', ['6.º grado (2026)']]
		]);
	});

	it('un alta con email repetido no deja nada a medias', async () => {
		const antes = (await listarUsuarios(db, { estado: 'todos' })).length;
		await expect(
			crearUsuarios(db, [
				{ nombre: 'Nueva', email: 'nueva@mail.com', rol: 'familia', clave: generarClave() },
				{ nombre: 'Repetida', email: 'familia@local.test', rol: 'familia', clave: generarClave() }
			])
		).rejects.toThrow();
		expect((await listarUsuarios(db, { estado: 'todos' })).length).toBe(antes);
		expect((await buscarPorEmails(db, ['nueva@mail.com'])).size).toBe(0);
	});

	it('filtros del listado y materias del docente', async () => {
		expect((await listarUsuarios(db, { estado: 'baja' })).map((u) => u.email)).toEqual([
			'baja@local.test'
		]);
		expect((await listarUsuarios(db, { rol: 'docente' })).map((u) => u.vinculos)).toEqual([
			['octavo/historia']
		]);
		await fijarMaterias(db, 'dev-docente', ['octavo/historia', 'octavo/geografia']);
		expect((await cargarUsuario(db, 'dev-docente'))?.materias.sort()).toEqual([
			'octavo/geografia',
			'octavo/historia'
		]);
	});
});
