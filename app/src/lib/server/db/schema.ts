/**
 * Esquema de la base D1 (Drizzle, SQLite). Documentado en MIGRACION.md («Modelo de datos»).
 *
 * Convenciones:
 * - Los ids del catálogo son texto legible y determinístico (`quinto`, `quinto/sociales`, `quinto/sociales/s3`),
 *   para que los seeds se puedan regenerar sin cambiar claves y las URLs salgan de los datos.
 * - Los campos `*_html` guardan HTML tal como viene del origen; se sanitizan al renderizar (src/lib/html.ts).
 * - Los campos `json` guardan listas u objetos chicos (paleta, consignas, párrafos).
 */
import { sql } from 'drizzle-orm';
import {
	index,
	integer,
	primaryKey,
	sqliteTable,
	text,
	uniqueIndex
} from 'drizzle-orm/sqlite-core';

const json = <T>(nombre: string) => text(nombre, { mode: 'json' }).$type<T>();
const fecha = (nombre: string) => integer(nombre, { mode: 'timestamp_ms' });
const ahora = sql`(cast(unixepoch('subsecond') * 1000 as integer))`;

// ───────────────────────────────────────────── catálogo

export const nivel = sqliteTable('nivel', {
	id: text('id').primaryKey(), // 'primaria' | 'secundaria'
	nombre: text('nombre').notNull(),
	orden: integer('orden').notNull(),
	// Botón desplegable de la portada (planificaciones/index.html)
	icono: text('icono'),
	color: text('color'),
	colorSuave: text('color_suave'),
	resumen: text('resumen'), // '2.º, 4.º, 5.º, 6.º y 7.º grado'
	subtituloPanel: text('subtitulo_panel') // 'Elegí el grado y entrá a sus materias'
});

export const grado = sqliteTable('grado', {
	id: text('id').primaryKey(), // 'segundo', 'quinto', 'octavo'…
	nivelId: text('nivel_id')
		.notNull()
		.references(() => nivel.id),
	nombre: text('nombre').notNull(), // '5.º grado'
	orden: integer('orden').notNull(),
	chip: text('chip'), // etiqueta de la portada del grado ('Primaria · Educación en casa', '1.º año · NES · CABA')
	deco: text('deco'), // emojis decorativos de la portada
	fuentes: text('fuentes'), // «Contenidos elaborados a partir de…» (primaria)
	cuaderno: text('cuaderno').notNull().default('carpeta'), // 'carpeta' | 'cuaderno' (2.º)
	notasHtml: text('notas_html'), // notas bibliográficas por defecto (NOTAS_DEF)
	bib: text('bib'), // prefijo de la bibliografía en R2: 'bibliografia/primaria/quinto/'
	paginaHtml: text('pagina_html'), // texto extra de la página del grado (8.º: encabezado e indicaciones)
	// Tarjeta del grado en la portada (planificaciones/index.html)
	icono: text('icono'),
	color: text('color'),
	colorSuave: text('color_suave'),
	subnivel: text('subnivel'), // '1.º año NES'
	portadaHtml: text('portada_html'), // párrafo descriptivo
	materiasPortada: text('materias_portada', { mode: 'json' }).$type<string[]>(), // nombres cortos de la lista
	datoPortada: text('dato_portada') // '32 semanas · 8 evaluaciones por materia'
});

