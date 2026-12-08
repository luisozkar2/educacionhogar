import { listarUsuarios } from '#lib/server/admin/usuarios.ts';
import { db } from '#lib/server/db/index.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ url }) => {
	const filtro = {
		texto: url.searchParams.get('q') ?? '',
		rol: url.searchParams.get('rol') ?? '',
		estado: (url.searchParams.get('estado') ?? 'activos') as
			'activos' | 'baja' | 'pendientes' | 'todos'
	};
	return { filtro, usuarios: await listarUsuarios(db(), filtro), ahora: Date.now() };
};
