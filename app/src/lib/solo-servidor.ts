/**
 * Datos que solo usa el render del servidor. Todas las páginas tienen `csr = false`, pero SvelteKit 3
 * igual serializa con devalue lo que devuelve cada `load` (y después lo descarta): con una materia entera
 * son decenas de KB de HTML recorridos carácter por carácter, la mayor parte de la CPU del pedido.
 * Un objeto envuelto con `soloServidor` lo reduce a un marcador el `transport` de `src/hooks.ts`;
 * el componente recibe el objeto original, con las mismas propiedades.
 */
export class SoloServidor {}

export function soloServidor<T extends object>(datos: T): T {
	return Object.assign<SoloServidor, T>(new SoloServidor(), datos);
}

const envolver = (v: unknown): unknown =>
	Array.isArray(v)
		? v.map(envolver)
		: v && typeof v === 'object' && Object.getPrototypeOf(v) === Object.prototype
			? soloServidor(v)
			: v;

/** Envuelve cada valor de lo que devuelve un `load` (el objeto de arriba queda plano). */
export function datosDelServidor<T extends Record<string, unknown>>(datos: T): T {
	const r: Record<string, unknown> = {};
	for (const [k, v] of Object.entries(datos)) r[k] = envolver(v);
	return r as T;
}
