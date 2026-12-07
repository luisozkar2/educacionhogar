import { fail } from '@sveltejs/kit';
import * as v from 'valibot';
import { anioActual, gradosYMaterias } from '#lib/server/admin/catalogo.ts';
import { emailDeAlumno, generarClave } from '#lib/server/admin/claves.ts';
import {
	buscarPorEmails,
	crearUsuarios,
	ROLES_CON_MATERIAS,
	type Vinculo
} from '#lib/server/admin/usuarios.ts';
import { db } from '#lib/server/db/index.ts';
import { campo } from '#lib/server/formularios.ts';
import { nombreCompleto, normalizarCelular } from '#lib/personas.ts';
import { soloAdmin } from '#lib/server/admin/guardia.ts';
import type { Actions, PageServerLoad } from './$types';

export const load: PageServerLoad = async () => ({
	grados: await gradosYMaterias(db()),
	anio: anioActual()
});

const Alta = v.object({
	nombre: v.pipe(v.string(), v.trim(), v.nonEmpty('Falta el nombre.'), v.maxLength(80)),
	apellido: v.pipe(v.string(), v.trim(), v.maxLength(80, 'El apellido es demasiado largo.')),
	celular: v.string(),
	email: v.pipe(v.string(), v.trim(), v.toLowerCase()),
	rol: v.picklist(['admin', 'docente', 'familia', 'alumno'], 'Elegí un rol.'),
	grado: v.string(),
	ciclo: v.pipe(v.string(), v.toNumber(), v.integer(), v.minValue(2020), v.maxValue(2100)),
	familia: v.pipe(v.string(), v.trim(), v.toLowerCase())
});

export const actions: Actions = soloAdmin({
	default: async ({ request }) => {
		const f = await request.formData();
		const valores = Object.fromEntries(
			['nombre', 'apellido', 'celular', 'email', 'rol', 'grado', 'ciclo', 'familia'].map((k) => [
				k,
				campo(f, k)
			])
		);
		const r = v.safeParse(Alta, valores);
		if (!r.success) return fail(400, { valores, error: r.issues[0].message });
		const a = r.output;
		const materias = f.getAll('materias').filter((x): x is string => typeof x === 'string');

		const celular = normalizarCelular(a.celular);
		if (!celular.ok) return fail(400, { valores, error: celular.error });
		if (a.rol !== 'alumno' && !a.email) return fail(400, { valores, error: 'Falta el email.' });
		if (a.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(a.email))
			return fail(400, { valores, error: 'El email está mal escrito.' });
		if (a.rol === 'alumno' && !a.grado)
			return fail(400, { valores, error: 'Elegí el grado del alumno.' });

		const completo = nombreCompleto({ name: a.nombre, apellido: a.apellido });
		const email = a.email || emailDeAlumno(completo);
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
		if (ROLES_CON_MATERIAS.includes(a.rol))
			vinculos.push(
				...(materias.length
					? materias.map((m) => ({ materia: { docenteId: id, materiaId: m } }))
					: [{ todasLasMaterias: id }])
			);

		const clave = generarClave();
		await crearUsuarios(
			db(),
			[
				{
					id,
					nombre: a.nombre,
					apellido: a.apellido || null,
					celular: celular.valor,
					email,
					rol: a.rol,
					clave
				}
			],
			vinculos
		);
		return { creado: { id, nombre: completo, email, rol: a.rol, clave } };
	}
});
