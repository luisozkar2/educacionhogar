/**
 * Hash de contraseñas con PBKDF2-SHA256 de WebCrypto (nativo en Workers: no gasta CPU de JS, a diferencia
 * del scrypt en JS que trae Better Auth, que pasa el límite de CPU del plan gratuito).
 *
 * Formato: pbkdf2$<iteraciones>$<sal base64>$<hash base64>. Workers admite hasta 100 000 iteraciones.
 */
export const ITERACIONES = 100_000;
const BYTES_SAL = 16;
const BITS = 256;

const aBase64 = (b: Uint8Array) => btoa(String.fromCharCode(...b));
const deBase64 = (s: string) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));

async function derivar(clave: string, sal: Uint8Array, iteraciones: number): Promise<Uint8Array> {
	const llave = await crypto.subtle.importKey(
		'raw',
		new TextEncoder().encode(clave.normalize('NFKC')),
		'PBKDF2',
		false,
		['deriveBits']
	);
	const bits = await crypto.subtle.deriveBits(
		{ name: 'PBKDF2', hash: 'SHA-256', salt: sal as BufferSource, iterations: iteraciones },
		llave,
		BITS
	);
	return new Uint8Array(bits);
}

export async function hashear(clave: string): Promise<string> {
	const sal = crypto.getRandomValues(new Uint8Array(BYTES_SAL));
	const hash = await derivar(clave, sal, ITERACIONES);
	return `pbkdf2$${ITERACIONES}$${aBase64(sal)}$${aBase64(hash)}`;
}

/** Comparación en tiempo constante (para no filtrar cuántos bytes coinciden). */
function iguales(a: Uint8Array, b: Uint8Array): boolean {
	if (a.length !== b.length) return false;
	let dif = 0;
	for (let i = 0; i < a.length; i++) dif |= a[i] ^ b[i];
	return dif === 0;
}

export async function verificar({
	hash,
	password
}: {
	hash: string;
	password: string;
}): Promise<boolean> {
	const partes = hash.split('$');
	if (partes.length !== 4 || partes[0] !== 'pbkdf2') return false;
	const iteraciones = Number(partes[1]);
	if (!Number.isInteger(iteraciones) || iteraciones < 1 || iteraciones > ITERACIONES) return false;
	try {
		const esperado = deBase64(partes[3]);
		return iguales(await derivar(password, deBase64(partes[2]), iteraciones), esperado);
	} catch {
		return false;
	}
}
