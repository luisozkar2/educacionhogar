import { describe, expect, it } from 'vitest';
import { enMemoria, olvidarContenido, VIGENCIA_MS } from './memoria';

describe('enMemoria', () => {
	it('carga una vez y reusa hasta que vence', async () => {
		const base = {};
		let cargas = 0;
		const cargar = () => Promise.resolve(++cargas);
		expect(await enMemoria(base, 'x', cargar, 0)).toBe(1);
		expect(await enMemoria(base, 'x', cargar, VIGENCIA_MS - 1)).toBe(1);
		expect(await enMemoria(base, 'x', cargar, VIGENCIA_MS)).toBe(2);
	});

	it('separa por base y por clave, y se vacía con olvidarContenido', async () => {
		const a = {};
		const b = {};
		expect(await enMemoria(a, 'k', () => Promise.resolve('a'), 0)).toBe('a');
		expect(await enMemoria(b, 'k', () => Promise.resolve('b'), 0)).toBe('b');
		expect(await enMemoria(a, 'otra', () => Promise.resolve('c'), 0)).toBe('c');
		olvidarContenido(a);
		expect(await enMemoria(a, 'k', () => Promise.resolve('nuevo'), 0)).toBe('nuevo');
		expect(await enMemoria(b, 'k', () => Promise.resolve('no'), 0)).toBe('b');
	});

	it('si la carga falla, el próximo pedido vuelve a intentar', async () => {
		const base = {};
		await expect(enMemoria(base, 'k', () => Promise.reject(new Error('D1')), 0)).rejects.toThrow();
		expect(await enMemoria(base, 'k', () => Promise.resolve('ok'), 1)).toBe('ok');
	});
});
