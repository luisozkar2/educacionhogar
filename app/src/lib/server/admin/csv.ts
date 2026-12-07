/**
 * Importación de familias por CSV.
 *
 * Formato (con encabezado; separador coma o punto y coma, como lo exporta Excel en castellano):
 *   familia_email,familia_nombre,familia_apellido,familia_celular,alumno_nombre,alumno_apellido,alumno_email,grado,ciclo
 *   perez@mail.com,Marta,Pérez,11 5864-1170,Juana,Pérez,,quinto,2027
 *
 * - Una fila por hijo. La familia se repite en cada fila de sus hijos.
 * - Obligatorias: familia_email, familia_nombre, alumno_nombre, grado. Las demás se pueden omitir
 *   (también la columna entera: los CSV con el formato anterior siguen sirviendo).
 * - familia_celular: con código de área, sin 0 ni 15 (ver normalizarCelular en src/lib/personas.ts).
 * - alumno_email es opcional: si falta, se genera uno en @alumnos.educacionhogar.invalid.
 * - grado: el id del grado (segundo, cuarto, quinto, sexto, septimo, octavo) o su nombre («5.º grado», «5»).
 * - ciclo: año lectivo; si falta, el año en curso.
 * - Si la familia ya existe (mismo email, rol familia), se le suman los hijos.
 *
 * Paso 1: analizarCsv() arma la vista previa con los errores por fila. Paso 2: el panel graba todo junto.
 */
import { normalizarCelular } from '../../personas';
import { emailValido } from './claves';

export const COLUMNAS = [
	'familia_email',
	'familia_nombre',
	'familia_apellido',
	'familia_celular',
	'alumno_nombre',
	'alumno_apellido',
	'alumno_email',
	'grado',
	'ciclo'
] as const;

const OBLIGATORIAS = ['familia_email', 'familia_nombre', 'alumno_nombre', 'grado'];

/** Parser de CSV (RFC 4180): comillas dobles, comillas escapadas y saltos de línea dentro de comillas. */
export function leerCsv(texto: string): string[][] {
	const t = texto.replace(/^\uFEFF/, '');
	const primera = t.split(/\r?\n/, 1)[0] ?? '';
	const sep = (primera.match(/;/g)?.length ?? 0) > (primera.match(/,/g)?.length ?? 0) ? ';' : ',';
	const filas: string[][] = [];
	let fila: string[] = [];
	let celda = '';
	let comillas = false;
	for (let i = 0; i < t.length; i++) {
		const c = t[i];
		if (comillas) {
			if (c === '"' && t[i + 1] === '"') {
				celda += '"';
				i++;
			} else if (c === '"') comillas = false;
			else celda += c;
		} else if (c === '"') comillas = true;
		else if (c === sep) {
			fila.push(celda);
			celda = '';
		} else if (c === '\n' || c === '\r') {
			if (c === '\r' && t[i + 1] === '\n') i++;
			fila.push(celda);
			filas.push(fila);
			fila = [];
			celda = '';
		} else celda += c;
	}
	if (celda !== '' || fila.length) {
		fila.push(celda);
		filas.push(fila);
	}
	return filas.filter((f) => f.some((c) => c.trim() !== ''));
}

export interface GradoConocido {
	id: string;
	nombre: string; // '5.º grado'
}

export interface UsuarioExistente {
	id: string;
	role: string;
}

export interface FilaImportada {
	linea: number; // número de línea en el archivo (1 = encabezado)
	familiaEmail: string;
	familiaNombre: string;
	familiaApellido: string;
	/** normalizado, o null si no vino */
	familiaCelular: string | null;
	alumnoNombre: string;
	alumnoApellido: string;
	alumnoEmail: string; // '' = se genera
	gradoId: string;
	ciclo: number;
	/** La familia ya existe en la base: se le suman los hijos. */
	familiaExistente: string | null;
	errores: string[];
}

export interface Analisis {
	filas: FilaImportada[];
	/** Errores del archivo entero (encabezado, vacío). */
	errores: string[];
	/** Familias nuevas a crear (por email), con sus datos. */
	familiasNuevas: Map<string, { nombre: string; apellido: string; celular: string | null }>;
	valido: boolean;
}

/** Acepta 'quinto', '5.º grado', '5º', '5', '1.º año NES'… */
export function resolverGrado(valor: string, grados: GradoConocido[]): string | null {
	const v = valor.trim().toLowerCase();
	if (!v) return null;
	const porId = grados.find((g) => g.id === v);
	if (porId) return porId.id;
	const numero = /^(\d+)/.exec(v.replace(/\s/g, ''))?.[1];
	if (!numero) return null;
	const g = grados.find((x) => new RegExp(`^${numero}\\.?\\s*º`).test(x.nombre));
	return g?.id ?? null;
}

