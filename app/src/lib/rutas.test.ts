import { describe, expect, it } from 'vitest';
import { numeroDeSemana, urlMateria, urlSemana } from './rutas';

describe('rutas de las materias', () => {
	it('arma las URLs', () => {
		expect(urlMateria('primaria', 'segundo', 'lengua')).toBe('/primaria/segundo/lengua');
		expect(urlMateria('secundaria', 'octavo', 'historia')).toBe('/secundaria/octavo/historia');
		expect(urlSemana('/primaria/segundo/lengua', 3)).toBe('/primaria/segundo/lengua/semana-3');
	});

	it.each([
		['3', 3],
		['32', 32],
		['0', null],
		['03', null],
		['-1', null],
		['3a', null],
		['', null],
		['1000', null]
	])('semana-%s → %s', (texto, n) => {
		expect(numeroDeSemana(texto)).toBe(n);
	});
});
