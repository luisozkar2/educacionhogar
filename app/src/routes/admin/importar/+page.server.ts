import { nombreCompleto } from '#lib/personas.ts';
import { fail } from '@sveltejs/kit';
import { anioActual, gradosYMaterias } from '#lib/server/admin/catalogo.ts';
import { emailDeAlumno, generarClave } from '#lib/server/admin/claves.ts';
import { analizarCsv, csvDeClaves, type Analisis } from '#lib/server/admin/csv.ts';
import {
	buscarPorEmails,
	crearUsuarios,
	type Alta,
	type Vinculo
} from '#lib/server/admin/usuarios.ts';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import { soloAdmin } from '#lib/server/admin/guardia.ts';
import type { Actions } from './$types';

const MAX_FILAS = 200;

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

		const altas: Alta[] = [];
		const vinculos: Vinculo[] = [];
		const familias = new Map<string, string>(); // email → id
		for (const f of a.filas)
			if (f.familiaExistente) familias.set(f.familiaEmail, f.familiaExistente);
		for (const [email, d] of a.familiasNuevas) {
			const id = crypto.randomUUID();
			familias.set(email, id);
			altas.push({
				id,
				nombre: d.nombre,
				apellido: d.apellido || null,
				celular: d.celular,
				email,
				rol: 'familia',
				clave: generarClave()
			});
		}
		for (const f of a.filas) {
			const id = crypto.randomUUID();
			altas.push({
				id,
				nombre: f.alumnoNombre,
				apellido: f.alumnoApellido || null,
				email:
					f.alumnoEmail ||
					emailDeAlumno(nombreCompleto({ name: f.alumnoNombre, apellido: f.alumnoApellido })),
				rol: 'alumno',
				clave: generarClave()
			});
			vinculos.push(
				{ familia: { familiaId: familias.get(f.familiaEmail) ?? '', alumnoId: id } },
				{ grado: { alumnoId: id, gradoId: f.gradoId, ciclo: f.ciclo } }
			);
		}
		// toda cuenta nueva arranca con todas las materias; el admin después destilda en la ficha
		for (const x of altas) if (x.id) vinculos.push({ todasLasMaterias: x.id });
		await crearUsuarios(db(), altas, vinculos);
		const claves = altas.map((x) => ({
			nombre: nombreCompleto({ name: x.nombre, apellido: x.apellido }),
			email: x.email,
			rol: x.rol,
			clave: x.clave
		}));
		return { grabado: claves, csv: csvDeClaves(claves) };
	}
});
