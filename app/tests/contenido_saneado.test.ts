/**
 * El HTML del contenido se sanitiza al generar los seed (scripts/lib/sql.ts), no en cada pedido. Este test carga
 * los seed y comprueba que pasarlos otra vez por el sanitizador no cambia nada: si un importador nuevo se
 * olvidara de sanitizar, falla acá. También mide lo que cuesta ahora preparar una página de materia.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { preparar } from '../src/lib/html';
import { cargarMateria, listarNiveles } from '../src/lib/server/consultas';
import { getDb, type Db } from '../src/lib/server/db/cliente';
import { reescribirEnlaces } from '../src/lib/server/enlaces';
import { mapearHtml } from '../src/lib/server/mapear-html';
import { sanearMateria } from '../src/lib/server/sanear';
import { D1Memoria } from './d1_memoria';

const APP = join(import.meta.dirname, '..');
let db: Db;
let materias: { grado: string; clave: string }[];

beforeAll(() => {
	const d1 = new D1Memoria();
	for (const f of ['primaria.sql', 'octavo.sql', 'portada.sql'])
		d1.db.exec(readFileSync(join(APP, 'seed', f), 'utf8'));
	db = getDb(d1.comoD1());
	materias = d1.db.prepare('SELECT grado_id AS grado, clave FROM materia').all() as {
		grado: string;
		clave: string;
	}[];
});

describe('contenido ya sanitizado en el seed', () => {
	it('todas las materias quedan iguales al sanitizarlas de nuevo', async () => {
		expect(materias.length).toBeGreaterThan(20);
		for (const m of materias) {
			const d = await cargarMateria(db, m.grado, m.clave);
			if (!d) throw new Error(`falta ${m.grado}/${m.clave}`);
			expect(sanearMateria(d), `${m.grado}/${m.clave}`).toEqual(d);
		}
	});

	it('la portada de cada grado también', async () => {
		for (const n of await listarNiveles(db))
			for (const g of n.grados)
				if (g.portadaHtml) expect(preparar(g.portadaHtml)).toBe(g.portadaHtml);
	});

	it('preparar una página de materia cuesta poco (sin sanitizar en cada pedido)', async () => {
		let peor = 0;
		for (const m of materias) {
			const d = await cargarMateria(db, m.grado, m.clave);
			if (!d) continue;
			const t0 = performance.now();
			mapearHtml(d, reescribirEnlaces(d, `/x/${m.grado}/${m.clave}`, 3));
			peor = Math.max(peor, performance.now() - t0);
		}
		console.log(`peor materia: ${peor.toFixed(2)} ms`);
		expect(peor).toBeLessThan(5);
	});
});
