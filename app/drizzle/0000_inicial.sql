CREATE TABLE `account` (
	`id` text PRIMARY KEY NOT NULL,
	`account_id` text NOT NULL,
	`provider_id` text NOT NULL,
	`user_id` text NOT NULL,
	`access_token` text,
	`refresh_token` text,
	`id_token` text,
	`access_token_expires_at` integer,
	`refresh_token_expires_at` integer,
	`scope` text,
	`password` text,
	`created_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`updated_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	FOREIGN KEY (`user_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `account_user` ON `account` (`user_id`);--> statement-breakpoint
CREATE TABLE `alumno_grado` (
	`alumno_id` text NOT NULL,
	`grado_id` text NOT NULL,
	`ciclo_lectivo` integer NOT NULL,
	PRIMARY KEY(`alumno_id`, `ciclo_lectivo`),
	FOREIGN KEY (`alumno_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`grado_id`) REFERENCES `grado`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE TABLE `descarga` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`grado_id` text NOT NULL,
	`materia_id` text,
	`orden` integer NOT NULL,
	`ruta` text,
	`url_externa` text,
	`etiqueta` text NOT NULL,
	`titulo_html` text NOT NULL,
	`detalle` text,
	`bytes` integer,
	FOREIGN KEY (`grado_id`) REFERENCES `grado`(`id`) ON UPDATE no action ON DELETE no action,
	FOREIGN KEY (`materia_id`) REFERENCES `materia`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `descarga_materia` ON `descarga` (`materia_id`);--> statement-breakpoint
CREATE TABLE `docente_materia` (
	`docente_id` text NOT NULL,
	`materia_id` text NOT NULL,
	PRIMARY KEY(`docente_id`, `materia_id`),
	FOREIGN KEY (`docente_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`materia_id`) REFERENCES `materia`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE TABLE `evaluacion` (
	`id` text PRIMARY KEY NOT NULL,
	`materia_id` text NOT NULL,
	`n` integer NOT NULL,
	`ancla` text NOT NULL,
	`tipo` text NOT NULL,
	`titulo` text NOT NULL,
	`despues_de_semana` integer,
	`semana_desde` integer,
	`semana_hasta` integer,
	`consignas` text,
	`claves` text,
	`html` text,
	FOREIGN KEY (`materia_id`) REFERENCES `materia`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE UNIQUE INDEX `evaluacion_materia_ancla` ON `evaluacion` (`materia_id`,`ancla`);--> statement-breakpoint
CREATE TABLE `familia_alumno` (
	`familia_id` text NOT NULL,
	`alumno_id` text NOT NULL,
	PRIMARY KEY(`familia_id`, `alumno_id`),
	FOREIGN KEY (`familia_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`alumno_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `familia_alumno_alumno` ON `familia_alumno` (`alumno_id`);--> statement-breakpoint
CREATE TABLE `grado` (
	`id` text PRIMARY KEY NOT NULL,
	`nivel_id` text NOT NULL,
	`nombre` text NOT NULL,
	`orden` integer NOT NULL,
	`chip` text,
	`deco` text,
	`fuentes` text,
	`cuaderno` text DEFAULT 'carpeta' NOT NULL,
	`notas_html` text,
	`bib` text,
	`pagina_html` text,
	FOREIGN KEY (`nivel_id`) REFERENCES `nivel`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE TABLE `libro` (
	`id` text PRIMARY KEY NOT NULL,
	`grado_id` text NOT NULL,
	`clave` text NOT NULL,
	`titulo` text NOT NULL,
	`ruta` text,
	`url_externa` text,
	`desfase` integer DEFAULT 0 NOT NULL,
	`modo` text DEFAULT 'impresa' NOT NULL,
	FOREIGN KEY (`grado_id`) REFERENCES `grado`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE UNIQUE INDEX `libro_grado_clave` ON `libro` (`grado_id`,`clave`);--> statement-breakpoint
CREATE TABLE `materia` (
	`id` text PRIMARY KEY NOT NULL,
	`grado_id` text NOT NULL,
	`clave` text NOT NULL,
	`orden` integer NOT NULL,
	`formato` text NOT NULL,
	`disponible` integer DEFAULT true NOT NULL,
	`nombre` text NOT NULL,
	`nombre_mensaje` text,
	`icono` text NOT NULL,
	`titulo` text NOT NULL,
	`subtitulo` text,
	`hero_h1` text NOT NULL,
	`hero_p` text NOT NULL,
	`chip` text,
	`deco` text,
	`stats` text,
	`descripcion` text,
	`color` text,
	`color_suave` text,
	`paleta` text,
	`bienvenida` text,
	`intro_html` text,
	`rutina_html` text,
	`anteojos` text,
	`notas_html` text,
	`descargas_texto` text,
	`anexo` text,
	`final_titulo` text,
	`final_html` text,
	`claves_html` text,
	`nota_menu` text,
	FOREIGN KEY (`grado_id`) REFERENCES `grado`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE UNIQUE INDEX `materia_grado_clave` ON `materia` (`grado_id`,`clave`);--> statement-breakpoint
CREATE TABLE `nivel` (
	`id` text PRIMARY KEY NOT NULL,
	`nombre` text NOT NULL,
	`orden` integer NOT NULL
);
--> statement-breakpoint
CREATE TABLE `semana` (
	`id` text PRIMARY KEY NOT NULL,
	`materia_id` text NOT NULL,
	`unidad_id` text,
	`n` integer NOT NULL,
	`orden` integer NOT NULL,
	`titulo` text NOT NULL,
	`tema` text,
	`leer` text,
	`recordar` text,
	`actividades` text,
	`carpeta` text,
	`imagen` text,
	`biblia_ref` text,
	`biblia_titulo` text,
	`biblia_texto` text,
	`biblia_pregunta` text,
	FOREIGN KEY (`materia_id`) REFERENCES `materia`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`unidad_id`) REFERENCES `unidad`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE UNIQUE INDEX `semana_materia_n` ON `semana` (`materia_id`,`n`);--> statement-breakpoint
CREATE INDEX `semana_unidad` ON `semana` (`unidad_id`);--> statement-breakpoint
CREATE TABLE `semana_audio` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`semana_id` text NOT NULL,
	`orden` integer NOT NULL,
	`titulo` text NOT NULL,
	`url` text NOT NULL,
	`detalle` text,
	FOREIGN KEY (`semana_id`) REFERENCES `semana`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE TABLE `semana_dato` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`semana_id` text NOT NULL,
	`orden` integer NOT NULL,
	`etiqueta_html` text NOT NULL,
	`valor_html` text NOT NULL,
	FOREIGN KEY (`semana_id`) REFERENCES `semana`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `semana_dato_semana` ON `semana_dato` (`semana_id`);--> statement-breakpoint
CREATE TABLE `semana_libro` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`semana_id` text NOT NULL,
	`libro_id` text NOT NULL,
	`orden` integer NOT NULL,
	`desde` integer NOT NULL,
	`hasta` integer NOT NULL,
	FOREIGN KEY (`semana_id`) REFERENCES `semana`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`libro_id`) REFERENCES `libro`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE INDEX `semana_libro_semana` ON `semana_libro` (`semana_id`);--> statement-breakpoint
CREATE TABLE `semana_seccion` (
	`id` text PRIMARY KEY NOT NULL,
	`semana_id` text NOT NULL,
	`orden` integer NOT NULL,
	`ancla` text,
	`tipo` text NOT NULL,
	`titulo` text NOT NULL,
	`html` text NOT NULL,
	FOREIGN KEY (`semana_id`) REFERENCES `semana`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `semana_seccion_semana` ON `semana_seccion` (`semana_id`);--> statement-breakpoint
CREATE TABLE `semana_video` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`semana_id` text NOT NULL,
	`seccion_id` text,
	`orden` integer NOT NULL,
	`youtube_id` text,
	`url` text NOT NULL,
	`titulo` text NOT NULL,
	`canal` text,
	`previo_html` text,
	FOREIGN KEY (`semana_id`) REFERENCES `semana`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`seccion_id`) REFERENCES `semana_seccion`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `semana_video_semana` ON `semana_video` (`semana_id`);--> statement-breakpoint
CREATE TABLE `session` (
	`id` text PRIMARY KEY NOT NULL,
	`expires_at` integer NOT NULL,
	`token` text NOT NULL,
	`created_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`updated_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`ip_address` text,
	`user_agent` text,
	`user_id` text NOT NULL,
	`impersonated_by` text,
	FOREIGN KEY (`user_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE UNIQUE INDEX `session_token_unique` ON `session` (`token`);--> statement-breakpoint
CREATE INDEX `session_user` ON `session` (`user_id`);--> statement-breakpoint
CREATE TABLE `tutora` (
	`id` text PRIMARY KEY NOT NULL,
	`orden` integer NOT NULL,
	`nombre` text NOT NULL,
	`nombre_corto` text NOT NULL,
	`rol` text NOT NULL,
	`telefono` text,
	`foto` text,
	`color` text
);
--> statement-breakpoint
CREATE TABLE `tutora_materia` (
	`tutora_id` text NOT NULL,
	`materia_id` text NOT NULL,
	`orden` integer DEFAULT 0 NOT NULL,
	PRIMARY KEY(`tutora_id`, `materia_id`),
	FOREIGN KEY (`tutora_id`) REFERENCES `tutora`(`id`) ON UPDATE no action ON DELETE cascade,
	FOREIGN KEY (`materia_id`) REFERENCES `materia`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE TABLE `unidad` (
	`id` text PRIMARY KEY NOT NULL,
	`materia_id` text NOT NULL,
	`n` integer NOT NULL,
	`ancla` text NOT NULL,
	`color` text NOT NULL,
	`titulo` text NOT NULL,
	`corto` text NOT NULL,
	`resumen_html` text,
	`versiculo_cita` text,
	`versiculo_ref` text,
	`semana_desde` integer,
	`semana_hasta` integer,
	FOREIGN KEY (`materia_id`) REFERENCES `materia`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE UNIQUE INDEX `unidad_materia_n` ON `unidad` (`materia_id`,`n`);--> statement-breakpoint
CREATE TABLE `user` (
	`id` text PRIMARY KEY NOT NULL,
	`name` text NOT NULL,
	`email` text NOT NULL,
	`email_verified` integer DEFAULT false NOT NULL,
	`image` text,
	`created_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`updated_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`role` text DEFAULT 'familia',
	`banned` integer DEFAULT false,
	`ban_reason` text,
	`ban_expires` integer
);
--> statement-breakpoint
CREATE UNIQUE INDEX `user_email_unique` ON `user` (`email`);--> statement-breakpoint
CREATE TABLE `verification` (
	`id` text PRIMARY KEY NOT NULL,
	`identifier` text NOT NULL,
	`value` text NOT NULL,
	`expires_at` integer NOT NULL,
	`created_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`updated_at` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL
);
--> statement-breakpoint
CREATE INDEX `verification_identifier` ON `verification` (`identifier`);