/**
 * D1 en memoria para tests, sobre node:sqlite. Implementa lo que usan Drizzle (drizzle-orm/d1) y los tests:
 * prepare/bind/all/first/run/raw y batch. Aplica las migraciones de ./drizzle.
 */
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { DatabaseSync, type SQLInputValue } from 'node:sqlite';

const DIR_MIGRACIONES = join(import.meta.dirname, '..', 'drizzle');

type Valor = SQLInputValue;

class Sentencia {
	constructor(
		private readonly db: DatabaseSync,
		private readonly sql: string,
		private readonly params: Valor[] = []
	) {}

	bind(...params: unknown[]) {
		return new Sentencia(this.db, this.sql, params.map(aSqlite));
	}

	all<T = Record<string, unknown>>() {
		const results = this.db.prepare(this.sql).all(...this.params) as T[];
		return Promise.resolve({ results, success: true, meta: {} });
	}

	first<T = Record<string, unknown>>(columna?: string) {
		const fila = this.db.prepare(this.sql).get(...this.params) as
			Record<string, unknown> | undefined;
		if (!fila) return Promise.resolve(null);
		return Promise.resolve((columna ? fila[columna] : fila) as T);
	}

	run() {
		const r = this.db.prepare(this.sql).run(...this.params);
		return Promise.resolve({
			success: true,
			results: [],
			meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) }
		});
	}

	raw<T = unknown[]>() {
		const st = this.db.prepare(this.sql);
		st.setReturnArrays(true);
		return Promise.resolve(st.all(...this.params) as T[]);
	}
}

function aSqlite(v: unknown): Valor {
	if (v === undefined) return null;
	if (typeof v === 'boolean') return v ? 1 : 0;
	if (v instanceof Date) return v.getTime();
	if (v instanceof ArrayBuffer) return new Uint8Array(v);
	return v as Valor;
}

export class D1Memoria {
	readonly db = new DatabaseSync(':memory:');

	constructor(migrar = true) {
		this.db.exec('PRAGMA foreign_keys = ON');
		if (migrar) this.migrar();
	}

	migrar() {
		for (const f of readdirSync(DIR_MIGRACIONES)
			.filter((x) => x.endsWith('.sql'))
			.sort()) {
			this.db.exec(
				readFileSync(join(DIR_MIGRACIONES, f), 'utf8').replaceAll('--> statement-breakpoint', '')
			);
		}
	}

	exec(sql: string) {
		this.db.exec(sql);
		return Promise.resolve({ count: 0, duration: 0 });
	}

	prepare(sql: string) {
		return new Sentencia(this.db, sql);
	}

	async batch(sentencias: Sentencia[]) {
		this.db.exec('BEGIN');
		try {
			const r = [];
			for (const s of sentencias) r.push(await s.all());
			this.db.exec('COMMIT');
			return r;
		} catch (e) {
			this.db.exec('ROLLBACK');
			throw e;
		}
	}

	/** Para pasarla donde se espera un D1Database. */
	comoD1(): D1Database {
		return this as unknown as D1Database;
	}
}
