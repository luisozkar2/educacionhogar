/**
 * Registro individual con aprobación: la solicitud queda «pendiente», no puede ingresar hasta que un admin
 * la aprueba, rechazarla la borra y nunca toca cuentas activas.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { sqlUsuariosDev } from '../scripts/seed_usuarios';
import { cargarUsuario, listarUsuarios } from '../src/lib/server/admin/usuarios';
import { materia } from '../src/lib/server/db/schema';
import { crearAuth, type Auth } from '../src/lib/server/auth/crear';
import { mensajeDeError } from '../src/lib/server/auth/errores';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import type { Mail } from '../src/lib/server/mail';
import {
	aprobarSolicitud,
	avisarCuentaExistente,
	avisarAprobacion,
	avisarSolicitudNueva,
	contarSolicitudes,
	emailsDeAdmins,
	listarSolicitudes,
	rechazarSolicitud,
	registrarSolicitud,
	type DatosRegistro
} from '../src/lib/server/registro';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
let auth: Auth;
let db: Db;
const mails: Mail[] = [];
const mailer = {
	enviar: (m: Mail) => {
		mails.push(m);
		return Promise.resolve();
	}
};

beforeAll(async () => {
	const d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
	d1.db.exec(await sqlUsuariosDev());
	db = getDb(d1.comoD1());
	auth = crearAuth({
		db,
		secreto: 'secreto-de-prueba-de-al-menos-32-caracteres!!',
		url: 'http://localhost:5173',
		mailer
	});
});

const pedido = (extra: Partial<DatosRegistro> = {}): DatosRegistro => ({
	nombre: 'Rocío',
	apellido: 'Sosa',
	celular: '11 2345-6789',
	email: 'rocio@ejemplo.test',
	password: 'una-clave-larga',
	repetida: 'una-clave-larga',
	mensaje: 'Tengo dos hijos, en 2.º y 5.º.',
	acepta: true,
	...extra
});

async function errorAlIngresar(email: string, password: string): Promise<string | null> {
	try {
		await auth.api.signInEmail({ body: { email, password } });
		return null;
	} catch (e) {
		return mensajeDeError(e);
	}
}

describe('validación del pedido', () => {
	it.each([
		[{ nombre: '' }, /nombre y tu apellido/],
		[{ apellido: '  ' }, /nombre y tu apellido/],
		[{ celular: '' }, /celular/],
		[{ celular: '123' }, /celular/i],
		[{ email: 'sin-arroba' }, /mal escrito/],
		[{ password: 'corta', repetida: 'corta' }, /8 caracteres/],
		[{ repetida: 'otra-clave-larga' }, /no coinciden/],
		[{ mensaje: 'x'.repeat(501) }, /muy largo/],
		[{ acepta: false }, /aceptar/]
	])('%o → error', async (extra, error) => {
		const r = await registrarSolicitud(db, pedido(extra));
		expect(r.ok).toBe(false);
		if (!r.ok) expect(r.error).toMatch(error);
	});

	it('email ya usado (aunque cambien mayúsculas): responde como una solicitud, sin crear nada', async () => {
		const antes = await contarSolicitudes(db);
		const r = await registrarSolicitud(db, pedido({ email: 'Familia@Local.test' }));
		expect(r).toMatchObject({ ok: true, existente: true, email: 'familia@local.test' });
		expect(await contarSolicitudes(db)).toBe(antes);
		mails.length = 0;
		if (r.ok && 'existente' in r) await avisarCuentaExistente(mailer, r, 'http://localhost:5173');
		expect(mails[0]).toMatchObject({ para: 'familia@local.test' });
		expect(mails[0].texto).toContain('/olvide');
	});
});

describe('solicitud → aprobación', () => {
	let id = '';

	it('crea la cuenta pendiente, como familia, con sus datos', async () => {
		const antes = await contarSolicitudes(db);
		const r = await registrarSolicitud(db, pedido());
		if (!r.ok || 'existente' in r) throw new Error('no creó la solicitud');
		id = r.id;
		expect(r.nombre).toBe('Rocío Sosa');
		expect(await contarSolicitudes(db)).toBe(antes + 1);
		const s = (await listarSolicitudes(db)).find((x) => x.id === id);
		expect(s).toMatchObject({
			email: 'rocio@ejemplo.test',
			celular: '5491123456789',
			mensajeRegistro: 'Tengo dos hijos, en 2.º y 5.º.'
		});
		const pend = await listarUsuarios(db, { estado: 'pendientes' });
		expect(pend.map((u) => u.id)).toContain(id);
		const activos = await listarUsuarios(db, { estado: 'activos' });
		expect(activos.map((u) => u.id)).not.toContain(id);
	});

	it('mientras está pendiente no puede ingresar', async () => {
		expect(await errorAlIngresar('rocio@ejemplo.test', 'una-clave-larga')).toMatch(
			/todavía no fue aprobada/
		);
	});

	it('el aviso a los admins va solo a admins habilitados', async () => {
		const admins = await emailsDeAdmins(db);
		expect(admins).toContain('admin@local.test');
		expect(admins).not.toContain('familia@local.test');
		expect(admins).not.toContain('rocio@ejemplo.test');
		mails.length = 0;
		await avisarSolicitudNueva(
			mailer,
			admins,
			{ nombre: 'Rocío Sosa', email: 'rocio@ejemplo.test' },
			'http://localhost:5173'
		);
		expect(mails).toHaveLength(admins.length);
		expect(mails[0].texto).toContain('http://localhost:5173/admin/solicitudes');
	});

	it('al aprobarla puede ingresar con el rol elegido y se le avisa', async () => {
		const u = await aprobarSolicitud(db, id, 'familia');
		if (!u) throw new Error('no se aprobó la solicitud');
		expect(u.email).toBe('rocio@ejemplo.test');
		expect(await aprobarSolicitud(db, id, 'admin')).toBeNull(); // ya no está pendiente
		// arranca con todas las materias del catálogo marcadas
		const total = (await db.select({ id: materia.id }).from(materia)).length;
		expect(total).toBeGreaterThan(0);
		expect((await cargarUsuario(db, id))?.materias).toHaveLength(total);
		expect(await errorAlIngresar('rocio@ejemplo.test', 'una-clave-larga')).toBeNull();
		mails.length = 0;
		await avisarAprobacion(mailer, u, 'http://localhost:5173');
		expect(mails[0]).toMatchObject({ para: 'rocio@ejemplo.test' });
		expect(mails[0].texto).toContain('http://localhost:5173/ingresar');
	});

	it('rechazar nunca borra una cuenta activa', async () => {
		expect(await rechazarSolicitud(db, id)).toBe(false);
		expect((await listarUsuarios(db, { estado: 'todos' })).map((u) => u.id)).toContain(id);
	});
});

describe('rechazo', () => {
	it('borra la solicitud y se puede volver a pedir con el mismo email', async () => {
		const r = await registrarSolicitud(db, pedido({ email: 'otra@ejemplo.test' }));
		if (!r.ok || 'existente' in r) throw new Error('no creó la solicitud');
		expect(await rechazarSolicitud(db, r.id)).toBe(true);
		expect((await listarSolicitudes(db)).map((s) => s.id)).not.toContain(r.id);
		const otra = await registrarSolicitud(db, pedido({ email: 'otra@ejemplo.test' }));
		expect(otra.ok).toBe(true);
	});
});
