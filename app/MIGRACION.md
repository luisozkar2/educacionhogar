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
| `nivel`          | Primaria y Secundaria (los desplegables de la portada: ícono, colores, resumen y subtítulo del panel).                                                                                                                                                                                                                                                                                                                                                                                                       |
| `grado`          | Un grado (`segundo`…`septimo`, `octavo`): nombre, chip y decoración de su portada, `fuentes` («Contenidos elaborados a partir de…»), `cuaderno` (carpeta o cuaderno), notas bibliográficas por defecto (`NOTAS_DEF`), prefijo de la bibliografía en R2 y su tarjeta en la portada (ícono, colores, párrafo, lista de materias y dato del pie).                                                                                                                                                               |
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

Los textos que traen HTML inline (`<strong>`, `<em>`, enlaces) y los bloques de 8.º se guardan tal cual y se **sanitizan al renderizar** con [src/lib/html.ts](src/lib/html.ts) (`sanitize-html` con lista blanca: formato de texto, listas, tablas, figuras y enlaces; las imágenes solo de Wikimedia Commons, YouTube o `/archivos/`; sin `script`, `style`, `iframe` ni atributos `on*`). El `onerror` de las fotos de Commons, que el sanitizador quita, lo reemplaza [static/js/plataforma.js](static/js/plataforma.js).

## Importación de primaria (fase 2)

1. `npm run importar:primaria` corre `python -I scripts/exportar_primaria.py`, que **importa** `grado.py` y los módulos de materia de `../herramientas/generador_primaria/<grado>/` sin modificarlos (con `sys.dont_write_bytecode`, para no dejar `__pycache__`) y escribe `seed/primaria/<grado>.json` y `seed/primaria/conteos.json`.
2. Después corre `scripts/seed_primaria.ts`, que escribe `seed/primaria.sql`. El SQL es idempotente: borra el contenido de primaria y lo vuelve a cargar, pero actualiza `grado` y `materia` con _upsert_ para no perder `alumno_grado` ni `docente_materia`.
3. `tests/importadores/primaria.test.ts` carga el SQL en una base en memoria y compara, por grado y materia, unidades, semanas, videos, libros citados, evaluaciones y miradas bíblicas con `conteos.json` (contados directo de los `.py`) y con el HTML publicado en `planificaciones/primaria/`. **Resultado: 0 diferencias en las 24 materias.**

Los JSON y el SQL generados se versionan: `npm run db:seed:local` no necesita Python, y los cambios de contenido se ven en el diff.

## Importación de 8.º (fase 3)

`npm run importar:octavo` corre [scripts/importar_octavo/](scripts/importar_octavo/) (TypeScript con `linkedom`) sobre `planificaciones/secundaria/octavo/` y escribe `seed/octavo/<materia>.json`, `seed/octavo/tutoras.json`, `seed/octavo.sql` y [seed/octavo/reporte.md](seed/octavo/reporte.md).

- [parser.ts](scripts/importar_octavo/parser.ts) recorre la estructura común: menú lateral, portada (`header.hero`), introducción (sin `#descargas`, que pasa a la tabla `descarga`), unidades (`section.level1`, incluida `#final`), semanas (`h2`, el cuadro → `semana_dato`, cada `section.level3` → `semana_seccion`), pruebas (`section.prueba` → `evaluacion`, con la semana después de la que aparecen) y claves. Los `a.video` se copian a `semana_video` y quedan en su lugar dentro de la sección; los `div.biblia` de cada semana se copian a los campos `biblia_*`.
- [reglas.ts](scripts/importar_octavo/reglas.ts) tiene las reglas por materia: cuántas semanas, unidades y pruebas se esperan, si hay `#final` y claves, y cómo se clasifican las subsecciones (por el emoji del título y, para los casos propios, por su texto: «📚 Notas bibliográficas» de Geografía, «✏️ Evaluación rápida» de Biología, «🖨️ Ficha» de Lengua, «🗓️ Clase a clase» de Matemática, «🎵 Song of the week» de Inglés…). Lo que no coincide con la regla va al reporte como «no mapeado». Los anchos del `<colgroup>` del cuadro semanal (Historia, Geografía y FEC lo tienen; el resto no) quedan en `materia.cuadro_anchos`.
- [inicio.ts](scripts/importar_octavo/inicio.ts) lee los datos de las tarjetas (`MATERIAS` de `index.html`: nombre, subtítulo, descripción, colores, números y tutoras) y del staff (`TUTORAS` de `tutoras.html`). Los nombres completos de las tutoras se cruzan con los números de WhatsApp del inicio por el comentario de cada línea.
- Las rutas relativas del sitio viejo se reescriben: `../../bibliografia/…` → `/archivos/bibliografia/…` (conserva `#page=N`), `historia.html#s3` → `/secundaria/octavo/historia#s3`, `index.html` → `/secundaria/octavo`.
- Inglés titula las semanas «Week N ·»: la palabra queda en `materia.palabra_semana`. Los diagnósticos de Lengua e Inglés tienen en el menú un título más corto que en la página: el del menú queda en `evaluacion.titulo_menu`.

