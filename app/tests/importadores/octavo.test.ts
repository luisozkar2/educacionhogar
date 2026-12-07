/**
 * Verificación de la importación de 8.º: por materia, semanas, enlaces a PDF, videos, miradas bíblicas,
 * otros enlaces de YouTube e imágenes coinciden entre el HTML original y lo extraído; nada queda sin mapear;
 * y la base cargada desde el SQL tiene lo mismo.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { importarOctavo, sqlOctavo, type ResultadoOctavo } from '../../scripts/importar_octavo';
import { idYoutube, reescribirEnlace } from '../../scripts/importar_octavo/parser';
import { tipoDeSeccion } from '../../scripts/importar_octavo/reglas';
import { D1Memoria } from '../d1_memoria';

let r: ResultadoOctavo;
let d1: D1Memoria;
beforeAll(() => {
	r = importarOctavo();
	d1 = new D1Memoria();
	d1.db.exec(sqlOctavo(r));
});

const contar = (sql: string, ...p: string[]) => (d1.db.prepare(sql).get(...p) as { n: number }).n;

describe('importación de 8.º', () => {
	it('importa las nueve materias', () => {
		expect(r.materias.map((m) => m.datos.clave)).toEqual([
			'historia',
			'geografia',
			'fec',
			'lengua',
			'matematica',
			'biologia',
			'musica',
			'arte',
			'ingles'
		]);
	});

	for (const clave of [
		'historia',
		'geografia',
		'fec',
		'lengua',
		'matematica',
		'biologia',
		'musica',
		'arte',
		'ingles'
	]) {
		describe(clave, () => {
			const m = () => r.materias.find((x) => x.datos.clave === clave)!;

			it('los conteos del original y de lo extraído coinciden', () => {
				expect(m().extraido).toEqual(m().original);
			});

			it('no queda nada sin mapear', () => {
				expect(m().datos.noMapeado).toEqual([]);
			});

			it('la base tiene las mismas semanas, videos y miradas bíblicas', () => {
				const id = `octavo/${clave}`;
				expect(contar('select count(*) n from semana where materia_id = ?', id)).toBe(
					m().original.semanas
				);
				expect(
					contar(
						'select count(*) n from semana_video v join semana s on s.id = v.semana_id where s.materia_id = ?',
						id
					)
				).toBe(m().original.videos);
				expect(
					contar(
						'select count(*) n from semana where materia_id = ? and biblia_texto is not null',
						id
					)
				).toBe(m().datos.semanas.length);
				expect(contar('select count(*) n from evaluacion where materia_id = ?', id)).toBe(
					m().datos.evaluaciones.length
				);
			});

			it('no quedan rutas relativas del sitio viejo', () => {
				const html = d1.db
					.prepare(
						`select group_concat(html, '') h from semana_seccion x join semana s on s.id = x.semana_id where s.materia_id = ?`
					)
					.get(`octavo/${clave}`) as { h: string | null };
				expect(html.h ?? '').not.toMatch(/(href|src)="\.\.\//);
				expect(html.h ?? '').not.toMatch(/href="[a-z]+\.html/);
			});
		});
	}

	it('todas las tutoras tienen teléfono y las materias, sus tutoras', () => {
		expect(r.sinTelefono).toEqual([]);
		expect(contar('select count(*) n from tutora')).toBe(11);
		expect(contar('select count(distinct materia_id) n from tutora_materia')).toBe(9);
		expect(contar("select count(*) n from ajuste where clave = 'whatsapp_tutoras'")).toBe(1);
	});
});

describe('reglas del parser', () => {
	it('reescribe las rutas viejas', () => {
		expect(reescribirEnlace('../../bibliografia/comun/VS.pdf#page=20', 'x')).toBe(
			'/archivos/bibliografia/comun/VS.pdf#page=20'
		);
		expect(reescribirEnlace('historia.html#s3', 'x')).toBe('/secundaria/octavo/historia#s3');
		expect(reescribirEnlace('index.html', 'x')).toBe('/secundaria/octavo');
		expect(reescribirEnlace('../../index.html#como-usar', 'x')).toBe('/#como-usar');
		expect(reescribirEnlace('#s4', 'x')).toBe('#s4');
		expect(reescribirEnlace('https://youtu.be/abc', 'x')).toBe('https://youtu.be/abc');
	});

	it('extrae el id de YouTube', () => {
		expect(idYoutube('https://www.youtube.com/watch?v=w6A5VY_cf7w')).toBe('w6A5VY_cf7w');
		expect(idYoutube('https://www.youtube.com/results?search_query=zamba')).toBeNull();
	});

	it('clasifica las subsecciones por emoji y por materia', () => {
		expect(tipoDeSeccion('historia', '📖 Para leer')).toBe('leer');
		expect(tipoDeSeccion('matematica', '📖 Teoría y ejercicios de la semana')).toBe('teoria');
		expect(tipoDeSeccion('geografia', '📚 Notas bibliográficas')).toBe('fuente');
		expect(tipoDeSeccion('biologia', '✏️ Evaluación rápida')).toBe('preguntas');
		expect(tipoDeSeccion('lengua', '🕊️ Mirada bíblica')).toBe('biblia');
		expect(tipoDeSeccion('ingles', '🎵 Song of the week')).toBe('otra');
	});
});
