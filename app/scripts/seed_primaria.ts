/**
 * Lee seed/primaria/<grado>.json (los genera scripts/exportar_primaria.py) y escribe seed/primaria.sql para D1.
 * El SQL es idempotente: borra el contenido de primaria y lo vuelve a cargar, pero conserva las filas de grado y
 * materia (upsert), para no perder lo que apunta a ellas (alumno_grado, docente_materia).
 * Uso: npx tsx scripts/seed_primaria.ts
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { escapar } from '../src/lib/html';
import { archivoSql, insertar, upsert } from './lib/sql';

export const GRADOS_PRIMARIA = ['segundo', 'cuarto', 'quinto', 'sexto', 'septimo'] as const;
const DIR = join(import.meta.dirname, '..', 'seed', 'primaria');

// ───────────── forma de los JSON (ver exportar_primaria.py)
interface DescargaJson {
	ruta?: string;
	url_externa?: string;
	etiqueta: string;
	titulo: string;
	detalle: string;
	bytes?: number | null;
}
interface SemanaJson {
	titulo: string;
	tema: string;
	libro: [string, number, number][];
	leer: string[];
	recordar: string[] | null;
	actividades: string[];
	carpeta: string[];
	videos: { id: string; titulo: string; canal: string }[];
	audios: { titulo: string; url: string; detalle: string }[];
	imagen: { archivo: string; alt: string; pie: string } | null;
	biblia: { ref: string; titulo: string; texto: string[]; conversar: string };
}
interface EvaluacionJson {
	n: number;
	tipo: string;
	titulo: string;
	semanas: [number, number];
	consignas: string[];
	claves: string[];
}
interface MateriaJson {
	clave: string;
	orden: number;
	nombre: string;
	icono: string;
	titulo: string;
	hero_h1: string;
	hero_p: string;
	deco: string;
	paleta: [string, string][];
	intro_texto: string[];
	rutina: string | null;
	anteojos: string[];
	notas: string[] | null;
	descargas_texto: string | null;
	descargas: DescargaJson[] | null;
	anexo: {
		id: string;
		titulo: string;
		corto: string;
		resumen: string;
		html: string;
		color?: number;
		nav?: [string, string][];
	} | null;
	tarjeta: { descripcion: string; color: string; suave: string; disponible: boolean };
	unidades: {
		id: string;
		titulo: string;
		corto: string;
		resumen: string;
		versiculo: [string, string];
		semanas: number[];
	}[];
	semanas: Record<string, SemanaJson>;
	evaluaciones: Record<string, EvaluacionJson>;
}
export interface GradoJson {
	id: string;
	orden: number;
	nombre: string;
	carpeta: string;
	bib: string;
	deco: string;
	fuentes: string | null;
	cuaderno: string;
	notas_def: string;
	libros: {
		clave: string;
		titulo: string;
		desfase: number;
		modo: string;
		ruta?: string;
		url_externa?: string;
	}[];
	descargas: DescargaJson[];
	materias: MateriaJson[];
}

export function leerGrado(id: string): GradoJson {
	return JSON.parse(readFileSync(join(DIR, `${id}.json`), 'utf8')) as GradoJson;
}

// ───────────── textos que arma generar.py

const dondeEscribir = (g: GradoJson) => (g.cuaderno === 'cuaderno' ? 'el cuaderno' : 'la carpeta');

function rutinaPorDefecto(g: GradoJson): string {
	return (
		'<p>El año tiene <strong>32 semanas</strong>. Una buena rutina es trabajar la materia <strong>tres veces por semana</strong>:</p>\n<ol>\n' +
		'<li><strong>Primer día:</strong> leer «📖 Para leer» y las páginas del libro, mirar la imagen y el video.</li>\n' +
		'<li><strong>Segundo día:</strong> hacer las «✏️ Actividades»: cuadros, mapas, entrevistas, collages, maquetas, lecciones orales.</li>\n' +
		`<li><strong>Tercer día:</strong> responder «📝 Para escribir en ${dondeEscribir(g)}» y conversar en familia sobre la «🕊️ Mirada bíblica».</li>\n</ol>`
	);
}

function resumenUnidad(u: MateriaJson['unidades'][number]): string {
	const [cita, ref] = u.versiculo;
	return (
		`<p><em>${escapar(u.resumen)}</em> <strong>Semanas ${u.semanas[0]} a ${u.semanas.at(-1)}.</strong> ` +
		`<strong>Versículo de la unidad:</strong> “${escapar(cita)}” (${escapar(ref)}).</p>`
	);
}

function descargaFila(g: GradoJson, materiaId: string | null, d: DescargaJson, orden: number) {
	return insertar('descarga', {
		grado_id: g.id,
		materia_id: materiaId,
		orden,
		ruta: d.ruta ?? null,
		url_externa: d.url_externa ?? null,
		etiqueta: d.etiqueta,
		titulo_html: escapar(d.titulo),
		detalle: d.detalle,
		bytes: d.bytes ?? null
	});
}

// ───────────── SQL

export function sqlGrado(g: GradoJson): string[] {
	const out: string[] = [];
	const pref = `${g.id}/`;
	// borrar el contenido anterior de este grado (las tablas hijas caen en cascada desde semana)
	out.push(
		`DELETE FROM semana WHERE materia_id LIKE '${pref}%';`,
		`DELETE FROM unidad WHERE materia_id LIKE '${pref}%';`,
		`DELETE FROM evaluacion WHERE materia_id LIKE '${pref}%';`,
		`DELETE FROM descarga WHERE grado_id = '${g.id}';`,
		`DELETE FROM libro WHERE grado_id = '${g.id}';`
	);
	out.push(
		upsert('grado', {
			id: g.id,
			nivel_id: 'primaria',
			nombre: g.nombre,
			orden: g.orden,
			chip: 'Primaria · Educación en casa',
			deco: g.deco,
			fuentes: g.fuentes,
			cuaderno: g.cuaderno,
			notas_html: g.notas_def,
			bib: g.bib,
			pagina_html: null
		})
	);
	for (const l of g.libros) {
		out.push(
			insertar('libro', {
				id: `${g.id}/${l.clave}`,
				grado_id: g.id,
				clave: l.clave,
				titulo: l.titulo,
				ruta: l.ruta ?? null,
				url_externa: l.url_externa ?? null,
				desfase: l.desfase,
				modo: l.modo
			})
		);
	}
	g.descargas.forEach((d, i) => out.push(descargaFila(g, null, d, i + 1)));

	for (const m of g.materias) {
		const mid = `${g.id}/${m.clave}`;
		const semanas = Object.entries(m.semanas).map(([n, s]) => [Number(n), s] as const);
		const nVideos = semanas.reduce((t, [, s]) => t + s.videos.length, 0);
		out.push(
			upsert('materia', {
				id: mid,
				grado_id: g.id,
				clave: m.clave,
				orden: m.orden,
				formato: 'primaria',
				disponible: m.tarjeta.disponible,
				nombre: m.nombre,
				nombre_mensaje: null,
				icono: m.icono,
				titulo: m.titulo,
				subtitulo: `${g.nombre} · Primaria`,
				hero_h1: m.hero_h1,
				hero_p: m.hero_p,
				chip: `${g.nombre} · Primaria`,
				deco: m.deco,
				stats: [
					{ n: String(m.unidades.length), texto: 'unidades' },
					{ n: '32', texto: 'semanas' },
					{ n: String(nVideos), texto: 'videos' },
					{ n: String(Object.keys(m.evaluaciones).length), texto: 'evaluaciones' }
				],
				descripcion: m.tarjeta.descripcion,
				color: m.tarjeta.color,
				color_suave: m.tarjeta.suave,
				paleta: m.paleta,
				bienvenida: `¡Bienvenido a ${m.nombre}!`,
				intro_html: m.intro_texto.map((p) => `<p>${p}</p>`).join(''),
				rutina_html: m.rutina ?? rutinaPorDefecto(g),
				anteojos: m.anteojos,
				notas_html: m.notas ? m.notas.map((x) => `<li>${x}</li>\n`).join('') : null,
				descargas_texto:
					m.descargas_texto ??
					`Los libros que usamos en Lengua, Matemática, Ciencias Sociales y Ciencias Naturales de ${g.nombre}.`,
				anexo: m.anexo,
				final_titulo: 'Claves de corrección',
				final_html: null,
				claves_html: null,
				nota_menu: null
			})
		);
		m.descargas?.forEach((d, i) => out.push(descargaFila(g, mid, d, i + 1)));

		m.unidades.forEach((u, k) => {
			const uid = `${mid}/u${k + 1}`;
			out.push(
				insertar('unidad', {
					id: uid,
					materia_id: mid,
					n: k + 1,
					ancla: u.id,
					etiqueta: `U${k + 1}`,
					color: `u${k + 1}`,
					titulo: u.titulo,
					corto: u.corto,
					resumen_html: resumenUnidad(u),
					versiculo_cita: u.versiculo[0],
					versiculo_ref: u.versiculo[1],
					semana_desde: u.semanas[0],
					semana_hasta: u.semanas.at(-1)
				})
			);
			u.semanas.forEach((n, orden) => {
				const s = m.semanas[String(n)];
				if (!s) throw new Error(`${mid}: la unidad ${k + 1} cita la semana ${n}, que no existe`);
				const sid = `${mid}/s${n}`;
				out.push(
					insertar('semana', {
						id: sid,
						materia_id: mid,
						unidad_id: uid,
						n,
						orden: orden + 1,
						titulo: s.titulo,
						tema: s.tema,
						leer: s.leer,
						recordar: s.recordar,
						actividades: s.actividades,
						carpeta: s.carpeta,
						imagen: s.imagen,
						biblia_ref: s.biblia.ref,
						biblia_titulo: s.biblia.titulo,
						biblia_texto: s.biblia.texto,
						biblia_pregunta: s.biblia.conversar
					})
				);
				s.libro.forEach(([clave, desde, hasta], i) =>
					out.push(
						insertar('semana_libro', {
							semana_id: sid,
							libro_id: `${g.id}/${clave}`,
							orden: i + 1,
							desde,
							hasta
						})
					)
				);
				s.videos.forEach((v, i) =>
					out.push(
						insertar('semana_video', {
							semana_id: sid,
							seccion_id: null,
							orden: i + 1,
							youtube_id: v.id,
							url: `https://www.youtube.com/watch?v=${v.id}`,
							titulo: v.titulo,
							canal: v.canal,
							previo_html: null
						})
					)
				);
				s.audios.forEach((a, i) =>
					out.push(
						insertar('semana_audio', {
							semana_id: sid,
							orden: i + 1,
							titulo: a.titulo,
							url: a.url,
							detalle: a.detalle
						})
					)
				);
			});
		});

		for (const [despues, ev] of Object.entries(m.evaluaciones)) {
			out.push(
				insertar('evaluacion', {
					id: `${mid}/p${ev.n}`,
					materia_id: mid,
					n: ev.n,
					ancla: `p${ev.n}`,
					tipo: ev.tipo,
					titulo: ev.titulo,
					despues_de_semana: Number(despues),
					semana_desde: ev.semanas[0],
					semana_hasta: ev.semanas[1],
					consignas: ev.consignas,
					claves: ev.claves,
					html: null
				})
			);
		}
	}
	return out;
}

export function sqlPrimaria(grados: GradoJson[]): string {
	const sentencias = [
		upsert('nivel', { id: 'primaria', nombre: 'Primaria', orden: 1 }),
		upsert('nivel', { id: 'secundaria', nombre: 'Secundaria', orden: 2 }),
		...grados.flatMap(sqlGrado)
	];
	return archivoSql(
		'Primaria: catálogo y planificaciones (desde seed/primaria/*.json)',
		sentencias
	);
}

if (process.argv[1]?.endsWith('seed_primaria.ts')) {
	const sql = sqlPrimaria(GRADOS_PRIMARIA.map(leerGrado));
	writeFileSync(join(DIR, '..', 'primaria.sql'), sql, 'utf8');
	console.log(`seed/primaria.sql · ${sql.split('\n').length} líneas`);
}
