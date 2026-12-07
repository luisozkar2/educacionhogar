import { describe, expect, it } from 'vitest';
import { hashear, ITERACIONES, verificar } from './hash';

describe('hash de contraseñas (PBKDF2)', () => {
	it('verifica la contraseña correcta y rechaza otra', async () => {
		const hash = await hashear('Familia-Local-2026');
		expect(hash).toMatch(
			new RegExp(`^pbkdf2\\$${ITERACIONES}\\$[A-Za-z0-9+/=]+\\$[A-Za-z0-9+/=]+$`)
		);
		expect(await verificar({ hash, password: 'Familia-Local-2026' })).toBe(true);
		expect(await verificar({ hash, password: 'familia-local-2026' })).toBe(false);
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
