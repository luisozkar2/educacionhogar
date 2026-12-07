import { fail } from '@sveltejs/kit';
import * as v from 'valibot';
import { anioActual, gradosYMaterias } from '#lib/server/admin/catalogo.ts';
import { emailDeAlumno, generarClave } from '#lib/server/admin/claves.ts';
import { buscarPorEmails, crearUsuarios, type Vinculo } from '#lib/server/admin/usuarios.ts';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import type { Actions, PageServerLoad } from './$types';

export const load: PageServerLoad = async () => ({
	grados: await gradosYMaterias(db()),
	anio: anioActual()
});

const Alta = v.object({
	nombre: v.pipe(v.string(), v.trim(), v.nonEmpty('Falta el nombre.'), v.maxLength(120)),
	email: v.pipe(v.string(), v.trim(), v.toLowerCase()),
	rol: v.picklist(['admin', 'docente', 'familia', 'alumno'], 'Elegí un rol.'),
	grado: v.string(),
	ciclo: v.pipe(v.string(), v.toNumber(), v.integer(), v.minValue(2020), v.maxValue(2100)),
	familia: v.pipe(v.string(), v.trim(), v.toLowerCase())
});

export const actions: Actions = {
	default: async ({ request }) => {
		const f = await request.formData();
		const valores = Object.fromEntries(
			['nombre', 'email', 'rol', 'grado', 'ciclo', 'familia'].map((k) => [k, campo(f, k)])
		);
		const r = v.safeParse(Alta, valores);
		if (!r.success) return fail(400, { valores, error: r.issues[0].message });
		const a = r.output;
		const materias = f.getAll('materias').filter((x): x is string => typeof x === 'string');

		if (a.rol !== 'alumno' && !a.email) return fail(400, { valores, error: 'Falta el email.' });
		if (a.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(a.email))
			return fail(400, { valores, error: 'El email está mal escrito.' });
		if (a.rol === 'alumno' && !a.grado)
			return fail(400, { valores, error: 'Elegí el grado del alumno.' });

		const email = a.email || emailDeAlumno(a.nombre);
		const existentes = await buscarPorEmails(db(), [email, a.familia].filter(Boolean));
		if (existentes.has(email))
			return fail(400, { valores, error: `Ya existe una cuenta con ${email}.` });
		const familia = a.familia ? existentes.get(a.familia) : undefined;
		if (a.rol === 'alumno' && a.familia && familia?.role !== 'familia')
			return fail(400, { valores, error: `No hay una cuenta de familia con ${a.familia}.` });

		const id = crypto.randomUUID();
		const vinculos: Vinculo[] = [];
		if (a.rol === 'alumno') {
			vinculos.push({ grado: { alumnoId: id, gradoId: a.grado, ciclo: a.ciclo } });
			if (familia) vinculos.push({ familia: { familiaId: familia.id, alumnoId: id } });
		}
		if (a.rol === 'docente')
			for (const m of materias) vinculos.push({ materia: { docenteId: id, materiaId: m } });

		const clave = generarClave();
		await crearUsuarios(db(), [{ id, nombre: a.nombre, email, rol: a.rol, clave }], vinculos);
		return { creado: { id, nombre: a.nombre, email, rol: a.rol, clave } };
	}
};
