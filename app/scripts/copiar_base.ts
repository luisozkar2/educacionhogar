/**
 * Copia de la D1 local en un archivo SQLite, para abrirla con DBeaver (u otro cliente de SQLite).
 *
 *   npm run base:copiar            → copia la base del ambiente Docker (contenedor «app» corriendo)
 *   npm run base:copiar -- --dev   → copia la base de `npm run dev` (.wrangler/ de esta carpeta)
 *
 * Deja `copias/educacionhogar-<docker|dev>.sqlite` (la carpeta no se sube a git). Usa el backup de SQLite,
 * así la copia sale entera aunque la app esté escribiendo. Es una foto: los cambios que se hagan en la
 * copia no llegan a la app.
 */
import { execFileSync } from 'node:child_process';
import { mkdirSync, readdirSync, rmSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { backup, DatabaseSync } from 'node:sqlite';

const APP = join(import.meta.dirname, '..');
const DIR_D1 = '.wrangler/state/v3/d1/miniflare-D1DatabaseObject';
const dev = process.argv.includes('--dev');
const salida = join(APP, 'copias', `educacionhogar-${dev ? 'dev' : 'docker'}.sqlite`);
mkdirSync(join(APP, 'copias'), { recursive: true });
rmSync(salida, { force: true });

/** El archivo de la base es el .sqlite con nombre de hash (metadata.sqlite es de miniflare). */
const esBase = (n: string) => /^[0-9a-f]{64}\.sqlite$/.test(n);

if (dev) {
	const dir = join(APP, DIR_D1);
	const archivo = readdirSync(dir).find(esBase);
	if (!archivo) throw new Error(`No hay base en ${dir}: corré npm run db:migrate:local`);
	const origen = new DatabaseSync(join(dir, archivo), { readOnly: true });
	await backup(origen, salida);
	origen.close();
} else {
	const docker = (...args: string[]) =>
		execFileSync('docker', ['compose', ...args], { cwd: APP, encoding: 'utf8' });
	// el backup se hace dentro del contenedor (mismo sistema de archivos que la app) y después se copia
	const script = `
		const { readdirSync } = require('node:fs');
		const { backup, DatabaseSync } = require('node:sqlite');
		const dir = '/app/${DIR_D1}';
		const archivo = readdirSync(dir).find((n) => /^[0-9a-f]{64}\\.sqlite$/.test(n));
		if (!archivo) { console.error('No hay base en el contenedor'); process.exit(1); }
		const db = new DatabaseSync(dir + '/' + archivo, { readOnly: true });
		backup(db, '/tmp/copia.sqlite').then(() => db.close());
	`;
	try {
		docker('exec', '-T', 'app', 'node', '-e', script);
	} catch {
		console.error('No pude leer la base del contenedor. ¿Está corriendo? (docker compose up -d)');
		process.exit(1);
	}
	docker('cp', 'app:/tmp/copia.sqlite', salida);
	docker('exec', '-T', 'app', 'rm', '-f', '/tmp/copia.sqlite');
}

const db = new DatabaseSync(salida, { readOnly: true });
const n = db.prepare('select count(*) as n from user').get() as { n: number };
db.close();
console.log(`Listo: ${salida}`);
console.log(`(${(statSync(salida).size / 1048576).toFixed(1)} MB, ${n.n} usuarios)`);
console.log('En DBeaver: Nueva conexión → SQLite → Path: ese archivo.');
