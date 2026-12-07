/** Utilidades para escribir archivos de seed SQL (D1/SQLite). */

export type ValorSql = string | number | boolean | null | undefined | object;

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
export function insertar(tabla: string, fila: Fila): string {
	const cols = Object.keys(fila);
	return `INSERT INTO ${tabla} (${cols.join(', ')}) VALUES (${cols.map((c) => literal(fila[c])).join(', ')});`;
}

/** INSERT … ON CONFLICT DO UPDATE: actualiza sin borrar (conserva lo que apunta a la fila, como docente_materia). */
export function upsert(tabla: string, fila: Fila, clave: string[] = ['id']): string {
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
