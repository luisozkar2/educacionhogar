CREATE TABLE `actividad` (
	`usuario_id` text PRIMARY KEY NOT NULL,
	`en` integer NOT NULL,
	`pagina` text NOT NULL,
	FOREIGN KEY (`usuario_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade
);
--> statement-breakpoint
CREATE INDEX `actividad_en` ON `actividad` (`en`);