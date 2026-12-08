/** URLs de las páginas de materia: el índice de la materia y una página por semana (primaria y 8.º). */

/** Índice de la materia: /primaria/segundo/lengua o /secundaria/octavo/historia. */
export function urlMateria(nivelId: string, gradoId: string, clave: string): string {
	return `/${nivelId}/${gradoId}/${clave}`;
}

/** Página de una semana a partir de la URL de la materia. */
export function urlSemana(base: string, n: number): string {
	return `${base}/semana-${n}`;
}

/** Número de semana del segmento de la URL ('3' de semana-3); null si no es un entero positivo. */
export function numeroDeSemana(texto: string): number | null {
	return /^[1-9]\d{0,2}$/.test(texto) ? Number(texto) : null;
}
