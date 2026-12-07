import { describe, expect, it } from 'vitest';
import {
	calcularAlcance,
	puedeVerArchivo,
	puedeVerGrado,
	puedeVerMateria,
	requisitoDeArchivo,
	rutaValida,
	SIN_ACCESO,
	type Alcance
} from './acceso';

const QUINTO = ['quinto/lengua', 'quinto/matematica', 'quinto/ingles'];
const admin = calcularAlcance('admin', { materias: [] });
const docente = calcularAlcance('docente', { materias: ['octavo/historia'] });
const familia5 = calcularAlcance('familia', { materias: QUINTO });
const familia5y8 = calcularAlcance('familia', { materias: [...QUINTO, 'octavo/historia'] });
const alumno5 = calcularAlcance('alumno', { materias: QUINTO });
const alumnoSinIngles = calcularAlcance('alumno', { materias: ['quinto/lengua'] });
const sinMaterias = calcularAlcance('familia', { materias: [] });
const rolRaro = calcularAlcance('otro', { materias: ['octavo/historia'] });

describe('alcance por rol', () => {
	const casos: [string, Alcance, string, string, boolean, boolean][] = [
		// nombre, alcance, grado, materia, ¿ve el grado?, ¿ve la materia?
		['admin', admin, 'octavo', 'historia', true, true],
		['admin', admin, 'segundo', 'ingles', true, true],
		['docente de Historia 8.º', docente, 'octavo', 'historia', true, true],
		['docente de Historia 8.º', docente, 'octavo', 'lengua', true, false],
		['docente de Historia 8.º', docente, 'quinto', 'sociales', false, false],
		['familia con materias de 5.º', familia5, 'quinto', 'lengua', true, true],
		['familia con materias de 5.º', familia5, 'octavo', 'historia', false, false],
		['familia con materias de 5.º', familia5, 'sexto', 'lengua', false, false],
		['familia con materias de 5.º y 8.º', familia5y8, 'octavo', 'historia', true, true],
		['alumno con materias de 5.º', alumno5, 'quinto', 'ingles', true, true],
		['alumno con materias de 5.º', alumno5, 'octavo', 'ingles', false, false],
		['alumno al que le quitaron Inglés', alumnoSinIngles, 'quinto', 'ingles', true, false],
		['familia sin materias', sinMaterias, 'quinto', 'lengua', false, false],
		['rol desconocido', rolRaro, 'quinto', 'lengua', false, false]
	];
	it.each(casos)('%s · %s/%s', (_n, a, grado, materia, verGrado, verMateria) => {
		expect(puedeVerGrado(a, grado)).toBe(verGrado);
		expect(puedeVerMateria(a, grado, materia)).toBe(verMateria);
	});

	it('sin sesión no ve nada', () => {
		expect(puedeVerGrado(SIN_ACCESO, 'quinto')).toBe(false);
		expect(puedeVerArchivo(SIN_ACCESO, 'bibliografia/primaria/quinto/x.pdf')).toBe(false);
	});
});

describe('rutas de archivos', () => {
	it.each([
		['bibliografia/primaria/quinto/Polimanual.pdf', true],
		['recursos/video/Como_usar_la_plataforma.mp4', true],
		['bibliografia/../.dev.vars', false],
		['bibliografia/primaria/./quinto/x.pdf', false],
		['/bibliografia/x.pdf', false],
		['bibliografia//x.pdf', false],
		['bibliografia\\x.pdf', false],
		['otra/x.pdf', false],
		['', false]
	])('%s → %s', (ruta, valida) => {
		expect(rutaValida(ruta)).toBe(valida);
	});

	it.each([
		['recursos/tutoras/web/lore.jpg', { tipo: 'sesion' }],
		['bibliografia/primaria/quinto/x.pdf', { tipo: 'grado', grado: 'quinto' }],
		['bibliografia/primaria/comun/NAP.pdf', { tipo: 'catalogo' }],
		[
			'bibliografia/secundaria/octavo/historia/x.pdf',
			{ tipo: 'materia', grado: 'octavo', materia: 'historia' }
		],
		['bibliografia/comun/HM_Cap1_El_comienzo.pdf', { tipo: 'catalogo' }],
		['bibliografia/x/../y.pdf', { tipo: 'invalido' }]
	])('%s pide %o', (ruta, req) => {
		expect(requisitoDeArchivo(ruta)).toEqual(req);
	});
});

describe('acceso a archivos', () => {
	const pdf8 = 'bibliografia/secundaria/octavo/historia/Kapelusz.pdf';
	const pdf5 = 'bibliografia/primaria/quinto/Polimanual_Sociales_5.pdf';
	const comun = 'bibliografia/primaria/comun/NAP_segundo_ciclo.pdf';
	const hm = 'bibliografia/comun/HM_Cap1_El_comienzo.pdf';
	const usosComun = [
		{ gradoId: 'cuarto', materia: null },
		{ gradoId: 'quinto', materia: null }
	];
	const usosHm = [{ gradoId: 'octavo', materia: 'historia' }];

	it('familia de 5.º: sus PDF sí, los de 8.º no', () => {
		expect(puedeVerArchivo(familia5, pdf5)).toBe(true);
		expect(puedeVerArchivo(familia5, pdf8)).toBe(false);
		expect(puedeVerArchivo(familia5, comun, usosComun)).toBe(true);
		expect(puedeVerArchivo(familia5, hm, usosHm)).toBe(false);
	});

	it('docente de Historia: los PDF de su materia y los compartidos que cita', () => {
		expect(puedeVerArchivo(docente, pdf8)).toBe(true);
		expect(puedeVerArchivo(docente, 'bibliografia/secundaria/octavo/lengua/x.pdf')).toBe(false);
		expect(puedeVerArchivo(docente, hm, usosHm)).toBe(true);
		expect(puedeVerArchivo(docente, comun, usosComun)).toBe(false);
		expect(puedeVerArchivo(docente, pdf5)).toBe(false);
	});

	it('un archivo compartido que no cita nadie solo lo ve el admin', () => {
		expect(puedeVerArchivo(familia5, comun, [])).toBe(false);
		expect(puedeVerArchivo(admin, comun, [])).toBe(true);
	});

	it('recursos (video, fotos de tutoras) con cualquier sesión, salvo rutas inválidas', () => {
		expect(puedeVerArchivo(sinMaterias, 'recursos/video/Como_usar_la_plataforma.mp4')).toBe(true);
		expect(puedeVerArchivo(admin, 'recursos/../wrangler.jsonc')).toBe(false);
	});
});
