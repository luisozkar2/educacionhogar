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
			usuario: { id: string; name: string; email: string; role: string } | null;
			/** Qué grados y materias puede ver; null sin sesión. */
			alcance: Alcance | null;
		}
	}
}

export {};