**Verificación** ([tests/importadores/octavo.test.ts](tests/importadores/octavo.test.ts) y el reporte): por materia, semanas, enlaces a PDF, videos, miradas bíblicas, otros enlaces de YouTube e imágenes coinciden entre el HTML original y lo extraído, y la base cargada desde el SQL tiene las mismas semanas, videos, miradas bíblicas y pruebas. **Resultado: 0 diferencias y nada sin mapear en las 9 materias.** Las 11 tutoras tienen número.

## Diseño y páginas (fase 4)

- **Rutas:** `/` (portada), `/primaria/[grado]`, `/primaria/[grado]/[materia]`, `/secundaria/[grado]`, `/secundaria/[grado]/[materia]`, `/secundaria/[grado]/tutoras`. Cada `+page.server.ts` lee D1 con las consultas de [consultas.ts](src/lib/server/consultas.ts) (una materia completa = una consulta por tabla, sin N+1) y sanea el HTML en el servidor.
- **Componentes** en [src/lib/componentes/](src/lib/componentes/): `Portada`, `TarjetaGrado`, `Plataforma` (página de materia) con `CabeceraMateria`, `MenuLateral`, `IntroPrimaria`, `Unidad`, `Semana`, `ParaLeer`, `ParaRecordar`, `Actividades`, `Carpeta`, `Video`, `MiradaBiblica`, `Libros`, `Descargas`, `Evaluacion`, `Claves`, `Tutoras` e `Html` (único punto con `{@html}`). Primaria y 8.º usan los mismos componentes; `materia.formato` elige el armado.
- **Sin hidratación en las páginas de contenido** (`csr = false`): una materia pesa 200–280 KB de HTML y, hidratada, viajaría dos veces (HTML + datos). El comportamiento del sitio viejo (menú ☰, progreso, menú activo, plegado de claves, «Descargar todo», miniaturas de YouTube diferidas, foto de Commons caída, desplegables de la portada) está en [static/js/plataforma.js](static/js/plataforma.js) y [static/js/portada.js](static/js/portada.js), copiado del original.
- **CSS:** [scripts/extraer_estilos.ts](scripts/extraer_estilos.ts) toma el `<style>` de cada página original (y `CSS_PRIMARIA` de `generar.py`) y lo encapsula bajo una clase raíz por tipo de página (`.plataforma`, `.pgrado`, `.pgrado8`, `.ptutoras`, `.portada`, `.ingreso`); las reglas de `html`, `body` y `:root` pasan a `:has(.raíz)`. Así conviven en la app sin pisarse.
- **Portada desde D1:** las tarjetas de niveles y grados se importan de `planificaciones/index.html` con `npm run importar:portada` (migración `0002_portada`); los números «2 niveles · 33 materias» se cuentan de la base. Los textos institucionales (misión, preguntas frecuentes) quedan fijos en el componente.
- **Redirecciones** ([redirecciones.ts](src/lib/server/redirecciones.ts), aplicadas en [hooks.server.ts](src/hooks.server.ts), con tests): `x.html` → `x`, `index.html` → carpeta, `login.html` → `/ingresar`, `bibliografia/…` y `recursos/…` → `/archivos/…`, y las tablas `PAGINAS`/`CARPETAS` de `planificaciones/404.html` (también con el prefijo `/planificaciones-8vo/`). Son 301; el `#ancla` lo conserva el navegador.
- **Comparación visual:** `npm run comparar` ([scripts/comparar.ts](scripts/comparar.ts), Playwright con el Edge instalado) captura 41 páginas en 1280×900 y 390×844, arriba de todo y en la semana 1, y las une lado a lado en `comparacion/` con el % de píxeles distintos. Resultado (148 capturas):
  - 142 con menos de 0,5 % (texto antialiasado).
  - Matemática, Arte y Biología de 8.º en celular, 2–4 %: el cuadro de la semana queda 1 px más arriba desde la tercera fila. El marcado es el mismo; es redondeo subpíxel de la posición de desplazamiento.
  - Tutoras, ~28 %: faltaban las fotos porque `/archivos` llega en la fase 5. Con la fase 5, menos de 0,5 %.
  - Corregido durante la comparación: el menú de primaria decía «¡Bienvenido a Lengua!» en lugar de «¡Bienvenido!», y el cuadro semanal de 8.º llevaba un `<colgroup>` 50/50 en todas las materias.

