/**
 * Endpoint /archivos: sesión, alcance y entrega desde R2 (Range, HEAD, ETag, Content-Disposition).
 * R2 es el de Miniflare (getPlatformProxy, en memoria); D1 es la base en memoria con el catálogo cargado.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { getPlatformProxy, type PlatformProxy } from 'wrangler';
import { calcularAlcance, type Alcance } from '../src/lib/server/acceso';
import { responderArchivo } from '../src/lib/server/archivos/endpoint';
import { disposicion, leerRango, resolverRango } from '../src/lib/server/archivos/servir';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
const PDF5 = 'bibliografia/primaria/quinto/prueba.pdf';
const PDF8 = 'bibliografia/secundaria/octavo/historia/prueba.pdf';
const NAP = 'bibliografia/primaria/comun/NAP_segundo_ciclo.pdf'; // lo citan 4.º, 5.º y 6.º
const HM = 'bibliografia/comun/HM_Cap1_El_comienzo.pdf'; // lo cita 8.º
const VIDEO = 'recursos/video/Como_usar_la_plataforma.mp4';
const BYTES = Uint8Array.from({ length: 1000 }, (_, i) => i % 256);

let proxy: PlatformProxy<Env>;
let db: Db;

const familia5 = calcularAlcance('familia', {
	materias: ['quinto/lengua', 'quinto/matematica', 'quinto/sociales', 'quinto/naturales']
});
const admin = calcularAlcance('admin', { materias: [] });

function pedir(ruta: string, alcance: Alcance | null, init: RequestInit = {}, query = '') {
	const url = new URL(`http://localhost/archivos/${ruta}${query}`);
	return responderArchivo({
		ruta,
		request: new Request(url, init),
		url,
		alcance,
		db,
		bucket: proxy.env.ARCHIVOS
	});
}

beforeAll(async () => {
	proxy = await getPlatformProxy<Env>({ configPath: join(APP, 'wrangler.jsonc'), persist: false });
	for (const r of [PDF5, PDF8, NAP, HM, VIDEO]) await proxy.env.ARCHIVOS.put(r, BYTES);
	const d1 = new D1Memoria();
	d1.db.exec(readFileSync(join(APP, 'seed', 'primaria.sql'), 'utf8'));
	d1.db.exec(readFileSync(join(APP, 'seed', 'octavo.sql'), 'utf8'));
	db = getDb(d1.comoD1());
});

afterAll(async () => {
	await proxy?.dispose();
});

describe('control de acceso', () => {
	it('sin sesión manda a ingresar y vuelve al archivo', async () => {
		const r = await pedir(PDF5, null, {}, '?descargar=1');
		expect(r.status).toBe(303);
		expect(r.headers.get('location')).toBe(
			'/ingresar?volver=' + encodeURIComponent(`/archivos/${PDF5}?descargar=1`)
		);
	});

	it('familia con hijo en 5.º: PDF de 5.º sí, de 8.º no', async () => {
		expect((await pedir(PDF5, familia5)).status).toBe(200);
		const r = await pedir(PDF8, familia5);
		expect(r.status).toBe(403);
		expect(await r.text()).toBe('No tenés acceso a este archivo.');
	});

	it('archivos compartidos según quién los cita en el catálogo', async () => {
		expect((await pedir(NAP, familia5)).status).toBe(200);
		expect((await pedir(HM, familia5)).status).toBe(403);
		expect((await pedir(HM, admin)).status).toBe(200);
	});

	it('el video y las fotos, con cualquier sesión', async () => {
		const sinMaterias = calcularAlcance('familia', { materias: [] });
		expect((await pedir(VIDEO, sinMaterias)).status).toBe(200);
	});

	it('rutas inválidas o inexistentes: 404', async () => {
		expect((await pedir('bibliografia/../wrangler.jsonc', admin)).status).toBe(404);
		expect((await pedir('bibliografia/primaria/quinto/no-existe.pdf', admin)).status).toBe(404);
	});
});

describe('entrega desde R2', () => {
	it('GET completo con tipo, tamaño, ETag y disposición inline', async () => {
		const r = await pedir(PDF5, admin);
		expect(r.status).toBe(200);
		expect(r.headers.get('content-type')).toBe('application/pdf');
		expect(r.headers.get('content-length')).toBe('1000');
		expect(r.headers.get('accept-ranges')).toBe('bytes');
		expect(r.headers.get('etag')).toMatch(/^"[0-9a-f]+"$/);
		expect(r.headers.get('content-disposition')).toMatch(/^inline; filename="prueba.pdf"/);
		expect(r.headers.get('cache-control')).toBe('private, max-age=3600');
		expect(new Uint8Array(await r.arrayBuffer())).toEqual(BYTES);
	});

	it('Range: tramo, desde un byte y sufijo (206)', async () => {
		let r = await pedir(PDF5, admin, { headers: { range: 'bytes=100-199' } });
		expect(r.status).toBe(206);
		expect(r.headers.get('content-range')).toBe('bytes 100-199/1000');
		expect(r.headers.get('content-length')).toBe('100');
		expect(new Uint8Array(await r.arrayBuffer())).toEqual(BYTES.slice(100, 200));

		r = await pedir(PDF5, admin, { headers: { range: 'bytes=900-' } });
		expect(r.headers.get('content-range')).toBe('bytes 900-999/1000');
		expect((await r.arrayBuffer()).byteLength).toBe(100);

		r = await pedir(PDF5, admin, { headers: { range: 'bytes=-10' } });
		expect(r.headers.get('content-range')).toBe('bytes 990-999/1000');
		expect(new Uint8Array(await r.arrayBuffer())).toEqual(BYTES.slice(990));
	});

	it('Range fuera del archivo: 416 con el tamaño', async () => {
		const r = await pedir(PDF5, admin, { headers: { range: 'bytes=5000-' } });
		expect(r.status).toBe(416);
		expect(r.headers.get('content-range')).toBe('bytes */1000');
	});

	it('HEAD: encabezados sin cuerpo', async () => {
		const r = await pedir(PDF5, admin, { method: 'HEAD' });
		expect(r.status).toBe(200);
		expect(r.headers.get('content-length')).toBe('1000');
		expect(r.body).toBeNull();
	});

	it('If-None-Match con el mismo ETag: 304', async () => {
		const etag = (await pedir(PDF5, admin)).headers.get('etag') ?? '';
		const r = await pedir(PDF5, admin, { headers: { 'if-none-match': etag } });
		expect(r.status).toBe(304);
	});

	it('?descargar=1 lo baja como adjunto', async () => {
		const r = await pedir(PDF5, admin, {}, '?descargar=1');
		expect(r.headers.get('content-disposition')).toMatch(/^attachment; filename="prueba.pdf"/);
	});
});

describe('utilidades', () => {
	it('lee y resuelve rangos', () => {
		expect(leerRango('bytes=0-99')).toEqual({ offset: 0, length: 100 });
		expect(leerRango('bytes=10-')).toEqual({ offset: 10 });
		expect(leerRango('bytes=-5')).toEqual({ suffix: 5 });
		expect(leerRango('bytes=5-1')).toBeNull();
		expect(leerRango('bytes=0-1,5-6')).toBeNull();
		expect(leerRango('items=0-1')).toBeNull();
		expect(resolverRango({ offset: 0, length: 5000 }, 1000)).toEqual({ inicio: 0, fin: 999 });
		expect(resolverRango({ suffix: 5000 }, 1000)).toEqual({ inicio: 0, fin: 999 });
		expect(resolverRango({ offset: 1000 }, 1000)).toBeNull();
	});

	it('nombre de archivo con tildes en Content-Disposition', () => {
		expect(disposicion('bibliografia/x/Canción ñandú.pdf', false)).toBe(
			`inline; filename="Cancion nandu.pdf"; filename*=UTF-8''Canci%C3%B3n%20%C3%B1and%C3%BA.pdf`
		);
	});
});
