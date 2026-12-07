/**
 * Extrae el CSS del sitio original y lo encapsula bajo una clase raíz por tipo de página, para que los estilos
 * de una página no se apliquen a otra al navegar dentro de la app:
 *
 *   selector cualquiera   → .raiz selector
 *   body / body.menu …    → body:has(.raiz) / .raiz.menu …   (la clase «menu» va en el contenedor)
 *   html, :root           → html:has(.raiz), :root:has(.raiz) (variables y scroll del documento)
 *   *                     → .raiz, .raiz *
 *
 * Fuentes: planificaciones/ (historia.html, index.html, octavo/index.html, tutoras.html, login.html) y
 * herramientas/generador_primaria/generar.py (bloque CSS_PRIMARIA y estilo de la página del grado).
 * Salida: src/lib/estilos/*.css (archivos generados: se vuelven a crear con `npx tsx scripts/extraer_estilos.ts`).
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import postcss, { type Rule } from 'postcss';

const REPO = join(import.meta.dirname, '..', '..');
const SITIO = join(REPO, 'planificaciones');
const GEN = join(REPO, 'herramientas', 'generador_primaria', 'generar.py');
const SALIDA = join(import.meta.dirname, '..', 'src', 'lib', 'estilos');

const estiloDe = (html: string) =>
	html.slice(html.indexOf('<style>') + 7, html.indexOf('</style>'));

export function encapsular(css: string, raiz: string): string {
	const ast = postcss.parse(css);
	ast.walkRules((regla: Rule) => {
		const padre = regla.parent;
		if (padre?.type === 'atrule' && /keyframes$/.test((padre as unknown as { name: string }).name))
			return;
		regla.selectors = regla.selectors.flatMap((sel) => {
			const s = sel.trim();
			if (s === '*') return [raiz, `${raiz} *`];
			if (s === '*::before' || s === '*::after') return [`${raiz} ${s}`];
			if (/^html\b/.test(s)) return [s.replace(/^html/, `html:has(${raiz})`)];
			if (/^:root\b/.test(s)) return [s.replace(/^:root/, `:root:has(${raiz})`)];
			if (/^body\b/.test(s)) {
				// body.clase … → .raiz.clase …; body solo → body:has(.raiz)
				const resto = s.slice(4);
				if (/^[.:[]/.test(resto)) return [`${raiz}${resto}`];
				return [resto.trim() ? `${raiz} ${resto.trim()}` : `body:has(${raiz})`];
			}
			return [`${raiz} ${s}`];
		});
	});
	return ast.toString().trim() + '\n';
}

function guardar(nombre: string, origen: string, css: string, raiz: string) {
	const encabezado = `/* Generado por scripts/extraer_estilos.ts desde ${origen}. No editar a mano. Raíz: ${raiz} */\n`;
	writeFileSync(join(SALIDA, nombre), encabezado + encapsular(css, raiz), 'utf8');
	console.log(`src/lib/estilos/${nombre}`);
}

if (process.argv[1]?.replaceAll('\\', '/').endsWith('extraer_estilos.ts')) {
	const gen = readFileSync(GEN, 'utf8');
	const cssPrimaria = gen.slice(
		gen.indexOf('CSS_PRIMARIA = """') + 18,
		gen.indexOf('"""', gen.indexOf('CSS_PRIMARIA = """') + 18)
	);
	const grado = gen.slice(gen.indexOf('def pagina_grado'));
	const cssGrado = estiloDe(grado).replaceAll('{{', '{').replaceAll('}}', '}');
	const leer = (r: string) => estiloDe(readFileSync(join(SITIO, r), 'utf8'));

	guardar(
		'plataforma.css',
		'planificaciones/secundaria/octavo/historia.html',
		leer('secundaria/octavo/historia.html'),
		'.plataforma'
	);
	guardar('primaria.css', 'generar.py (CSS_PRIMARIA)', cssPrimaria, '.primaria');
	guardar('grado-primaria.css', 'generar.py (pagina_grado)', cssGrado, '.pgrado');
	guardar(
		'grado-octavo.css',
		'planificaciones/secundaria/octavo/index.html',
		leer('secundaria/octavo/index.html'),
		'.pgrado8'
	);
	guardar(
		'tutoras.css',
		'planificaciones/secundaria/octavo/tutoras.html',
		leer('secundaria/octavo/tutoras.html'),
		'.ptutoras'
	);
	guardar('portada.css', 'planificaciones/index.html', leer('index.html'), '.portada');
	guardar('ingreso.css', 'planificaciones/login.html', leer('login.html'), '.ingreso');
}
