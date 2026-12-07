import { resumenCatalogo } from '#lib/server/admin/catalogo.ts';
import { db } from '#lib/server/db/index.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async () => ({ grados: await resumenCatalogo(db()) });
