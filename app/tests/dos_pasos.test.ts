/**
 * Verificación en dos pasos (plugin twoFactor de Better Auth) sobre la D1 en memoria: activación con el primer
 * código, ingreso en dos pasos, código incorrecto, códigos de respaldo de un solo uso y quitarla desde el panel.
 * Los códigos se calculan acá con RFC 6238 (HMAC-SHA1, 6 dígitos, 30 s), igual que una app de autenticación.
 */
import { createHmac } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { sqlUsuariosDev } from '../scripts/seed_usuarios';
import { quitarDosPasos } from '../src/lib/server/admin/usuarios';
import {
	confianzaVigente,
	sinCookieDeConfianza,
	valorConfianza
} from '../src/lib/server/auth/confianza';
import { crearAuth, type Auth } from '../src/lib/server/auth/crear';
import { esUriTotp, qrComoImagen, secretoDeUri } from '../src/lib/server/auth/dos_pasos';
import { mensajeDeError } from '../src/lib/server/auth/errores';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
const ADMIN = { email: 'admin@local.test', password: 'Admin-Local-2026' };
let auth: Auth;
let db: Db;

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
		mailer: { enviar: () => Promise.resolve() }
	});
});

function base32(s: string): Buffer {
	const abc = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
	let bits = '';
	for (const c of s.replace(/=+$/, '').toUpperCase())
		bits += abc.indexOf(c).toString(2).padStart(5, '0');
	const bytes = bits.match(/.{8}/g) ?? [];
	return Buffer.from(bytes.map((b) => parseInt(b, 2)));
}

/** Código de 6 dígitos para el momento `t` (ms), como lo muestra la app. */
function totp(secreto: string, t = Date.now()): string {
	const contador = Buffer.alloc(8);
	contador.writeBigUInt64BE(BigInt(Math.floor(t / 1000 / 30)));
	const h = createHmac('sha1', base32(secreto)).update(contador).digest();
	const o = h[h.length - 1] & 0xf;
	const n = (h.readUInt32BE(o) & 0x7fffffff) % 1_000_000;
	return n.toString().padStart(6, '0');
}

const cookiesDe = (r: Response) =>
	new Headers({
		cookie: r.headers
			.getSetCookie()
			.map((c) => c.split(';')[0])
			.join('; ')
	});

async function ingresar(headers?: Headers) {
	const r = await auth.api.signInEmail({ body: ADMIN, headers, asResponse: true });
	return { r, cuerpo: await r.clone().json<Record<string, unknown>>(), h: cookiesDe(r) };
}

async function error(p: Promise<unknown>) {
	try {
		await p;
		return null;
	} catch (e) {
		return mensajeDeError(e);
	}
}