## Autenticación y acceso (fase 5)

- **Better Auth** ([auth/crear.ts](src/lib/server/auth/crear.ts)): email y contraseña sin registro abierto (las cuentas las crea el admin), plugin `admin` con los roles `admin`, `docente`, `familia` y `alumno` (solo `admin` tiene permisos del plugin), sesiones de 30 días («Recordarme» deja la cookie persistente; si no, dura hasta cerrar el navegador), reseteo de contraseña por mail con enlace de una hora. La API queda en `/api/auth/*` y la atiende el hook.
- **Hash** ([auth/hash.ts](src/lib/server/auth/hash.ts)): PBKDF2-SHA256 de WebCrypto, 100 000 iteraciones (el máximo de Workers), sal de 16 bytes, formato `pbkdf2$iter$sal$hash`. Medido: **≈19 ms por verificación** en Node 26 (test `hash.test.ts`). El scrypt de Better Auth corre en JS y pasa holgado el límite de CPU del plan gratuito.
- **Páginas:** `/ingresar` (con el diseño de `login.html`; ahora se ingresa con el email), `/olvide`, `/restablecer`, `/cuenta` (cambio de contraseña, cierra las otras sesiones) y `/salir`. Son formularios comunes (sin JS), con mensajes en castellano ([auth/errores.ts](src/lib/server/auth/errores.ts)). Después de ingresar se vuelve a `?volver=` solo si es una ruta interna.
- **Hook** ([hooks.server.ts](src/hooks.server.ts)): 1) redirecciones viejas; 2) `/api/auth/*`; 3) sesión y alcance (`locals.usuario`, `locals.alcance`); 4) sin sesión, todo salvo `/ingresar`, `/olvide`, `/restablecer` y `/api/auth` va a `/ingresar?volver=…` (303). Las respuestas llevan `Cache-Control: private, no-store`.
- **Reglas** ([acceso.ts](src/lib/server/acceso.ts), funciones puras con tests): admin ve todo; docente, sus materias (y en el inicio del grado solo esas tarjetas); familia, los grados de sus hijos; alumno, su grado. Del alumno se toma el ciclo lectivo más reciente cargado. La portada muestra solo las tarjetas de los grados permitidos. Sin permiso: 403 «No tenés acceso a este grado.» (o «…a esta materia.»).
- **Archivos** (`/archivos/<ruta>`, [archivos/endpoint.ts](src/lib/server/archivos/endpoint.ts) y [servir.ts](src/lib/server/archivos/servir.ts)): pide sesión (si no, al ingreso y de vuelta al archivo), valida la ruta (sin `..`, solo `bibliografia/` y `recursos/`), comprueba el alcance y sirve desde R2 con `Range` (206 y 416), `HEAD`, `ETag`/`If-None-Match` (304), `Content-Type` por extensión, `Content-Disposition` inline (o adjunto con `?descargar=1`), `Cache-Control: private` y `X-Content-Type-Options: nosniff`; los SVG van con una CSP que no deja ejecutar scripts. Permisos por carpeta: `recursos/` cualquier sesión; `bibliografia/primaria/<grado>/` quien ve el grado; `bibliografia/secundaria/<grado>/<materia>/` quien ve la materia; las carpetas compartidas (`comun/`) quien vea algún grado o materia que cite el archivo en `libro` o `descarga`.
- **Usuarios de prueba:** `scripts/seed_usuarios.ts` → `seed/usuarios_dev.sql` (no se versiona: la sal cambia en cada corrida), cargado por `db:seed:local` y nunca en remoto.
- **Tests:** reglas por rol y por carpeta (`acceso.test.ts`), endpoint de archivos contra el R2 de Miniflare (`tests/archivos.test.ts`: sin sesión → ingreso, familia de 5.º → 403 en un PDF de 8.º, Range, 416, HEAD, 304, adjunto), Better Auth sobre D1 en memoria (`tests/auth.test.ts`: ingreso, errores, cuenta dada de baja, baja que cierra sesiones abiertas, solo admin da de baja, reseteo por mail, destino seguro) y hash.
- Probado a mano en `npm run dev`: sin sesión, `/`, las páginas y un PDF con link directo van a `/ingresar`; la familia de prueba entra y vuelve a donde iba, ve 5.º, recibe 403 en 8.º y en sus PDF, y el video responde 206; la cuenta dada de baja ve «Tu cuenta está dada de baja…»; `/salir` cierra la sesión.

