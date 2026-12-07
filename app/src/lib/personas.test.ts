import { describe, expect, it } from 'vitest';
import { enlaceWhatsApp, formatoCelular, nombreCompleto, normalizarCelular } from './personas';

describe('nombre completo', () => {
	it('junta nombre y apellido, y tolera el apellido vacío', () => {
		expect(nombreCompleto({ name: 'Juana', apellido: 'Pérez' })).toBe('Juana Pérez');
		expect(nombreCompleto({ name: 'Juana', apellido: null })).toBe('Juana');
		expect(nombreCompleto({ name: ' Juana ', apellido: '  ' })).toBe('Juana');
	});
});

describe('celular', () => {
	const ok = (t: string) => {
		const r = normalizarCelular(t);
		return r.ok ? r.valor : `ERROR`;
	};

	it('acepta las formas habituales de escribir un celular argentino', () => {
		for (const t of [
			'11 5864-1170',
			'1158641170',
			'011 5864 1170',
			'(011) 5864-1170',
			'+54 9 11 5864-1170',
			'+54 11 5864 1170',
			'54 9 11 5864 1170',
			'5491158641170',
			'0054 9 11 5864 1170'
		])
			expect(ok(t), t).toBe('5491158641170');
		expect(ok('351 412-3456')).toBe('5493514123456');
		expect(ok('2944 12-3456')).toBe('5492944123456');
	});

	it('vacío es válido (no se guarda)', () => {
		expect(normalizarCelular('')).toEqual({ ok: true, valor: null });
		expect(normalizarCelular('   ')).toEqual({ ok: true, valor: null });
	});

	it('números de otros países con +', () => {
		expect(ok('+598 99 123 456')).toBe('59899123456');
		expect(ok('+1 (555) 123-4567')).toBe('15551234567');
		expect(ok('+598 12')).toBe('ERROR');
	});

	it('rechaza el 15, números cortos y letras', () => {
		expect(ok('11 15 5864-1170')).toBe('ERROR');
		expect(ok('011 15 5864 1170')).toBe('ERROR');
		expect(ok('5864-1170')).toBe('ERROR');
		expect(ok('llamame al 11 5864 1170')).toBe('ERROR');
		const r = normalizarCelular('123');
		expect(r.ok ? '' : r.error).toMatch(/código de área/);
	});

	it('formato para mostrar y enlace de WhatsApp (ida y vuelta)', () => {
		expect(formatoCelular('5491158641170')).toBe('+54 9 1158641170');
		expect(formatoCelular('59899123456')).toBe('+59899123456');
		expect(formatoCelular(null)).toBe('');
		expect(ok(formatoCelular('5491158641170'))).toBe('5491158641170');
		expect(ok(formatoCelular('59899123456'))).toBe('59899123456');
		expect(enlaceWhatsApp('5491158641170')).toBe('https://wa.me/5491158641170');
		expect(enlaceWhatsApp(null)).toBeNull();
	});
});
