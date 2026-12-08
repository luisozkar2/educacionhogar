/**
 * «Confiar en este dispositivo» de la verificación en dos pasos, con plazo fijo.
 *
 * Better Auth (trustDevice) deja una cookie `trust_device` que evita pedir el código, pero la renueva en cada
 * ingreso: quien entra seguido no volvería a ver el código nunca. Para pedirlo cada CONFIANZA_DIAS días sí o sí,
 * al verificar el código se guarda además una cookie firmada con la fecha límite (COOKIE_CONFIANZA). Al ingresar,
 * si esa fecha pasó (o la cookie falta o fue alterada), se le saca `trust_device` al pedido y Better Auth vuelve
 * a pedir el código.
 */

export const CONFIANZA_DIAS = 15;
export const CONFIANZA_SEGUNDOS = CONFIANZA_DIAS * 24 * 60 * 60;
export const COOKIE_CONFIANZA = 'dos_pasos_hasta';

const codificador = new TextEncoder();

async function firma(secreto: string, texto: string): Promise<string> {
	const clave = await crypto.subtle.importKey(
		'raw',
		codificador.encode(secreto),
		{ name: 'HMAC', hash: 'SHA-256' },
		false,
		['sign']
	);
	const bytes = new Uint8Array(
		await crypto.subtle.sign('HMAC', clave, codificador.encode(`confianza!${texto}`))
	);
	return btoa(String.fromCharCode(...bytes))
		.replace(/\+/g, '-')
		.replace(/\//g, '_')
		.replace(/=+$/, '');
}

/** Valor de la cookie: la fecha límite (ms) y su firma. */
export async function valorConfianza(secreto: string, ahora = Date.now()): Promise<string> {
	const hasta = String(ahora + CONFIANZA_SEGUNDOS * 1000);
	return `${hasta}.${await firma(secreto, hasta)}`;
}

/** true si la cookie es auténtica y la fecha límite no pasó. */
export async function confianzaVigente(
	secreto: string,
	valor: string | undefined,
	ahora = Date.now()
): Promise<boolean> {
	const m = /^(\d{1,15})\.([\w-]+)$/.exec(valor ?? '');
	if (!m) return false;
	if (Number(m[1]) <= ahora) return false;
	return m[2] === (await firma(secreto, m[1]));
}

/** Copia de los headers sin la cookie trust_device de Better Auth (con o sin prefijo). */
export function sinCookieDeConfianza(headers: Headers): Headers {
	const h = new Headers(headers);
	const cookies = (h.get('cookie') ?? '')
		.split(';')
		.map((c) => c.trim())
		.filter((c) => c && !/^[^=]*trust_device=/.test(c));
	if (cookies.length) h.set('cookie', cookies.join('; '));
	else h.delete('cookie');
	return h;
}
