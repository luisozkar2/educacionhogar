/**
 * Reglas de acceso (funciones puras; los vínculos los lee cargarAlcance()).
 *
 * - admin: todo.
 * - docente: las materias que tiene asignadas (y la página de sus grados, que lista solo esas).
 * - familia: los grados de sus hijos.
 * - alumno: su grado.
 * Para alumnos se toma el ciclo lectivo más reciente cargado (así no se corta el acceso si el admin
 * todavía no pasó a los chicos de año).
 *
 * Archivos: `recursos/…` (video, fotos de tutoras, marca) los ve cualquier sesión; `bibliografia/primaria/<grado>/…`
 * quien ve el grado; `bibliografia/secundaria/<grado>/<materia>/…` quien ve la materia; el resto (carpetas
 * `comun/`) quien vea algún grado o materia que lo cite en `libro` o `descarga` (`usos`).
 */
import { desc, eq, inArray } from 'drizzle-orm';
import type { Db } from './db/cliente';
import * as t from './db/schema';

export type Rol = (typeof t.ROLES)[number];

export type Alcance =
	| { todo: true }
	| {
			todo: false;
			/** Grados cuyo inicio puede ver. */
			grados: ReadonlySet<string>;
			/** Materias permitidas ('octavo/historia'); null = todas las de sus grados. */
			materias: ReadonlySet<string> | null;
	  };

export const SIN_ACCESO: Alcance = { todo: false, grados: new Set(), materias: new Set() };

export interface Vinculos {
	/** Grado actual del alumno (o de cada hijo, para familia). */
	grados: string[];
	/** Materias del docente ('grado/clave'). */
	materias: string[];
}

export function calcularAlcance(rol: string | null | undefined, v: Vinculos): Alcance {
	switch (rol) {
		case 'admin':
			return { todo: true };
		case 'docente':
			return {
				todo: false,
				grados: new Set(v.materias.map((m) => m.split('/')[0])),
				materias: new Set(v.materias)
			};
		case 'familia':
		case 'alumno':
			return { todo: false, grados: new Set(v.grados), materias: null };
		default:
			return SIN_ACCESO;
	}
}

export function puedeVerGrado(a: Alcance, gradoId: string): boolean {
	return a.todo || a.grados.has(gradoId);
}

export function puedeVerMateria(a: Alcance, gradoId: string, clave: string): boolean {
	if (a.todo) return true;
	if (!a.grados.has(gradoId)) return false;
	return a.materias === null || a.materias.has(`${gradoId}/${clave}`);
}

/** Lo que pide un archivo según su carpeta. `usos` solo hace falta para las carpetas compartidas. */
export type Requisito =
	| { tipo: 'sesion' }
	| { tipo: 'grado'; grado: string }
	| { tipo: 'materia'; grado: string; materia: string }
	| { tipo: 'catalogo' }
	| { tipo: 'invalido' };

/** Ruta válida dentro del bucket: sin «..», sin barras dobles, solo bibliografia/ y recursos/. */
export function rutaValida(ruta: string): boolean {
	if (!ruta || ruta.length > 512) return false;
	if (ruta.startsWith('/') || ruta.includes('\\') || ruta.includes('//')) return false;
	if (ruta.split('/').some((p) => p === '..' || p === '.' || p === '')) return false;
	return /^(bibliografia|recursos)\//.test(ruta);
}

export function requisitoDeArchivo(ruta: string): Requisito {
	if (!rutaValida(ruta)) return { tipo: 'invalido' };
	const p = ruta.split('/');
	if (p[0] === 'recursos') return { tipo: 'sesion' };
	// bibliografia/primaria/<grado>/archivo
	if (p[1] === 'primaria' && p.length >= 4 && p[2] !== 'comun')
		return { tipo: 'grado', grado: p[2] };
	// bibliografia/secundaria/<grado>/<materia>/archivo
	if (p[1] === 'secundaria' && p.length >= 5 && p[3] !== 'comun')
		return { tipo: 'materia', grado: p[2], materia: p[3] };
	return { tipo: 'catalogo' };
}

export interface Uso {
	gradoId: string;
	/** Clave de la materia ('historia'), o null si es bibliografía del grado. */
	materia: string | null;
}

export function puedeVerArchivo(a: Alcance, ruta: string, usos: Uso[] = []): boolean {
	const r = requisitoDeArchivo(ruta);
	switch (r.tipo) {
		case 'invalido':
			return false;
		case 'sesion':
			return true;
		case 'grado':
			return puedeVerGrado(a, r.grado);
		case 'materia':
			return puedeVerMateria(a, r.grado, r.materia);
		case 'catalogo':
			return (
				a.todo ||
				usos.some((u) =>
					u.materia === null
						? puedeVerGrado(a, u.gradoId)
						: puedeVerMateria(a, u.gradoId, u.materia)
				)
			);
	}
}

// ───────────────────────────────────────────── lectura de vínculos (D1)

/** Lee los vínculos del usuario y calcula su alcance. Una o dos consultas según el rol. */
export async function cargarAlcance(
	db: Db,
	usuario: { id: string; role?: string | null }
): Promise<Alcance> {
	const rol = usuario.role;
	if (rol === 'admin') return { todo: true };
	if (rol === 'docente') {
		const filas = await db
			.select({ materiaId: t.docenteMateria.materiaId })
			.from(t.docenteMateria)
			.where(eq(t.docenteMateria.docenteId, usuario.id));
		return calcularAlcance(rol, { grados: [], materias: filas.map((f) => f.materiaId) });
	}
	if (rol === 'familia' || rol === 'alumno') {
		const alumnos =
			rol === 'alumno'
				? [usuario.id]
				: (
						await db
							.select({ id: t.familiaAlumno.alumnoId })
							.from(t.familiaAlumno)
							.where(eq(t.familiaAlumno.familiaId, usuario.id))
					).map((f) => f.id);
		if (!alumnos.length) return calcularAlcance(rol, { grados: [], materias: [] });
		const filas = await db
			.select({ alumnoId: t.alumnoGrado.alumnoId, gradoId: t.alumnoGrado.gradoId })
			.from(t.alumnoGrado)
			.where(inArray(t.alumnoGrado.alumnoId, alumnos))
			.orderBy(desc(t.alumnoGrado.cicloLectivo));
		// el ciclo más reciente de cada alumno (vienen ordenados de más nuevo a más viejo)
		const actual = new Map<string, string>();
		for (const f of filas) if (!actual.has(f.alumnoId)) actual.set(f.alumnoId, f.gradoId);
		return calcularAlcance(rol, { grados: [...actual.values()], materias: [] });
	}
	return SIN_ACCESO;
}

/** Grados y materias del catálogo que citan un archivo (para las carpetas compartidas). */
export async function usosDeArchivo(db: Db, ruta: string): Promise<Uso[]> {
	const [descargas, libros] = await Promise.all([
		db
			.select({ gradoId: t.descarga.gradoId, materia: t.materia.clave })
			.from(t.descarga)
			.leftJoin(t.materia, eq(t.materia.id, t.descarga.materiaId))
			.where(eq(t.descarga.ruta, ruta)),
		db.select({ gradoId: t.libro.gradoId }).from(t.libro).where(eq(t.libro.ruta, ruta))
	]);
	return [...descargas, ...libros.map((l) => ({ gradoId: l.gradoId, materia: null }))];
}
