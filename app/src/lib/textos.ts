/** Textos fijos compartidos por los componentes (los mismos de generar.py). */

export const EMOJI_EVALUACION: Record<string, string> = {
	mensual: '📝',
	trimestral: '🏅',
	anual: '🏆'
};

export const ANTEOJOS: [string, string, string][] = [
	['🌱', 'Creación', '¿Qué hay de bueno en esto, que muestra la obra de Dios?'],
	[
		'💔',
		'Caída',
		'¿Dónde aparece el pecado: el orgullo, la injusticia o el mal uso de lo que Dios nos dio?'
	],
	['✝️', 'Redención', '¿Cómo obra Dios para rescatar y restaurar, y qué hizo Jesús?'],
	['👑', 'Propósito', '¿Qué me enseña esto para vivir hoy?']
];

export const dondeEscribir = (cuaderno: string) =>
	cuaderno === 'cuaderno' ? 'el cuaderno' : 'la carpeta';

/** Estilo de las tarjetas de una unidad: hereda su color (lo hacía el JS de la plantilla). */
export const estiloUnidad = (color: string) => `--c:var(--${color});--cs:var(--${color}s)`;
