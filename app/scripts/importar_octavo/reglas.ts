/**
 * Reglas por materia de 8.º. La estructura es común (ver parser.ts); lo que cambia es:
 * - cómo se llaman las subsecciones de cada semana (se clasifican por su emoji y su texto),
 * - qué son las «pruebas» (pruebas por unidad, diagnósticos o ninguna),
 * - qué forma tiene el año (unidades, semanas, si hay #final y #claves).
 * Cada regla declara lo que se espera y `verificar` lista lo que no coincide (va al reporte).
 */

export type TipoSeccion =
	'leer' | 'fuente' | 'actividad' | 'preguntas' | 'videos' | 'biblia' | 'ficha' | 'teoria' | 'otra';

interface Regla {
	semanas: number;
	unidades: number; // sin contar #final
	final: boolean; // tiene section#final
	claves: boolean;
	evaluaciones: number;
	tipoEvaluacion: 'prueba' | 'diagnostico' | null;
	/** Títulos de subsección propios de la materia (prefijo del h3 sin emoji → tipo). */
	secciones?: Record<string, TipoSeccion>;
	nota: string;
}

export const REGLAS: Record<string, Regla> = {
	historia: {
		semanas: 16,
		unidades: 4,
		final: true,
		claves: true,
		evaluaciones: 5,
		tipoEvaluacion: 'prueba',
		nota: '4 unidades de 4 semanas, prueba por unidad y prueba final integradora (#pf) en #final, con las claves.'
	},
	geografia: {
		semanas: 16,
		unidades: 4,
		final: true,
		claves: true,
		evaluaciones: 5,
		tipoEvaluacion: 'prueba',
		secciones: { 'Notas bibliográficas': 'fuente' },
		nota: 'Igual que Historia; la fuente de cada semana se titula «📚 Notas bibliográficas».'
	},
	fec: {
		semanas: 16,
		unidades: 4,
		final: true,
		claves: true,
		evaluaciones: 5,
		tipoEvaluacion: 'prueba',
		nota: 'Igual que Historia, con unidades de 5, 4, 5 y 2 semanas.'
	},
	lengua: {
		semanas: 32,
		unidades: 3,
		final: true,
		claves: true,
		evaluaciones: 6,
		tipoEvaluacion: 'diagnostico',
		secciones: {
			Gramática: 'teoria',
			Ortografía: 'teoria',
			Cierre: 'actividad',
			Proyecto: 'actividad',
			Ficha: 'ficha'
		},
		nota: 'Anual: 31 semanas en tres bloques y la semana 32 dentro de #final, junto a las claves. Las «pruebas» son 6 diagnósticos intercalados. Las subsecciones llevan sufijo -sN.'
	},
	matematica: {
		semanas: 32,
		unidades: 8,
		final: true,
		claves: true,
		evaluaciones: 0,
		tipoEvaluacion: null,
		secciones: {
			'Clase a clase': 'otra',
			'Teoría y ejercicios': 'teoria',
			'Hoja de ejercitación': 'ficha'
		},
		nota: '8 unidades de 4 semanas (las 5 a 8 repiten los colores u1…u4). #final contiene solo #claves (el solucionario).'
	},
	biologia: {
		semanas: 30,
		unidades: 3,
		final: false,
		claves: false,
		evaluaciones: 0,
		tipoEvaluacion: null,
		secciones: { 'Evaluación rápida': 'preguntas' },
		nota: '30 semanas en tres secciones, sin #final ni claves.'
	},
	musica: {
		semanas: 12,
		unidades: 3,
		final: false,
		claves: false,
		evaluaciones: 0,
		tipoEvaluacion: null,
		secciones: {
			'Teoría para estudiar': 'teoria',
			Ejercicios: 'actividad',
			Actividad: 'actividad'
		},
		nota: '12 semanas en tres meses. La teoría está en la página. Tres «videos» son búsquedas de YouTube: quedan como enlaces dentro de su sección.'
	},
	arte: {
		semanas: 12,
		unidades: 3,
		final: false,
		claves: false,
		evaluaciones: 0,
		tipoEvaluacion: null,
		secciones: {
			Trabajo: 'actividad',
			Trabajos: 'actividad',
			Ejemplo: 'otra',
			'Para pensar': 'preguntas',
			Teoría: 'teoria',
			Cierre: 'actividad'
		},
		nota: '12 semanas en tres unidades; trabajos prácticos con imágenes de ejemplo (bibliografia/secundaria/octavo/arte/img/).'
	},
	ingles: {
		semanas: 30,
		unidades: 6,
		final: false,
		claves: false,
		evaluaciones: 7,
		tipoEvaluacion: 'diagnostico',
		secciones: { 'Para trabajar': 'leer', Producción: 'actividad', 'Song of the week': 'otra' },
		nota: '5 unidades del programa y la 6 de repaso (Workbook). Los 7 diagnósticos solo describen qué evalúan.'
	}
};

export function reglaDe(clave: string) {
	const r = REGLAS[clave];
	if (!r) throw new Error(`Materia de 8.º sin regla: ${clave}`);
	return {
		...r,
		verificar({
			semanas,
			evaluaciones,
			unidades
		}: {
			semanas: { n: number }[];
			evaluaciones: unknown[];
			unidades: { ancla: string }[];
		}): string[] {
			const out: string[] = [];
			const comunes = unidades.filter((u) => u.ancla !== 'final').length;
			const final = unidades.some((u) => u.ancla === 'final');
			if (semanas.length !== r.semanas)
				out.push(`se esperaban ${r.semanas} semanas y hay ${semanas.length}`);
			if (comunes !== r.unidades) out.push(`se esperaban ${r.unidades} unidades y hay ${comunes}`);
			if (final !== r.final) out.push(r.final ? 'falta #final' : 'hay un #final inesperado');
			if (evaluaciones.length !== r.evaluaciones)
				out.push(`se esperaban ${r.evaluaciones} pruebas y hay ${evaluaciones.length}`);
			const ns = semanas.map((s) => s.n);
			if (ns.some((n, i) => n !== i + 1))
				out.push(`las semanas no son correlativas: ${ns.join(',')}`);
			return out;
		}
	};
}

const POR_EMOJI: [RegExp, TipoSeccion][] = [
	[/^🕊️?/u, 'biblia'],
	[/^🎬/u, 'videos'],
	[/^📚/u, 'fuente'],
	[/^❓/u, 'preguntas'],
	[/^🖨️?/u, 'ficha'],
	[/^(✏️?|✍️?)/u, 'actividad']
];

/** Tipo de una subsección a partir de su título (h3), con las reglas propias de la materia primero. */
export function tipoDeSeccion(clave: string, titulo: string): TipoSeccion {
	const sinEmoji = titulo.replace(/^[^\p{L}\p{N}]+/u, '');
	for (const [prefijo, tipo] of Object.entries(REGLAS[clave]?.secciones ?? {}))
		if (sinEmoji.startsWith(prefijo)) return tipo;
	if (/^📖/u.test(titulo)) return /^Teoría/.test(sinEmoji) ? 'teoria' : 'leer';
	for (const [re, tipo] of POR_EMOJI) if (re.test(titulo)) return tipo;
	return 'otra';
}

export function tipoDeEvaluacion(clave: string, ancla: string, titulo: string): string {
	if (ancla === 'pf') return 'final';
	return REGLAS[clave]?.tipoEvaluacion ?? (/diagn/i.test(titulo) ? 'diagnostico' : 'prueba');
}
