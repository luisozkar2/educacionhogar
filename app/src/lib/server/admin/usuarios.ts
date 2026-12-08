/**
 * Usuarios y vínculos para el panel de administración.
 * Las altas se graban directo en D1 (user + account + vínculos) en un solo `batch`, que D1 ejecuta como
 * transacción: una importación de CSV queda entera o no queda. Rol, baja y contraseña de cuentas existentes
 * pasan por Better Auth (que además cierra las sesiones al dar de baja).
 */
import {
	and,
	asc,
	count,
	desc,
	eq,
	inArray,
	isNull,
	like,
	ne,
	or,
	sql,
	type SQL
} from 'drizzle-orm';
import type { BatchItem } from 'drizzle-orm/batch';
import { nombreCompleto } from '../../personas';
import { hashear } from '../auth/hash';
import type { Db } from '../db/cliente';
import * as t from '../db/schema';

export type Rol = t.Rol;

export interface FiltroUsuarios {
	texto?: string;
	rol?: string;
	/** activos: habilitados y aprobados; baja: deshabilitados; pendientes: solicitudes sin aprobar */
	estado?: 'activos' | 'baja' | 'pendientes' | 'todos';
}

export interface UsuarioListado {
	id: string;
	name: string;
	apellido: string | null;
	celular: string | null;
	email: string;
	role: string;
	banned: boolean;
	estado: 'pendiente' | 'activa';
	createdAt: Date;
	/** Texto corto con los vínculos: «5.º grado (2026)», «hijos: Juana, Tomás», «octavo/historia». */
	vinculos: string[];
	/** Última página abierta (tabla actividad); null si no entró desde que se anota. */
	ultimaActividad: Date | null;
}

export async function listarUsuarios(db: Db, f: FiltroUsuarios = {}): Promise<UsuarioListado[]> {
	const condiciones: SQL[] = [];
	if (f.texto) {
		const q = `%${f.texto.trim().toLowerCase()}%`;
		const por: SQL[] = [like(t.user.email, q), like(t.user.name, q), like(t.user.apellido, q)];
		// el celular se guarda solo con dígitos: «11 5864-1170» encuentra 5491158641170
		const digitos = f.texto.replace(/\D/g, '');
		if (digitos.length >= 4) por.push(like(t.user.celular, `%${digitos}%`));
		condiciones.push(or(...por)!);
	}
	if (f.rol && (t.ROLES as readonly string[]).includes(f.rol))
		condiciones.push(eq(t.user.role, f.rol));
	const habilitada = or(eq(t.user.banned, false), isNull(t.user.banned))!;
	if (f.estado === 'baja') condiciones.push(eq(t.user.banned, true));
	else if (f.estado === 'pendientes') condiciones.push(eq(t.user.estado, 'pendiente'));
	else if (f.estado !== 'todos') condiciones.push(habilitada, eq(t.user.estado, 'activa'));

	const usuarios = await db
		.select({
			id: t.user.id,
			name: t.user.name,
			apellido: t.user.apellido,
			celular: t.user.celular,
			email: t.user.email,
			role: t.user.role,
			banned: t.user.banned,
			estado: t.user.estado,
			createdAt: t.user.createdAt
		})
		.from(t.user)
		.where(condiciones.length ? and(...condiciones) : undefined)
		.orderBy(sql`lower(coalesce(${t.user.apellido}, ${t.user.name}))`, asc(t.user.name))
		.limit(500);
	const ids = usuarios.map((u) => u.id);
	if (!ids.length) return [];

	const [grados, hijos, materias, nombresGrado, [{ totalMaterias }], actividad] = await Promise.all(
		[
			db
				.select()
				.from(t.alumnoGrado)
				.where(inArray(t.alumnoGrado.alumnoId, ids))
				.orderBy(desc(t.alumnoGrado.cicloLectivo)),
			db
				.select({
					familiaId: t.familiaAlumno.familiaId,
					name: t.user.name,
					apellido: t.user.apellido
				})
				.from(t.familiaAlumno)
				.innerJoin(t.user, eq(t.user.id, t.familiaAlumno.alumnoId))
				.where(inArray(t.familiaAlumno.familiaId, ids)),
			db.select().from(t.docenteMateria).where(inArray(t.docenteMateria.docenteId, ids)),
			db.select({ id: t.grado.id, nombre: t.grado.nombre }).from(t.grado),
			db.select({ totalMaterias: count() }).from(t.materia),
			db
				.select({ id: t.actividad.usuarioId, en: t.actividad.en })
				.from(t.actividad)
				.where(inArray(t.actividad.usuarioId, ids))
		]
	);
	const ultima = new Map(actividad.map((a) => [a.id, a.en]));
	const nombreGrado = new Map(nombresGrado.map((g) => [g.id, g.nombre]));

	return usuarios.map((u) => {
		const v: string[] = [];
		const g = grados.find((x) => x.alumnoId === u.id); // el más reciente
		if (g) v.push(`${nombreGrado.get(g.gradoId) ?? g.gradoId} (${g.cicloLectivo})`);
		const h = hijos.filter((x) => x.familiaId === u.id).map((x) => nombreCompleto(x));
		if (h.length) v.push(`hijos: ${h.join(', ')}`);
		const m = materias.filter((x) => x.docenteId === u.id).map((x) => x.materiaId);
		if (m.length) v.push(resumenMaterias(m, totalMaterias));
		return {
			...u,
			role: u.role ?? 'familia',
			banned: Boolean(u.banned),
			vinculos: v,
			ultimaActividad: ultima.get(u.id) ?? null
		};
	});
}

