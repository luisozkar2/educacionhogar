import { describe, expect, it } from 'vitest';
import { citar, seDescarga, textoLibros, tipoDeLibro, urlLibro, type Libro } from './libros';
import { nombreDeFormato, tamanioOctavo, tamanioPrimaria } from './formato';

const libro = (p: Partial<Libro>): Libro => ({
	clave: 'X',
	titulo: 'Libro X',
	ruta: 'bibliografia/x.pdf',
	urlExterna: null,
	desfase: 0,
	modo: 'impresa',
	...p
});

describe('citas de libros (como pdf_link de generar.py)', () => {
	it('suma el desfase a la página impresa', () => {
		expect(citar(libro({ desfase: 2 }), 6, 7)).toEqual({ paginas: 'págs. 6-7', pagina: 8 });
		expect(citar(libro({ desfase: 3 }), 275, 275)).toEqual({ paginas: 'pág. 275', pagina: 278 });
	});
	it('modo pdf: cita la página del PDF', () => {
		expect(citar(libro({ modo: 'pdf' }), 10, 12)).toEqual({
			paginas: 'págs. 10-12 del PDF',
			pagina: 10
		});
	});
	it('modo fichas: dos fichas por página desde la base', () => {
		expect(citar(libro({ modo: 'fichas', desfase: 34 }), 19, 20)).toEqual({
			paginas: 'fichas 19 a 20',
			pagina: 44
		});
		expect(citar(libro({ modo: 'fichas', desfase: 74 }), 1, 1)).toEqual({
			paginas: 'ficha 1',
			pagina: 75
		});
	});
	it('arma la URL, el tipo y el aviso de descarga', () => {
		expect(urlLibro(libro({}))).toBe('/archivos/bibliografia/x.pdf');
		expect(urlLibro(libro({ ruta: null, urlExterna: 'https://a.b/download/1' }))).toBe(
			'https://a.b/download/1'
		);
		expect(seDescarga({ urlExterna: 'https://a.b/download/1' })).toBe(true);
		expect(tipoDeLibro('Polimanual 5 · Carpeta de Lengua')).toBe('Carpeta');
		expect(tipoDeLibro('Súper Árbol · Fichero')).toBe('Fichero');
		expect(tipoDeLibro('Yo amo aprender 5')).toBe('Libro');
	});
	it('texto del cuadro', () => {
		expect(
			textoLibros([
				{ libro: libro({ titulo: 'PS' }), desde: 6, hasta: 7 },
				{ libro: libro({ titulo: 'YA' }), desde: 1, hasta: 1 }
			])
		).toBe('PS, págs. 6-7 · YA, pág. 1');
	});
});

describe('formatos', () => {
	it('tamaños', () => {
		expect(tamanioPrimaria(17_090_000)).toBe('16,3 MB');
		expect(tamanioPrimaria(870_400)).toBe('850 KB');
		expect(tamanioOctavo(94_371_840)).toBe('90 MB');
		expect(tamanioOctavo(54_272)).toBe('53 KB');
	});
	it('nombre del formato', () => {
		expect(nombreDeFormato('a/b.docx')).toBe('Documento de Word');
		expect(nombreDeFormato('a/b.pdf')).toBe('PDF');
	});
});
