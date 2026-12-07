/** Formatos de texto compartidos (tamaños de archivo, nombres de formato). */

/** Tamaño como en generar.py: «16,3 MB» (con un decimal) o «850 KB». */
export function tamanioPrimaria(bytes: number): string {
	if (bytes >= 1048576) return `${(bytes / 1048576).toFixed(1).replace('.', ',')} MB`;
	return `${Math.round(bytes / 1024)} KB`;
}

/** Tamaño como en las plataformas de 8.º: «90 MB», «53 KB». */
export function tamanioOctavo(bytes: number): string {
	if (bytes >= 1048576) return `${Math.round(bytes / 1048576)} MB`;
	return `${Math.round(bytes / 1024)} KB`;
}

export function nombreDeFormato(ruta: string): string {
	return /\.docx?$/i.test(ruta) ? 'Documento de Word' : 'PDF';
}

export const MB = (bytes: number) => Math.round(bytes / 1048576);