/** «todas las materias», o la lista si son pocas, o cuántas. */
export function resumenMaterias(materias: string[], total: number): string {
	if (total > 0 && materias.length >= total) return 'todas las materias';
	if (materias.length <= 3) return materias.join(', ');
	return `${materias.length} materias`;
}

export async function cargarUsuario(db: Db, id: string) {
	const [u] = await db.select().from(t.user).where(eq(t.user.id, id));
	if (!u) return null;
	const [grados, hijos, padres, materias] = await Promise.all([
		db
			.select()
			.from(t.alumnoGrado)
			.where(eq(t.alumnoGrado.alumnoId, id))
			.orderBy(desc(t.alumnoGrado.cicloLectivo)),
		db
			.select({ id: t.user.id, name: t.user.name, apellido: t.user.apellido, email: t.user.email })
			.from(t.familiaAlumno)
			.innerJoin(t.user, eq(t.user.id, t.familiaAlumno.alumnoId))
			.where(eq(t.familiaAlumno.familiaId, id)),
		db
			.select({ id: t.user.id, name: t.user.name, apellido: t.user.apellido, email: t.user.email })
			.from(t.familiaAlumno)
			.innerJoin(t.user, eq(t.user.id, t.familiaAlumno.familiaId))
			.where(eq(t.familiaAlumno.alumnoId, id)),
		db
			.select({ materiaId: t.docenteMateria.materiaId })
			.from(t.docenteMateria)
			.where(eq(t.docenteMateria.docenteId, id))
	]);
	return {
		usuario: { ...u, role: u.role ?? 'familia', banned: Boolean(u.banned) },
		grados,
		hijos,
		padres,
		materias: materias.map((m) => m.materiaId)
	};
}

export async function buscarPorEmails(db: Db, emails: string[]) {
	if (!emails.length) return new Map<string, { id: string; role: string }>();
	const filas = await db
		.select({ id: t.user.id, email: t.user.email, role: t.user.role })
		.from(t.user)
		.where(inArray(t.user.email, emails));
	return new Map(filas.map((f) => [f.email, { id: f.id, role: f.role ?? 'familia' }]));
}

// ───────────────────────────────────────────── altas

export interface Alta {
	id?: string;
	/** nombre de pila */
	nombre: string;
	apellido?: string | null;
	/** ya normalizado con normalizarCelular() */
	celular?: string | null;
	email: string;
	rol: Rol;
	clave: string;
	/** 'pendiente' para las que se piden en /registrarse; por defecto 'activa' */
	estado?: 'pendiente' | 'activa';
	mensajeRegistro?: string | null;
}

export interface Vinculo {
	familia?: { familiaId: string; alumnoId: string };
	grado?: { alumnoId: string; gradoId: string; ciclo: number };
	materia?: { docenteId: string; materiaId: string };
	/** id de una cuenta a la que se le marcan todas las materias del catálogo (una sola sentencia) */
	todasLasMaterias?: string;
}

/** Sentencias de un alta (user + account con la contraseña hasheada). */
async function sentenciasDeAlta(db: Db, a: Alta & { id: string }) {
	const ahora = new Date();
	return [
		db.insert(t.user).values({
			id: a.id,
			name: a.nombre,
			apellido: a.apellido || null,
			celular: a.celular || null,
			email: a.email.toLowerCase(),
			emailVerified: false,
			role: a.rol,
			estado: a.estado ?? 'activa',
			mensajeRegistro: a.mensajeRegistro || null,
			banned: false,
			createdAt: ahora,
			updatedAt: ahora
		}),
		db.insert(t.account).values({
			id: crypto.randomUUID(),
			accountId: a.id,
			providerId: 'credential',
			userId: a.id,
			password: await hashear(a.clave),
			createdAt: ahora,
			updatedAt: ahora
		})
	];
}

