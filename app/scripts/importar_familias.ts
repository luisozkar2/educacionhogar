/**
 * Importa un CSV de familias (el mismo formato que /admin/importar) desde la PC. Sirve para listas grandes: en el
 * plan gratuito de Workers cada contraseña cuesta ≈4 ms de CPU y el panel crea pocas cuentas por pedido. Acá
 * los hashes se calculan en la PC y el SQL se ejecuta en la D1 con wrangler.
 *
 * Uso (desde app/, con wrangler logueado para --remoto):
 *   npm run importar:familias -- --csv familias.csv            # revisa y crea en la base local
 *   npm run importar:familias -- --csv familias.csv --remoto   # producción
 *   … --previa   solo muestra qué haría, sin crear nada
 *
 * Las contraseñas generadas quedan en <archivo>-claves.csv, al lado del CSV de entrada (no en el repositorio).
 * El SQL lleva los hashes: va a un archivo temporal que se borra enseguida.
 */
import { execFileSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { anioActual } from '../src/lib/server/admin/catalogo';
import { analizarCsv, csvDeClaves, type UsuarioExistente } from '../src/lib/server/admin/csv';
import { planDeImportacion } from '../src/lib/server/admin/importacion';
import { sqlDeImportacion } from './lib/importacion_sql';
import { literal } from './lib/sql';

const args = process.argv.slice(2);
const opcion = (n: string) => (args.includes(n) ? args[args.indexOf(n) + 1] : undefined);
const archivo = opcion('--csv');
const remoto = args.includes('--remoto');
const previa = args.includes('--previa');
if (!archivo || !existsSync(archivo)) {
	console.error('Uso: npm run importar:familias -- --csv <archivo.csv> [--remoto] [--previa]');
	process.exit(2);
}

const windows = process.platform === 'win32';
// En Windows `npx` es un .cmd y hay que pasar por la shell, que parte los argumentos en los espacios:
// se entrecomillan (las consultas solo llevan comillas simples).
const argumento = (a: string) =>
	windows && /[\s"&|<>^]/.test(a) ? `"${a.replace(/"/g, '""')}"` : a;

function wrangler(extra: string[]): string {
	return execFileSync(
		'npx',
		['wrangler', 'd1', 'execute', 'DB', remoto ? '--remote' : '--local', ...extra].map(argumento),
		{ encoding: 'utf8', shell: windows, maxBuffer: 64 * 1024 * 1024 }
	);
}

function consultar<T>(sql: string): T[] {
	const salida = wrangler(['--json', '--command', sql]);
	const json = JSON.parse(salida.slice(salida.indexOf('['))) as { results: T[] }[];
	return json.flatMap((r) => r.results);
}

const BOM = String.fromCharCode(0xfeff);
const texto = readFileSync(archivo, 'utf8').replace(new RegExp(`^${BOM}`), '');
const grados = consultar<{ id: string; nombre: string }>('SELECT id, nombre FROM grado');
const emails = [
	...new Set([...texto.toLowerCase().matchAll(/[^\s,;"]+@[^\s,;"]+/g)].map((m) => m[0]))
];
const existentes = new Map<string, UsuarioExistente>();
if (emails.length)
	for (const u of consultar<{ id: string; email: string; role: string | null }>(
		`SELECT id, email, role FROM user WHERE email IN (${emails.map((e) => literal(e)).join(', ')})`
	))
		existentes.set(u.email, { id: u.id, role: u.role ?? 'familia' });

const a = analizarCsv(texto, grados, existentes, anioActual());
for (const e of a.errores) console.error(`✗ ${e}`);
for (const f of a.filas) for (const e of f.errores) console.error(`✗ línea ${f.linea}: ${e}`);
if (!a.valido) {
	console.error('\nHay errores: corregí el CSV y volvé a correrlo. No se creó nada.');
	process.exit(1);
}

const plan = planDeImportacion(a);
const familias = plan.altas.filter((x) => x.rol === 'familia').length;
console.log(
	`${a.filas.length} alumnos · ${familias} familias nuevas · ${plan.altas.length} cuentas a crear (${remoto ? 'producción' : 'base local'})`
);
if (previa) process.exit(0);

const dir = mkdtempSync(join(tmpdir(), 'importar-familias-'));
try {
	const ruta = join(dir, 'familias.sql');
	writeFileSync(ruta, await sqlDeImportacion(plan));
	wrangler(['--file', ruta, '--yes']);
} finally {
	rmSync(dir, { recursive: true, force: true });
}

const salida = archivo.replace(/\.csv$/i, '') + '-claves.csv';
writeFileSync(salida, BOM + csvDeClaves(plan.claves));
console.log(`\nListo: se crearon ${plan.altas.length} cuentas.`);
console.log(`Contraseñas en ${salida}: entregalas y después borrá ese archivo.`);
