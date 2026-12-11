import type { Transport } from '@sveltejs/kit/hooks';
import { SoloServidor } from '#lib/solo-servidor.ts';

/** Ver `soloServidor`: no se serializa (sin csr, el navegador nunca lo lee). */
export const transport: Transport = {
	SoloServidor: {
		encode: (v) => v instanceof SoloServidor && 1,
		decode: () => null
	}
};
