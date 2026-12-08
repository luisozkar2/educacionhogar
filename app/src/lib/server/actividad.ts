/**
 * «En línea»: última actividad de cada cuenta, para el panel de administración.
 *
 * Cada página que se abre con sesión anota la hora y la ruta en la tabla `actividad` (una fila por cuenta, sin
 * historial). Para no escribir en D1 en cada clic se anota como mucho cada CADA_MS por cuenta: un mapa en memoria
 * del isolate evita la consulta, y la condición del UPSERT lo garantiza aunque haya varios isolates.
 * Una cuenta está «en línea» si tuvo actividad en los últimos EN_LINEA_MS. Es en vivo con unos minutos de margen.
 */
import { desc, eq, gt, sql } from 'drizzle-orm';
import { EN_LINEA_MS } from '#lib/actividad.ts';
import type { Db } from './db/cliente';
import * as t from './db/schema';

export { EN_LINEA_MS };
export const CADA_MS = 2 * 60_000;
/** «Últimas 24 horas» en la página En línea. */
export const RECIENTES_MS = 24 * 60 * 60_000;

/** Solo las páginas que se abren (GET), no archivos, la API ni los recursos de la app. */
export function cuentaComoActividad(metodo: string, ruta: string): boolean {
	if (metodo !== 'GET') return false;
	if (/^\/(archivos|api|_app)\//.test(ruta) || ruta === '/salir') return false;
	return !/\.[a-z0-9]+$/i.test(ruta);
}

const ultimaEscritura = new Map<string, number>();

/** Anota la visita; devuelve false si no hacía falta escribir (la última fue hace menos de CADA_MS). */
export async function anotarActividad(
	db: Db,
	usuarioId: string,
	pagina: string,
	ahora = Date.now()
): Promise<boolean> {
	if ((ultimaEscritura.get(usuarioId) ?? 0) > ahora - CADA_MS) return false;
	ultimaEscritura.set(usuarioId, ahora);
	if (ultimaEscritura.size > 5000) ultimaEscritura.clear(); // que no crezca sin límite
	const en = new Date(ahora);
	await db
		.insert(t.actividad)
		.values({ usuarioId, en, pagina: pagina.slice(0, 200) })
		.onConflictDoUpdate({
			target: t.actividad.usuarioId,
			set: { en, pagina: pagina.slice(0, 200) },
			setWhere: sql`${t.actividad.en} <= ${ahora - CADA_MS}`
		});
	return true;
}

/** Solo para los tests: olvida qué cuentas se anotaron en este isolate. */
export function olvidarEscrituras() {
	ultimaEscritura.clear();
}

export interface Catalogo {
	grados: Map<string, string>;
	materias: Map<string, string>;
}

export async function cargarCatalogo(db: Db): Promise<Catalogo> {
	const [grados, materias] = await Promise.all([
		db.select({ id: t.grado.id, nombre: t.grado.nombre }).from(t.grado),
		db.select({ id: t.materia.id, nombre: t.materia.nombre }).from(t.materia)
	]);
	return {
		grados: new Map(grados.map((g) => [g.id, g.nombre])),
		materias: new Map(materias.map((m) => [m.id, m.nombre]))
	};
}

/** Nombre legible de la página («Historia · 8.º grado · Semana 4»). */
export function describirPagina(ruta: string, c: Catalogo): string {
	if (ruta === '/') return 'Inicio';
	if (ruta === '/cuenta') return 'Mi cuenta';
	if (ruta === '/admin' || ruta.startsWith('/admin/')) return 'Panel de administración';
	const m = /^\/(?:primaria|secundaria)\/([^/]+)(?:\/([^/]+))?(?:\/semana-(\d+))?\/?$/.exec(ruta);
	if (m) {
		const [, grado, clave, semana] = m;
		const nombreGrado = c.grados.get(grado) ?? grado;
		if (!clave) return `Materias de ${nombreGrado}`;
		if (clave === 'tutoras') return `Tutoras de ${nombreGrado}`;
		const materia = c.materias.get(`${grado}/${clave}`) ?? clave;
		return `${materia} · ${nombreGrado}${semana ? ` · Semana ${semana}` : ''}`;
	}
	return ruta;
}

export interface Conexion {
	id: string;
	name: string;
	apellido: string | null;
	email: string;
	role: string | null;
	en: Date;
	pagina: string;
	enLinea: boolean;
}

/** Cuentas con actividad en las últimas 24 horas, la más reciente primero. */
export async function listarActividad(db: Db, ahora = Date.now()): Promise<Conexion[]> {
	const [filas, c] = await Promise.all([
		db
			.select({
				id: t.user.id,
				name: t.user.name,
				apellido: t.user.apellido,
				email: t.user.email,
				role: t.user.role,
				en: t.actividad.en,
				ruta: t.actividad.pagina
			})
			.from(t.actividad)
			.innerJoin(t.user, eq(t.user.id, t.actividad.usuarioId))
			.where(gt(t.actividad.en, new Date(ahora - RECIENTES_MS)))
			.orderBy(desc(t.actividad.en))
			.limit(500),
		cargarCatalogo(db)
	]);
	return filas.map(({ ruta, ...f }) => ({
		...f,
		pagina: describirPagina(ruta, c),
		enLinea: f.en.getTime() > ahora - EN_LINEA_MS
	}));
}

export async function contarEnLinea(db: Db, ahora = Date.now()): Promise<number> {
	const [{ n }] = await db
		.select({ n: sql<number>`count(*)` })
		.from(t.actividad)
		.where(gt(t.actividad.en, new Date(ahora - EN_LINEA_MS)));
	return n;
}

/** Última actividad de una cuenta (null si nunca entró desde que existe el registro). */
export async function actividadDe(db: Db, usuarioId: string) {
	const [f] = await db.select().from(t.actividad).where(eq(t.actividad.usuarioId, usuarioId));
	if (!f) return null;
	return { en: f.en, pagina: describirPagina(f.pagina, await cargarCatalogo(db)) };
}

/** Sesiones abiertas (sin vencer) de una cuenta, la más nueva primero. */
export async function sesionesAbiertas(db: Db, usuarioId: string, ahora = Date.now()) {
	const filas = await db
		.select({
			creada: t.session.createdAt,
			vence: t.session.expiresAt,
			ip: t.session.ipAddress,
			agente: t.session.userAgent
		})
		.from(t.session)
		.where(eq(t.session.userId, usuarioId))
		.orderBy(desc(t.session.createdAt));
	return filas
		.filter((s) => s.vence.getTime() > ahora)
		.map(({ agente, ...s }) => ({ ...s, dispositivo: dispositivo(agente) }));
}

/** «Chrome en Android», «Edge en Windows»… a partir del user-agent. */
export function dispositivo(agente: string | null): string {
	if (!agente) return 'Dispositivo desconocido';
	const navegador = /Edg\//.test(agente)
		? 'Edge'
		: /OPR\//.test(agente)
			? 'Opera'
			: /Firefox\//.test(agente)
				? 'Firefox'
				: /Chrome\//.test(agente)
					? 'Chrome'
					: /Safari\//.test(agente)
						? 'Safari'
						: 'Navegador';
	const sistema = /iPhone|iPad/.test(agente)
		? 'iPhone/iPad'
		: /Android/.test(agente)
			? 'Android'
			: /Windows/.test(agente)
				? 'Windows'
				: /Mac OS X/.test(agente)
					? 'Mac'
					: /Linux/.test(agente)
						? 'Linux'
						: 'otro sistema';
	return `${navegador} en ${sistema}`;
}
