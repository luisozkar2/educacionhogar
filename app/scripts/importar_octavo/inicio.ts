/**
 * Datos de secundaria/octavo/index.html (tarjetas de materias y números de WhatsApp de las tutoras)
 * y de secundaria/octavo/tutoras.html (staff: nombre, rol, foto y color).
 * Están en literales de JavaScript dentro del <script>; se evalúan en un contexto vacío de `vm`
 * (son datos del propio repositorio, sin acceso a nada del proceso).
 */
import { runInNewContext } from 'node:vm';

export interface TarjetaMateria {
	nombre: string;
	materia: string;
	tutoras: string[];
	sub: string;
	icono: string;
	desc: string;
	archivo: string;
	color: string;
	suave: string;
	stats: Record<string, number>;
}

export interface TutoraOctavo {
	id: string;
	orden: number;
	nombre: string;
	nombreCorto: string;
	rol: string;
	telefono: string | null;
	foto: string;
	color: string;
	suave: string;
}

function literal<T>(js: string, nombre: string): T {
	const m = js.match(new RegExp(`const ${nombre} = ([\\[{][\\s\\S]*?\\n[\\]}]);`));
	if (!m?.[1]) throw new Error(`No se encontró const ${nombre}`);
	return runInNewContext(`(${m[1]})`, Object.create(null) as object, { timeout: 1000 }) as T;
}

export function leerInicio(indexHtml: string): {
	materias: TarjetaMateria[];
	telefonos: Record<string, { nombre: string; tel: string; completo: string | null }>;
} {
	const materias = literal<TarjetaMateria[]>(indexHtml, 'MATERIAS');
	const tutoras = literal<Record<string, { nombre: string; tel: string }>>(indexHtml, 'TUTORAS');
	const telefonos: Record<string, { nombre: string; tel: string; completo: string | null }> = {};
	for (const [clave, t] of Object.entries(tutoras)) {
		// el nombre completo está en el comentario de la línea: «loreS: { … },  // Lore Sosa · Historia»
		const linea = indexHtml.match(new RegExp(`^\\s*${clave}:\\s*\\{[^\\n]*//\\s*([^·\\n]+)`, 'm'));
		telefonos[clave] = { ...t, completo: linea?.[1]?.trim() ?? null };
	}
	return { materias, telefonos };
}

export function leerTutoras(
	tutorasHtml: string,
	telefonos: ReturnType<typeof leerInicio>['telefonos']
): { tutoras: TutoraOctavo[]; whatsappGeneral: string | null; sinTelefono: string[] } {
	const lista = literal<
		{ nombre: string; rol: string; foto: string; color: string; suave: string }[]
	>(tutorasHtml, 'TUTORAS');
	const general = tutorasHtml.match(/const WHATSAPP_TUTOR = "(\d+)"/)?.[1] ?? null;
	const porNombre = new Map(
		Object.entries(telefonos).map(([clave, t]) => [t.completo, { clave, ...t }])
	);
	const sinTelefono: string[] = [];
	const tutoras = lista.map((t, i) => {
		const tel = porNombre.get(t.nombre);
		if (!tel) sinTelefono.push(t.nombre);
		return {
			id: tel?.clave ?? t.foto,
			orden: i + 1,
			nombre: t.nombre,
			nombreCorto: tel?.nombre ?? t.nombre.split(' ')[0] ?? t.nombre,
			rol: t.rol,
			telefono: tel?.tel ?? null,
			foto: `recursos/tutoras/web/${t.foto}.jpg`,
			color: t.color,
			suave: t.suave
		};
	});
	return { tutoras, whatsappGeneral: general, sinTelefono };
}
