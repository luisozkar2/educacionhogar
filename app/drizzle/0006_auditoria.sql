CREATE TABLE `auditoria` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`fecha` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	`actor_id` text,
	`actor_email` text,
	`accion` text NOT NULL,
	`objetivo` text,
	`detalle` text,
	`resultado` integer NOT NULL,
	`ip` text
);
--> statement-breakpoint
CREATE INDEX `auditoria_fecha` ON `auditoria` (`fecha`);