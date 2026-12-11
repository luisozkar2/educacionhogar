import { fail } from '@sveltejs/kit';
import { anioActual, gradosYMaterias } from '#lib/server/admin/catalogo.ts';
import { analizarCsv, csvDeClaves, type Analisis } from '#lib/server/admin/csv.ts';
import { planDeImportacion } from '#lib/server/admin/importacion.ts';
import { buscarPorEmails, crearUsuarios } from '#lib/server/admin/usuarios.ts';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import { soloAdmin } from '#lib/server/admin/guardia.ts';
import type { Actions } from './$types';

const MAX_FILAS = 200;
/**
 * Cuentas nuevas por pedido. Cada contraseña cuesta ≈4 ms de CPU y el plan gratuito de Workers da 10 ms por
 * pedido: desde el panel entran pocas. Para más, scripts/importar_familias.ts (ver MIGRACION.md).
 */
const MAX_CUENTAS_PANEL = 2;
const demasiadas = (n: number) =>
	`Este archivo crea ${n} cuentas y desde el panel entran hasta ${MAX_CUENTAS_PANEL} por vez (límite del plan gratuito de Cloudflare). ` +
	'Partilo en archivos más chicos o importalo desde la PC con «npm run importar:familias» (ver MIGRACION.md).';

async function leerTexto(f: FormData): Promise<string> {
	const archivo = f.get('archivo');
	if (archivo instanceof File && archivo.size) return archivo.text();
	return campo(f, 'texto');
}

async function analizar(texto: string): Promise<Analisis> {
	const grados = (await gradosYMaterias(db())).map((g) => ({ id: g.id, nombre: g.nombre }));
	const emails = new Set<string>();
	for (const linea of texto.toLowerCase().matchAll(/[^\s,;"]+@[^\s,;"]+/g)) emails.add(linea[0]);
	const existentes = await buscarPorEmails(db(), [...emails]);
	return analizarCsv(texto, grados, existentes, anioActual());
}

/** Lo que vuelve a la página (el Map no se serializa). */
const vista = (a: Analisis) => ({
	filas: a.filas,
	errores: a.errores,
	familiasNuevas: a.familiasNuevas.size,
	valido: a.valido
});

export const actions: Actions = soloAdmin({
	previa: async ({ request }) => {
		const texto = await leerTexto(await request.formData());
		if (!texto.trim()) return fail(400, { error: 'Elegí un archivo o pegá el contenido.' });
		const a = await analizar(texto);
		if (a.filas.length > MAX_FILAS)
			return fail(400, {
				error: `Son ${a.filas.length} filas: importá de a ${MAX_FILAS} como máximo.`
			});
		const cuentas = a.familiasNuevas.size + a.filas.length;
		if (cuentas > MAX_CUENTAS_PANEL)
			return fail(400, { texto, analisis: vista(a), error: demasiadas(cuentas) });
		return { texto, analisis: vista(a) };
	},

	grabar: async ({ request }) => {
		const texto = campo(await request.formData(), 'texto');
		const a = await analizar(texto); // se vuelve a validar: la base pudo cambiar desde la vista previa
		if (!a.valido || a.filas.length > MAX_FILAS)
			return fail(400, {
				texto,
				analisis: vista(a),
				error: 'Hay errores: corregilos y volvé a probar.'
			});
		const plan = planDeImportacion(a);
		if (plan.altas.length > MAX_CUENTAS_PANEL)
			return fail(400, { texto, analisis: vista(a), error: demasiadas(plan.altas.length) });
		await crearUsuarios(db(), plan.altas, plan.vinculos);
		return { grabado: plan.claves, csv: csvDeClaves(plan.claves) };
	}
});
