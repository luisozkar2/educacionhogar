/**
 * Sanitización del HTML del contenido. Se aplica al generar los seed (scripts/lib/sql.ts), así D1 guarda el HTML
 * ya limpio y las páginas no lo vuelven a procesar en cada pedido.
 * Lista blanca pensada para el contenido de las planificaciones: texto con formato, listas, tablas,
 * figuras de Wikimedia Commons y enlaces. Todo lo demás (scripts, estilos, eventos on*) se descarta.
 */
import sanitizeHtml from 'sanitize-html';

const ETIQUETAS = [
	'p',
	'br',
	'hr',
	'strong',
	'b',
	'em',
	'i',
	'u',
	's',
	'small',
	'sup',
	'sub',
	'code',
	'mark',
	'span',
	'div',
	'a',
	'ul',
	'ol',
	'li',
	'dl',
	'dt',
	'dd',
	'blockquote',
	'h2', // títulos de las claves de 8.º (el menú lateral los usa) y del anexo de primaria
	'h3',
	'h4',
	'h5',
	'h6',
	'table',
	'colgroup',
	'col',
	'caption',
	'thead',
	'tbody',
	'tfoot',
	'tr',
	'th',
	'td',
	'figure',
	'figcaption',
	'img',
	'section',
	'details',
	'summary'
];

const HOSTS_IMAGEN = [
	'commons.wikimedia.org',
	'upload.wikimedia.org',
	'img.youtube.com',
	'i.ytimg.com'
];

const OPCIONES: sanitizeHtml.IOptions = {
	allowedTags: ETIQUETAS,
	allowedAttributes: {
		'*': ['class', 'id', 'title', 'lang'],
		a: ['href', 'target', 'rel', 'download', 'data-url'],
		img: ['src', 'alt', 'width', 'height', 'loading'],
		ol: ['type', 'start'],
		li: ['value'],
		td: ['colspan', 'rowspan'],
		th: ['colspan', 'rowspan'],
		col: ['style', 'span']
	},
	allowedStyles: { col: { width: [/^\d+(\.\d+)?%$/] } },
	allowedSchemes: ['http', 'https', 'mailto', 'tel'],
	allowedSchemesByTag: { img: ['https'] },
	allowProtocolRelative: false,
	allowedIframeHostnames: [],
	transformTags: {
		a: (tag, attribs) => {
			const a = { ...attribs };
			if (a.target === '_blank' || /^https?:/.test(a.href ?? '')) {
				a.target = '_blank';
				a.rel = 'noopener';
			}
			return { tagName: tag, attribs: a };
		},
		img: (tag, attribs) => ({ tagName: tag, attribs: { loading: 'lazy', ...attribs } })
	},
	exclusiveFilter: (frame) => {
		if (frame.tag !== 'img') return false;
		const src = frame.attribs.src ?? '';
		if (src.startsWith('/archivos/')) return false;
		try {
			return !HOSTS_IMAGEN.includes(new URL(src).hostname);
		} catch {
			return true;
		}
	}
};

// Las imágenes locales (/archivos/…) son rutas relativas: sanitize-html las acepta porque no tienen esquema.

export function limpiar(html: string | null | undefined): string {
	if (!html) return '';
	return sanitizeHtml(html, OPCIONES);
}

/**
 * HTML listo para mostrar: sanitizado y con las miniaturas de video preparadas para carga diferida
 * (el `style="background-image:…"` original se descarta al sanitizar; el id de YouTube queda en `data-yt`
 * y la acción `plataforma` del cliente pone la miniatura cuando el video entra en pantalla).
 */
export function preparar(html: string | null | undefined): string {
	return limpiar(html).replace(
		/(<a class="video" href="https:\/\/www\.youtube\.com\/watch\?v=([\w-]{11})"[^>]*>)<span class="vthumb">/g,
		'$1<span class="vthumb" data-yt="$2">'
	);
}

/** Escapa texto plano para interpolarlo en HTML. */
export function escapar(texto: string): string {
	return texto.replace(
		/[&<>"']/g,
		(c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c] ?? c
	);
}
