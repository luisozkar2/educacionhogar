/**
 * Sirve un objeto del bucket privado (R2) con lo que necesita un visor de PDF o un <video>:
 * HEAD, Range (206 / 416), ETag con If-None-Match (304), Content-Type por extensión y
 * Content-Disposition inline (o attachment con ?descargar=1, para «Descargar todo»).
 * El control de acceso lo hace quien llama (routes/archivos/[...ruta]/+server.ts).
 */
import { tipoDeContenido } from './tipos';

export type Bucket = Pick<R2Bucket, 'get' | 'head'>;

export type Rango = { offset: number; length?: number } | { suffix: number };

/**
 * Lee un encabezado Range de un solo tramo. Devuelve null si no hay o si no se entiende
 * (varios tramos, otra unidad): en ese caso se manda el archivo entero, como permite la RFC 9110.
 */
export function leerRango(valor: string | null): Rango | null {
	if (!valor) return null;
	const m = /^bytes=(\d*)-(\d*)$/.exec(valor.trim());
	if (!m || (m[1] === '' && m[2] === '')) return null;
	if (m[1] === '') return { suffix: Number(m[2]) };
	const offset = Number(m[1]);
	if (m[2] === '') return { offset };
	const fin = Number(m[2]);
	if (fin < offset) return null;
	return { offset, length: fin - offset + 1 };
}

/** Tramo concreto [inicio, fin] para un tamaño, o null si no se puede satisfacer (416). */
export function resolverRango(r: Rango, tamanio: number): { inicio: number; fin: number } | null {
	if ('suffix' in r) {
		if (r.suffix === 0 || tamanio === 0) return null;
		return { inicio: Math.max(0, tamanio - r.suffix), fin: tamanio - 1 };
	}
	if (r.offset >= tamanio) return null;
	const fin = r.length === undefined ? tamanio - 1 : Math.min(tamanio - 1, r.offset + r.length - 1);
	return { inicio: r.offset, fin };
}

/** Nombre para Content-Disposition, con versión ASCII y UTF-8 (RFC 6266). */
export function disposicion(ruta: string, descargar: boolean): string {
	const nombre = ruta.split('/').pop() ?? 'archivo';
	const ascii = nombre
		.normalize('NFD')
		.replace(/[^\x20-\x7e]/g, '')
		.replace(/["\\]/g, '_');
	return `${descargar ? 'attachment' : 'inline'}; filename="${ascii}"; filename*=UTF-8''${encodeURIComponent(nombre)}`;
}

function encabezados(ruta: string, obj: R2Object, descargar: boolean): Headers {
	const h = new Headers();
	obj.writeHttpMetadata(h);
	if (!h.has('content-type')) h.set('content-type', tipoDeContenido(ruta));
	h.set('etag', obj.httpEtag);
	h.set('accept-ranges', 'bytes');
	h.set('cache-control', 'private, max-age=3600');
	h.set('content-disposition', disposicion(ruta, descargar));
	h.set('x-content-type-options', 'nosniff');
	// un SVG abierto directo podría ejecutar scripts en nuestro dominio
	if (ruta.toLowerCase().endsWith('.svg'))
		h.set('content-security-policy', "default-src 'none'; style-src 'unsafe-inline'; sandbox");
	return h;
}

export async function servirArchivo(
	bucket: Bucket,
	ruta: string,
	request: Request,
	descargar = false
): Promise<Response> {
	if (request.method === 'HEAD') {
		const obj = await bucket.head(ruta);
		if (!obj) return new Response(null, { status: 404 });
		const h = encabezados(ruta, obj, descargar);
		h.set('content-length', String(obj.size));
		return new Response(null, { status: 200, headers: h });
	}

	const rango = leerRango(request.headers.get('range'));
	const noCoincide = request.headers.get('if-none-match');

	const opciones: R2GetOptions = {
		...(rango ? { range: rango } : {}),
		...(noCoincide
			? { onlyIf: { etagDoesNotMatch: noCoincide.replace(/^W\//, '').replaceAll('"', '') } }
			: {})
	};
	let obj: R2Object | R2ObjectBody | null;
	try {
		obj = await bucket.get(ruta, opciones);
	} catch (e) {
		// R2 rechaza un rango fuera del archivo: se contesta 416 con el tamaño real
		const cabeza = rango ? await bucket.head(ruta) : null;
		if (!cabeza) throw e;
		const h = encabezados(ruta, cabeza, descargar);
		h.set('content-range', `bytes */${cabeza.size}`);
		return new Response(null, { status: 416, headers: h });
	}
	if (!obj) return new Response('No encontramos ese archivo.', { status: 404 });

	const h = encabezados(ruta, obj, descargar);
	if (!('body' in obj)) return new Response(null, { status: 304, headers: h }); // no cambió

	if (rango) {
		const tramo = resolverRango(rango, obj.size);
		if (!tramo) {
			await obj.body.cancel();
			h.set('content-range', `bytes */${obj.size}`);
			return new Response(null, { status: 416, headers: h });
		}
		h.set('content-range', `bytes ${tramo.inicio}-${tramo.fin}/${obj.size}`);
		h.set('content-length', String(tramo.fin - tramo.inicio + 1));
		return new Response(obj.body, { status: 206, headers: h });
	}
	h.set('content-length', String(obj.size));
	return new Response(obj.body, { status: 200, headers: h });
}
