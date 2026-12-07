/**
 * Better Auth sobre la D1 en memoria, con los usuarios de prueba (scripts/seed_usuarios.ts):
 * ingreso, errores en castellano, baja (banUser), alcance de cada rol y reseteo de contraseña por mail.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { sqlUsuariosDev } from '../scripts/seed_usuarios';
import { cargarAlcance, puedeVerGrado, puedeVerMateria } from '../src/lib/server/acceso';
import { crearAuth, type Auth } from '../src/lib/server/auth/crear';
import { destinoSeguro, mensajeDeError } from '../src/lib/server/auth/errores';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import type { Mail } from '../src/lib/server/mail';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
const URL_APP = 'http://localhost:5173';
let auth: Auth;
let db: Db;
const mails: Mail[] = [];

beforeAll(async () => {
	const d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
	d1.db.exec(await sqlUsuariosDev());
	db = getDb(d1.comoD1());
	auth = crearAuth({
		db,
		secreto: 'secreto-de-prueba-de-al-menos-32-caracteres!!',
		url: URL_APP,
		mailer: {
			enviar: (m) => {
				mails.push(m);
				return Promise.resolve();
			}
		}
	});
});

/** Ingresa y devuelve los encabezados con la cookie de sesión. */
async function ingresar(email: string, password: string): Promise<Headers> {
	const r = await auth.api.signInEmail({ body: { email, password }, asResponse: true });
	if (!r.ok) throw new Error(`No pudo ingresar ${email}: ${r.status} ${await r.text()}`);
	const cookie = r.headers
		.getSetCookie()
		.map((c) => c.split(';')[0])
		.join('; ');
	return new Headers({ cookie });
}

async function errorDe(p: Promise<unknown>): Promise<string | null> {
	try {
		await p;
		return null;
	} catch (e) {
		return mensajeDeError(e);
	}
}

describe('ingreso', () => {
	it('con email y contraseña correctos abre sesión con el rol', async () => {
		const h = await ingresar('familia@local.test', 'Familia-Local-2026');
		const s = await auth.api.getSession({ headers: h });
		expect(s?.user.email).toBe('familia@local.test');
		expect(s?.user.role).toBe('familia');
	});

	it('contraseña incorrecta o email inexistente: mismo mensaje', async () => {
		const body = { email: 'familia@local.test', password: 'otra-cosa' };
		expect(await errorDe(auth.api.signInEmail({ body }))).toBe('Email o contraseña incorrectos.');
		expect(
			await errorDe(auth.api.signInEmail({ body: { ...body, email: 'nadie@local.test' } }))
		).toBe('Email o contraseña incorrectos.');
	});

	it('una cuenta dada de baja no puede ingresar', async () => {
		expect(
			await errorDe(
				auth.api.signInEmail({ body: { email: 'baja@local.test', password: 'Baja-Local-2026' } })
			)
		).toBe('Tu cuenta está deshabilitada. Si creés que es un error, escribinos.');
	});

	it('no hay registro abierto', async () => {
		await expect(
			auth.api.signUpEmail({ body: { email: 'x@local.test', password: '12345678', name: 'X' } })
		).rejects.toThrow();
	});
});

describe('alcance de los usuarios de prueba', () => {
	const alcanceDe = async (email: string, clave: string) => {
		const s = await auth.api.getSession({ headers: await ingresar(email, clave) });
		if (!s) throw new Error('sin sesión');
		return cargarAlcance(db, s.user);
	};

	it('familia con hijo en 5.º: 5.º sí, 8.º no', async () => {
		const a = await alcanceDe('familia@local.test', 'Familia-Local-2026');
		expect(puedeVerGrado(a, 'quinto')).toBe(true);
		expect(puedeVerGrado(a, 'octavo')).toBe(false);
		expect(puedeVerMateria(a, 'octavo', 'historia')).toBe(false);
	});

	it('alumno de 5.º: su grado', async () => {
		const a = await alcanceDe('alumno@local.test', 'Alumno-Local-2026');
		expect(puedeVerMateria(a, 'quinto', 'ingles')).toBe(true);
		expect(puedeVerGrado(a, 'sexto')).toBe(false);
	});

	it('docente de Historia de 8.º: solo Historia', async () => {
		const a = await alcanceDe('docente@local.test', 'Docente-Local-2026');
		expect(puedeVerMateria(a, 'octavo', 'historia')).toBe(true);
		expect(puedeVerMateria(a, 'octavo', 'lengua')).toBe(false);
		expect(puedeVerGrado(a, 'quinto')).toBe(false);
	});

	it('admin: todo', async () => {
		const a = await alcanceDe('admin@local.test', 'Admin-Local-2026');
		expect(a.todo).toBe(true);
	});
});

