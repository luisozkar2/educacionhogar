import { env } from 'cloudflare:workers';
import { getDb } from './cliente';

export { getDb, type Db } from './cliente';

/**
 * Base de datos de la app (binding DB). Con adapter-cloudflare 8 los bindings se leen de `cloudflare:workers`
 * (en `vite dev` los emula wrangler con la D1 local de .wrangler/state).
 */
export function db() {
	return getDb(env.DB);
}
