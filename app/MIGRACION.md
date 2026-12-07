# Migración al nuevo stack

Rama `mig_nuevo_stack`. El sitio estático (`../planificaciones/`) pasa a ser una aplicación SvelteKit en Cloudflare Workers con D1, R2 privado y Better Auth. Las carpetas de origen (`planificaciones/`, `herramientas/`, `material_original/`, `documentos/`) no se modifican.

## Stack

| Capa              | Tecnología                                                      |
| ----------------- | --------------------------------------------------------------- |
| Lenguaje          | TypeScript (strict)                                             |
| Framework         | SvelteKit 3 con `@sveltejs/adapter-cloudflare`                  |
| Ejecución         | Cloudflare Workers con static assets                            |
| Base de datos     | Cloudflare D1                                                   |
| ORM y migraciones | Drizzle ORM + drizzle-kit (las migraciones las aplica wrangler) |
| Archivos          | Cloudflare R2, bucket privado `educacionhogar-privado`          |
| Autenticación     | Better Auth (email y contraseña) con el plugin `admin`          |
| Colas             | Binding `COLA_CORRECCION` (solo productor, sin lógica)          |
| Mails             | Interfaz `Mailer`: consola (desarrollo) y Resend (producción)   |
| CI/CD             | GitHub Actions con `wrangler deploy` (solo `workflow_dispatch`) |

## Modelo de datos

Esquema: [src/lib/server/db/schema.ts](src/lib/server/db/schema.ts). Migraciones: [drizzle/](drizzle/) (las genera `npm run db:generate` y las aplica wrangler).

```mermaid
erDiagram
	nivel ||--o{ grado : agrupa
	grado ||--o{ materia : tiene
	grado ||--o{ libro : cita
	grado ||--o{ descarga : "bibliografía del grado"
	materia ||--o{ descarga : "bibliografía propia"
	materia ||--o{ unidad : tiene
	materia ||--o{ evaluacion : tiene
	unidad ||--o{ semana : agrupa
	semana ||--o{ semana_dato : "cuadro (8.º)"
	semana ||--o{ semana_seccion : "subsecciones (8.º)"
	semana ||--o{ semana_libro : "páginas del libro"
	libro ||--o{ semana_libro : ""
	semana ||--o{ semana_video : videos
	semana_seccion |o--o{ semana_video : "dentro de"
	semana ||--o{ semana_audio : "audios (Inglés)"
	tutora ||--o{ tutora_materia : atiende
	materia ||--o{ tutora_materia : ""
	user ||--o{ session : ""
	user ||--o{ account : "credenciales"
	user ||--o{ familia_alumno : "familia"
	user ||--o{ familia_alumno : "alumno"
	user ||--o{ alumno_grado : "cursa (por ciclo)"
	grado ||--o{ alumno_grado : ""
	user ||--o{ docente_materia : "enseña"
	materia ||--o{ docente_materia : ""
```

Los ids del catálogo son texto legible y estable (`quinto`, `quinto/sociales`, `quinto/sociales/s3`): los seeds se pueden regenerar sin cambiar claves, y las rutas de la app salen directo de los datos.

### Catálogo

