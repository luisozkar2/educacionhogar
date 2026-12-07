/** Valor de texto de un campo de formulario ('' si falta o si es un archivo). */
export function campo(f: FormData, nombre: string): string {
	const v = f.get(nombre);
	return typeof v === 'string' ? v : '';
}
