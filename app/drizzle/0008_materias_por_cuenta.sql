-- Desde ahora la familia y el alumno ven las materias marcadas en su cuenta (docente_materia), como el docente.
-- Para que nadie pierda acceso, a las cuentas que ya existen se les marcan las materias de los grados
-- que veían hasta ahora: el del ciclo más reciente del alumno o de cada hijo de la familia.
INSERT OR IGNORE INTO `docente_materia` (`docente_id`, `materia_id`)
SELECT c.`cuenta`, m.`id`
FROM (
	SELECT u.`id` AS `cuenta`, ag.`grado_id`
	FROM `user` u
	JOIN `alumno_grado` ag ON ag.`alumno_id` = u.`id`
	WHERE u.`role` = 'alumno'
		AND ag.`ciclo_lectivo` = (SELECT max(x.`ciclo_lectivo`) FROM `alumno_grado` x WHERE x.`alumno_id` = ag.`alumno_id`)
	UNION
	SELECT fa.`familia_id`, ag.`grado_id`
	FROM `familia_alumno` fa
	JOIN `user` u ON u.`id` = fa.`familia_id`
	JOIN `alumno_grado` ag ON ag.`alumno_id` = fa.`alumno_id`
	WHERE u.`role` = 'familia'
		AND ag.`ciclo_lectivo` = (SELECT max(x.`ciclo_lectivo`) FROM `alumno_grado` x WHERE x.`alumno_id` = ag.`alumno_id`)
) c
JOIN `materia` m ON m.`grado_id` = c.`grado_id`;
