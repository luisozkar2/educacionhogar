/**
 * Usuarios de prueba para la base local → seed/usuarios_dev.sql (no se versiona: la sal cambia en cada corrida).
 * Usa el mismo hash que la app (PBKDF2). Lo corre `npm run db:seed:local`; nunca va a producción.
 * Las contraseñas están en .dev.vars.example.
 */
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { hashear } from '../src/lib/server/auth/hash';
import { archivoSql, upsert } from './lib/sql';

export interface UsuarioDev {
	id: string;
	nombre: string;
	apellido: string;
	/** normalizado (549 + área + número) */
	celular: string | null;
	email: string;
	clave: string;
	rol: 'admin' | 'docente' | 'familia' | 'alumno';
	baja?: boolean;
}

export const USUARIOS_DEV: UsuarioDev[] = [
	{
		id: 'dev-admin',
		nombre: 'Admin',
		apellido: 'Local',
		celular: null,
		email: 'admin@local.test',
		clave: 'Admin-Local-2026',
		rol: 'admin'
	},
	{
		id: 'dev-docente',
		nombre: 'Laura',
		apellido: 'Gómez',
		celular: '5491100000002',
		email: 'docente@local.test',
		clave: 'Docente-Local-2026',
		rol: 'docente'
	},
	{
		id: 'dev-familia',
		nombre: 'Marta',
		apellido: 'Pérez',
		celular: '5491100000001',
		email: 'familia@local.test',
		clave: 'Familia-Local-2026',
		rol: 'familia'
	},
	{
		id: 'dev-alumno',
		nombre: 'Juana',
		apellido: 'Pérez',
		celular: null,
		email: 'alumno@local.test',
		clave: 'Alumno-Local-2026',
		rol: 'alumno'
	},
	{
		id: 'dev-baja',
		nombre: 'Cuenta',
		apellido: 'Dada de baja',
		celular: null,
		email: 'baja@local.test',
		clave: 'Baja-Local-2026',
		rol: 'familia',
		baja: true
	}
];

export const CICLO_DEV = 2026;

export async function sqlUsuariosDev(): Promise<string> {
	const ahora = Date.now();
	const s: string[] = [];
	for (const u of USUARIOS_DEV) {
		s.push(
			upsert('user', {
				id: u.id,
				name: u.nombre,
				apellido: u.apellido,
				celular: u.celular,
				email: u.email,
				email_verified: true,
				role: u.rol,
				banned: u.baja ?? false,
				ban_reason: u.baja ? 'Cuenta de prueba dada de baja' : null,
				created_at: ahora,
				updated_at: ahora
			}),
			upsert('account', {
				id: `${u.id}-clave`,
				account_id: u.id,
				provider_id: 'credential',
				user_id: u.id,
				password: await hashear(u.clave),
				created_at: ahora,
				updated_at: ahora
			})
		);
	}
	s.push(
		"DELETE FROM docente_materia WHERE docente_id LIKE 'dev-%';",
		"DELETE FROM familia_alumno WHERE familia_id LIKE 'dev-%';",
		"DELETE FROM alumno_grado WHERE alumno_id LIKE 'dev-%';",
		upsert('docente_materia', { docente_id: 'dev-docente', materia_id: 'octavo/historia' }, [
			'docente_id',
			'materia_id'
		]),
		upsert('familia_alumno', { familia_id: 'dev-familia', alumno_id: 'dev-alumno' }, [
			'familia_id',
			'alumno_id'
		]),
		upsert(
			'alumno_grado',
			{ alumno_id: 'dev-alumno', grado_id: 'quinto', ciclo_lectivo: CICLO_DEV },
			['alumno_id', 'ciclo_lectivo']
		),
		// la familia y el alumno de prueba ven las materias de 5.º (lo que se ve sale de docente_materia)
		...['dev-familia', 'dev-alumno'].map(
			(id) =>
				`INSERT OR IGNORE INTO docente_materia (docente_id, materia_id) SELECT '${id}', id FROM materia WHERE grado_id = 'quinto';`
		)
	);
	return archivoSql('Usuarios de desarrollo (solo base local)', s);
}

if (process.argv[1] && import.meta.filename === process.argv[1]) {
	const salida = join(import.meta.dirname, '..', 'seed', 'usuarios_dev.sql');
	writeFileSync(salida, await sqlUsuariosDev());
	console.log(`${USUARIOS_DEV.length} usuarios de prueba → seed/usuarios_dev.sql`);
}