describe('verificación en dos pasos', () => {
	let secreto = '';
	let respaldo: string[] = [];

	it('se activa recién con el primer código de la app', async () => {
		const { h, cuerpo } = await ingresar();
		expect(cuerpo.twoFactorRedirect).toBeUndefined(); // todavía no la tiene
		const r = await auth.api.enableTwoFactor({
			body: { password: ADMIN.password, method: 'totp' },
			headers: h
		});
		if (r.method !== 'totp') throw new Error('sin TOTP');
		expect(esUriTotp(r.totpURI)).toBe(true);
		expect(r.totpURI).toContain('issuer=Educaci');
		expect(qrComoImagen(r.totpURI)).toMatch(/^data:image\/svg\+xml;base64,/);
		secreto = secretoDeUri(r.totpURI).replaceAll(' ', '');
		respaldo = r.backupCodes;
		expect(respaldo).toHaveLength(10);

		// sin confirmar, el ingreso sigue siendo de un paso
		expect((await ingresar()).cuerpo.twoFactorRedirect).toBeUndefined();

		expect(await error(auth.api.verifyTOTP({ body: { code: '000000' }, headers: h }))).toMatch(
			/no es correcto/
		);
		await auth.api.verifyTOTP({ body: { code: totp(secreto) }, headers: h });
	});

	it('con la contraseña sola ya no abre sesión: pide el código', async () => {
		const { r, cuerpo, h } = await ingresar();
		expect(cuerpo.twoFactorRedirect).toBe(true);
		expect(
			r.headers.getSetCookie().some((c) => /session_token=[^;]+/.test(c) && !/Max-Age=0/.test(c))
		).toBe(false);
		expect(await auth.api.getSession({ headers: h })).toBeNull();
	});

	it('código incorrecto → error; correcto → sesión con dos pasos', async () => {
		const { h } = await ingresar();
		expect(await error(auth.api.verifyTOTP({ body: { code: '123456' }, headers: h }))).toMatch(
			/no es correcto/
		);
		const r = await auth.api.verifyTOTP({
			body: { code: totp(secreto, Date.now() + 30_000) },
			headers: h,
			asResponse: true
		});
		expect(r.ok).toBe(true);
		const s = await auth.api.getSession({ headers: cookiesDe(r) });
		expect(s?.user.email).toBe(ADMIN.email);
		expect(s?.user.twoFactorEnabled).toBe(true);
	});

	it('sin el primer paso, un código solo no sirve', async () => {
		expect(
			await error(auth.api.verifyTOTP({ body: { code: totp(secreto) }, headers: new Headers() }))
		).toMatch(/Volvé a escribir tu email/);
	});

	it('cada código de respaldo sirve una sola vez', async () => {
		const a = await ingresar();
		const r = await auth.api.verifyBackupCode({
			body: { code: respaldo[0] },
			headers: a.h,
			asResponse: true
		});
		expect(r.ok).toBe(true);
		const b = await ingresar();
		expect(
			await error(auth.api.verifyBackupCode({ body: { code: respaldo[0] }, headers: b.h }))
		).toMatch(/respaldo no es válido/);
	});

	it('dispositivo de confianza: no pide el código, salvo que se le saque la cookie', async () => {
		const { h } = await ingresar();
		const r = await auth.api.verifyTOTP({
			body: { code: totp(secreto, Date.now() - 30_000), trustDevice: true },
			headers: h,
			asResponse: true
		});
		const confianza = r.headers.getSetCookie().find((c) => /trust_device=/.test(c)) ?? '';
		expect(confianza).toMatch(new RegExp(`Max-Age=${15 * 24 * 60 * 60}`));
		const conCookie = new Headers({ cookie: confianza.split(';')[0] });
		const a = await ingresar(conCookie);
		expect(a.cuerpo.twoFactorRedirect).toBeUndefined();
		expect((await auth.api.getSession({ headers: a.h }))?.user.email).toBe(ADMIN.email);
		// vencido el plazo propio (confianza.ts), el ingreso va sin esa cookie y vuelve a pedir el código
		expect((await ingresar(sinCookieDeConfianza(conCookie))).cuerpo.twoFactorRedirect).toBe(true);
	});

	it('quitarla desde el panel: vuelve a entrar con la contraseña sola', async () => {
		const { h } = await ingresar();
		const r = await auth.api.verifyBackupCode({
			body: { code: respaldo[1] },
			headers: h,
			asResponse: true
		});
		const s = await auth.api.getSession({ headers: cookiesDe(r) });
		await quitarDosPasos(db, s!.user.id);
		expect(await auth.api.getSession({ headers: cookiesDe(r) })).toBeNull(); // cerró sus sesiones
		const otra = await ingresar();
		expect(otra.cuerpo.twoFactorRedirect).toBeUndefined();
		expect((await auth.api.getSession({ headers: otra.h }))?.user.twoFactorEnabled).toBe(false);
	});
});

describe('plazo fijo del dispositivo de confianza', () => {
	const S = 'secreto-de-prueba-de-al-menos-32-caracteres!!';
	const DIA = 24 * 60 * 60 * 1000;

	it('vale 15 días desde el código, sin renovarse', async () => {
		const t = Date.UTC(2026, 11, 1);
		const v = await valorConfianza(S, t);
		expect(await confianzaVigente(S, v, t + 14 * DIA)).toBe(true);
		expect(await confianzaVigente(S, v, t + 15 * DIA)).toBe(false);
	});

	it('rechaza la cookie que falta, está alterada o la firmó otro secreto', async () => {
		const t = Date.now();
		const v = await valorConfianza(S, t);
		const [hasta, firma] = v.split('.');
		expect(await confianzaVigente(S, undefined, t)).toBe(false);
		expect(await confianzaVigente(S, `${Number(hasta) + 30 * DIA}.${firma}`, t)).toBe(false);
		expect(await confianzaVigente('otro-secreto-de-al-menos-32-caracteres!!', v, t)).toBe(false);
		expect(await confianzaVigente(S, 'basura', t)).toBe(false);
	});

	it('saca solo la cookie trust_device, con o sin prefijo', () => {
		const h = new Headers({
			cookie: 'a=1; better-auth.trust_device=x; __Secure-better-auth.trust_device=y; b=2'
		});
		expect(sinCookieDeConfianza(h).get('cookie')).toBe('a=1; b=2');
		expect(
			sinCookieDeConfianza(new Headers({ cookie: 'better-auth.trust_device=x' })).has('cookie')
		).toBe(false);
	});
});
