/**
 * SQL de una importación de familias (scripts/importar_familias.ts): las mismas filas que crearUsuarios() de
 * src/lib/server/admin/usuarios.ts, pero como archivo para `wrangler d1 execute --file`. Las contraseñas se
 * hashean acá, en la PC.
 */
import type { PlanDeImportacion } from '../../src/lib/server/admin/importacion';
import { hashear } from '../../src/lib/server/auth/hash';
import { archivoSql, insertar, literal } from './sql';

export async function sqlDeImportacion(
	plan: PlanDeImportacion,
	ahora = Date.now()
): Promise<string> {
	const s: string[] = [];
	for (const a of plan.altas) {
		s.push(
			insertar('user', {
				id: a.id,
				name: a.nombre,
				apellido: a.apellido || null,
				celular: a.celular || null,
				email: a.email.toLowerCase(),
				email_verified: false,
				role: a.rol,
				estado: 'activa',
				banned: false,
				created_at: ahora,
				updated_at: ahora
			}),
			insertar('account', {
				id: crypto.randomUUID(),
				account_id: a.id,
				provider_id: 'credential',
				user_id: a.id,
				password: await hashear(a.clave),
				created_at: ahora,
				updated_at: ahora
			})
		);
	}
	for (const v of plan.vinculos) {
		if (v.familia)
			s.push(
				`INSERT OR IGNORE INTO familia_alumno (familia_id, alumno_id) VALUES (${literal(v.familia.familiaId)}, ${literal(v.familia.alumnoId)});`
			);
		if (v.grado)
			s.push(
				`INSERT INTO alumno_grado (alumno_id, grado_id, ciclo_lectivo) VALUES (${literal(v.grado.alumnoId)}, ${literal(v.grado.gradoId)}, ${literal(v.grado.ciclo)}) ON CONFLICT(alumno_id, ciclo_lectivo) DO UPDATE SET grado_id = excluded.grado_id;`
			);
		if (v.todasLasMaterias)
			s.push(
				`INSERT OR IGNORE INTO docente_materia (docente_id, materia_id) SELECT ${literal(v.todasLasMaterias)}, id FROM materia;`
			);
	}
	return archivoSql('Importación de familias (con contraseñas: no guardar)', s);
}
