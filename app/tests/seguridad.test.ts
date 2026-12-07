/**
 * Seguridad del panel: solo un admin puede usar /admin, con cualquier método, y toda acción del panel
 * pasa por `soloAdmin` (las form actions de SvelteKit no ejecutan el `load` del layout antes de correr).
 */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { describe, expect, it, vi } from 'vitest';

vi.mock('@sveltejs/kit', () => ({
	error: (status: number, message: string) => {
		throw Object.assign(new Error(message), { status });
	}
}));

const { accesoAdmin, exigirAdmin, soloAdmin } = await import('../src/lib/server/admin/guardia');

const APP = join(import.meta.dirname, '..');

function archivos(dir: string): string[] {
	return readdirSync(dir).flatMap((n) => {
		const p = join(dir, n);
		return statSync(p).isDirectory() ? archivos(p) : [p];
	});
}

describe('guardia del panel', () => {
	const admin = { role: 'admin', dosFactores: true };
	it.each([
		['/admin', null, 'ingresar'],
		['/admin/usuarios/nuevo', null, 'ingresar'],
		['/admin/solicitudes', { role: 'familia' }, 'prohibido'],
		['/admin', { role: 'docente' }, 'prohibido'],
		['/admin/usuarios/x', { role: 'alumno' }, 'prohibido'],
		['/admin/importar', admin, 'sigue'],
		['/admin/solicitudes', { role: 'admin', dosFactores: false }, 'activar'],
		['/admin', { role: 'admin' }, 'activar'],
		['/cuenta', { role: 'admin', dosFactores: false }, 'sigue'],
		['/administracion', { role: 'familia' }, 'sigue'], // otra ruta, no el panel
		['/primaria/quinto', { role: 'familia' }, 'sigue']
	])('%s con %o → %s', (ruta, usuario, esperado) => {
		expect(accesoAdmin(ruta, usuario)).toBe(esperado);
	});

	it('soloAdmin corta la acción antes de ejecutarla', () => {
		const hecho = vi.fn((e: { locals: unknown }) => (e.locals ? 'ok' : 'sin locals'));
		const acciones = soloAdmin({ borrar: hecho });
		expect(() => acciones.borrar({ locals: { usuario: { role: 'familia' } } })).toThrow(
			/solo para administradores/
		);
		expect(() => acciones.borrar({ locals: { usuario: null } })).toThrow();
		expect(hecho).not.toHaveBeenCalled();
		expect(() => acciones.borrar({ locals: { usuario: { role: 'admin' } } })).toThrow(/dos pasos/);
		expect(hecho).not.toHaveBeenCalled();
		expect(acciones.borrar({ locals: { usuario: { role: 'admin', dosFactores: true } } })).toBe(
			'ok'
		);
		expect(() => exigirAdmin({ usuario: { role: 'docente' } })).toThrow();
	});

	it('toda acción del panel está envuelta en soloAdmin', () => {
		const sinGuardia = archivos(join(APP, 'src', 'routes', 'admin'))
			.filter((p) => /\+(page|layout)\.server\.ts$/.test(p))
			.filter((p) => {
				const s = readFileSync(p, 'utf8');
				return (
					/export const actions/.test(s) && !/export const actions[^=]*=\s*soloAdmin\(/.test(s)
				);
			})
			.map((p) => relative(APP, p));
		expect(sinGuardia).toEqual([]);
	});

	it('no hay endpoints (+server.ts) dentro del panel sin revisar', () => {
		const endpoints = archivos(join(APP, 'src', 'routes', 'admin')).filter((p) =>
			p.endsWith('+server.ts')
		);
		expect(endpoints).toEqual([]);
	});
});

describe('límite de intentos', async () => {
	const { dentroDelLimite, tieneLimite } = await import('../src/lib/server/limites');

	/** Limitador de prueba: deja pasar `max` pedidos por clave. */
	function limitador(max: number) {
		const cuenta = new Map<string, number>();
		return {
			claves: cuenta,
			limit: ({ key }: { key: string }) => {
				cuenta.set(key, (cuenta.get(key) ?? 0) + 1);
				return Promise.resolve({ success: (cuenta.get(key) ?? 0) <= max });
			}
		};
	}
	const pedido = (ruta: string, email = 'a@b.test', ip = '1.2.3.4') =>
		new Request(`http://x${ruta}`, {
			method: 'POST',
			headers: { 'cf-connecting-ip': ip, 'content-type': 'application/x-www-form-urlencoded' },
			body: new URLSearchParams({ email, password: 'x' })
		});

	it('solo los POST de los formularios públicos y de cuenta', () => {
		expect(tieneLimite('POST', '/ingresar')).toBe(true);
		expect(tieneLimite('POST', '/registrarse')).toBe(true);
		expect(tieneLimite('GET', '/ingresar')).toBe(false);
		expect(tieneLimite('POST', '/primaria/segundo/lengua')).toBe(false);
	});

	it('ingreso: 5 por IP y email; después corta, pero otro email sigue', async () => {
		const lim = { LIMITE_INGRESO: limitador(5), LIMITE_IP: limitador(20) };
		const r = [];
		for (let i = 0; i < 7; i++)
			r.push(await dentroDelLimite(pedido('/ingresar'), '/ingresar', lim));
		expect(r).toEqual([true, true, true, true, true, false, false]);
		expect(await dentroDelLimite(pedido('/ingresar', 'otro@b.test'), '/ingresar', lim)).toBe(true);
		expect([...lim.LIMITE_INGRESO.claves.keys()]).toContain('ingreso:1.2.3.4:a@b.test');
	});

	it('probar muchos emails desde la misma IP también corta (20 por minuto)', async () => {
		const lim = { LIMITE_INGRESO: limitador(5), LIMITE_IP: limitador(20) };
		const r = [];
		for (let i = 0; i < 22; i++)
			r.push(await dentroDelLimite(pedido('/ingresar', `u${i}@b.test`), '/ingresar', lim));
		expect(r.filter((x) => !x)).toHaveLength(2);
	});

	it('registro y olvidé: 3 por IP', async () => {
		const lim = { LIMITE_MAILS: limitador(3), LIMITE_IP: limitador(20) };
		const r = [];
		for (let i = 0; i < 4; i++)
			r.push(await dentroDelLimite(pedido('/registrarse'), '/registrarse', lim));
		expect(r).toEqual([true, true, true, false]);
	});

	it('el cuerpo original queda para la acción', async () => {
		const p = pedido('/ingresar', 'queda@b.test');
		await dentroDelLimite(p, '/ingresar', { LIMITE_INGRESO: limitador(5) });
		expect((await p.formData()).get('email')).toBe('queda@b.test');
	});

	it('sin bindings (tests, scripts) no limita', async () => {
		expect(await dentroDelLimite(pedido('/ingresar'), '/ingresar', {})).toBe(true);
	});
});

describe('API pública de Better Auth', async () => {
	const { apiAuthPermitida } = await import('../src/lib/server/auth/api_publica');
	it.each([
		['GET', '/api/auth/reset-password/AbC123_-xyz', true],
		['POST', '/api/auth/reset-password/AbC123', false],
		['POST', '/api/auth/sign-in/email', false],
		['GET', '/api/auth/get-session', false],
		['POST', '/api/auth/admin/set-role', false],
		['POST', '/api/auth/update-user', false],
		['GET', '/api/auth/reset-password/../admin', false]
	])('%s %s → %s', (metodo, ruta, esperado) => {
		expect(apiAuthPermitida(metodo, ruta)).toBe(esperado);
	});
});

describe('secreto de Better Auth', async () => {
	const { esProduccion, problemaDelSecreto, SECRETO_DE_EJEMPLO } =
		await import('../src/lib/server/auth/secreto');
	it('rechaza el faltante, el de ejemplo y el corto', () => {
		expect(problemaDelSecreto(undefined)).toMatch(/Falta/);
		expect(problemaDelSecreto(SECRETO_DE_EJEMPLO)).toMatch(/ejemplo/);
		expect(problemaDelSecreto('corto')).toMatch(/32/);
		expect(problemaDelSecreto('x'.repeat(44))).toBeNull();
	});
	it('producción = https y no localhost', () => {
		expect(esProduccion('https://www.educacionhogar.com.ar')).toBe(true);
		expect(esProduccion('http://localhost:8787')).toBe(false);
		expect(esProduccion('https://localhost:8787')).toBe(false);
		expect(esProduccion(undefined)).toBe(false);
	});
});

describe('CSV de contraseñas', async () => {
	const { csvDeClaves } = await import('../src/lib/server/admin/csv');
	it('una celda que empieza con = + - @ no se interpreta como fórmula', () => {
		const csv = csvDeClaves([
			{
				nombre: '=HYPERLINK("http://x","clic")',
				email: '@a',
				rol: 'familia',
				clave: 'Abcd-efgh-1234'
			}
		]);
		const fila = csv.split('\n')[1];
		expect(fila.startsWith('"\'=HYPERLINK')).toBe(true);
		expect(fila).toContain(",'@a,");
		expect(fila.endsWith(',Abcd-efgh-1234')).toBe(true);
	});
});

describe('auditoría', async () => {
	const { camposAuditables, nombreAccion } = await import('../src/lib/server/auditoria');
	it('anota solo los campos de la lista blanca: nunca contraseñas', async () => {
		const f = new FormData();
		f.set('email', 'x@y.test');
		f.set('rol', 'admin');
		f.set('password', 'secreta');
		f.set('clave', 'secreta');
		f.set('foto', new File(['abc'], 'cara.jpg'));
		const c = await camposAuditables({ formData: () => Promise.resolve(f) });
		expect(c).toEqual({ email: 'x@y.test', rol: 'admin', foto: '[archivo cara.jpg, 3 bytes]' });
	});
	it('nombre legible de la acción', () => {
		expect(nombreAccion('/admin/usuarios/abc', '?/rol', 'abc')).toBe('usuarios · rol');
		expect(nombreAccion('/admin/usuarios/nuevo', '')).toBe('usuarios/nuevo');
		expect(nombreAccion('/admin/solicitudes', '?/aprobar')).toBe('solicitudes · aprobar');
	});
});
