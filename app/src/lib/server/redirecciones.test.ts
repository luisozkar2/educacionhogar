import { describe, expect, it } from 'vitest';
import { redireccion } from './redirecciones';

describe('redireccion', () => {
	it.each([
		['/index.html', '/'],
		['/login.html', '/ingresar'],
		['/primaria/quinto/index.html', '/primaria/quinto'],
		['/primaria/quinto/lengua.html', '/primaria/quinto/lengua'],
		['/secundaria/octavo/tutoras.html', '/secundaria/octavo/tutoras'],
		['/secundaria/octavo/historia.html', '/secundaria/octavo/historia'],
		[
			'/bibliografia/primaria/quinto/Polimanual.pdf',
			'/archivos/bibliografia/primaria/quinto/Polimanual.pdf'
		],
		[
			'/recursos/video/Como_usar_la_plataforma.mp4',
			'/archivos/recursos/video/Como_usar_la_plataforma.mp4'
		],
		// URLs anteriores a noviembre de 2026 (404.html)
		['/Historia1_Plataforma.html', '/secundaria/octavo/historia'],
		['/planificaciones-8vo/Historia1_Plataforma.html', '/secundaria/octavo/historia'],
		['/octavo.html', '/secundaria/octavo'],
		['/tutoras.html', '/secundaria/octavo/tutoras'],
		['/Quinto_Sociales.html', '/primaria/quinto/sociales'],
		['/sexto.html', '/primaria/sexto'],
		[
			'/bibliografia/historia/Kapelusz.pdf',
			'/archivos/bibliografia/secundaria/octavo/historia/Kapelusz.pdf'
		],
		[
			'/bibliografia/quinto/NAP_segundo_ciclo.pdf',
			'/archivos/bibliografia/primaria/comun/NAP_segundo_ciclo.pdf'
		],
		[
			'/bibliografia/quinto/Ingles_I_love_English_5.pdf',
			'/archivos/bibliografia/primaria/comun/Ingles_I_love_English_5.pdf'
		],
		['/bibliografia/quinto/Otro.pdf', '/archivos/bibliografia/primaria/quinto/Otro.pdf'],
		['/tutoras/web/ana.jpg', '/archivos/recursos/tutoras/web/ana.jpg'],
		['/video/Como_usar_la_plataforma.mp4', '/archivos/recursos/video/Como_usar_la_plataforma.mp4']
	])('%s → %s', (vieja, nueva) => {
		expect(redireccion(vieja)).toBe(nueva);
	});

	it('la carpeta vieja video/ no pisa recursos/video/', () => {
		expect(redireccion('/recursos/video/x.mp4')).toBe('/archivos/recursos/video/x.mp4');
	});

	it.each([
		'/',
		'/primaria/quinto',
		'/primaria/quinto/lengua',
		'/archivos/recursos/video/x.mp4',
		'/ingresar',
		'/admin'
	])('%s no se redirige', (ruta) => {
		expect(redireccion(ruta)).toBeNull();
	});
});
