import { error, fail, redirect } from '@sveltejs/kit';
import { actividadDe, sesionesAbiertas } from '#lib/server/actividad.ts';
import { anioActual, gradosYMaterias } from '#lib/server/admin/catalogo.ts';
import { emailValido, generarClave, sinEmailReal } from '#lib/server/admin/claves.ts';
import { normalizarCelular } from '#lib/personas.ts';
import {
	buscarPorEmails,
	cargarUsuario,
	desvincularHijo,
	darTodasLasMaterias,
	fijarMaterias,
	ROLES_CON_MATERIAS,
	quitarGrado,
	actualizarDatos,
	quitarDosPasos,
	vincular
} from '#lib/server/admin/usuarios.ts';
import { auth } from '#lib/server/auth/index.ts';
import { mensajeDeError } from '#lib/server/auth/errores.ts';
import { db } from '#lib/server/db/index.ts';
import { env } from 'cloudflare:workers';
import { crearMailer, mailsActivos } from '#lib/server/mail/index.ts';
import { aprobarSolicitud, avisarAprobacion, rechazarSolicitud } from '#lib/server/registro.ts';
import { campo } from '#lib/server/formularios.ts';
import { soloAdmin } from '#lib/server/admin/guardia.ts';
import type { Actions, PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ params, locals }) => {
	const u = await cargarUsuario(db(), params.id);
	if (!u) error(404, 'No existe esa cuenta.');
	const [actividad, sesiones] = await Promise.all([
		actividadDe(db(), params.id),
		sesionesAbiertas(db(), params.id)
	]);
	return {
		actividad,
		sesiones,
		ahora: Date.now(),
		usuario: u.usuario,
		gradosAlumno: u.grados,
		hijos: u.hijos,
		padres: u.padres,
		materias: u.materias,
		sinEmail: sinEmailReal(u.usuario.email),
		mails: mailsActivos(env),
		catalogo: await gradosYMaterias(db()),
		anio: anioActual(),
		yo: locals.usuario?.id
	};
};

const ROLES = ['admin', 'docente', 'familia', 'alumno'] as const;

const conMaterias = (rol: string) =>
	ROLES_CON_MATERIAS.includes(rol) ? ', con todas las materias marcadas' : '';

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

export const actions: Actions = soloAdmin({
	datos: async ({ request, params }) => {
		const f = await request.formData();
		const nombre = campo(f, 'nombre').trim();
		const apellido = campo(f, 'apellido').trim();
		const email = campo(f, 'email').trim().toLowerCase();
		if (!nombre) return fail(400, { error: 'Falta el nombre.' });
		if (nombre.length > 80 || apellido.length > 80)
			return fail(400, { error: 'El nombre o el apellido son demasiado largos.' });
		if (!emailValido(email)) return fail(400, { error: 'El email está mal escrito.' });
		const celular = normalizarCelular(campo(f, 'celular'));
		if (!celular.ok) return fail(400, { error: celular.error });
		const ok = await actualizarDatos(db(), params.id, {
			nombre,
			apellido: apellido || null,
			celular: celular.valor,
			email
		});
		if (!ok) return fail(400, { error: `Ya existe otra cuenta con ${email}.` });
		return { ok: 'Datos actualizados.' };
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
			// Que el cambio rija ya: se cierran sus sesiones abiertas (vuelve a ingresar con el rol nuevo).
			if (params.id !== locals.usuario?.id)
				await auth().api.revokeUserSessions({
					body: { userId: params.id },
					headers: request.headers
				});
			return { ok: `Rol cambiado a ${rol}. Se cerraron sus sesiones abiertas.` };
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
		if (!mailsActivos(env))
			return fail(400, {
				error: 'Los mails todavía no están activados: generá una contraseña nueva.'
			});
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

	aprobar: async ({ request, params, url }) => {
		const rol = campo(await request.formData(), 'rol');
		if (!(ROLES as readonly string[]).includes(rol)) return fail(400, { error: 'Elegí un rol.' });
		const u = await aprobarSolicitud(db(), params.id, rol as (typeof ROLES)[number]);
		if (!u) return fail(400, { error: 'Esta cuenta ya no está pendiente.' });
		if (!mailsActivos(env))
			return {
				ok: `Cuenta aprobada como ${rol}${conMaterias(rol)}. Los mails todavía no están activados: avisale vos (por WhatsApp, por ejemplo).`
			};
		try {
			await avisarAprobacion(crearMailer(env), u, url.origin);
			return {
				ok: `Cuenta aprobada como ${rol}${conMaterias(rol)}. Le avisamos por mail a ${u.email}.`
			};
		} catch (e) {
			console.error('No se pudo avisar la aprobación:', e);
			return {
				ok: `Cuenta aprobada como ${rol}${conMaterias(rol)}. No se pudo mandar el mail: avisale vos.`
			};
		}
	},

	rechazar: async ({ params }) => {
		if (!(await rechazarSolicitud(db(), params.id)))
			return fail(400, { error: 'Esta cuenta ya no está pendiente.' });
		redirect(303, '/admin/solicitudes');
	},

	cerrarSesiones: async ({ request, params, locals }) => {
		if (params.id === locals.usuario?.id)
			return fail(400, { error: 'Para cerrar tus propias sesiones usá «Salir».' });
		return intentar(async () => {
			await auth().api.revokeUserSessions({
				body: { userId: params.id },
				headers: request.headers
			});
			return { ok: 'Se cerraron todas sus sesiones: tiene que volver a ingresar.' };
		});
	},

	dosPasos: async ({ params, locals }) => {
		if (params.id === locals.usuario?.id)
			return fail(400, { error: 'La tuya la manejás desde «Mi cuenta».' });
		await quitarDosPasos(db(), params.id);
		return {
			ok: 'Se quitó la verificación en dos pasos y se cerraron sus sesiones. Si es admin, al entrar se le va a pedir activarla de nuevo.'
		};
	},

	baja: async ({ request, params, locals }) => {
		if (params.id === locals.usuario?.id)
			return fail(400, { error: 'No podés deshabilitar tu propia cuenta.' });
		const motivo = campo(await request.formData(), 'motivo').trim() || undefined;
		return intentar(async () => {
			await auth().api.banUser({
				body: { userId: params.id, banReason: motivo },
				headers: request.headers
			});
			return { ok: 'Cuenta deshabilitada: no puede ingresar y se cerraron sus sesiones.' };
		});
	},

	alta: async ({ request, params }) =>
		intentar(async () => {
			await auth().api.unbanUser({ body: { userId: params.id }, headers: request.headers });
			const u = await cargarUsuario(db(), params.id);
			await darTodasLasMaterias(db(), params.id, u?.usuario.role);
			return {
				ok: ROLES_CON_MATERIAS.includes(u?.usuario.role ?? '')
					? 'Cuenta habilitada otra vez, con todas las materias marcadas: destildá las que no correspondan.'
					: 'Cuenta habilitada otra vez.'
			};
		}),

	todasMaterias: async ({ params }) => {
		const u = await cargarUsuario(db(), params.id);
		if (!u || !ROLES_CON_MATERIAS.includes(u.usuario.role))
			return fail(400, { error: 'Esta cuenta no tiene materias para marcar.' });
		await darTodasLasMaterias(db(), params.id, u.usuario.role);
		return { ok: 'Todas las materias marcadas.' };
	},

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
});