export const materia = sqliteTable(
	'materia',
	{
		id: text('id').primaryKey(), // 'quinto/sociales'
		gradoId: text('grado_id')
			.notNull()
			.references(() => grado.id),
		clave: text('clave').notNull(), // 'sociales' (también es el segmento de la URL)
		orden: integer('orden').notNull(),
		formato: text('formato', { enum: ['primaria', 'octavo'] }).notNull(),
		disponible: integer('disponible', { mode: 'boolean' }).notNull().default(true),
		nombre: text('nombre').notNull(), // 'Ciencias Sociales'
		nombreMensaje: text('nombre_mensaje'), // cómo se nombra en el mensaje de WhatsApp a la tutora (8.º)
		icono: text('icono').notNull(),
		titulo: text('titulo').notNull(), // 'Ciencias Sociales 5' / 'Historia 1'
		subtitulo: text('subtitulo'), // línea chica del logo del menú lateral
		subtituloTarjeta: text('subtitulo_tarjeta'), // línea chica de la tarjeta (8.º), si es distinta
		heroH1: text('hero_h1').notNull(),
		heroP: text('hero_p').notNull(),
		chip: text('chip'),
		deco: text('deco'),
		stats: json<{ n: string; texto: string }[]>('stats'), // números de la portada de la materia
		statsTarjeta: json<{ n: string; texto: string }[]>('stats_tarjeta'), // números de la tarjeta (8.º)
		palabraSemana: text('palabra_semana').notNull().default('Semana'), // 'Week' en Inglés de 8.º
		cuadroAnchos: json<string[]>('cuadro_anchos'), // 8.º: anchos del <colgroup> del cuadro semanal (null = sin colgroup)
		descripcion: text('descripcion'), // texto de la tarjeta en la página del grado
		color: text('color'), // color de la tarjeta
		colorSuave: text('color_suave'),
		paleta: json<[string, string][]>('paleta'), // colores de unidad (--uN, --uNs)
		bienvenida: text('bienvenida'), // título de la sección #intro (nav y h2)
		introHtml: text('intro_html'), // primaria: párrafos de bienvenida · 8.º: toda la introducción salvo #descargas
		rutinaHtml: text('rutina_html'),
		anteojos: json<string[]>('anteojos'), // primaria: un ejemplo por anteojo (Creación, Caída, Redención, Propósito)
		notasHtml: text('notas_html'), // notas bibliográficas propias (si no, las del grado)
		descargasTexto: text('descargas_texto'),
		anexo: json<{
			id: string;
			titulo: string;
			corto: string;
			resumen: string;
			html: string;
			color?: number;
			nav?: [string, string][];
		}>('anexo'),
		finalTitulo: text('final_titulo'), // 8.º: título de la unidad #final ('Evaluación final y claves')
		finalHtml: text('final_html'), // 8.º: bloque de #final que no es prueba ni claves
		clavesHtml: text('claves_html'), // 8.º: sección de claves completa · primaria: se arma con evaluacion.claves
		notaMenu: json<[string, string][]>('nota_menu') // 8.º: enlaces extra del menú [ancla, texto]
	},
	(t) => [uniqueIndex('materia_grado_clave').on(t.gradoId, t.clave)]
);

export const unidad = sqliteTable(
	'unidad',
	{
		id: text('id').primaryKey(), // 'quinto/sociales/u1'
		materiaId: text('materia_id')
			.notNull()
			.references(() => materia.id, { onDelete: 'cascade' }),
		n: integer('n').notNull(), // orden dentro de la materia
		ancla: text('ancla').notNull(), // 'u1' ('final' en 8.º: evaluación final y claves)
		etiqueta: text('etiqueta'), // 'U1' en el menú lateral (null: sin etiqueta)
		color: text('color').notNull(), // 'u1'…'u5'
		titulo: text('titulo').notNull(),
		corto: text('corto').notNull(), // texto del menú lateral
		resumenHtml: text('resumen_html'), // primaria: resumen · 8.º: contenido completo del blockquote
		versiculoCita: text('versiculo_cita'),
		versiculoRef: text('versiculo_ref'),
		semanaDesde: integer('semana_desde'),
		semanaHasta: integer('semana_hasta')
	},
	(t) => [uniqueIndex('unidad_materia_n').on(t.materiaId, t.n)]
);

