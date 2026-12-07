// Tipos globales de la app. Ver https://svelte.dev/docs/kit/types#app.d.ts
// Los bindings de Cloudflare (DB, ARCHIVOS, COLA_CORRECCION) se leen con `import { env } from 'cloudflare:workers'`.
declare global {
	namespace App {
		interface Error {
			message: string;
		}
	}
}

export {};
