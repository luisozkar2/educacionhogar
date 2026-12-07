/**
 * Datos personales de las cuentas: nombre completo y celular.
 * El celular se guarda normalizado para WhatsApp: solo dígitos con el código de país
 * (Argentina: 549 + código de área + número, 13 dígitos; por ejemplo 5491158641170).
 */

export interface ConNombre {
	name: string;
	apellido?: string | null;
}

/** «Juana Pérez» (o solo el nombre si no cargaron el apellido). */
export function nombreCompleto(u: ConNombre): string {
	return [u.name, u.apellido]
		.map((x) => x?.trim())
		.filter(Boolean)
		.join(' ');
}

export const AYUDA_CELULAR =
	'Escribí el celular con el código de área, sin el 0 ni el 15. Por ejemplo: 11 5864-1170.';

export type Celular = { ok: true; valor: string | null } | { ok: false; error: string };

/**
 * Acepta cómo lo escribe la gente: «11 5864-1170», «011 5864 1170», «+54 9 11 5864-1170»,
 * «54 11 5864 1170», y números de otros países con «+» (o «00»). Vacío → null.
 */
export function normalizarCelular(texto: string): Celular {
	const limpio = texto.trim();
	if (!limpio) return { ok: true, valor: null };
	if (/[^\d\s()+.-]/.test(limpio)) return { ok: false, error: AYUDA_CELULAR };
	let d = limpio.replace(/\D/g, '');
	const internacional = limpio.startsWith('+') || d.startsWith('00');
	if (d.startsWith('00')) d = d.slice(2);

	let argentino: string;
	if (d.startsWith('54') && (internacional || d.length >= 12)) argentino = d.slice(2);
	else if (internacional) {
		// otro país: se guarda tal cual (largo razonable según E.164)
		return d.length >= 8 && d.length <= 15
			? { ok: true, valor: d }
			: { ok: false, error: 'El número internacional parece incompleto.' };
	} else argentino = d.startsWith('0') ? d.slice(1) : d;

	// lo que queda: [9] + código de área + número = 10 dígitos (sin el 9)
	if (argentino.startsWith('9') && argentino.length === 11) argentino = argentino.slice(1);
	if (argentino.startsWith('0') && argentino.length === 11) argentino = argentino.slice(1);
	if (argentino.length !== 10) return { ok: false, error: AYUDA_CELULAR };
	return { ok: true, valor: `549${argentino}` };
}

/**
 * Para mostrar: «+54 9 1158641170» (los de otros países, «+59899123456»). No se separa el código de
 * área porque tiene de 2 a 4 dígitos según la ciudad y no se puede saber sin una tabla.
 */
export function formatoCelular(valor: string | null | undefined): string {
	if (!valor) return '';
	if (valor.length === 13 && valor.startsWith('549')) return `+54 9 ${valor.slice(3)}`;
	return `+${valor}`;
}

export function enlaceWhatsApp(valor: string | null | undefined): string | null {
	return valor ? `https://wa.me/${valor}` : null;
}
