// Tipos globales de la app. Ver https://svelte.dev/docs/kit/types#app.d.ts
// Los bindings de Cloudflare (DB, ARCHIVOS, COLA_CORRECCION) se leen con `import { env } from 'cloudflare:workers'`.
import type { Alcance } from '#lib/server/acceso.ts';

declare global {
	namespace App {
		interface Error {
			message: string;
		}
		interface Locals {
			/** Usuario con sesión, o null en las páginas públicas (/ingresar, /olvide, /restablecer). */
			usuario: {
				id: string;
				/** nombre de pila; el completo es nombreCompleto() de #lib/personas.ts */
				name: string;
				apellido: string | null;
				email: string;
				role: string;
				/** verificación en dos pasos activada (obligatoria para usar el panel de administración) */
				dosFactores: boolean;
			} | null;
			/** Qué grados y materias puede ver; null sin sesión. */
			alcance: Alcance | null;
		}
	}
}

export {};