describe('baja y reseteo', () => {
	it('dar de baja cierra las sesiones abiertas y bloquea el ingreso', async () => {
		const hAdmin = await ingresar('admin@local.test', 'Admin-Local-2026');
		const hAlumno = await ingresar('alumno@local.test', 'Alumno-Local-2026');
		expect(await auth.api.getSession({ headers: hAlumno })).not.toBeNull();

		await auth.api.banUser({ body: { userId: 'dev-alumno' }, headers: hAdmin });
		expect(await auth.api.getSession({ headers: hAlumno })).toBeNull();
		expect(
			await errorDe(
				auth.api.signInEmail({
					body: { email: 'alumno@local.test', password: 'Alumno-Local-2026' }
				})
			)
		).toMatch(/deshabilitada/);

		await auth.api.unbanUser({ body: { userId: 'dev-alumno' }, headers: hAdmin });
		await expect(ingresar('alumno@local.test', 'Alumno-Local-2026')).resolves.toBeInstanceOf(
			Headers
		);
	});

	it('un no admin no puede dar de baja', async () => {
		const h = await ingresar('docente@local.test', 'Docente-Local-2026');
		await expect(
			auth.api.banUser({ body: { userId: 'dev-familia' }, headers: h })
		).rejects.toThrow();
	});

	it('olvidé mi contraseña: manda el enlace y la nueva reemplaza a la vieja', async () => {
		mails.length = 0;
		await auth.api.requestPasswordReset({
			body: { email: 'familia@local.test', redirectTo: '/restablecer' }
		});
		expect(mails).toHaveLength(1);
		expect(mails[0].para).toBe('familia@local.test');
		const enlace = /https?:\/\/\S+/.exec(mails[0].texto)?.[0] ?? '';
		expect(enlace.startsWith(`${URL_APP}/api/auth/reset-password/`)).toBe(true);
		const token = new URL(enlace).pathname.split('/').pop() ?? '';

		await auth.api.resetPassword({ body: { token, newPassword: 'Nueva-Clave-2026' } });
		await expect(ingresar('familia@local.test', 'Nueva-Clave-2026')).resolves.toBeInstanceOf(
			Headers
		);
		expect(
			await errorDe(
				auth.api.signInEmail({
					body: { email: 'familia@local.test', password: 'Familia-Local-2026' }
				})
			)
		).toBe('Email o contraseña incorrectos.');
		// el token no se puede volver a usar
		expect(
			await errorDe(auth.api.resetPassword({ body: { token, newPassword: 'Otra-Clave-2026' } }))
		).toMatch(/venció|No se pudo/);
	});
});

describe('destino después de ingresar', () => {
	it.each([
		['/primaria/quinto/lengua', '/primaria/quinto/lengua'],
		['/archivos/bibliografia/x.pdf?descargar=1', '/archivos/bibliografia/x.pdf?descargar=1'],
		[null, '/'],
		['https://otro.sitio', '/'],
		['//otro.sitio/x', '/'],
		['/\\otro.sitio', '/'],
		['/ingresar', '/'],
		['/api/auth/sign-out', '/']
	])('%s → %s', (volver, destino) => {
		expect(destinoSeguro(volver)).toBe(destino);
	});
});