## Administración (fase 6)

Todo bajo `/admin`, solo para el rol `admin` ([admin/+layout.server.ts](src/routes/admin/+layout.server.ts): 403 «Esta sección es solo para administradores.»). Son formularios comunes (sin JS) con validación `valibot`; el pie de la portada muestra «⚙️ Administración» solo al admin.

- **Usuarios** (`/admin`): listado con búsqueda por nombre o email (con o sin tildes), filtro por rol y por estado (activas / dadas de baja), y una columna con los vínculos (grado y ciclo del alumno, hijos de la familia, materias del docente).
- **Nueva cuenta** (`/admin/usuarios/nuevo`): nombre, rol, email; para alumnos, grado, ciclo lectivo y (opcional) email de la familia a la que se vincula; para docentes, sus materias. La contraseña se genera (`Abcd-efgh-2345`, [admin/claves.ts](src/lib/server/admin/claves.ts)) y **se muestra una sola vez** para entregarla; en la base solo queda el hash.
- **Ficha de un usuario** (`/admin/usuarios/<id>`): cambiar nombre y rol (el admin no puede quitarse su propio rol), contraseña nueva generada (cierra las sesiones abiertas) o enlace de reseteo por mail, baja con motivo y alta (`banUser`/`unbanUser` de Better Auth: la baja corta también las sesiones abiertas; nadie se puede dar de baja a sí mismo), grados del alumno por ciclo lectivo, hijos de una familia y materias de un docente.
- **Importar familias** (`/admin/importar`): CSV (archivo o pegado), separado por `,` o `;`, con o sin BOM, hasta 200 filas. Columnas: `familia_email,familia_nombre,alumno_nombre,alumno_email,grado,ciclo` (`alumno_email` y `ciclo` son opcionales, el ciclo por defecto es el año en curso; `grado` acepta la clave o el nombre: `quinto`, `5.º grado`). Ejemplo: [seed/ejemplo_familias.csv](seed/ejemplo_familias.csv). Paso 1: vista previa con los errores por fila (grado inexistente, email inválido o ya usado, duplicado dentro del archivo, ciclo fuera de rango, columnas faltantes). Paso 2: vuelve a validar, crea familias y alumnos con sus vínculos en **un solo `db.batch`** (si algo falla no queda nada a medias) y muestra las contraseñas, con un CSV para descargar.
- **Catálogo** (`/admin/catalogo`): grados y materias con sus conteos de unidades, semanas, videos, libros y evaluaciones. Solo lectura: el contenido se sigue cargando con los importadores.
- **Tutoras** (`/admin/tutoras`): datos de cada tutora (nombre, nombre corto, rol, teléfono con formato `54…`, colores) y su foto (JPG, PNG o WebP de hasta 3 MB, se guarda en R2 como `recursos/tutoras/web/<id>-<marca de tiempo>.<ext>`); el WhatsApp general queda en la tabla `ajuste` (`whatsapp_tutoras`).
- **Cómo se crean las cuentas:** las altas (de a una o por CSV) escriben `user` y `account` directamente, con el mismo hash PBKDF2 de Better Auth, en el mismo batch que los vínculos. Better Auth no ofrece una alta en lote dentro de una transacción. El resto de las operaciones (rol, baja, alta, contraseña) pasan por la API del plugin `admin`.
- **Tests** (`tests/admin.test.ts`): generador de contraseñas, lector de CSV (comillas, `;`, BOM), errores por fila, alta atómica e ingreso con la contraseña generada, filtros del listado y materias de docentes.
- Probado a mano en `npm run dev`: la familia recibe 403 en `/admin`; alta de cuentas de cada rol; importación del CSV de ejemplo (5 cuentas, búsqueda «lópez» encuentra 3); baja que corta la sesión abierta; el admin no puede darse de baja.

