/**
 * Chequeo de BETTER_AUTH_SECRET: firma las cookies de sesión, así que con un secreto débil o conocido alguien
 * podría fabricar una sesión. En producción (URL https que no es localhost) un secreto malo frena la app;
 * en desarrollo solo avisa.
 */
export const SECRETO_DE_EJEMPLO = 'cambiame-por-una-cadena-larga-y-aleatoria-de-desarrollo';

export function problemaDelSecreto(secreto: string | undefined): string | null {
	if (!secreto) return 'Falta BETTER_AUTH_SECRET (copiá .dev.vars.example a .dev.vars).';
	if (secreto === SECRETO_DE_EJEMPLO) return 'BETTER_AUTH_SECRET es el valor de ejemplo.';
	if (secreto.length < 32) return 'BETTER_AUTH_SECRET tiene menos de 32 caracteres.';
	return null;
}

export function esProduccion(url: string | undefined): boolean {
	if (!url?.startsWith('https://')) return false;
	const host = new URL(url).hostname;
	return host !== 'localhost' && host !== '127.0.0.1';
}
