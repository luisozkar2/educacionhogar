import { describe, expect, it } from 'vitest';
import { insertar, literal, upsert } from './sql';

describe('sql de seed', () => {
	it('escapa comillas y convierte tipos', () => {
		expect(literal("D'Artagnan")).toBe("'D''Artagnan'");
		expect(literal(null)).toBe('NULL');
		expect(literal(true)).toBe('1');
		expect(literal(['a', "b'"])).toBe(`'["a","b''"]'`);
	});
	it('arma insert y upsert', () => {
		expect(insertar('t', { id: 'x', n: 2 })).toBe("INSERT INTO t (id, n) VALUES ('x', 2);");
		expect(upsert('t', { id: 'x', n: 2 })).toBe(
			"INSERT INTO t (id, n) VALUES ('x', 2) ON CONFLICT(id) DO UPDATE SET n = excluded.n;"
		);
	});

	it('si todas las columnas son clave, no actualiza nada', () => {
		expect(upsert('v', { a: 1, b: 2 }, ['a', 'b'])).toBe(
			'INSERT INTO v (a, b) VALUES (1, 2) ON CONFLICT(a, b) DO NOTHING;'
		);
	});
});