### Siguiente paso: edición de planificaciones desde formularios

El catálogo hoy es de solo lectura y se carga con los importadores. Para editarlo desde la web:

1. Primaria primero (campos tipados): formularios por semana (título, tema, para leer, actividades, carpeta, libros con página, videos con validación por oEmbed, imagen) y por evaluación.
2. Decidir para 8.º si las secciones HTML pasan a campos tipados o se editan como texto enriquecido (ver «Pendientes y dudas»).
3. Historial de cambios (tabla con autor, fecha y valor anterior) para poder volver atrás.
4. Permisos: el admin edita todo; el docente, sus materias.
5. Cuando la web pase a ser la fuente, dejar de usar `generar.py` y los importadores para ese grado (si no, una nueva importación pisaría lo editado).

## Despliegue (fase 7)

- **Workflow** [.github/workflows/desplegar-app.yml](../.github/workflows/desplegar-app.yml) («Desplegar app»): **solo a mano** (`workflow_dispatch`) y solo si se corre desde la rama `mig_nuevo_stack` (al pasar a `master`, cambiar el `if:` del job). Dentro de `app/`: `npm ci`, copia `.dev.vars.example` a `.dev.vars` (lo necesitan los tipos y los tests; no tiene secretos reales), `check`, `lint`, `test`, `build`, migraciones de D1 en remoto (se pueden saltear con la casilla «migrar») y `wrangler deploy`, con `cloudflare/wrangler-action` y los secrets del repositorio `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID` (los mismos que usa `publicar-sitio.yml`). `publicar-sitio.yml` no se tocó: el sitio viejo sigue publicándose igual hasta el corte.
- **Archivos a R2** ([scripts/subir_archivos_r2.sh](scripts/subir_archivos_r2.sh)): recorre `planificaciones/bibliografia` y `planificaciones/recursos` con las mismas reglas que `r2:seed:local` (196 archivos, 1644 MB hoy) y sube cada uno con `wrangler r2 object put educacionhogar-privado/<ruta> --remote --content-type …`. Sin `--subir` solo lista (dry run). Acepta `--solo <prefijo>`. Los archivos de más de 300 MiB (hoy ninguno: el mayor tiene menos de 100 MB) no se suben y se avisan para hacerlos con rclone o la API S3 de R2.
- **Primer admin** ([scripts/crear_admin.ts](scripts/crear_admin.ts)): `npm run crear:admin -- --email … --nombre "…" [--remoto]` crea una cuenta `admin` con contraseña generada, que se muestra una sola vez. El SQL con el hash va a un archivo temporal que se borra enseguida.

### Pase a producción

Lo corre el administrador, desde `app/`, con wrangler logueado (`npx wrangler login`) en la cuenta de Cloudflare donde hoy está Pages. Nada de esto se ejecutó durante la migración.

1. **Crear los recursos:**
   ```sh
   npx wrangler d1 create educacionhogar
   npx wrangler r2 bucket create educacionhogar-privado     # privado: no le actives dominio público ni r2.dev
   npx wrangler queues create educacionhogar-correccion
   ```