export const semana = sqliteTable(
	'semana',
	{
		id: text('id').primaryKey(), // 'quinto/sociales/s3'
		materiaId: text('materia_id')
			.notNull()
			.references(() => materia.id, { onDelete: 'cascade' }),
		unidadId: text('unidad_id').references(() => unidad.id, { onDelete: 'cascade' }),
		n: integer('n').notNull(),
		orden: integer('orden').notNull(), // posición dentro de la unidad
		titulo: text('titulo').notNull(),
		tema: text('tema'),
		// Campos tipados (primaria). En 8.º el contenido va en semana_seccion y semana_dato.
		leer: json<string[]>('leer'), // párrafos (HTML inline)
		recordar: json<string[]>('recordar'),
		actividades: json<string[]>('actividades'),
		carpeta: json<string[]>('carpeta'),
		imagen: json<{ archivo: string; alt: string; pie: string }>('imagen'),
		// Mirada bíblica (ambos formatos; en 8.º se extrae del div.biblia, que además queda en su sección)
		bibliaRef: text('biblia_ref'),
		bibliaTitulo: text('biblia_titulo'),
		bibliaTexto: json<string[]>('biblia_texto'),
		bibliaPregunta: text('biblia_pregunta')
	},
	(t) => [
		uniqueIndex('semana_materia_n').on(t.materiaId, t.n),
		index('semana_unidad').on(t.unidadId)
	]
);

/** Filas del cuadro inicial de cada semana de 8.º (en primaria el cuadro se arma con los campos). */
export const semanaDato = sqliteTable(
	'semana_dato',
	{
		id: integer('id').primaryKey({ autoIncrement: true }),
		semanaId: text('semana_id')
			.notNull()
			.references(() => semana.id, { onDelete: 'cascade' }),
		orden: integer('orden').notNull(),
		etiquetaHtml: text('etiqueta_html').notNull(),
		valorHtml: text('valor_html').notNull()
	},
	(t) => [index('semana_dato_semana').on(t.semanaId)]
);

/** Subsecciones de una semana de 8.º, en orden (📖 Para leer, ✏️ Actividad, 🎬 Video…). */
export const semanaSeccion = sqliteTable(
	'semana_seccion',
	{
		id: text('id').primaryKey(), // '<semana>/<orden>'
		semanaId: text('semana_id')
			.notNull()
			.references(() => semana.id, { onDelete: 'cascade' }),
		orden: integer('orden').notNull(),
		ancla: text('ancla'),
		tipo: text('tipo', {
			enum: [
				'leer',
				'fuente',
				'actividad',
				'preguntas',
				'videos',
				'biblia',
				'ficha',
				'teoria',
				'otra'
			]
		}).notNull(),
		titulo: text('titulo').notNull(), // con su emoji, tal como el h3 original
		html: text('html').notNull() // contenido sin los videos (que están en semana_video)
	},
	(t) => [index('semana_seccion_semana').on(t.semanaId)]
);

export const libro = sqliteTable(
	'libro',
	{
		id: text('id').primaryKey(), // 'quinto/PS'
		gradoId: text('grado_id')
			.notNull()
			.references(() => grado.id),
		clave: text('clave').notNull(),
		titulo: text('titulo').notNull(),
		ruta: text('ruta'), // clave en R2 ('bibliografia/primaria/quinto/Polimanual_Sociales_5.pdf')
		urlExterna: text('url_externa'), // libros no alojados (https://…)
		desfase: integer('desfase').notNull().default(0), // página del PDF = impresa + desfase
		modo: text('modo', { enum: ['impresa', 'pdf', 'fichas'] })
			.notNull()
			.default('impresa')
	},
	(t) => [uniqueIndex('libro_grado_clave').on(t.gradoId, t.clave)]
);

export const semanaLibro = sqliteTable(
	'semana_libro',
	{
		id: integer('id').primaryKey({ autoIncrement: true }),
		semanaId: text('semana_id')
			.notNull()
			.references(() => semana.id, { onDelete: 'cascade' }),
		libroId: text('libro_id')
			.notNull()
			.references(() => libro.id),
		orden: integer('orden').notNull(),
		desde: integer('desde').notNull(),
		hasta: integer('hasta').notNull()
	},
	(t) => [index('semana_libro_semana').on(t.semanaId)]
);

