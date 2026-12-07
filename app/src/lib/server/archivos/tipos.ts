/** Content-Type por extensión, para R2 y para el endpoint /archivos. */
const TIPOS: Record<string, string> = {
	pdf: 'application/pdf',
	jpg: 'image/jpeg',
	jpeg: 'image/jpeg',
	png: 'image/png',
	webp: 'image/webp',
	svg: 'image/svg+xml',
	mp4: 'video/mp4',
	doc: 'application/msword',
	docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
};

export function tipoDeContenido(ruta: string): string {
	const ext = ruta.split('.').pop()?.toLowerCase() ?? '';
	return TIPOS[ext] ?? 'application/octet-stream';
}