2. **Pegar el `database_id`** que devuelve `d1 create` en `wrangler.jsonc` (reemplaza `00000000-…`), commitearlo en `mig_nuevo_stack` y subir la rama. Sin este paso, el workflow falla en las migraciones.
3. **Primer despliegue:** GitHub → Actions → «Desplegar app» → Run workflow (rama `mig_nuevo_stack`). Crea las tablas y publica el Worker en `https://educacionhogar.<subdominio>.workers.dev`.
4. **Secrets del Worker** (cada uno pide el valor; existen a partir del primer despliegue):
   ```sh
   npx wrangler secret put BETTER_AUTH_SECRET    # 32+ caracteres aleatorios: node -e "console.log(crypto.randomBytes(32).toString('base64url'))"
   npx wrangler secret put BETTER_AUTH_URL       # primero la URL de workers.dev; en el paso 10, https://www.educacionhogar.com.ar
   ```
   Para mandar mails de verdad (reseteo de contraseña): verificar el dominio en Resend, `npx wrangler secret put RESEND_API_KEY`, cambiar `"MAILER": "consola"` por `"resend"` en `vars` de `wrangler.jsonc` y volver a desplegar. Mientras tanto los mails se escriben en los logs del Worker (`npx wrangler tail`).
5. **Catálogo y planificaciones:** `npm run db:seed:local -- --remoto` (carga `seed/*.sql` en la D1 remota; los usuarios de prueba nunca van a remoto).
6. **Archivos:** `bash scripts/subir_archivos_r2.sh` (revisar la lista) y después `bash scripts/subir_archivos_r2.sh --subir`. Son unos 1,6 GB: se puede ir por partes con `--solo bibliografia/primaria`, `--solo bibliografia/secundaria`, `--solo recursos`.
7. **Primer admin:** `npm run crear:admin -- --email <tu email> --nombre "<tu nombre>" --remoto`. Guardar la contraseña y cambiarla en `/cuenta` al entrar.
8. **Cuentas:** en `/admin/importar`, el CSV de familias (formato en «Administración (fase 6)»); las docentes, desde «Nueva cuenta». Entregar las contraseñas generadas.
9. **Probar en workers.dev:** sin sesión todo va a `/ingresar`; una familia ve solo el grado de su hijo y recibe 403 en otro; un PDF con `#page=N` abre en esa página; el video de la portada se reproduce; `/admin` solo para admin; una cuenta dada de baja no entra; `npx wrangler tail` sin errores. Medir el CPU del ingreso (ver «Pendientes y dudas»).
10. **Mover el dominio:** en el panel, Workers & Pages → proyecto Pages `educacionhogar` → Custom domains → quitar `www.educacionhogar.com.ar`; después Worker `educacionhogar` → Settings → Domains & Routes → Add → Custom domain `www.educacionhogar.com.ar` (crea el DNS solo). Actualizar `BETTER_AUTH_URL` (paso 4). Si el dominio sin `www` también apunta a Pages, hacer lo mismo con él o dejar una redirección a `www`. Las URL viejas (`*.html`, `/bibliografia/…`, las de antes de noviembre) las redirige el Worker.
11. **Después del corte:** dejar de correr `publicar-sitio.yml` (desactivarlo en Actions) y, cuando no se use más, retirar `archivos.educacionhogar.com.ar` (dominio público del bucket `educacionhogar-archivos`). Pasar `mig_nuevo_stack` a `master` y cambiar el `if:` del workflow.

**Vuelta atrás:** quitar el custom domain del Worker y volver a asignarlo al proyecto Pages `educacionhogar` (paso 10 al revés). El proyecto Pages, el bucket `educacionhogar-archivos` y su dominio no se borran hasta al menos 30 días después del corte, para poder volver en minutos. La D1 y el R2 nuevos no afectan al sitio viejo.

## Decisiones

