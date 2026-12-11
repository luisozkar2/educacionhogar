import { describe, expect, it } from 'vitest';
import { hashear, ITERACIONES, MAX_ITERACIONES, verificar } from './hash';

describe('hash de contraseñas (PBKDF2)', () => {
	it('verifica la contraseña correcta y rechaza otra', async () => {
		const hash = await hashear('Familia-Local-2026');
		expect(hash).toMatch(
			new RegExp(`^pbkdf2\\$${ITERACIONES}\\$[A-Za-z0-9+/=]+\\$[A-Za-z0-9+/=]+$`)
		);
		expect(await verificar({ hash, password: 'Familia-Local-2026' })).toBe(true);
		expect(await verificar({ hash, password: 'familia-local-2026' })).toBe(false);
	});

	it('sigue verificando hashes hechos con otra cantidad de iteraciones (hasta 100 000)', async () => {
		const sal = crypto.getRandomValues(new Uint8Array(16));
		const llave = await crypto.subtle.importKey(
			'raw',
			new TextEncoder().encode('vieja'),
			'PBKDF2',
			false,
			['deriveBits']
		);
		const bits = new Uint8Array(
			await crypto.subtle.deriveBits(
				{ name: 'PBKDF2', hash: 'SHA-256', salt: sal, iterations: 100_000 },
				llave,
				256
			)
		);
		const b64 = (b: Uint8Array) => btoa(String.fromCharCode(...b));
		const viejo = ['pbkdf2', '100000', b64(sal), b64(bits)].join('$');
		expect(await verificar({ hash: viejo, password: 'vieja' })).toBe(true);
		expect(await verificar({ hash: viejo, password: 'otra' })).toBe(false);
		expect(ITERACIONES).toBeLessThanOrEqual(MAX_ITERACIONES);
	});

	it('usa una sal distinta cada vez', async () => {
		expect(await hashear('igual')).not.toBe(await hashear('igual'));
	});

	it('normaliza Unicode (la misma tilde escrita de dos formas)', async () => {
		const hash = await hashear('canción');
		expect(await verificar({ hash, password: 'canción' })).toBe(true);
	});

	it('rechaza hashes con otro formato o con más iteraciones de las permitidas', async () => {
		const hash = await hashear('x');
		const [, , sal, h] = hash.split('$');
		expect(await verificar({ hash: `scrypt$${sal}$${h}`, password: 'x' })).toBe(false);
		expect(await verificar({ hash: `pbkdf2$999999$${sal}$${h}`, password: 'x' })).toBe(false);
		expect(await verificar({ hash: 'pbkdf2$100000$%%%$%%%', password: 'x' })).toBe(false);
	});

	it('tarda poco (mide el costo de un ingreso)', async () => {
		const hash = await hashear('medicion');
		const t0 = performance.now();
		await verificar({ hash, password: 'medicion' });
		const ms = performance.now() - t0;
		console.log(`PBKDF2-SHA256 ${ITERACIONES} iteraciones: ${ms.toFixed(1)} ms`);
		expect(ms).toBeLessThan(1000);
	});
});
