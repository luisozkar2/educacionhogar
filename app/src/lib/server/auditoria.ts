/**
 * Registro de auditoría del panel: cada formulario que se manda en /admin queda anotado (quién, qué, sobre qué
 * cuenta, resultado). Lo graba `hooks.server.ts` para todas las acciones, así ninguna se olvida.
 * Solo guarda los campos de la lista blanca: nunca contraseñas ni el contenido de archivos.
 */
import { desc } from 'drizzle-orm';
import type { Db } from './db/cliente';
import { auditoria } from './db/schema';

const CAMPOS = [
	'id',
	'rol',
	'motivo',
	'email',
	'nombre',
	'apellido',
	'celular',
	'grado',
	'ciclo',
	'familia',
	'hijo',
	'alumno',
	'materia',
	'materias'
];
const MAX = 120;

/** Los campos que se pueden anotar de un formulario (lee una copia del pedido). */
export async function camposAuditables(request: {
	formData(): Promise<FormData>;
}): Promise<Record<string, string>> {
	const salida: Record<string, string> = {};
	try {
		const f = await request.formData();
		for (const [k, v] of f.entries()) {
			if (typeof v !== 'string') {
				if (v.size) salida[k] = `[archivo ${v.name}, ${v.size} bytes]`;
			} else if (CAMPOS.includes(k) && v) {
				salida[k] = salida[k] ? `${salida[k]}, ${v}`.slice(0, MAX) : v.slice(0, MAX);
			}
		}
	} catch {
		// sin cuerpo de formulario
	}
	return salida;
}

/** «/admin/usuarios/abc?/rol» → «usuarios · rol»; «/admin/usuarios/nuevo» → «usuarios/nuevo». */
export function nombreAccion(ruta: string, busqueda: string, id?: string): string {
	let r = ruta.replace(/^\/admin\/?/, '') || 'usuarios';
	if (id) r = r.replace(`/${id}`, '');
	const accion = busqueda.startsWith('?/') ? busqueda.slice(2).split('&')[0] : '';
	return accion ? `${r} · ${accion}` : r;
}

export interface Evento {
	actorId: string | null;
	actorEmail: string | null;
	accion: string;
	objetivo: string | null;
	detalle: Record<string, string>;
	resultado: number;
	ip: string | null;
}

export async function registrarAuditoria(db: Db, e: Evento): Promise<void> {
	await db.insert(auditoria).values({
		...e,
		detalle: Object.keys(e.detalle).length ? JSON.stringify(e.detalle) : null
	});
}

export async function listarAuditoria(db: Db, limite = 300) {
	return db.select().from(auditoria).orderBy(desc(auditoria.id)).limit(limite);
}
