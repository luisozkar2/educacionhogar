/**
 * Ayudas para activar la verificación en dos pasos desde «Mi cuenta»: el QR para escanear con la app de
 * autenticación (como imagen SVG en data:, sin {@html}) y la clave para cargarla a mano.
 */
import { renderSVG } from 'uqr';

/** «otpauth://totp/…?secret=ABC…» → imagen del QR lista para un <img src>. */
export function qrComoImagen(uri: string): string {
	const svg = renderSVG(uri, { border: 2, pixelSize: 6 });
	return `data:image/svg+xml;base64,${btoa(svg)}`;
}

/** La clave secreta en grupos de 4 («ABCD EFGH …»), para escribirla a mano si no se puede escanear. */
export function secretoDeUri(uri: string): string {
	try {
		const s = new URL(uri).searchParams.get('secret') ?? '';
		return s.replace(/(.{4})/g, '$1 ').trim();
	} catch {
		return '';
	}
}

/** Solo URIs de la app de autenticación (lo que vuelve del formulario oculto se valida antes de dibujarlo). */
export const esUriTotp = (uri: string) => /^otpauth:\/\/totp\/[^\s]{1,300}$/.test(uri);
