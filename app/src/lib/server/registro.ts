/**
 * Registro individual: cualquiera puede pedir una cuenta en /registrarse. Queda «pendiente» (no puede
 * ingresar) hasta que un admin la aprueba en /admin/solicitudes; rechazarla la borra (puede volver a pedirla).
 */
import { and, count, eq, isNull, ne, or } from 'drizzle-orm';
import { nombreCompleto, normalizarCelular } from '../personas';
import { emailValido } from './admin/claves';
import { crearUsuarios, darTodasLasMaterias, type Rol } from './admin/usuarios';
import type { Db } from './db/cliente';
import { user } from './db/schema';
import type { Mailer } from './mail';

export const MAX_MENSAJE = 500;

export interface DatosRegistro {
	nombre: string;
	apellido: string;
	celular: string;
	email: string;
	password: string;
	repetida: string;
	mensaje: string;
	acepta: boolean;
}

/**
 * `existente`: ya había una cuenta (o solicitud) con ese email. La página responde lo mismo que a una
 * solicitud nueva (para no revelar quién tiene cuenta) y le avisa por mail a esa casilla.
 */
export type ResultadoRegistro =
	| { ok: true; id: string; email: string; nombre: string }
	| { ok: true; existente: true; email: string; nombre: string }
	| { ok: false; error: string };

export async function registrarSolicitud(db: Db, d: DatosRegistro): Promise<ResultadoRegistro> {
	const nombre = d.nombre.trim();
	const apellido = d.apellido.trim();
	const email = d.email.trim().toLowerCase();
	const mensaje = d.mensaje.trim();
	if (!nombre || !apellido) return { ok: false, error: 'Escribí tu nombre y tu apellido.' };
	if (nombre.length > 80 || apellido.length > 80)
		return { ok: false, error: 'El nombre o el apellido son demasiado largos.' };
	const celular = normalizarCelular(d.celular);
	if (!celular.ok) return { ok: false, error: celular.error };
	if (!celular.valor) return { ok: false, error: 'Escribí tu celular, así te podemos contactar.' };
	if (!emailValido(email)) return { ok: false, error: 'El email está mal escrito.' };
	if (d.password.length < 8)
		return { ok: false, error: 'La contraseña tiene que tener al menos 8 caracteres.' };
	if (d.password.length > 128) return { ok: false, error: 'La contraseña es demasiado larga.' };
	if (d.password !== d.repetida) return { ok: false, error: 'Las dos contraseñas no coinciden.' };
	if (mensaje.length > MAX_MENSAJE)
		return { ok: false, error: `El mensaje es muy largo (hasta ${MAX_MENSAJE} letras).` };
	if (!d.acepta)
		return { ok: false, error: 'Para pedir la cuenta tenés que aceptar el uso de tus datos.' };

	const [existe] = await db.select({ id: user.id }).from(user).where(eq(user.email, email));
	if (existe)
		return { ok: true, existente: true, email, nombre: nombreCompleto({ name: nombre, apellido }) };

	const [id] = await crearUsuarios(db, [
		{
			nombre,
			apellido,
			celular: celular.valor,
			email,
			rol: 'familia',
			clave: d.password,
			estado: 'pendiente',
			mensajeRegistro: mensaje || null
		}
	]);
	return { ok: true, id, email, nombre: nombreCompleto({ name: nombre, apellido }) };
}

export async function contarSolicitudes(db: Db): Promise<number> {
	const [r] = await db.select({ n: count() }).from(user).where(eq(user.estado, 'pendiente'));
	return r?.n ?? 0;
}

export async function listarSolicitudes(db: Db) {
	return db
		.select({
			id: user.id,
			name: user.name,
			apellido: user.apellido,
			celular: user.celular,
			email: user.email,
			mensajeRegistro: user.mensajeRegistro,
			createdAt: user.createdAt
		})
		.from(user)
		.where(eq(user.estado, 'pendiente'))
		.orderBy(user.createdAt);
}

/**
 * Aprueba una solicitud con el rol elegido y le marca todas las materias (el admin después destilda
 * las que no correspondan). Devuelve los datos para el mail, o null si no estaba pendiente.
 */
export async function aprobarSolicitud(db: Db, id: string, rol: Rol) {
	const [u] = await db
		.update(user)
		.set({ estado: 'activa', role: rol, updatedAt: new Date() })
		.where(and(eq(user.id, id), eq(user.estado, 'pendiente')))
		.returning({ email: user.email, name: user.name, apellido: user.apellido });
	if (!u) return null;
	await darTodasLasMaterias(db, id, rol);
	return u;
}

/** Rechaza (borra) una solicitud pendiente; nunca borra una cuenta activa. */
export async function rechazarSolicitud(db: Db, id: string): Promise<boolean> {
	const r = await db
		.delete(user)
		.where(and(eq(user.id, id), eq(user.estado, 'pendiente')))
		.returning({ id: user.id });
	return r.length > 0;
}

/** Emails de los admins habilitados (para avisarles de una solicitud nueva). */
export async function emailsDeAdmins(db: Db): Promise<string[]> {
	const filas = await db
		.select({ email: user.email })
		.from(user)
		.where(
			and(
				eq(user.role, 'admin'),
				ne(user.estado, 'pendiente'),
				or(eq(user.banned, false), isNull(user.banned))
			)
		);
	return filas.map((f) => f.email);
}

// ───────────────────────────────────────────── avisos por mail

export async function avisarSolicitudNueva(
	mailer: Mailer,
	admins: string[],
	s: { nombre: string; email: string },
	origen: string
) {
	for (const para of admins)
		await mailer.enviar({
			para,
			asunto: `Nueva solicitud de cuenta: ${s.nombre} · Educación Libre`,
			texto: [
				`${s.nombre} (${s.email}) pidió una cuenta en Educación Libre.`,
				'',
				`Revisala y aprobala en ${origen}/admin/solicitudes`
			].join('\n')
		});
}

/** A quien pide una cuenta con un email que ya está registrado (en lugar de decírselo en la página). */
export async function avisarCuentaExistente(
	mailer: Mailer,
	s: { email: string; nombre: string },
	origen: string
) {
	await mailer.enviar({
		para: s.email,
		asunto: 'Ya tenés una cuenta · Educación Libre',
		texto: [
			`Hola, ${s.nombre}:`,
			'',
			'Alguien (seguramente vos) pidió una cuenta en Educación Libre con este email, pero ya hay una cuenta o un pedido con él.',
			`Si no te acordás la contraseña, pedí una nueva en ${origen}/olvide`,
			'Si tu pedido todavía no fue aprobado, no hace falta volver a pedirlo: te avisamos por mail.',
			'',
			'Si no fuiste vos, ignorá este mensaje.'
		].join('\n')
	});
}

export async function avisarAprobacion(
	mailer: Mailer,
	u: { email: string; name: string },
	origen: string
) {
	await mailer.enviar({
		para: u.email,
		asunto: 'Tu cuenta fue aprobada · Educación Libre',
		texto: [
			`Hola, ${u.name}:`,
			'',
			'Ya podés entrar a Educación Libre con tu email y la contraseña que elegiste:',
			`${origen}/ingresar`,
			'',
			'Si no te acordás de la contraseña, pedí una nueva desde esa misma página.'
		].join('\n')
	});
}
