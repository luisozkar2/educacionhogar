/**
 * GET/HEAD /archivos/<ruta>: pide sesión, comprueba el alcance y sirve desde R2.
 * - Sin sesión: 303 a /ingresar?volver=… (un link directo a un PDF lleva al ingreso y vuelve).
 * - Ruta inválida o inexistente: 404. Sin permiso: 403.
 */
import {
	puedeVerArchivo,
	requisitoDeArchivo,
	rutaValida,
	usosDeArchivo,
	type Alcance
} from '../acceso';
import type { Db } from '../db/cliente';
import { servirArchivo, type Bucket } from './servir';

export interface PedidoArchivo {
	ruta: string;
	request: Request;
	url: URL;
	alcance: Alcance | null; // null = sin sesión
	db: Db;
	bucket: Bucket;
}

export function aIngresar(url: URL): Response {
	const volver = url.pathname + url.search;
	return new Response(null, {
		status: 303,
		headers: { location: `/ingresar?volver=${encodeURIComponent(volver)}` }
	});
}

export async function responderArchivo(p: PedidoArchivo): Promise<Response> {
	if (!p.alcance) return aIngresar(p.url);
	if (!rutaValida(p.ruta)) return new Response('No encontramos ese archivo.', { status: 404 });
	const usos =
		requisitoDeArchivo(p.ruta).tipo === 'catalogo' && !p.alcance.todo
			? await usosDeArchivo(p.db, p.ruta)
			: [];
	if (!puedeVerArchivo(p.alcance, p.ruta, usos))
		return new Response('No tenés acceso a este archivo.', { status: 403 });
	return servirArchivo(p.bucket, p.ruta, p.request, p.url.searchParams.has('descargar'));
}
