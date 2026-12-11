/**
 * Lee las tarjetas de la portada (planificaciones/index.html) y completa en D1 los datos de presentación
 * de cada nivel (botón desplegable) y de cada grado (tarjeta). No crea grados: solo actualiza los que
 * ya cargaron los importadores de primaria y 8.º.
 *
 * Salida: seed/portada.json y seed/portada.sql (UPDATE).
 * Uso: npm run importar:portada
 */
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { parseHTML } from 'linkedom';
import { archivoSql, literal, sanearFila, type Fila } from './lib/sql';

const APP = join(import.meta.dirname, '..');
const SITIO = join(APP, '..', 'planificaciones');

export interface NivelPortada {
	id: string;
	icono: string;
	color: string;
	colorSuave: string;
	resumen: string;
	subtituloPanel: string;
}

export interface GradoPortada {
	id: string;
	nivelId: string;
	icono: string;
	color: string;
	colorSuave: string;
	subnivel: string | null;
	portadaHtml: string;
	materiasPortada: string[];
	datoPortada: string;
}

const texto = (n: Element | null | undefined) => (n?.textContent ?? '').replace(/\s+/g, ' ').trim();

/** Lee `--c:#xxx;--cs:#yyy` del atributo style. */
function colores(el: Element): { color: string; colorSuave: string } {
	const st = el.getAttribute('style') ?? '';
	const c = /--c:\s*([^;]+)/.exec(st)?.[1]?.trim();
	const cs = /--cs:\s*([^;]+)/.exec(st)?.[1]?.trim();
	if (!c || !cs) throw new Error(`Sin colores en: ${st}`);
	return { color: c, colorSuave: cs };
}

export function leerPortada(html: string): { niveles: NivelPortada[]; grados: GradoPortada[] } {
	const { document } = parseHTML(html);
	const niveles: NivelPortada[] = [];
	const grados: GradoPortada[] = [];

	for (const btn of document.querySelectorAll('button.etapa-btn')) {
		const panelId = btn.getAttribute('data-panel') ?? '';
		const id = panelId.replace(/^panel-/, '');
		const panel = document.getElementById(panelId);
		if (!panel) throw new Error(`Falta el panel ${panelId}`);
		niveles.push({
			id,
			icono: texto(btn.querySelector('.ico')),
			...colores(btn),
			resumen: texto(btn.querySelector('.txt small')),
			subtituloPanel: texto(panel.querySelector('h3.etapa small'))
		});

		for (const a of panel.querySelectorAll('a.grado')) {
			const href = a.getAttribute('href') ?? '';
			const m = /^(primaria|secundaria)\/([a-z]+)\/index\.html$/.exec(href);
			if (!m) throw new Error(`Enlace de grado inesperado: ${href}`);
			const nivelesTexto = [...a.querySelectorAll('.cab .nivel')].map(texto);
			grados.push({
				id: m[2],
				nivelId: m[1],
				icono: texto(a.querySelector('.cab .ico')),
				...colores(a),
				subnivel: nivelesTexto[1] ?? null,
				portadaHtml: (a.querySelector('p.para')?.innerHTML ?? '').trim(),
				materiasPortada: [...a.querySelectorAll('ul li')].map(texto),
				datoPortada: texto(a.querySelector('.pie .dato'))
			});
		}
	}
	return { niveles, grados };
}

function update(tabla: string, id: string, fila: Fila): string {
	const set = Object.entries(sanearFila(tabla, fila)).map(([c, v]) => `${c} = ${literal(v)}`);
	return `UPDATE ${tabla} SET ${set.join(', ')} WHERE id = ${literal(id)};`;
}

export function sqlPortada(p: { niveles: NivelPortada[]; grados: GradoPortada[] }): string {
	const sentencias = [
		...p.niveles.map((n) =>
			update('nivel', n.id, {
				icono: n.icono,
				color: n.color,
				color_suave: n.colorSuave,
				resumen: n.resumen,
				subtitulo_panel: n.subtituloPanel
			})
		),
		...p.grados.map((g) =>
			update('grado', g.id, {
				icono: g.icono,
				color: g.color,
				color_suave: g.colorSuave,
				subnivel: g.subnivel,
				portada_html: g.portadaHtml,
				materias_portada: g.materiasPortada,
				dato_portada: g.datoPortada
			})
		)
	];
	return archivoSql(
		'Portada: niveles y tarjetas de grado (desde planificaciones/index.html)',
		sentencias
	);
}

if (process.argv[1] && import.meta.filename === process.argv[1]) {
	const p = leerPortada(readFileSync(join(SITIO, 'index.html'), 'utf8'));
	mkdirSync(join(APP, 'seed'), { recursive: true });
	writeFileSync(join(APP, 'seed', 'portada.json'), JSON.stringify(p, null, '\t') + '\n');
	writeFileSync(join(APP, 'seed', 'portada.sql'), sqlPortada(p));
	console.log(`Portada: ${p.niveles.length} niveles, ${p.grados.length} grados → seed/portada.sql`);
}
