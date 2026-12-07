/**
 * Importa 8.º grado desde planificaciones/secundaria/octavo/ y escribe:
 *   seed/octavo/<materia>.json · seed/octavo/tutoras.json · seed/octavo.sql · seed/octavo/reporte.md
 * Uso (desde app/): npm run importar:octavo
 */
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { escapar } from '../../src/lib/html';
import { archivoSql, insertar, upsert } from '../lib/sql';
import { leerInicio, leerTutoras, type TarjetaMateria, type TutoraOctavo } from './inicio';
import { parsearMateria, type MateriaOctavo } from './parser';
import { REGLAS } from './reglas';

const APP = join(import.meta.dirname, '..', '..');
const SITIO = join(APP, '..', 'planificaciones');
const ORIGEN = join(SITIO, 'secundaria', 'octavo');
const SALIDA = join(APP, 'seed', 'octavo');

export interface Conteo {
	semanas: number;
	pdf: number;
	videos: number;
	biblia: number;
	youtubeOtros: number;
	imagenes: number;
}

/** Conteos sobre el HTML original (solo el contenido: main > .wrap). */
export function contarOriginal(html: string): Conteo {
	const cuerpo = html.slice(html.indexOf('<main>'), html.lastIndexOf('</main>'));
	const n = (re: RegExp) => (cuerpo.match(re) ?? []).length;
	return {
		semanas: n(/<section id="s\d+" class="level2"/g),
		pdf: n(/href="[^"]*\.pdf(#[^"]*)?"/g),
		videos: n(/<a class="video" /g),
		biblia: n(/class="biblia"/g),
		youtubeOtros: n(/<a (?!class="video")[^>]*href="https?:\/\/(www\.)?(youtube\.com|youtu\.be)/g),
		imagenes: n(/<img /g)
	};
}

/** Todo el HTML que se guarda de una materia, para contar sobre lo extraído. */
function htmlGuardado(m: MateriaOctavo): string {
	return [
		m.introHtml,
		m.descargasTexto ?? '',
		...m.unidades.map((u) => u.resumenHtml),
		...m.semanas.flatMap((s) => [...s.datos.flat(), ...s.secciones.map((x) => x.html)]),
		...m.evaluaciones.map((e) => e.html),
		m.clavesHtml ?? ''
	].join('\n');
}

export function contarExtraido(m: MateriaOctavo): Conteo {
	const h = htmlGuardado(m);
	const n = (re: RegExp) => (h.match(re) ?? []).length;
	return {
		semanas: m.semanas.length,
		pdf:
			n(/href="[^"]*\.pdf(#[^"]*)?"/g) +
			m.descargas.filter((d) => /\.pdf$/i.test(d.ruta ?? d.urlExterna ?? '')).length,
		videos: m.semanas.reduce((t, s) => t + s.secciones.reduce((u, x) => u + x.videos.length, 0), 0),
		biblia: n(/class="biblia"/g),
		youtubeOtros: n(/<a (?!class="video")[^>]*href="https?:\/\/(www\.)?(youtube\.com|youtu\.be)/g),
		imagenes: n(/<img /g)
	};
}

export interface ResultadoOctavo {
	materias: { datos: MateriaOctavo; tarjeta: TarjetaMateria; original: Conteo; extraido: Conteo }[];
	tutoras: TutoraOctavo[];
	whatsappGeneral: string | null;
	sinTelefono: string[];
}

export function importarOctavo(): ResultadoOctavo {
	const inicio = leerInicio(readFileSync(join(ORIGEN, 'index.html'), 'utf8'));
	const { tutoras, whatsappGeneral, sinTelefono } = leerTutoras(
		readFileSync(join(ORIGEN, 'tutoras.html'), 'utf8'),
		inicio.telefonos
	);
	const materias = inicio.materias
		.filter((t) => t.archivo)
		.map((tarjeta) => {
			const clave = tarjeta.archivo.replace(/\.html$/, '');
			const html = readFileSync(join(ORIGEN, tarjeta.archivo), 'utf8');
			const datos = parsearMateria(clave, html);
			return { datos, tarjeta, original: contarOriginal(html), extraido: contarExtraido(datos) };
		});
	return { materias, tutoras, whatsappGeneral, sinTelefono };
}

// ───────────────────────────── SQL

const bytesDe = (ruta: string | null) => {
	if (!ruta) return null;
	const p = join(SITIO, ruta);
	return existsSync(p) ? statSync(p).size : null;
};

export function sqlOctavo(r: ResultadoOctavo): string {
	const out: string[] = [
		upsert('nivel', { id: 'primaria', nombre: 'Primaria', orden: 1 }),
		upsert('nivel', { id: 'secundaria', nombre: 'Secundaria', orden: 2 }),
		"DELETE FROM semana WHERE materia_id LIKE 'octavo/%';",
		"DELETE FROM unidad WHERE materia_id LIKE 'octavo/%';",
		"DELETE FROM evaluacion WHERE materia_id LIKE 'octavo/%';",
		"DELETE FROM descarga WHERE grado_id = 'octavo';",
		"DELETE FROM tutora_materia WHERE materia_id LIKE 'octavo/%';",
		upsert('grado', {
			id: 'octavo',
			nivel_id: 'secundaria',
			nombre: '8.º grado',
			orden: 8,
			chip: '8.º grado · 1.º año NES · CABA',
			deco: '📚✏️🌎',
			fuentes: null,
			cuaderno: 'carpeta',
			notas_html: null,
			bib: 'bibliografia/secundaria/octavo/',
			pagina_html: null
		})
	];
	r.materias.forEach(({ datos: m, tarjeta: t }, i) => {
		const mid = `octavo/${m.clave}`;
		out.push(
			upsert('materia', {
				id: mid,
				grado_id: 'octavo',
				clave: m.clave,
				orden: i + 1,
				formato: 'octavo',
				disponible: true,
				nombre: t.nombre,
				nombre_mensaje: t.materia,
				icono: m.icono,
				titulo: m.titulo,
				subtitulo: m.subtitulo,
				subtitulo_tarjeta: t.sub,
				hero_h1: m.heroH1,
				hero_p: m.heroP,
				chip: m.chip,
				deco: m.deco,
				stats: m.stats,
				palabra_semana: m.palabraSemana,
				cuadro_anchos: m.cuadroAnchos,
				stats_tarjeta: Object.entries(t.stats).map(([texto, n]) => ({ n: String(n), texto })),
				descripcion: t.desc,
				color: t.color,
				color_suave: t.suave,
				paleta: m.paleta,
				bienvenida: m.bienvenida,
				intro_html: m.introHtml,
				rutina_html: null,
				anteojos: null,
				notas_html: null,
				descargas_texto: m.descargasTexto,
				anexo: null,
				final_titulo: m.unidades.find((u) => u.ancla === 'final')?.titulo ?? null,
				final_html: null,
				claves_html: m.clavesHtml,
				nota_menu: m.notaMenu.length ? m.notaMenu : null
			})
		);
		m.descargas.forEach((d, k) =>
			out.push(
				insertar('descarga', {
					grado_id: 'octavo',
					materia_id: mid,
					orden: k + 1,
					ruta: d.ruta,
					url_externa: d.urlExterna,
					etiqueta: d.etiqueta,
					titulo_html: d.tituloHtml,
					detalle: d.detalle,
					bytes: bytesDe(d.ruta)
				})
			)
		);
		for (const u of m.unidades) {
			out.push(
				insertar('unidad', {
					id: `${mid}/${u.ancla}`,
					materia_id: mid,
					n: u.n,
					ancla: u.ancla,
					etiqueta: u.etiqueta,
					color: u.color,
					titulo: u.titulo,
					corto: u.corto,
					resumen_html: u.resumenHtml,
					versiculo_cita: u.versiculoCita,
					versiculo_ref: u.versiculoRef,
					semana_desde: u.semanaDesde,
					semana_hasta: u.semanaHasta
				})
			);
		}
		for (const s of m.semanas) {
			const sid = `${mid}/s${s.n}`;
			out.push(
				insertar('semana', {
					id: sid,
					materia_id: mid,
					unidad_id: `${mid}/${s.unidad}`,
					n: s.n,
					orden: s.orden,
					titulo: s.titulo,
					tema: s.tituloMenu, // en 8.º el texto del menú, si es distinto del título
					biblia_ref: s.biblia?.ref ?? null,
					biblia_titulo: s.biblia?.titulo ?? null,
					biblia_texto: s.biblia?.texto ?? null,
					biblia_pregunta: s.biblia?.pregunta ?? null
				})
			);
			s.datos.forEach(([e, v], k) =>
				out.push(
					insertar('semana_dato', { semana_id: sid, orden: k + 1, etiqueta_html: e, valor_html: v })
				)
			);
			let nv = 0;
			s.secciones.forEach((x, k) => {
				const xid = `${sid}/${k + 1}`;
				out.push(
					insertar('semana_seccion', {
						id: xid,
						semana_id: sid,
						orden: k + 1,
						ancla: x.ancla,
						tipo: x.tipo,
						titulo: x.titulo,
						html: x.html
					})
				);
				for (const v of x.videos)
					out.push(
						insertar('semana_video', {
							semana_id: sid,
							seccion_id: xid,
							orden: ++nv,
							youtube_id: v.youtubeId,
							url: v.url,
							titulo: v.titulo,
							canal: v.canal,
							previo_html: null
						})
					);
			});
		}
		for (const e of m.evaluaciones) {
			out.push(
				insertar('evaluacion', {
					id: `${mid}/${e.ancla}`,
					materia_id: mid,
					n: e.n,
					ancla: e.ancla,
					tipo: e.tipo,
					titulo: e.titulo,
					titulo_menu: e.tituloMenu && e.tituloMenu !== e.titulo ? e.tituloMenu : null,
					despues_de_semana: e.unidad === 'final' ? null : e.despuesDeSemana,
					semana_desde: null,
					semana_hasta: null,
					consignas: null,
					claves: null,
					html: e.html
				})
			);
		}
	});
	for (const t of r.tutoras) {
		out.push(
			upsert('tutora', {
				id: t.id,
				orden: t.orden,
				nombre: t.nombre,
				nombre_corto: t.nombreCorto,
				rol: t.rol,
				telefono: t.telefono,
				foto: t.foto,
				color: t.color,
				color_suave: t.suave
			})
		);
	}
	r.materias.forEach(({ datos: m, tarjeta: t }) =>
		t.tutoras.forEach((clave, k) =>
			out.push(
				insertar('tutora_materia', {
					tutora_id: clave,
					materia_id: `octavo/${m.clave}`,
					orden: k + 1
				})
			)
		)
	);
	if (r.whatsappGeneral)
		out.push(upsert('ajuste', { clave: 'whatsapp_tutoras', valor: r.whatsappGeneral }, ['clave']));
	return archivoSql(
		'8.º grado: catálogo, planificaciones y tutoras (desde planificaciones/secundaria/octavo)',
		out
	);
}

// ───────────────────────────── reporte

export function reporte(r: ResultadoOctavo): string {
	const campos: (keyof Conteo)[] = [
		'semanas',
		'pdf',
		'videos',
		'biblia',
		'youtubeOtros',
		'imagenes'
	];
	const nombres: Record<keyof Conteo, string> = {
		semanas: 'Semanas',
		pdf: 'Enlaces a PDF',
		videos: 'Videos',
		biblia: 'Miradas bíblicas',
		youtubeOtros: 'Otros enlaces de YouTube',
		imagenes: 'Imágenes'
	};
	const filas = r.materias.map(({ datos, original, extraido }) => {
		const celdas = campos.map((c) =>
			original[c] === extraido[c] ? `${original[c]}` : `**${original[c]} → ${extraido[c]}**`
		);
		const dif = campos.filter((c) => original[c] !== extraido[c]).length;
		return `| ${datos.clave} | ${celdas.join(' | ')} | ${dif === 0 ? '✅ 0' : `❌ ${dif}`} |`;
	});
	const total = r.materias.reduce(
		(t, m) => t + campos.filter((c) => m.original[c] !== m.extraido[c]).length,
		0
	);
	const semanasBiblia = r.materias.map(({ datos }) => {
		const con = datos.semanas.filter((s) => s.biblia).length;
		return `| ${datos.clave} | ${datos.semanas.length} | ${con} | ${datos.semanas.filter((s) => s.biblia?.titulo).length} | ${datos.semanas.filter((s) => s.biblia?.pregunta).length} |`;
	});
	const secciones = r.materias.map(({ datos }) => {
		const t = new Map<string, number>();
		for (const s of datos.semanas)
			for (const x of s.secciones) t.set(x.tipo, (t.get(x.tipo) ?? 0) + 1);
		return `| ${datos.clave} | ${[...t].map(([k, v]) => `${k} ${v}`).join(' · ')} |`;
	});
	const menu = r.materias.flatMap(({ datos }) => [
		...datos.semanas
			.filter((s) => s.tituloMenu)
			.map((s) => `- ${datos.clave} s${s.n}: menú «${s.tituloMenu}» · título «${s.titulo}»`),
		...datos.evaluaciones
			.filter((e) => e.tituloMenu && e.tituloMenu !== e.titulo)
			.map((e) => `- ${datos.clave} ${e.ancla}: menú «${e.tituloMenu}» · título «${e.titulo}»`),
		...(datos.bienvenidaMenu && datos.bienvenidaMenu !== datos.bienvenida
			? [`- ${datos.clave} #intro: menú «${datos.bienvenidaMenu}» · título «${datos.bienvenida}»`]
			: [])
	]);
	const noMapeado = r.materias.flatMap(({ datos }) =>
		datos.noMapeado.map((x) => `- ${datos.clave}: ${x}`)
	);
	const extrasMenu = r.materias.flatMap(({ datos }) =>
		datos.notaMenu.map(([a, t]) => `- ${datos.clave}: #${a} «${t}»`)
	);
	const sinArchivo = r.materias.flatMap(({ datos }) =>
		datos.descargas
			.filter((d) => d.ruta && !existsSync(join(SITIO, d.ruta)))
			.map((d) => `- ${datos.clave}: ${d.ruta}`)
	);
	return `# Reporte de la importación de 8.º grado

Generado por \`npm run importar:octavo\`. Compara lo que se cuenta en el HTML original (\`planificaciones/secundaria/octavo/<materia>.html\`, dentro de \`<main>\`) con lo extraído al esquema (todo el HTML guardado más las filas de \`descarga\` y \`semana_video\`). En negrita, original → extraído.

**Diferencias: ${total}.**

| Materia | ${campos.map((c) => nombres[c]).join(' | ')} | Diferencias |
| --- | ${campos.map(() => '---:').join(' | ')} | --- |
${filas.join('\n')}

- *Videos*: enlaces \`a.video\` (miniatura y título). Se guardan en \`semana_video\` y el enlace queda en su lugar dentro de la sección.
- *Miradas bíblicas*: recuadros \`div.biblia\` (incluye el de la introducción). Los de cada semana también se copian a los campos \`biblia_*\` de \`semana\`.
- *Otros enlaces de YouTube*: búsquedas o videos enlazados como texto (Música, Inglés); quedan como enlaces.

## Mirada bíblica por semana

| Materia | Semanas | Con recuadro | Con título | Con «Para conversar» |
| --- | ---: | ---: | ---: | ---: |
${semanasBiblia.join('\n')}

## Subsecciones por tipo

| Materia | Tipos |
| --- | --- |
${secciones.join('\n')}

## Reglas por materia

${Object.entries(REGLAS)
	.map(([k, v]) => `- **${k}**: ${v.nota}`)
	.join('\n')}

## Tutoras

${r.tutoras.map((t) => `- ${t.nombre} (\`${t.id}\`, ${t.nombreCorto}): ${t.telefono ? 'con WhatsApp' : '**sin número en el inicio de 8.º**'}`).join('\n')}

## Títulos del menú distintos del título de la página

${menu.length ? `${menu.join('\n')}\n\nSe conservan los dos: en las semanas, el del menú queda en \`semana.tema\`; en las pruebas, en \`evaluacion.titulo_menu\`.` : 'Ninguno.'}

## Enlaces extra del menú lateral

${extrasMenu.length ? extrasMenu.join('\n') : 'Ninguno.'}

## Archivos de descarga que no están en planificaciones/

${sinArchivo.length ? sinArchivo.join('\n') : 'Ninguno.'}

## No mapeado

${noMapeado.length ? noMapeado.join('\n') : 'Nada: todos los nodos del contenido se asignaron a una tabla.'}
`;
}

if (process.argv[1]?.replaceAll('\\', '/').endsWith('importar_octavo/index.ts')) {
	const r = importarOctavo();
	mkdirSync(SALIDA, { recursive: true });
	for (const { datos } of r.materias)
		writeFileSync(
			join(SALIDA, `${datos.clave}.json`),
			JSON.stringify(datos, null, 1) + '\n',
			'utf8'
		);
	writeFileSync(
		join(SALIDA, 'tutoras.json'),
		JSON.stringify({ tutoras: r.tutoras, whatsappGeneral: r.whatsappGeneral }, null, 1) + '\n',
		'utf8'
	);
	writeFileSync(join(APP, 'seed', 'octavo.sql'), sqlOctavo(r), 'utf8');
	writeFileSync(join(SALIDA, 'reporte.md'), reporte(r), 'utf8');
	for (const m of r.materias)
		console.log(`${m.datos.clave}: ${m.datos.semanas.length} semanas, ${m.extraido.videos} videos`);
	console.log('seed/octavo.sql y seed/octavo/reporte.md listos');
}

export { escapar };
