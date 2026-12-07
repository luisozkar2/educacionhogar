/**
 * Better Auth de la app: una instancia por isolate, con los bindings y secrets de cloudflare:workers.
 * sveltekitCookies hace que las llamadas a auth.api desde form actions dejen la cookie de sesión.
 */
import { env } from 'cloudflare:workers';
import { getRequestEvent } from '$app/server';
import { sveltekitCookies } from 'better-auth/svelte-kit';
import { db } from '../db';
import { crearMailer } from '../mail';
import { crearAuth, type Auth } from './crear';
import { esProduccion, problemaDelSecreto } from './secreto';

let instancia: Auth | undefined;

export function auth(): Auth {
	if (!instancia) {
		const problema = problemaDelSecreto(env.BETTER_AUTH_SECRET);
		if (problema && (esProduccion(env.BETTER_AUTH_URL) || !env.BETTER_AUTH_SECRET))
			throw new Error(`${problema} Generá uno con: openssl rand -base64 32`);
		if (problema)
			console.warn(`⚠️  ${problema} Sirve para desarrollo; en producción la app no arranca.`);
	}
	return (instancia ??= crearAuth({
		db: db(),
		secreto: env.BETTER_AUTH_SECRET,
		url: env.BETTER_AUTH_URL,
		mailer: crearMailer(env),
		plugins: [sveltekitCookies(getRequestEvent)]
	}));
}

export type { Auth } from './crear';
