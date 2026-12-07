/**
 * Enlaces a los libros citados en cada semana. Replica pdf_link(), libro_texto() y libro_lista() de
 * herramientas/generador_primaria/generar.py.
 */
export interface Libro {
	clave: string;
	titulo: string;
	ruta: string | null;
	urlExterna: string | null;
	desfase: number;
	modo: 'impresa' | 'pdf' | 'fichas';
}

export interface Cita {
	/** Texto de las páginas: «pág. 6», «págs. 6-7», «págs. 3-4 del PDF», «fichas 19 a 20». */
	paginas: string;
	/** Página del PDF a la que apunta el enlace (#page=N). */
	pagina: number;
}

export function citar(libro: Libro, desde: number, hasta: number): Cita {
	if (libro.modo === 'fichas') {
		return {
			paginas: desde === hasta ? `ficha ${desde}` : `fichas ${desde} a ${hasta}`,
			pagina: libro.desfase + Math.floor((desde + 1) / 2)
		};
	}
	const base = desde === hasta ? `pág. ${desde}` : `págs. ${desde}-${hasta}`;
	return {
		paginas: libro.modo === 'pdf' ? `${base} del PDF` : base,
		pagina: desde + libro.desfase
	};
}

/** URL del PDF: los libros externos (sitios oficiales) van tal cual; los alojados, por /archivos. */
export function urlLibro(libro: Pick<Libro, 'ruta' | 'urlExterna'>): string {
	return libro.urlExterna ?? `/archivos/${libro.ruta ?? ''}`;
}

/** «Libro», «Carpeta», «Fichero» o «Guía», según el título (como generar.py). */
export function tipoDeLibro(titulo: string): string {
	if (titulo.includes('Carpeta de')) return 'Carpeta';
	if (titulo.includes('Fichero')) return 'Fichero';
	if (titulo.includes('Guía')) return 'Guía';
	return 'Libro';
}

/** El enlace descarga el PDF en vez de abrirlo (rutas /download/ de Colombia Aprende). */
export const seDescarga = (libro: Pick<Libro, 'urlExterna'>) =>
	(libro.urlExterna ?? '').includes('/download/');

export function textoLibros(citas: { libro: Libro; desde: number; hasta: number }[]): string {
	return citas
		.map(({ libro, desde, hasta }) => `${libro.titulo}, ${citar(libro, desde, hasta).paginas}`)
		.join(' · ');
}
