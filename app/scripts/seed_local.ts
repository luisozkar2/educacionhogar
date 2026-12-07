/**
 * Carga los datos de semilla en la D1 local (.wrangler/state), en este orden:
 *   seed/primaria.sql · seed/octavo.sql · seed/portada.sql · seed/usuarios_dev.sql
 * Los archivos se generan con `npm run importar:primaria`, `npm run importar:octavo` y scripts/seed_usuarios.ts.
 * Uso: npm run db:seed:local [-- --remoto]   (el modo remoto lo corre el administrador, no la CI)
 */
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { join } from 'node:path';

const remoto = process.argv.includes('--remoto');
const ORDEN = ['primaria.sql', 'octavo.sql', 'portada.sql', 'usuarios_dev.sql'];
const raiz = join(import.meta.dirname, '..');

if (!remoto && existsSync(join(raiz, 'scripts', 'seed_usuarios.ts'))) {
	execFileSync('npx', ['tsx', 'scripts/seed_usuarios.ts'], {
		cwd: raiz,
		stdio: 'inherit',
		shell: true
	});
}

for (const archivo of ORDEN) {
	if (remoto && archivo === 'usuarios_dev.sql') continue; // los usuarios de prueba nunca van a producción
	const ruta = join('seed', archivo);
	if (!existsSync(join(raiz, ruta))) {
		console.log(`· ${ruta}: no existe todavía, se saltea`);
		continue;
	}
	console.log(`→ ${ruta}`);
	execFileSync(
		'npx',
		['wrangler', 'd1', 'execute', 'DB', remoto ? '--remote' : '--local', '--file', ruta, '--yes'],
		{
			cwd: raiz,
			stdio: 'inherit',
			shell: true
		}
	);
}
