/**
 * Último recurso si un administrador perdió el celular y los códigos de respaldo, y no hay otro admin que se
 * la quite desde su ficha en el panel: borra su verificación en dos pasos y cierra sus sesiones. Al ingresar
 * de nuevo, el panel le pide activarla otra vez.
 *
 *   npm run admin:quitar-dos-pasos -- --email vos@ejemplo.com             # base local
 *   npm run admin:quitar-dos-pasos -- --email vos@ejemplo.com --remoto    # producción (wrangler logueado)
 *
 * Queda anotado en la auditoría del panel.
 */
import { execFileSync } from 'node:child_process';
import { emailValido } from '../src/lib/server/admin/claves';
import { literal } from './lib/sql';

const args = process.argv.slice(2);
const opcion = (n: string) => (args.includes(n) ? args[args.indexOf(n) + 1] : undefined);
const email = opcion('--email')?.trim().toLowerCase();
const remoto = args.includes('--remoto');

if (!email || !emailValido(email)) {
	console.error('Uso: npm run admin:quitar-dos-pasos -- --email <email> [--remoto]');
	process.exit(2);
}

const e = literal(email);
const usuario = `(SELECT id FROM user WHERE email = ${e})`;
const sql = [
	`DELETE FROM two_factor WHERE user_id = ${usuario};`,
	`DELETE FROM session WHERE user_id = ${usuario};`,
	`UPDATE user SET two_factor_enabled = 0, updated_at = ${Date.now()} WHERE email = ${e};`,
	`INSERT INTO auditoria (fecha, actor_email, accion, objetivo, resultado) SELECT ${Date.now()}, 'script quitar_dos_pasos', 'quitar verificación en dos pasos', id, 200 FROM user WHERE email = ${e};`,
	`SELECT email, role, two_factor_enabled FROM user WHERE email = ${e};`
].join(' ');

execFileSync(
	'npx',
	['wrangler', 'd1', 'execute', 'DB', remoto ? '--remote' : '--local', '--command', sql, '--yes'],
	{ stdio: 'inherit', shell: process.platform === 'win32' }
);
console.log(
	`\nSi arriba aparece la cuenta con two_factor_enabled = 0, ${email} ya puede ingresar con su contraseña y volver a activar la verificación en «Mi cuenta».`
);
