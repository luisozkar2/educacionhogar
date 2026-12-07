/**
 * Direcciones del sitio estático → direcciones de la app (301). Se aplica en hooks.server.ts antes de pedir sesión;
 * el #ancla no llega al servidor y el navegador lo conserva al seguir la redirección.
 *
 * 1. Páginas y carpetas anteriores a la reorganización de noviembre de 2026 (tablas de planificaciones/404.html).
 * 2. Sitio estático actual: `x.html` → `x`, `index.html` → carpeta, `login.html` → `/ingresar`,
 *    `bibliografia/…` y `recursos/…` → `/archivos/…`.
 */

/** Páginas viejas (por nombre de archivo, en cualquier carpeta) → ruta nueva del sitio estático. */
export const PAGINAS: Record<string, string> = {
	'octavo.html': 'secundaria/octavo/index.html',
	'tutoras.html': 'secundaria/octavo/tutoras.html',
	'Historia1_Plataforma.html': 'secundaria/octavo/historia.html',
	'Geografia1_Plataforma.html': 'secundaria/octavo/geografia.html',
	'FEC1_Plataforma.html': 'secundaria/octavo/fec.html',
	'Lengua1_Plataforma.html': 'secundaria/octavo/lengua.html',
	'Matematica1_Plataforma.html': 'secundaria/octavo/matematica.html',
	'Biologia1_Plataforma.html': 'secundaria/octavo/biologia.html',
	'Musica1_Plataforma.html': 'secundaria/octavo/musica.html',
	'Arte1_Plataforma.html': 'secundaria/octavo/arte.html',
	'Ingles1_Plataforma.html': 'secundaria/octavo/ingles.html',
	'quinto.html': 'primaria/quinto/index.html',
	'Quinto_Lengua.html': 'primaria/quinto/lengua.html',
	'Quinto_Matematica.html': 'primaria/quinto/matematica.html',
	'Quinto_Sociales.html': 'primaria/quinto/sociales.html',
	'Quinto_Naturales.html': 'primaria/quinto/naturales.html',
	'Quinto_Ingles.html': 'primaria/quinto/ingles.html',
	'sexto.html': 'primaria/sexto/index.html',
	'Sexto_Lengua.html': 'primaria/sexto/lengua.html',
	'Sexto_Matematica.html': 'primaria/sexto/matematica.html',
	'Sexto_Sociales.html': 'primaria/sexto/sociales.html',
	'Sexto_Naturales.html': 'primaria/sexto/naturales.html',
	'Sexto_Ingles.html': 'primaria/sexto/ingles.html'
};

/** Carpetas viejas → nuevas (PDF, fotos y video). Gana la primera que coincide. */
export const CARPETAS: [string, string][] = [
	[
		'bibliografia/quinto/NAP_segundo_ciclo.pdf',
		'bibliografia/primaria/comun/NAP_segundo_ciclo.pdf'
	],
	['bibliografia/quinto/Ingles_I_love_', 'bibliografia/primaria/comun/Ingles_I_love_'],
	['bibliografia/quinto/', 'bibliografia/primaria/quinto/'],
	['bibliografia/sexto/', 'bibliografia/primaria/sexto/'],
	['bibliografia/historia/', 'bibliografia/secundaria/octavo/historia/'],
	['bibliografia/geografia/', 'bibliografia/secundaria/octavo/geografia/'],
	['bibliografia/fec/', 'bibliografia/secundaria/octavo/fec/'],
	['bibliografia/lengua/', 'bibliografia/secundaria/octavo/lengua/'],
	['bibliografia/matematica/', 'bibliografia/secundaria/octavo/matematica/'],
	['bibliografia/biologia/', 'bibliografia/secundaria/octavo/biologia/'],
	['bibliografia/musica/', 'bibliografia/secundaria/octavo/musica/'],
	['bibliografia/arte/', 'bibliografia/secundaria/octavo/arte/'],
	['bibliografia/ingles/', 'bibliografia/secundaria/octavo/ingles/'],
	['tutoras/web/', 'recursos/tutoras/web/'],
	['video/', 'recursos/video/']
];

/** Prefijo con el que el sitio estuvo publicado en GitHub Pages. */
const PREFIJO_VIEJO = '/planificaciones-8vo/';

function decodificar(s: string): string {
	try {
		return decodeURIComponent(s);
	} catch {
		return s;
	}
}

/** Devuelve la ruta nueva (sin query) o null si `ruta` no es una dirección vieja. */
export function redireccion(ruta: string): string | null {
	let r = ruta;
	if (r.startsWith(PREFIJO_VIEJO)) r = '/' + r.slice(PREFIJO_VIEJO.length);

	// 1. Tablas de 404.html
	const nombre = r.split('/').pop() ?? '';
	const pagina = PAGINAS[decodificar(nombre)];
	if (pagina) {
		r = '/' + pagina;
	} else {
		// Solo al principio de la ruta: en el sitio viejo todo colgaba de la raíz (o de PREFIJO_VIEJO).
		const carpeta = CARPETAS.find(([viejo]) => r.startsWith('/' + viejo));
		if (carpeta) r = '/' + carpeta[1] + r.slice(1 + carpeta[0].length);
	}

	// 2. Sitio estático actual → app
	if (r.startsWith('/bibliografia/') || r.startsWith('/recursos/')) r = '/archivos' + r;
	else if (r === '/login.html') r = '/ingresar';
	else if (r.endsWith('/index.html')) r = r.slice(0, -'/index.html'.length) || '/';
	else if (r.endsWith('.html')) r = r.slice(0, -'.html'.length);

	return r === ruta ? null : r;
}
