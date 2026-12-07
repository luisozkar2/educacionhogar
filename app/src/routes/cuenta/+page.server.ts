import { fail } from '@sveltejs/kit';
import { eq } from 'drizzle-orm';
import { formatoCelular, normalizarCelular } from '#lib/personas.ts';
import { sinEmailReal } from '#lib/server/admin/claves.ts';
import { actualizarDatos } from '#lib/server/admin/usuarios.ts';
import { auth } from '#lib/server/auth/index.ts';
import { mensajeDeError } from '#lib/server/auth/errores.ts';
import { db } from '#lib/server/db/index.ts';
import { user } from '#lib/server/db/schema.ts';
import { esUriTotp, qrComoImagen, secretoDeUri } from '#lib/server/auth/dos_pasos.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const csr = false;

export const load: PageServerLoad = async ({ locals, url }) => {
	const id = locals.usuario?.id ?? '';
	const [u] = await db()
		.select({ name: user.name, apellido: user.apellido, celular: user.celular, email: user.email })
		.from(user)
		.where(eq(user.id, id));
	return {
		datos: {
			nombre: u?.name ?? '',
			apellido: u?.apellido ?? '',
			celular: formatoCelular(u?.celular),
			email: u?.email ?? '',
			sinEmail: sinEmailReal(u?.email ?? '')
		},
		// Verificación en dos pasos: obligatoria para los admins (sin ella no entran al panel).
		dosPasos: {
			activa: Boolean(locals.usuario?.dosFactores),
			mostrar: locals.usuario?.role === 'admin' || Boolean(locals.usuario?.dosFactores),
			obligatoria: locals.usuario?.role === 'admin',
			pedida: url.searchParams.get('activar') === 'dos-pasos'
		}
	};
};

export const actions: Actions = {
	// Nombre, apellido y celular. El email no se cambia acá (es el usuario para entrar): lo cambia el admin.
	datos: async ({ request, locals }) => {
		if (!locals.usuario) return fail(401, { datosError: 'Tu sesión venció.' });
		const f = await request.formData();
		const nombre = campo(f, 'nombre').trim();
		const apellido = campo(f, 'apellido').trim();
		const valores = { nombre, apellido, celular: campo(f, 'celular') };
		if (!nombre) return fail(400, { valores, datosError: 'Falta el nombre.' });
		if (nombre.length > 80 || apellido.length > 80)
			return fail(400, { valores, datosError: 'El nombre o el apellido son demasiado largos.' });
		const celular = normalizarCelular(valores.celular);
		if (!celular.ok) return fail(400, { valores, datosError: celular.error });
		await actualizarDatos(db(), locals.usuario.id, {
			nombre,
			apellido: apellido || null,
			celular: celular.valor
		});
		return { datosListo: true };
	},

	clave: async ({ request }) => {
		const f = await request.formData();
		const actual = campo(f, 'actual');
		const nueva = campo(f, 'nueva');
		if (nueva !== campo(f, 'repetida'))
			return fail(400, { mensaje: 'Las dos contraseñas nuevas no coinciden.' });
		try {
			await auth().api.changePassword({
				body: { currentPassword: actual, newPassword: nueva, revokeOtherSessions: true },
				headers: request.headers
			});
		} catch (e) {
			const m = mensajeDeError(e);
			return fail(400, {
				mensaje:
					m === 'Email o contraseña incorrectos.' ? 'La contraseña actual no es correcta.' : m
			});
		}
		return { listo: true };
	},

	// ── Verificación en dos pasos ──
	// 1. Con la contraseña, Better Auth crea el secreto (todavía sin activar) y 10 códigos de respaldo.
	dosPasosIniciar: async ({ request }) => {
		const password = campo(await request.formData(), 'password');
		try {
			const r = await auth().api.enableTwoFactor({
				body: { password, method: 'totp' },
				headers: request.headers
			});
			if (r.method !== 'totp') throw new Error('Se esperaba una clave de app de autenticación.');
			return pasoConfirmar(r.totpURI, r.backupCodes);
		} catch (e) {
			return fail(400, { dpError: errorDeClave(e) });
		}
	},

	// 2. El primer código de la app confirma que quedó bien cargada: recién ahí se activa.
	dosPasosConfirmar: async ({ request }) => {
		const f = await request.formData();
		const uri = campo(f, 'uri');
		const codigos = campo(f, 'codigos').split(',').filter(Boolean).slice(0, 20);
		const codigo = campo(f, 'codigo').replace(/\s+/g, '');
		if (!esUriTotp(uri)) return fail(400, { dpError: 'Empezá de nuevo la activación.' });
		if (!/^\d{6}$/.test(codigo))
			return fail(400, {
				...pasoConfirmar(uri, codigos),
				dpError: 'Escribí los 6 números que muestra la app.'
			});
		try {
			await auth().api.verifyTOTP({ body: { code: codigo }, headers: request.headers });
		} catch (e) {
			return fail(400, { ...pasoConfirmar(uri, codigos), dpError: mensajeDeError(e) });
		}
		return { dpListo: 'Listo: la verificación en dos pasos quedó activada.' };
	},

	dosPasosRespaldo: async ({ request }) => {
		const password = campo(await request.formData(), 'password');
		try {
			const r = await auth().api.generateBackupCodes({
				body: { password },
				headers: request.headers
			});
			return { dpCodigosNuevos: r.backupCodes };
		} catch (e) {
			return fail(400, { dpError: errorDeClave(e) });
		}
	},

	dosPasosDesactivar: async ({ request }) => {
		const password = campo(await request.formData(), 'password');
		try {
			await auth().api.disableTwoFactor({ body: { password }, headers: request.headers });
		} catch (e) {
			return fail(400, { dpError: errorDeClave(e) });
		}
		return { dpListo: 'Desactivaste la verificación en dos pasos.' };
	}
};

function pasoConfirmar(uri: string, codigos: string[]) {
	return {
		dpUri: uri,
		dpQr: qrComoImagen(uri),
		dpSecreto: secretoDeUri(uri),
		dpCodigos: codigos
	};
}

function errorDeClave(e: unknown): string | null {
	const m = mensajeDeError(e);
	return m === 'Email o contraseña incorrectos.' ? 'La contraseña no es correcta.' : m;
}