export const semanaVideo = sqliteTable(
	'semana_video',
	{
		id: integer('id').primaryKey({ autoIncrement: true }),
		semanaId: text('semana_id')
			.notNull()
			.references(() => semana.id, { onDelete: 'cascade' }),
		seccionId: text('seccion_id').references(() => semanaSeccion.id, { onDelete: 'cascade' }),
		orden: integer('orden').notNull(),
		youtubeId: text('youtube_id'), // null si es una búsqueda u otro enlace
		url: text('url').notNull(),
		titulo: text('titulo').notNull(),
		canal: text('canal'),
		previoHtml: text('previo_html') // texto antes del video en el mismo párrafo («Alternativa:»)
	},
	(t) => [index('semana_video_semana').on(t.semanaId)]
);

export const semanaAudio = sqliteTable('semana_audio', {
	id: integer('id').primaryKey({ autoIncrement: true }),
	semanaId: text('semana_id')
		.notNull()
		.references(() => semana.id, { onDelete: 'cascade' }),
	orden: integer('orden').notNull(),
	titulo: text('titulo').notNull(),
	url: text('url').notNull(),
	detalle: text('detalle')
});

/** Bibliografía para descargar. Con materia_id null, son las del grado (las que usa cada materia sin lista propia). */
export const descarga = sqliteTable(
	'descarga',
	{
		id: integer('id').primaryKey({ autoIncrement: true }),
		gradoId: text('grado_id')
			.notNull()
			.references(() => grado.id),
		materiaId: text('materia_id').references(() => materia.id, { onDelete: 'cascade' }),
		orden: integer('orden').notNull(),
		ruta: text('ruta'), // clave en R2
		urlExterna: text('url_externa'),
		etiqueta: text('etiqueta').notNull(), // 'Libro', 'VS', 'Carpeta'…
		tituloHtml: text('titulo_html').notNull(),
		detalle: text('detalle'), // texto del <small>
		bytes: integer('bytes')
	},
	(t) => [index('descarga_materia').on(t.materiaId)]
);

export const evaluacion = sqliteTable(
	'evaluacion',
	{
		id: text('id').primaryKey(), // 'quinto/sociales/p1'
		materiaId: text('materia_id')
			.notNull()
			.references(() => materia.id, { onDelete: 'cascade' }),
		n: integer('n').notNull(), // orden dentro de la materia
		ancla: text('ancla').notNull(), // 'p1', 'pf'
		tipo: text('tipo').notNull(), // primaria: mensual | trimestral | anual · 8.º: prueba | diagnostico | final
		titulo: text('titulo').notNull(),
		tituloMenu: text('titulo_menu'), // 8.º: texto del menú lateral, si es distinto del título
		despuesDeSemana: integer('despues_de_semana'), // se muestra después de esta semana (null: en #final)
		semanaDesde: integer('semana_desde'),
		semanaHasta: integer('semana_hasta'),
		consignas: json<string[]>('consignas'), // primaria
		claves: json<string[]>('claves'), // primaria
		html: text('html') // 8.º: cuerpo completo de la prueba
	},
	(t) => [uniqueIndex('evaluacion_materia_ancla').on(t.materiaId, t.ancla)]
);

export const tutora = sqliteTable('tutora', {
	id: text('id').primaryKey(), // clave corta ('camila')
	orden: integer('orden').notNull(),
	nombre: text('nombre').notNull(),
	nombreCorto: text('nombre_corto').notNull(),
	rol: text('rol').notNull(),
	telefono: text('telefono'), // solo dígitos: 54 9 + característica + número
	foto: text('foto'), // clave en R2 ('recursos/tutoras/web/…jpg')
	color: text('color'),
	colorSuave: text('color_suave')
});

/** Ajustes sueltos editables (por ejemplo, el WhatsApp general de la página de tutoras). */
export const ajuste = sqliteTable('ajuste', {
	clave: text('clave').primaryKey(),
	valor: text('valor').notNull()
});

export const tutoraMateria = sqliteTable(
	'tutora_materia',
	{
		tutoraId: text('tutora_id')
			.notNull()
			.references(() => tutora.id, { onDelete: 'cascade' }),
		materiaId: text('materia_id')
			.notNull()
			.references(() => materia.id, { onDelete: 'cascade' }),
		orden: integer('orden').notNull().default(0)
	},
	(t) => [primaryKey({ columns: [t.tutoraId, t.materiaId] })]
);