| Tabla            | Qué guarda                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `nivel`          | Primaria y Secundaria (los desplegables de la portada).                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `grado`          | Un grado (`segundo`…`septimo`, `octavo`): nombre, chip y decoración de su portada, `fuentes` («Contenidos elaborados a partir de…»), `cuaderno` (carpeta o cuaderno), notas bibliográficas por defecto (`NOTAS_DEF`) y prefijo de la bibliografía en R2.                                                                                                                                                                                                                                                     |
| `materia`        | Una materia de un grado. `clave` es el segmento de la URL. `formato` dice cómo se arma la página: `primaria` (desde campos, como `generar.py`) u `octavo` (desde el HTML importado). Guarda nombre, ícono, títulos y portada (`hero_h1`, `hero_p`, `stats`), tarjeta (descripción y colores), paleta de unidades, bienvenida, rutina, «anteojos», notas, anexo (circuito de lectura) y, en 8.º, la introducción, el bloque final y las claves como HTML. `disponible = false` es una tarjeta «Próximamente». |
| `unidad`         | Unidad de una materia: título, texto corto del menú, resumen, versículo (cita y referencia), rango de semanas y color (`u1`…`u5`).                                                                                                                                                                                                                                                                                                                                                                           |
| `semana`         | Número (correlativo en todo el año), título y tema. En primaria, los campos tipados: `leer` (párrafos), `recordar`, `actividades`, `carpeta`, `imagen` (Commons). En los dos formatos, la mirada bíblica: referencia, título, texto (párrafos) y pregunta «Para conversar».                                                                                                                                                                                                                                  |
| `semana_dato`    | Filas del cuadro inicial de cada semana de 8.º (en primaria el cuadro se arma con tema, libro, referencia bíblica y evaluación).                                                                                                                                                                                                                                                                                                                                                                             |
| `semana_seccion` | Subsecciones de una semana de 8.º en su orden original, con su tipo (`leer`, `fuente`, `actividad`, `preguntas`, `videos`, `biblia`, `ficha`, `teoria`, `otra`), su título con emoji y su HTML.                                                                                                                                                                                                                                                                                                              |
| `semana_libro`   | Páginas de un libro para una semana (desde, hasta). El enlace al PDF se calcula con el desfase y el modo del libro.                                                                                                                                                                                                                                                                                                                                                                                          |
| `semana_video`   | Videos de YouTube (id, título, canal) o enlaces de búsqueda, en orden; si vienen de una sección de 8.º, `seccion_id` la indica.                                                                                                                                                                                                                                                                                                                                                                              |
| `semana_audio`   | Audios de Inglés (título, enlace, detalle).                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `libro`          | Libro citable de un grado: clave (`PS`, `YA`…), título, ruta en R2 o URL externa, desfase de página y modo (`impresa`, `pdf`, `fichas`).                                                                                                                                                                                                                                                                                                                                                                     |
| `descarga`       | Bibliografía para descargar: del grado (`materia_id` nulo) o de una materia. Ruta en R2 o URL externa, etiqueta, título, detalle y tamaño.                                                                                                                                                                                                                                                                                                                                                                   |
| `evaluacion`     | Evaluaciones y pruebas. Primaria: tipo (mensual, trimestral, anual), rango de semanas, consignas y claves. 8.º: HTML completo de la prueba o diagnóstico, y en qué semana aparece.                                                                                                                                                                                                                                                                                                                           |
| `tutora`         | Staff de 8.º: nombre, nombre corto, rol, teléfono (solo dígitos), foto en R2 y color.                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `tutora_materia` | Qué tutoras atienden cada materia (botones de WhatsApp del inicio de 8.º).                                                                                                                                                                                                                                                                                                                                                                                                                                   |

### Usuarios y alcance

| Tabla             | Qué guarda                                                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `user`            | Tabla de Better Auth más los campos del plugin `admin`: `role` (`admin`, `docente`, `familia`, `alumno`), `banned`, `ban_reason`, `ban_expires`. |
| `session`         | Sesiones de Better Auth (token, vencimiento, IP, navegador).                                                                                     |
| `account`         | Credenciales: para email y contraseña, `provider_id = 'credential'` y el hash en `password`.                                                     |
| `verification`    | Tokens de Better Auth (reseteo de contraseña).                                                                                                   |
| `familia_alumno`  | Qué alumnos son hijos de cada familia.                                                                                                           |
| `alumno_grado`    | Qué grado cursa cada alumno en cada ciclo lectivo (un grado por alumno y año).                                                                   |
| `docente_materia` | Qué materias tiene asignadas cada docente.                                                                                                       |

### HTML guardado

Los textos que traen HTML inline (`<strong>`, `<em>`, enlaces) y los bloques de 8.º se guardan tal cual y se **sanitizan al renderizar** con [src/lib/html.ts](src/lib/html.ts) (`sanitize-html` con lista blanca: formato de texto, listas, tablas, figuras y enlaces; las imágenes solo de Wikimedia Commons, YouTube o `/archivos/`; sin `script`, `style`, `iframe` ni atributos `on*`). El `onerror` de las fotos de Commons, que el sanitizador quita, lo reemplaza una acción de Svelte en el cliente.

## Importación de primaria (fase 2)

1. `npm run importar:primaria` corre `python -I scripts/exportar_primaria.py`, que **importa** `grado.py` y los módulos de materia de `../herramientas/generador_primaria/<grado>/` sin modificarlos (con `sys.dont_write_bytecode`, para no dejar `__pycache__`) y escribe `seed/primaria/<grado>.json` y `seed/primaria/conteos.json`.
2. Después corre `scripts/seed_primaria.ts`, que escribe `seed/primaria.sql`. El SQL es idempotente: borra el contenido de primaria y lo vuelve a cargar, pero actualiza `grado` y `materia` con _upsert_ para no perder `alumno_grado` ni `docente_materia`.
3. `tests/importadores/primaria.test.ts` carga el SQL en una base en memoria y compara, por grado y materia, unidades, semanas, videos, libros citados, evaluaciones y miradas bíblicas con `conteos.json` (contados directo de los `.py`) y con el HTML publicado en `planificaciones/primaria/`. **Resultado: 0 diferencias en las 24 materias.**

