/**
 * Usuarios y vínculos para el panel de administración.
 * Las altas se graban directo en D1 (user + account + vínculos) en un solo `batch`, que D1 ejecuta como
 * transacción: una importación de CSV queda entera o no queda. Rol, baja y contraseña de cuentas existentes
 * pasan por Better Auth (que además cierra las sesiones al dar de baja).
 */
import { and, asc, desc, eq, inArray, isNull, like, or, type SQL } from 'drizzle-orm';
import type { BatchItem } from 'drizzle-orm/batch';
import { hashear } from '../auth/hash';
import type { Db } from '../db/cliente';
import * as t from '../db/schema';

export type Rol = t.Rol;

export interface FiltroUsuarios {
	texto?: string;
	rol?: string;
	estado?: 'activos' | 'baja' | 'todos';
}

export interface UsuarioListado {
	id: string;
	name: string;
	email: string;
	role: string;
	banned: boolean;
	createdAt: Date;
	/** Texto corto con los vínculos: «5.º grado (2026)», «hijos: Juana, Tomás», «octavo/historia». */
	vinculos: string[];
}

export async function listarUsuarios(db: Db, f: FiltroUsuarios = {}): Promise<UsuarioListado[]> {
	const condiciones: SQL[] = [];
	if (f.texto) {
		const q = `%${f.texto.trim().toLowerCase()}%`;
		condiciones.push(or(like(t.user.email, q), like(t.user.name, q))!);
	}
	if (f.rol && (t.ROLES as readonly string[]).includes(f.rol))
		condiciones.push(eq(t.user.role, f.rol));
	if (f.estado === 'baja') condiciones.push(eq(t.user.banned, true));
	else if (f.estado !== 'todos')
		condiciones.push(or(eq(t.user.banned, false), isNull(t.user.banned))!);

	const usuarios = await db
		.select({
			id: t.user.id,
			name: t.user.name,
			email: t.user.email,
			role: t.user.role,
			banned: t.user.banned,
			createdAt: t.user.createdAt
		})
		.from(t.user)
		.where(condiciones.length ? and(...condiciones) : undefined)
		.orderBy(asc(t.user.name))
		.limit(500);
	const ids = usuarios.map((u) => u.id);
	if (!ids.length) return [];

	const [grados, hijos, materias, nombresGrado] = await Promise.all([
		db
			.select()
			.from(t.alumnoGrado)
			.where(inArray(t.alumnoGrado.alumnoId, ids))
			.orderBy(desc(t.alumnoGrado.cicloLectivo)),
		db
			.select({ familiaId: t.familiaAlumno.familiaId, nombre: t.user.name })
			.from(t.familiaAlumno)
			.innerJoin(t.user, eq(t.user.id, t.familiaAlumno.alumnoId))
			.where(inArray(t.familiaAlumno.familiaId, ids)),
		db.select().from(t.docenteMateria).where(inArray(t.docenteMateria.docenteId, ids)),
		db.select({ id: t.grado.id, nombre: t.grado.nombre }).from(t.grado)
	]);
	const nombreGrado = new Map(nombresGrado.map((g) => [g.id, g.nombre]));

	return usuarios.map((u) => {
		const v: string[] = [];
		const g = grados.find((x) => x.alumnoId === u.id); // el más reciente
		if (g) v.push(`${nombreGrado.get(g.gradoId) ?? g.gradoId} (${g.cicloLectivo})`);
		const h = hijos.filter((x) => x.familiaId === u.id).map((x) => x.nombre);
		if (h.length) v.push(`hijos: ${h.join(', ')}`);
		const m = materias.filter((x) => x.docenteId === u.id).map((x) => x.materiaId);
		if (m.length) v.push(m.join(', '));
		return {
			...u,
			role: u.role ?? 'familia',
			banned: Boolean(u.banned),
			vinculos: v
		};
	});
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
			.select({ id: t.user.id, name: t.user.name, email: t.user.email })
			.from(t.familiaAlumno)
			.innerJoin(t.user, eq(t.user.id, t.familiaAlumno.alumnoId))
			.where(eq(t.familiaAlumno.familiaId, id)),
		db
			.select({ id: t.user.id, name: t.user.name, email: t.user.email })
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
	nombre: string;
	email: string;
	rol: Rol;
	clave: string;
}

export interface Vinculo {
	familia?: { familiaId: string; alumnoId: string };
	grado?: { alumnoId: string; gradoId: string; ciclo: number };
	materia?: { docenteId: string; materiaId: string };
}

/** Sentencias de un alta (user + account con la contraseña hasheada). */
async function sentenciasDeAlta(db: Db, a: Alta & { id: string }) {
	const ahora = new Date();
	return [
		db.insert(t.user).values({
			id: a.id,
			name: a.nombre,
			email: a.email.toLowerCase(),
			emailVerified: false,
			role: a.rol,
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

export async function vincular(db: Db, v: Vinculo) {
	const s = sentenciasDeVinculo(db, v);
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

/** Reemplaza las materias de un docente. */
export async function fijarMaterias(db: Db, docenteId: string, materias: string[]) {
	await db.batch([
		db.delete(t.docenteMateria).where(eq(t.docenteMateria.docenteId, docenteId)),
		...materias.map((m) =>
			db.insert(t.docenteMateria).values({ docenteId, materiaId: m }).onConflictDoNothing()
		)
	]);
}

export async function renombrar(db: Db, id: string, nombre: string) {
	await db.update(t.user).set({ name: nombre, updatedAt: new Date() }).where(eq(t.user.id, id));
}