// ───────────────────────────────────────────── usuarios (Better Auth + plugin admin)

export const ROLES = ['admin', 'docente', 'familia', 'alumno'] as const;
export type Rol = (typeof ROLES)[number];

export const user = sqliteTable('user', {
	id: text('id').primaryKey(),
	/** Nombre de pila (Better Auth lo usa en los mails). El nombre completo es name + apellido. */
	name: text('name').notNull(),
	apellido: text('apellido'),
	/** Normalizado para WhatsApp: solo dígitos con código de país (549 + área + número). Ver src/lib/personas.ts. */
	celular: text('celular'),
	/**
	 * 'pendiente': se registró sola en /registrarse y espera que un admin la apruebe (no puede ingresar).
	 * 'activa': aprobada o creada por un admin. Deshabilitar una cuenta es aparte: banned (plugin admin).
	 */
	estado: text('estado', { enum: ['pendiente', 'activa'] })
		.notNull()
		.default('activa'),
	/** Lo que escribió la persona al registrarse (hijos, grados…), para el admin. */
	mensajeRegistro: text('mensaje_registro'),
	email: text('email').notNull().unique(),
	emailVerified: integer('email_verified', { mode: 'boolean' }).notNull().default(false),
	image: text('image'),
	createdAt: fecha('created_at').notNull().default(ahora),
	updatedAt: fecha('updated_at').notNull().default(ahora),
	role: text('role').default('familia'),
	banned: integer('banned', { mode: 'boolean' }).default(false),
	banReason: text('ban_reason'),
	banExpires: fecha('ban_expires'),
	/** Verificación en dos pasos (plugin twoFactor): obligatoria para entrar al panel de administración. */
	twoFactorEnabled: integer('two_factor_enabled', { mode: 'boolean' }).default(false)
});

/**
 * Última actividad de cada cuenta, para «En línea» del panel: una sola fila por cuenta (la hora y la página de
 * la última visita), nunca un historial. Se escribe como mucho cada 2 minutos por cuenta (ver
 * src/lib/server/actividad.ts). Se borra con la cuenta.
 */
export const actividad = sqliteTable(
	'actividad',
	{
		usuarioId: text('usuario_id')
			.primaryKey()
			.references(() => user.id, { onDelete: 'cascade' }),
		en: fecha('en').notNull(),
		pagina: text('pagina').notNull()
	},
	(t) => [index('actividad_en').on(t.en)]
);

/**
 * Secreto de la app de autenticación (cifrado con BETTER_AUTH_SECRET) y códigos de respaldo (cifrados) de
 * cada cuenta con verificación en dos pasos. Lo maneja el plugin twoFactor de Better Auth.
 */