- **Textos que arma `generar.py`.** Lo que depende solo de los datos del grado (rutina por defecto, «Para escribir en la carpeta/el cuaderno», texto de descargas por defecto, resumen y versículo de cada unidad, números de la portada) se calcula al exportar y se guarda; lo que depende del render (enlaces a los libros con su desfase, cuadro de la semana, mapa del año, tabla de los anteojos) se arma en los componentes con la misma lógica.
- **Modo de página de los libros `TR` y `BC`.** `generar.py` cita «pág. N del PDF» para esas dos claves aunque no tengan modo; al exportar se les asigna `modo = 'pdf'`, que da el mismo texto y la misma página.
- **Ids de catálogo legibles** (`quinto/sociales/s3`): ver «Modelo de datos».
- **Bindings desde `cloudflare:workers`.** Con `@sveltejs/adapter-cloudflare` 8 el worker ya no pasa `platform.env`: D1, R2 y la cola se leen con `import { env } from 'cloudflare:workers'` ([db/index.ts](src/lib/server/db/index.ts)). En `vite dev` el adapter emula ese módulo con wrangler y la D1/R2 locales de `.wrangler/state`.
- **`@sveltejs/kit` fuera del pre-empaquetado del entorno `ssr`** ([vite.config.ts](vite.config.ts)): si no, en `vite dev` hay dos copias de Kit y los `redirect()`/`error()` salen como 500.
- **Imports `#lib/…` con extensión** (`#lib/html.ts`, `#lib/server/db/index.ts`): SvelteKit 3 reemplazó `$lib` por los _subpath imports_ de Node (`package.json` → `imports`), que no completan extensiones.
- **GoatCounter** sigue en la portada, igual que hoy (cuenta visitas sin cookies).

## Pendientes y dudas

- **Alumnos sin email.** Better Auth exige un email único. Para alumnos sin correo se genera `<nombre>.<4 caracteres>@alumnos.educacionhogar.invalid` (el dominio `.invalid` no existe, así que nunca se manda un mail ahí; la ficha no ofrece el reseteo por mail para esas cuentas). El alumno ingresa con ese «email», que es largo de tipear. Alternativa: el plugin `username` de Better Auth (ingreso con usuario) y una migración que lo agregue.
- **CPU de la importación masiva.** Cada cuenta nueva calcula un hash PBKDF2 (≈19 ms). Una importación de 200 filas (unas 300 cuentas) son ≈6 s de CPU en un solo pedido: entra en el plan pago (30 s), no en el gratuito. Si hiciera falta, partir el CSV o pasar la importación a la cola.

- **CPU del hash en el plan gratuito de Workers.** En Workers el tiempo de WebCrypto cuenta como CPU, y el plan gratuito da 10 ms por pedido (el pago, 30 s). Con ≈19 ms por verificación, cada ingreso puede pasarse del límite del plan gratuito. Opciones: plan pago, o bajar las iteraciones (el formato guarda las iteraciones de cada hash, así que conviven hashes viejos y nuevos sin migrar). Hay que medirlo en el Worker real después del primer despliegue.
- **Límite de intentos de ingreso.** Los formularios llaman a Better Auth desde el servidor, donde su limitador de pedidos no actúa. Conviene una regla de Rate Limiting de Cloudflare sobre `POST /ingresar` y `/olvide` (se configura en el panel, no en el código).
- **Número de WhatsApp de la página de ingreso** (`5491158641170`): quedó fijo en [Ingreso.svelte](src/lib/componentes/Ingreso.svelte), como en `login.html`. Si cambia seguido, pasarlo a la tabla `ajuste`.

- **Mirada bíblica de Historia.** En 14 de las 16 semanas el recuadro no termina con «Para conversar» (en las demás materias, sí). Se muestra igual que hoy; solo queda vacío el campo `biblia_pregunta` de esas semanas.
- **Contenido de 8.º como HTML.** Las subsecciones de 8.º se guardan como HTML (sanitizado al mostrar), no en campos tipados como primaria: las nueve plataformas usan títulos y estructuras distintas. Cuando se haga la edición desde formularios, habrá que decidir si se pasan a campos o se editan como texto enriquecido.

- **Inglés de 5.º: `vocab` y `ejercicios`.** Las semanas de `quinto/ingles.py` tienen esas dos claves, que `generar.py` no muestra (las usa `libros_ingles.py` para armar los PDF). No se importan. Si se quiere mostrarlas en la web, hay que sumar campos.
