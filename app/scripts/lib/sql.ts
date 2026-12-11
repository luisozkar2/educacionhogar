/** Utilidades para escribir archivos de seed SQL (D1/SQLite). */
import { preparar } from '../../src/lib/html';

export type ValorSql = string | number | boolean | null | undefined | object;

/**
 * Columnas con HTML del contenido, por tabla. insertar() y upsert() las sanitizan con preparar() al escribir el
 * seed, así la D1 guarda el HTML ya limpio y las páginas no lo vuelven a sanear en cada pedido (en el plan
 * gratuito de Workers no entra: 14–17 ms por materia de 8.º). Un test verifica que todo el contenido cargado
 * queda igual al pasarlo de nuevo por sanearMateria.
 * - html: texto HTML · lista: arreglo de HTML · objeto:<campo>: objeto JSON con ese campo en HTML
 */
type Tipo = 'html' | 'lista' | `objeto:${string}`;
export const COLUMNAS_HTML: Record<string, Record<string, Tipo>> = {
	grado: { notas_html: 'html', portada_html: 'html' },
	materia: {
		intro_html: 'html',
		rutina_html: 'html',
		notas_html: 'html',
		descargas_texto: 'html',
		claves_html: 'html',
		anteojos: 'lista',
		anexo: 'objeto:html'
	},
	unidad: { resumen_html: 'html' },
	semana: {
		leer: 'lista',
		recordar: 'lista',
		actividades: 'lista',
		carpeta: 'lista',
		biblia_texto: 'lista',
		biblia_pregunta: 'html',
		imagen: 'objeto:pie'
	},
	semana_dato: { etiqueta_html: 'html', valor_html: 'html' },
	semana_seccion: { html: 'html' },
	evaluacion: { consignas: 'lista', claves: 'lista', html: 'html' },
	descarga: { titulo_html: 'html' }
};

function sanear(tipo: Tipo, v: ValorSql): ValorSql {
	if (v === null || v === undefined) return v;
	if (tipo === 'html') return typeof v === 'string' ? preparar(v) : v;
	if (tipo === 'lista')
		return Array.isArray(v)
			? (v as unknown[]).map((x) => (typeof x === 'string' ? preparar(x) : x))
			: v;
	const campo = tipo.slice('objeto:'.length);
	if (typeof v !== 'object' || Array.isArray(v)) return v;
	const o = v as Record<string, unknown>;
	return typeof o[campo] === 'string' ? { ...o, [campo]: preparar(o[campo]) } : v;
}

/** La fila con sus columnas HTML sanitizadas (ver COLUMNAS_HTML). */
export function sanearFila(tabla: string, fila: Fila): Fila {
	const cols = COLUMNAS_HTML[tabla];
	if (!cols) return fila;
	const r: Fila = { ...fila };
	for (const [c, tipo] of Object.entries(cols)) if (c in r) r[c] = sanear(tipo, r[c]);
	return r;
}

export function literal(v: ValorSql): string {
	if (v === null || v === undefined) return 'NULL';
	if (typeof v === 'boolean') return v ? '1' : '0';
	if (typeof v === 'number') {
		if (!Number.isFinite(v)) throw new Error(`Número inválido: ${v}`);
		return String(v);
	}
	const s = typeof v === 'string' ? v : JSON.stringify(v);
	return `'${s.replaceAll("'", "''")}'`;
}

export type Fila = Record<string, ValorSql>;

/** INSERT simple. */
export function insertar(tabla: string, filaOriginal: Fila): string {
	const fila = sanearFila(tabla, filaOriginal);
	const cols = Object.keys(fila);
	return `INSERT INTO ${tabla} (${cols.join(', ')}) VALUES (${cols.map((c) => literal(fila[c])).join(', ')});`;
}

/** INSERT … ON CONFLICT DO UPDATE: actualiza sin borrar (conserva lo que apunta a la fila, como docente_materia). */
export function upsert(tabla: string, filaOriginal: Fila, clave: string[] = ['id']): string {
	const fila = sanearFila(tabla, filaOriginal);
	const cols = Object.keys(fila);
	const set = cols.filter((c) => !clave.includes(c)).map((c) => `${c} = excluded.${c}`);
	if (!set.length)
		return `${insertar(tabla, fila).slice(0, -1)} ON CONFLICT(${clave.join(', ')}) DO NOTHING;`;
	return `${insertar(tabla, fila).slice(0, -1)} ON CONFLICT(${clave.join(', ')}) DO UPDATE SET ${set.join(', ')};`;
}

/** Une sentencias en un archivo, con un encabezado. */
export function archivoSql(titulo: string, sentencias: string[]): string {
	return [
		`-- ${titulo}`,
		'-- Archivo generado: no editar a mano.',
		'PRAGMA defer_foreign_keys = true;',
		...sentencias,
		''
	].join('\n');
}