function sentenciasDeVinculo(db: Db, v: Vinculo) {
	const s: BatchItem<'sqlite'>[] = [];
	if (v.familia) s.push(db.insert(t.familiaAlumno).values(v.familia).onConflictDoNothing());
	if (v.grado)
		s.push(
			db
				.insert(t.alumnoGrado)
				.values({
					alumnoId: v.grado.alumnoId,
					gradoId: v.grado.gradoId,
					cicloLectivo: v.grado.ciclo
				})
				.onConflictDoUpdate({
					target: [t.alumnoGrado.alumnoId, t.alumnoGrado.cicloLectivo],
					set: { gradoId: v.grado.gradoId }
				})
		);
	if (v.materia) s.push(db.insert(t.docenteMateria).values(v.materia).onConflictDoNothing());
	if (v.todasLasMaterias)
		s.push(
			db
				.insert(t.docenteMateria)
				.select(
					db
						.select({
							docenteId: sql<string>`${v.todasLasMaterias}`.as('docente_id'),
							materiaId: t.materia.id
						})
						.from(t.materia)
						// SQLite necesita un WHERE para distinguir el ON CONFLICT del INSERT de un JOIN … ON
						.where(sql`true`)
				)
				.onConflictDoNothing()
		);
	return s;
}

/** Crea usuarios y vínculos de una vez (todo o nada). Devuelve los ids asignados, en orden. */
export async function crearUsuarios(
	db: Db,
	altas: Alta[],
	vinculos: Vinculo[] = []
): Promise<string[]> {
	const conId = altas.map((a) => ({ ...a, id: a.id ?? crypto.randomUUID() }));
	const s: BatchItem<'sqlite'>[] = [];
	for (const a of conId) s.push(...(await sentenciasDeAlta(db, a)));
	for (const v of vinculos) s.push(...sentenciasDeVinculo(db, v));
	if (s.length) await db.batch(s as [BatchItem<'sqlite'>, ...BatchItem<'sqlite'>[]]);
	return conId.map((a) => a.id);
}

// ───────────────────────────────────────────── vínculos de cuentas existentes

export async function vincular(db: Db, ...vinculos: Vinculo[]) {
	const s = vinculos.flatMap((v) => sentenciasDeVinculo(db, v));
	if (s.length) await db.batch(s as [BatchItem<'sqlite'>, ...BatchItem<'sqlite'>[]]);
}

export async function desvincularHijo(db: Db, familiaId: string, alumnoId: string) {
	await db
		.delete(t.familiaAlumno)
		.where(and(eq(t.familiaAlumno.familiaId, familiaId), eq(t.familiaAlumno.alumnoId, alumnoId)));
}

export async function quitarGrado(db: Db, alumnoId: string, ciclo: number) {
	await db
		.delete(t.alumnoGrado)
		.where(and(eq(t.alumnoGrado.alumnoId, alumnoId), eq(t.alumnoGrado.cicloLectivo, ciclo)));
}

/** Roles que tienen materias marcadas (el admin ve todo). */
export const ROLES_CON_MATERIAS: readonly string[] = ['docente', 'familia', 'alumno'];

/**
 * Marca todas las materias del catálogo en la cuenta, sin quitar nada (al aprobarla o habilitarla).
 * No hace nada con los admins ni con roles sin materias.
 */
export async function darTodasLasMaterias(
	db: Db,
	usuarioId: string,
	rol: string | null | undefined
) {
	if (!rol || !ROLES_CON_MATERIAS.includes(rol)) return;
	await vincular(db, { todasLasMaterias: usuarioId });
}

/** Reemplaza las materias de una cuenta. */
export async function fijarMaterias(db: Db, docenteId: string, materias: string[]) {
	await db.batch([
		db.delete(t.docenteMateria).where(eq(t.docenteMateria.docenteId, docenteId)),
		...materias.map((m) =>
			db.insert(t.docenteMateria).values({ docenteId, materiaId: m }).onConflictDoNothing()
		)
	]);
}

export interface DatosPersonales {
	nombre: string;
	apellido: string | null;
	/** ya normalizado con normalizarCelular() */
	celular: string | null;
	/** solo lo cambia el admin; undefined = no se toca */
	email?: string;
}

/** Actualiza nombre, apellido, celular (y email, si viene). Devuelve false si el email ya es de otra cuenta. */
export async function actualizarDatos(db: Db, id: string, d: DatosPersonales): Promise<boolean> {
	const email = d.email?.trim().toLowerCase();
	if (email) {
		const [otra] = await db
			.select({ id: t.user.id })
			.from(t.user)
			.where(and(eq(t.user.email, email), ne(t.user.id, id)));
		if (otra) return false;
	}
	await db
		.update(t.user)
		.set({
			name: d.nombre,
			apellido: d.apellido || null,
			celular: d.celular || null,
			...(email ? { email } : {}),
			updatedAt: new Date()
		})
		.where(eq(t.user.id, id));
	return true;
}

/**
 * Quita la verificación en dos pasos de una cuenta (perdió el celular y los códigos de respaldo) y cierra sus
 * sesiones. Si es admin, al volver a ingresar el panel le pide activarla otra vez.
 */
export async function quitarDosPasos(db: Db, id: string): Promise<void> {
	await db.batch([
		db.delete(t.twoFactor).where(eq(t.twoFactor.userId, id)),
		db.delete(t.session).where(eq(t.session.userId, id)),
		db
			.update(t.user)
			.set({ twoFactorEnabled: false, updatedAt: new Date() })
			.where(eq(t.user.id, id))
	]);
}
