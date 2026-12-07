import { error, fail } from '@sveltejs/kit';
import { anioActual, gradosYMaterias } from '#lib/server/admin/catalogo.ts';
import { generarClave, sinEmailReal } from '#lib/server/admin/claves.ts';
import {
	buscarPorEmails,
	cargarUsuario,
	desvincularHijo,
	fijarMaterias,
	quitarGrado,
	renombrar,
	vincular
} from '#lib/server/admin/usuarios.ts';
import { auth } from '#lib/server/auth/index.ts';
import { mensajeDeError } from '#lib/server/auth/errores.ts';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ params }) => {
	const u = await cargarUsuario(db(), params.id);
	if (!u) error(404, 'No existe esa cuenta.');
	return {
		usuario: u.usuario,
		gradosAlumno: u.grados,
		hijos: u.hijos,
		padres: u.padres,
		materias: u.materias,
		sinEmail: sinEmailReal(u.usuario.email),
		catalogo: await gradosYMaterias(db()),
		anio: anioActual()
	};
};

const ROLES = ['admin', 'docente', 'familia', 'alumno'] as const;

/** Envuelve una acción: errores de Better Auth → mensaje en castellano. */
async function intentar(f: () => Promise<Record<string, unknown> | void>) {
	try {
		return (await f()) ?? { ok: 'Listo.' };
	} catch (e) {
		const m = mensajeDeError(e);
		if (m) return fail(400, { error: m });
		throw e;
	}
}

export const actions: Actions = {
	nombre: async ({ request, params }) => {
		const nombre = campo(await request.formData(), 'nombre').trim();
		if (!nombre) return fail(400, { error: 'Falta el nombre.' });
		await renombrar(db(), params.id, nombre);
		return { ok: 'Nombre actualizado.' };
	},

	rol: async ({ request, params, locals }) => {
		const rol = campo(await request.formData(), 'rol');
		if (!(ROLES as readonly string[]).includes(rol)) return fail(400, { error: 'Rol inválido.' });
		if (params.id === locals.usuario?.id && rol !== 'admin')
			return fail(400, { error: 'No podés sacarte el rol de administrador a vos mismo.' });
		return intentar(async () => {
			await auth().api.setRole({
				body: { userId: params.id, role: rol as (typeof ROLES)[number] },
				headers: request.headers
			});
			return { ok: `Rol cambiado a ${rol}.` };
		});
	},

	claveNueva: async ({ request, params }) =>
		intentar(async () => {
			const clave = generarClave();
			await auth().api.setUserPassword({
				body: { userId: params.id, newPassword: clave },
				headers: request.headers
			});
			await auth().api.revokeUserSessions({
				body: { userId: params.id },
				headers: request.headers
			});
			return { clave };
		}),

	claveMail: async ({ params }) => {
		const u = await cargarUsuario(db(), params.id);
		if (!u || sinEmailReal(u.usuario.email))
			return fail(400, {
				error: 'Esta cuenta no tiene un email real: generá una contraseña nueva.'
			});
		return intentar(async () => {
			await auth().api.requestPasswordReset({
				body: { email: u.usuario.email, redirectTo: '/restablecer' }
			});
			return { ok: `Le mandamos a ${u.usuario.email} un enlace para elegir una contraseña nueva.` };
		});
	},

	baja: async ({ request, params, locals }) => {
		if (params.id === locals.usuario?.id)
			return fail(400, { error: 'No podés darte de baja a vos mismo.' });
		const motivo = campo(await request.formData(), 'motivo').trim() || undefined;
		return intentar(async () => {
			await auth().api.banUser({
				body: { userId: params.id, banReason: motivo },
				headers: request.headers
			});
			return { ok: 'Cuenta dada de baja: no puede ingresar y se cerraron sus sesiones.' };
		});
	},

	alta: async ({ request, params }) =>
		intentar(async () => {
			await auth().api.unbanUser({ body: { userId: params.id }, headers: request.headers });
			return { ok: 'Cuenta dada de alta otra vez.' };
		}),

	grado: async ({ request, params }) => {
		const f = await request.formData();
		const gradoId = campo(f, 'grado');
		const ciclo = Number(campo(f, 'ciclo'));
		if (!gradoId || !Number.isInteger(ciclo)) return fail(400, { error: 'Elegí grado y ciclo.' });
		await vincular(db(), { grado: { alumnoId: params.id, gradoId, ciclo } });
		return { ok: 'Grado guardado.' };
	},

	quitarGrado: async ({ request, params }) => {
		await quitarGrado(db(), params.id, Number(campo(await request.formData(), 'ciclo')));
		return { ok: 'Grado quitado.' };
	},

	hijo: async ({ request, params }) => {
		const email = campo(await request.formData(), 'email')
			.trim()
			.toLowerCase();
		const alumno = (await buscarPorEmails(db(), [email])).get(email);
		if (alumno?.role !== 'alumno')
			return fail(400, { error: `No hay una cuenta de alumno con ${email || 'ese email'}.` });
		await vincular(db(), { familia: { familiaId: params.id, alumnoId: alumno.id } });
		return { ok: 'Hijo vinculado.' };
	},

	quitarHijo: async ({ request, params }) => {
		await desvincularHijo(db(), params.id, campo(await request.formData(), 'alumno'));
		return { ok: 'Hijo desvinculado (la cuenta del alumno sigue existiendo).' };
	},

	materias: async ({ request, params }) => {
		const materias = (await request.formData())
			.getAll('materias')
			.filter((x): x is string => typeof x === 'string');
		await fijarMaterias(db(), params.id, materias);
		return { ok: 'Materias guardadas.' };
	}
};
