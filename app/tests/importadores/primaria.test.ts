/**
 * Verificación de la importación de primaria: por grado y materia, la base cargada desde seed/primaria.sql tiene
 * las mismas unidades, semanas, videos, libros, evaluaciones y miradas bíblicas que los módulos .py
 * (seed/primaria/conteos.json, calculado por exportar_primaria.py) y que el HTML publicado en planificaciones/.
 */
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { D1Memoria } from '../d1_memoria';

const APP = join(import.meta.dirname, '..', '..');
const SITIO = join(APP, '..', 'planificaciones');
type Conteo = Record<
	'unidades' | 'semanas' | 'videos' | 'libros' | 'evaluaciones' | 'biblia',
	number
>;
const conteos = JSON.parse(
	readFileSync(join(APP, 'seed', 'primaria', 'conteos.json'), 'utf8')
) as Record<string, Record<string, Conteo>>;

let d1: D1Memoria;
beforeAll(() => {
	d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
});

function contar(sql: string, ...p: string[]): number {
	return (d1.db.prepare(sql).get(...p) as { n: number }).n;
}

function deLaBase(materiaId: string): Conteo {
	return {
		unidades: contar('select count(*) n from unidad where materia_id = ?', materiaId),
		semanas: contar('select count(*) n from semana where materia_id = ?', materiaId),
		videos: contar(
			'select count(*) n from semana_video v join semana s on s.id = v.semana_id where s.materia_id = ?',
			materiaId
		),
		libros: contar(
			'select count(*) n from semana_libro l join semana s on s.id = l.semana_id where s.materia_id = ?',
			materiaId
		),
		evaluaciones: contar('select count(*) n from evaluacion where materia_id = ?', materiaId),
		biblia: contar(
			'select count(*) n from semana where materia_id = ? and biblia_ref is not null',
			materiaId
		)
	};
}

function delHtml(html: string): Omit<Conteo, 'libros'> & { libros: number } {
	const n = (re: RegExp) => (html.match(re) ?? []).length;
	// los enlaces a libros de cada semana están en «Leé también en el libro»: <ul class="descargas"> con #page=
	const bloquesLibro =
		html.match(/<p>Leé también en el libro:<\/p>\n<ul class="descargas">[\s\S]*?<\/ul>/g) ?? [];
	return {
		unidades: n(
			/<section id="[^"]+" class="level1 unidad" data-color="u\d">\n<h1 class="unidad" data-color="u\d">Unidad /g
		),
		semanas: n(/<section id="s\d+" class="level2">/g),
		videos: n(/<a class="video" /g),
		libros: bloquesLibro.reduce((t, b) => t + (b.match(/<li>/g) ?? []).length, 0),
		evaluaciones: n(/<section id="p\d+" class="level2 prueba">/g),
		biblia: n(/<section id="mirada-biblica-s\d+" class="level3">/g)
	};
}

describe('importación de primaria', () => {
	for (const [grado, materias] of Object.entries(conteos)) {
		describe(grado, () => {
			for (const [clave, esperado] of Object.entries(materias)) {
				it(`${clave}: la base coincide con los .py`, () => {
					expect(deLaBase(`${grado}/${clave}`)).toEqual(esperado);
				});

				const pagina = join(SITIO, 'primaria', grado, `${clave}.html`);
				it.runIf(existsSync(pagina))(`${clave}: la base coincide con el HTML publicado`, () => {
					expect(deLaBase(`${grado}/${clave}`)).toEqual(delHtml(readFileSync(pagina, 'utf8')));
				});
			}
		});
	}

	it('todos los libros citados existen y los videos tienen título', () => {
		expect(
			contar(
				'select count(*) n from semana_libro l left join libro b on b.id = l.libro_id where b.id is null'
			)
		).toBe(0);
		expect(
			contar("select count(*) n from semana_video where titulo = '' or youtube_id is null")
		).toBe(0);
	});

	it('hay 24 materias en 5 grados', () => {
		expect(contar("select count(*) n from grado where nivel_id = 'primaria'")).toBe(5);
		expect(contar("select count(*) n from materia where formato = 'primaria'")).toBe(24);
	});
});