export const twoFactor = sqliteTable(
	'two_factor',
	{
		id: text('id').primaryKey(),
		secret: text('secret').notNull(),
		backupCodes: text('backup_codes').notNull(),
		userId: text('user_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		verified: integer('verified', { mode: 'boolean' }).default(true),
		failedVerificationCount: integer('failed_verification_count').default(0),
		lockedUntil: fecha('locked_until')
	},
	(t) => [index('two_factor_user').on(t.userId), index('two_factor_secret').on(t.secret)]
);

export const session = sqliteTable(
	'session',
	{
		id: text('id').primaryKey(),
		expiresAt: fecha('expires_at').notNull(),
		token: text('token').notNull().unique(),
		createdAt: fecha('created_at').notNull().default(ahora),
		updatedAt: fecha('updated_at').notNull().default(ahora),
		ipAddress: text('ip_address'),
		userAgent: text('user_agent'),
		userId: text('user_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		impersonatedBy: text('impersonated_by')
	},
	(t) => [index('session_user').on(t.userId)]
);

export const account = sqliteTable(
	'account',
	{
		id: text('id').primaryKey(),
		accountId: text('account_id').notNull(),
		providerId: text('provider_id').notNull(),
		userId: text('user_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		accessToken: text('access_token'),
		refreshToken: text('refresh_token'),
		idToken: text('id_token'),
		accessTokenExpiresAt: fecha('access_token_expires_at'),
		refreshTokenExpiresAt: fecha('refresh_token_expires_at'),
		scope: text('scope'),
		password: text('password'),
		createdAt: fecha('created_at').notNull().default(ahora),
		updatedAt: fecha('updated_at').notNull().default(ahora)
	},
	(t) => [index('account_user').on(t.userId)]
);

export const verification = sqliteTable(
	'verification',
	{
		id: text('id').primaryKey(),
		identifier: text('identifier').notNull(),
		value: text('value').notNull(),
		expiresAt: fecha('expires_at').notNull(),
		createdAt: fecha('created_at').notNull().default(ahora),
		updatedAt: fecha('updated_at').notNull().default(ahora)
	},
	(t) => [index('verification_identifier').on(t.identifier)]
);

// ───────────────────────────────────────────── vínculos de alcance

export const familiaAlumno = sqliteTable(
	'familia_alumno',
	{
		familiaId: text('familia_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		alumnoId: text('alumno_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' })
	},
	(t) => [
		primaryKey({ columns: [t.familiaId, t.alumnoId] }),
		index('familia_alumno_alumno').on(t.alumnoId)
	]
);

export const alumnoGrado = sqliteTable(
	'alumno_grado',
	{
		alumnoId: text('alumno_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		gradoId: text('grado_id')
			.notNull()
			.references(() => grado.id),
		cicloLectivo: integer('ciclo_lectivo').notNull()
	},
	(t) => [primaryKey({ columns: [t.alumnoId, t.cicloLectivo] })]
);

/**
 * Materias que puede ver una cuenta de docente, familia o alumno (ver src/lib/server/acceso.ts).
 * El nombre (docente_materia, docente_id) es histórico: al principio solo los docentes tenían materias.
 */
export const docenteMateria = sqliteTable(
	'docente_materia',
	{
		docenteId: text('docente_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		materiaId: text('materia_id')
			.notNull()
			.references(() => materia.id, { onDelete: 'cascade' })
	},
	(t) => [primaryKey({ columns: [t.docenteId, t.materiaId] })]
);

/**
 * Seguimiento: semanas que una cuenta marcó como hechas (por ahora solo en los grados de
 * GRADOS_CON_SEGUIMIENTO, ver src/lib/server/seguimiento.ts). Es por cuenta, no por alumno.
 * semana_id es el id legible de la semana (`segundo/lengua/s3`).
 */
export const semanaHecha = sqliteTable(
	'semana_hecha',
	{
		usuarioId: text('usuario_id')
			.notNull()
			.references(() => user.id, { onDelete: 'cascade' }),
		// Sin clave foránea a semana a propósito: el seed borra y vuelve a insertar las semanas de cada
		// grado (con los mismos ids), y una cascada borraría el progreso de las familias en cada recarga.
		semanaId: text('semana_id').notNull(),
		hechaEn: integer('hecha_en', { mode: 'timestamp_ms' }).notNull().default(ahora)
	},
	(t) => [primaryKey({ columns: [t.usuarioId, t.semanaId] })]
);

// ───────────────────────────────────────────── auditoría

/**
 * Registro de lo que se hace en el panel de administración (quién, qué acción, sobre qué cuenta, cuándo).
 * Sin claves foráneas a propósito: el registro tiene que sobrevivir aunque se borre la cuenta.
 * Nunca guarda contraseñas (ver src/lib/server/auditoria.ts).
 */
export const auditoria = sqliteTable(
	'auditoria',
	{
		id: integer('id').primaryKey({ autoIncrement: true }),
		fecha: integer('fecha', { mode: 'timestamp_ms' }).notNull().default(ahora),
		actorId: text('actor_id'),
		actorEmail: text('actor_email'),
		accion: text('accion').notNull(),
		objetivo: text('objetivo'),
		detalle: text('detalle'),
		resultado: integer('resultado').notNull(),
		ip: text('ip')
	},
	(t) => [index('auditoria_fecha').on(t.fecha)]
);
