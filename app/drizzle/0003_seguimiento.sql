CREATE TABLE `semana_hecha` (
	`usuario_id` text NOT NULL,
	`semana_id` text NOT NULL,
	`hecha_en` integer DEFAULT (cast(unixepoch('subsecond') * 1000 as integer)) NOT NULL,
	PRIMARY KEY(`usuario_id`, `semana_id`),
	FOREIGN KEY (`usuario_id`) REFERENCES `user`(`id`) ON UPDATE no action ON DELETE cascade
);
