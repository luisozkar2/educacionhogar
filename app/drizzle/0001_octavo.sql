CREATE TABLE `ajuste` (
	`clave` text PRIMARY KEY NOT NULL,
	`valor` text NOT NULL
);
--> statement-breakpoint
ALTER TABLE `evaluacion` ADD `titulo_menu` text;--> statement-breakpoint
ALTER TABLE `materia` ADD `subtitulo_tarjeta` text;--> statement-breakpoint
ALTER TABLE `materia` ADD `stats_tarjeta` text;--> statement-breakpoint
ALTER TABLE `materia` ADD `palabra_semana` text DEFAULT 'Semana' NOT NULL;--> statement-breakpoint
ALTER TABLE `tutora` ADD `color_suave` text;--> statement-breakpoint
ALTER TABLE `unidad` ADD `etiqueta` text;