Los JSON y el SQL generados se versionan: `npm run db:seed:local` no necesita Python, y los cambios de contenido se ven en el diff.

## Importación de 8.º (fase 3)

`npm run importar:octavo` corre [scripts/importar_octavo/](scripts/importar_octavo/) (TypeScript con `linkedom`) sobre `planificaciones/secundaria/octavo/` y escribe `seed/octavo/<materia>.json`, `seed/octavo/tutoras.json`, `seed/octavo.sql` y [seed/octavo/reporte.md](seed/octavo/reporte.md).

- [parser.ts](scripts/importar_octavo/parser.ts) recorre la estructura común: menú lateral, portada (`header.hero`), introducción (sin `#descargas`, que pasa a la tabla `descarga`), unidades (`section.level1`, incluida `#final`), semanas (`h2`, el cuadro → `semana_dato`, cada `section.level3` → `semana_seccion`), pruebas (`section.prueba` → `evaluacion`, con la semana después de la que aparecen) y claves. Los `a.video` se copian a `semana_video` y quedan en su lugar dentro de la sección; los `div.biblia` de cada semana se copian a los campos `biblia_*`.
- [reglas.ts](scripts/importar_octavo/reglas.ts) tiene las reglas por materia: cuántas semanas, unidades y pruebas se esperan, si hay `#final` y claves, y cómo se clasifican las subsecciones (por el emoji del título y, para los casos propios, por su texto: «📚 Notas bibliográficas» de Geografía, «✏️ Evaluación rápida» de Biología, «🖨️ Ficha» de Lengua, «🗓️ Clase a clase» de Matemática, «🎵 Song of the week» de Inglés…). Lo que no coincide con la regla va al reporte como «no mapeado».
- [inicio.ts](scripts/importar_octavo/inicio.ts) lee los datos de las tarjetas (`MATERIAS` de `index.html`: nombre, subtítulo, descripción, colores, números y tutoras) y del staff (`TUTORAS` de `tutoras.html`). Los nombres completos de las tutoras se cruzan con los números de WhatsApp del inicio por el comentario de cada línea.
- Las rutas relativas del sitio viejo se reescriben: `../../bibliografia/…` → `/archivos/bibliografia/…` (conserva `#page=N`), `historia.html#s3` → `/secundaria/octavo/historia#s3`, `index.html` → `/secundaria/octavo`.
- Inglés titula las semanas «Week N ·»: la palabra queda en `materia.palabra_semana`. Los diagnósticos de Lengua e Inglés tienen en el menú un título más corto que en la página: el del menú queda en `evaluacion.titulo_menu`.

**Verificación** ([tests/importadores/octavo.test.ts](tests/importadores/octavo.test.ts) y el reporte): por materia, semanas, enlaces a PDF, videos, miradas bíblicas, otros enlaces de YouTube e imágenes coinciden entre el HTML original y lo extraído, y la base cargada desde el SQL tiene las mismas semanas, videos, miradas bíblicas y pruebas. **Resultado: 0 diferencias y nada sin mapear en las 9 materias.** Las 11 tutoras tienen número.

## Decisiones

- **Textos que arma `generar.py`.** Lo que depende solo de los datos del grado (rutina por defecto, «Para escribir en la carpeta/el cuaderno», texto de descargas por defecto, resumen y versículo de cada unidad, números de la portada) se calcula al exportar y se guarda; lo que depende del render (enlaces a los libros con su desfase, cuadro de la semana, mapa del año, tabla de los anteojos) se arma en los componentes con la misma lógica.
- **Modo de página de los libros `TR` y `BC`.** `generar.py` cita «pág. N del PDF» para esas dos claves aunque no tengan modo; al exportar se les asigna `modo = 'pdf'`, que da el mismo texto y la misma página.
- **Ids de catálogo legibles** (`quinto/sociales/s3`): ver «Modelo de datos».

## Pendientes y dudas

- **Mirada bíblica de Historia.** En 14 de las 16 semanas el recuadro no termina con «Para conversar» (en las demás materias, sí). Se muestra igual que hoy; solo queda vacío el campo `biblia_pregunta` de esas semanas.
- **Contenido de 8.º como HTML.** Las subsecciones de 8.º se guardan como HTML (sanitizado al mostrar), no en campos tipados como primaria: las nueve plataformas usan títulos y estructuras distintas. Cuando se haga la edición desde formularios, habrá que decidir si se pasan a campos o se editan como texto enriquecido.

- **Inglés de 5.º: `vocab` y `ejercicios`.** Las semanas de `quinto/ingles.py` tienen esas dos claves, que `generar.py` no muestra (las usa `libros_ingles.py` para armar los PDF). No se importan. Si se quiere mostrarlas en la web, hay que sumar campos.
