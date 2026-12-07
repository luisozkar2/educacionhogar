import { drizzle } from 'drizzle-orm/d1';
import * as schema from './schema';

/** Cliente Drizzle sobre una D1 (la real, la local de wrangler o la de los tests). */
export const getDb = (d1: D1Database) => drizzle(d1, { schema });

export type Db = ReturnType<typeof getDb>;
