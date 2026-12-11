import { drizzle } from 'drizzle-orm/d1';
import * as schema from './schema';

const clientes = new WeakMap<D1Database, ReturnType<typeof crear>>();
const crear = (d1: D1Database) => drizzle(d1, { schema });

/**
 * Cliente Drizzle sobre una D1 (la real, la local de wrangler o la de los tests). Uno por binding:
 * armarlo recorre todo el esquema (relaciones incluidas) y costaba CPU en cada `db()`.
 */
export function getDb(d1: D1Database) {
	let c = clientes.get(d1);
	if (!c) clientes.set(d1, (c = crear(d1)));
	return c;
}

export type Db = ReturnType<typeof getDb>;
