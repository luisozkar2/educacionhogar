/**
 * Copia los archivos del sitio actual (planificaciones/bibliografia y planificaciones/recursos) al R2 LOCAL de wrangler,
 * con la misma ruta como clave (bibliografia/…, recursos/…). No sube nada a Cloudflare.
 * Uso: npm run r2:seed:local [-- --solo bibliografia/primaria/quinto] [-- --forzar]
 */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { getPlatformProxy } from 'wrangler';
import { tipoDeContenido } from '../src/lib/server/archivos/tipos';

const ORIGEN = join(import.meta.dirname, '..', '..', 'planificaciones');
const CARPETAS = ['bibliografia', 'recursos'];
const EXTENSIONES = /\.(pdf|jpe?g|png|svg|webp|mp4|docx?)$/i;
const IGNORAR = [`recursos${sep}tutoras${sep}nuevas fotos`];

const args = process.argv.slice(2);
const solo = args.includes('--solo') ? args[args.indexOf('--solo') + 1] : undefined;
const forzar = args.includes('--forzar');

function* recorrer(dir: string): Generator<string> {
	for (const e of readdirSync(dir, { withFileTypes: true })) {
		const ruta = join(dir, e.name);
		if (IGNORAR.some((i) => ruta.includes(i))) continue;
		if (e.isDirectory()) yield* recorrer(ruta);
		else if (EXTENSIONES.test(e.name)) yield ruta;
	}
}

const { env, dispose } = await getPlatformProxy<Env>({ persist: true });
let subidos = 0;
let salteados = 0;
let bytes = 0;
try {
	for (const carpeta of CARPETAS) {
		for (const archivo of recorrer(join(ORIGEN, carpeta))) {
			const clave = relative(ORIGEN, archivo).split(sep).join('/');
			if (solo && !clave.startsWith(solo)) continue;
			// Las fotos originales de las tutoras (recursos/tutoras/*.jpeg) no se publican: solo las de web/.
			if (/^recursos\/tutoras\/[^/]+$/.test(clave)) continue;
			const tam = statSync(archivo).size;
			if (!forzar) {
				const actual = await env.ARCHIVOS.head(clave);
				if (actual && actual.size === tam) {
					salteados++;
					continue;
				}
			}
			await env.ARCHIVOS.put(clave, readFileSync(archivo), {
				httpMetadata: { contentType: tipoDeContenido(clave) }
			});
			subidos++;
			bytes += tam;
			console.log(`↑ ${clave} (${(tam / 1048576).toFixed(1)} MB)`);
		}
	}
} finally {
	await dispose();
}
console.log(
	`Listo: ${subidos} subidos (${(bytes / 1048576).toFixed(0)} MB), ${salteados} ya estaban.`
);
