import { env } from 'cloudflare:workers';
import { responderArchivo } from '#lib/server/archivos/endpoint.ts';
import { db } from '#lib/server/db/index.ts';
import type { RequestHandler } from './$types';

/** PDF, fotos y video desde el bucket privado, con control de acceso (ver archivos/endpoint.ts). */
const servir: RequestHandler = ({ params, request, url, locals }) =>
	responderArchivo({
		ruta: params.ruta,
		request,
		url,
		alcance: locals.alcance,
		db: db(),
		bucket: env.ARCHIVOS
	});

export const GET = servir;
export const HEAD = servir;
