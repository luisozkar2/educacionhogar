/**
 * Crea una cuenta de administrador con una contraseña generada (para el primer ingreso en producción,
 * cuando todavía no hay nadie que pueda entrar a /admin). La contraseña se muestra una sola vez.
 *
 * Uso (desde app/):
 *   npm run crear:admin -- --email vos@ejemplo.com --nombre "Tu nombre" --apellido "Tu apellido"
 *   npm run crear:admin -- --email vos@ejemplo.com --nombre "Tu nombre" --apellido "…" --remoto   # producción
 * Opcional: --celular "11 5864-1170".
 *
 * Con --remoto lo corre el administrador con wrangler logueado; la CI no lo usa.
 */
import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { emailValido, generarClave } from '../src/lib/server/admin/claves';
import { normalizarCelular } from '../src/lib/personas';
import { hashear } from '../src/lib/server/auth/hash';
import { archivoSql, insertar } from './lib/sql';

const args = process.argv.slice(2);
const opcion = (n: string) => (args.includes(n) ? args[args.indexOf(n) + 1] : undefined);
const email = opcion('--email')?.trim().toLowerCase();
const nombre = opcion('--nombre')?.trim();
const apellido = opcion('--apellido')?.trim() || null;
const celular = normalizarCelular(opcion('--celular') ?? '');
const remoto = args.includes('--remoto');

if (!email || !emailValido(email) || !nombre || !celular.ok) {
	if (!celular.ok) console.error(celular.error);
	console.error(
		'Uso: npm run crear:admin -- --email <email> --nombre "<nombre>" [--apellido "<apellido>"] [--celular "<celular>"] [--remoto]'
	);
	process.exit(2);
}

const id = crypto.randomUUID();
const clave = generarClave();
const ahora = Date.now();
const sql = archivoSql(`Cuenta de administrador ${email}`, [
	insertar('user', {
		id,
		name: nombre,
		apellido,
		celular: celular.valor,
		email,
		email_verified: true,
		role: 'admin',
		banned: false,
		created_at: ahora,
		updated_at: ahora
	}),
	insertar('account', {
		id: `${id}-clave`,
		account_id: id,
		provider_id: 'credential',
		user_id: id,
		password: await hashear(clave),
		created_at: ahora,
		updated_at: ahora
	})
]);

// El SQL lleva el hash: va a un archivo temporal que se borra enseguida, nunca a seed/.
const dir = mkdtempSync(join(tmpdir(), 'crear-admin-'));
const archivo = join(dir, 'admin.sql');
try {
	writeFileSync(archivo, sql);
	execFileSync(
		'npx',
		[
			'wrangler',
			'd1',
			'execute',
			'DB',
			remoto ? '--remote' : '--local',
			'--file',
			archivo,
			'--yes'
		],
		{ stdio: 'inherit', shell: process.platform === 'win32' }
	);
} finally {
	rmSync(dir, { recursive: true, force: true });
}

console.log(`\nCuenta creada (${remoto ? 'producción' : 'base local'}):`);
console.log(`  email:      ${email}`);
console.log(`  contraseña: ${clave}`);
console.log('Guardala ahora: no se vuelve a mostrar. Después podés cambiarla en /cuenta.');