export function analizarCsv(
	texto: string,
	grados: GradoConocido[],
	existentes: Map<string, UsuarioExistente>,
	anioActual: number
): Analisis {
	const res: Analisis = { filas: [], errores: [], familiasNuevas: new Map(), valido: false };
	const filas = leerCsv(texto);
	if (filas.length < 2) {
		res.errores.push('El archivo no tiene filas para importar (la primera es el encabezado).');
		return res;
	}
	const encabezado = filas[0].map((c) => c.trim().toLowerCase());
	const faltan = OBLIGATORIAS.filter((c) => !encabezado.includes(c));
	if (faltan.length) {
		res.errores.push(`Faltan columnas en el encabezado: ${faltan.join(', ')}.`);
		return res;
	}
	const col = (f: string[], nombre: string) => {
		const i = encabezado.indexOf(nombre);
		return i < 0 ? '' : (f[i] ?? '').trim();
	};

	const alumnosEnArchivo = new Map<string, number>();
	const nombresDeFamilia = new Map<string, string>();
	filas.slice(1).forEach((f, i) => {
		const errores: string[] = [];
		const familiaEmail = col(f, 'familia_email').toLowerCase();
		const familiaNombre = col(f, 'familia_nombre');
		const familiaApellido = col(f, 'familia_apellido');
		const celular = normalizarCelular(col(f, 'familia_celular'));
		const alumnoNombre = col(f, 'alumno_nombre');
		const alumnoApellido = col(f, 'alumno_apellido');
		const alumnoEmail = col(f, 'alumno_email').toLowerCase();
		const gradoTexto = col(f, 'grado');
		const cicloTexto = col(f, 'ciclo');

		if (!emailValido(familiaEmail)) errores.push('Email de la familia vacío o mal escrito.');
		if (!familiaNombre) errores.push('Falta el nombre de la familia.');
		if (!alumnoNombre) errores.push('Falta el nombre del alumno.');
		if (!celular.ok) errores.push(`Celular de la familia: ${celular.error}`);
		if ([familiaNombre, familiaApellido, alumnoNombre, alumnoApellido].some((x) => x.length > 80))
			errores.push('Algún nombre o apellido es demasiado largo (más de 80 letras).');
		if (alumnoEmail && !emailValido(alumnoEmail)) errores.push('Email del alumno mal escrito.');
		if (alumnoEmail && alumnoEmail === familiaEmail)
			errores.push('El alumno no puede tener el mismo email que la familia.');

		const gradoId = resolverGrado(gradoTexto, grados);
		if (!gradoId) errores.push(`No existe el grado «${gradoTexto}».`);

		const ciclo = cicloTexto ? Number(cicloTexto) : anioActual;
		if (!Number.isInteger(ciclo) || ciclo < 2020 || ciclo > 2100)
			errores.push(`Ciclo lectivo inválido: «${cicloTexto}».`);

		const existeFamilia = existentes.get(familiaEmail);
		if (existeFamilia && existeFamilia.role !== 'familia')
			errores.push(`${familiaEmail} ya es una cuenta de ${existeFamilia.role}, no de familia.`);
		if (alumnoEmail && existentes.has(alumnoEmail))
			errores.push(`Ya existe una cuenta con el email ${alumnoEmail}.`);
		if (alumnoEmail) {
			const otra = alumnosEnArchivo.get(alumnoEmail);
			if (otra) errores.push(`El email del alumno se repite (línea ${otra}).`);
			else alumnosEnArchivo.set(alumnoEmail, i + 2);
		}
		if (familiaEmail && familiaNombre) {
			const previo = nombresDeFamilia.get(familiaEmail);
			if (previo && previo !== familiaNombre)
				errores.push(`La familia ${familiaEmail} figura con otro nombre («${previo}»).`);
			else nombresDeFamilia.set(familiaEmail, familiaNombre);
		}

		res.filas.push({
			linea: i + 2,
			familiaEmail,
			familiaNombre,
			familiaApellido,
			familiaCelular: celular.ok ? celular.valor : null,
			alumnoNombre,
			alumnoApellido,
			alumnoEmail,
			gradoId: gradoId ?? '',
			ciclo,
			familiaExistente: existeFamilia?.role === 'familia' ? existeFamilia.id : null,
			errores
		});
	});

	for (const f of res.filas)
		if (!f.familiaExistente && !res.familiasNuevas.has(f.familiaEmail))
			res.familiasNuevas.set(f.familiaEmail, {
				nombre: f.familiaNombre,
				apellido: f.familiaApellido,
				celular: f.familiaCelular
			});
	res.valido = res.filas.every((f) => !f.errores.length);
	return res;
}

/** CSV con las contraseñas generadas, para descargar y entregar. */
export function csvDeClaves(
	filas: { nombre: string; email: string; rol: string; clave: string }[]
): string {
	const celda = (valor: string) => {
		// Una celda que empieza con = + - @ (o tab/retorno) es una fórmula para Excel: se le antepone «'».
		const s = /^[=+\-@\t\r]/.test(valor) ? `'${valor}` : valor;
		return /[",;\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
	};
	return [
		'nombre,email,rol,clave',
		...filas.map((f) => [f.nombre, f.email, f.rol, f.clave].map(celda).join(','))
	].join('\n');
}
