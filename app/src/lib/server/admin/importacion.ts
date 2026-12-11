/**
 * De un CSV de familias ya analizado (csv.ts) a las cuentas y vínculos a crear. Lo usan el panel
 * (/admin/importar, para pocas filas) y el script scripts/importar_familias.ts (para muchas: en el plan gratuito
 * de Workers cada contraseña cuesta ≈4 ms de CPU y un pedido tiene 10 ms).
 */
import { nombreCompleto } from '#lib/personas.ts';
import { emailDeAlumno, generarClave } from './claves';
import type { Analisis } from './csv';
import type { Alta, Vinculo } from './usuarios';

export interface PlanDeImportacion {
	altas: (Alta & { id: string })[];
	vinculos: Vinculo[];
	/** Para entregar: nombre, email, rol y contraseña de cada cuenta nueva. */
	claves: { nombre: string; email: string; rol: string; clave: string }[];
}

export function planDeImportacion(a: Analisis): PlanDeImportacion {
	const altas: PlanDeImportacion['altas'] = [];
	const vinculos: Vinculo[] = [];
	const familias = new Map<string, string>(); // email → id
	for (const f of a.filas) if (f.familiaExistente) familias.set(f.familiaEmail, f.familiaExistente);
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
	for (const x of altas) vinculos.push({ todasLasMaterias: x.id });
	const claves = altas.map((x) => ({
		nombre: nombreCompleto({ name: x.nombre, apellido: x.apellido }),
		email: x.email,
		rol: x.rol,
		clave: x.clave
	}));
	return { altas, vinculos, claves };
}
