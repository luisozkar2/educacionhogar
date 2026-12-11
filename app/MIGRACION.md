# Migración al nuevo stack

Hecho en la rama `mig_nuevo_stack` y pasado a `master` para publicar. El sitio estático (`../planificaciones/`) pasa a ser una aplicación SvelteKit en Cloudflare Workers con D1, R2 privado y Better Auth. Las carpetas de origen (`planificaciones/`, `herramientas/`, `material_original/`, `documentos/`) no se modifican.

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
- **Hash** ([auth/hash.ts](src/lib/server/auth/hash.ts)): PBKDF2-SHA256 de WebCrypto, 20 000 iteraciones para entrar en el plan gratuito (ver «Despliegue»; 100 000, el máximo de Workers, son ≈19 ms), sal de 16 bytes, formato `pbkdf2$iter$sal$hash`. El scrypt de Better Auth corre en JS y pasa holgado el límite de CPU del plan gratuito.
- **Páginas:** `/ingresar` (con el diseño de `login.html`; ahora se ingresa con el email), `/olvide`, `/restablecer`, `/cuenta` (cambio de contraseña, cierra las otras sesiones) y `/salir`. Son formularios comunes (sin JS), con mensajes en castellano ([auth/errores.ts](src/lib/server/auth/errores.ts)). Después de ingresar se vuelve a `?volver=` solo si es una ruta interna.
- **Hook** ([hooks.server.ts](src/hooks.server.ts)): 1) redirecciones viejas; 2) `/api/auth/*`; 3) sesión y alcance (`locals.usuario`, `locals.alcance`); 4) sin sesión, todo salvo `/ingresar`, `/olvide`, `/restablecer` y `/api/auth` va a `/ingresar?volver=…` (303). Las respuestas llevan `Cache-Control: private, no-store`.
- **Reglas** ([acceso.ts](src/lib/server/acceso.ts), funciones puras con tests): admin ve todo; docente, familia y alumno, las materias marcadas en su cuenta (tabla `docente_materia`; en el inicio del grado solo esas tarjetas). Al aprobar una solicitud, al habilitar una cuenta y al crearla (a mano o por CSV) se le marcan todas; el admin destilda en la ficha las que no correspondan («Marcar todas» las vuelve a marcar). Una materia nueva del catálogo no se agrega sola a las cuentas existentes. El grado del alumno y los hijos de la familia quedan como datos, pero ya no deciden el acceso; la migración `0008_materias_por_cuenta` les marcó a las cuentas existentes las materias de los grados que veían. La portada muestra solo las tarjetas de los grados permitidos. Sin permiso: 403 «No tenés acceso a este grado.» (o «…a esta materia.»).
- **Archivos** (`/archivos/<ruta>`, [archivos/endpoint.ts](src/lib/server/archivos/endpoint.ts) y [servir.ts](src/lib/server/archivos/servir.ts)): pide sesión (si no, al ingreso y de vuelta al archivo), valida la ruta (sin `..`, solo `bibliografia/` y `recursos/`), comprueba el alcance y sirve desde R2 con `Range` (206 y 416), `HEAD`, `ETag`/`If-None-Match` (304), `Content-Type` por extensión, `Content-Disposition` inline (o adjunto con `?descargar=1`), `Cache-Control: private` y `X-Content-Type-Options: nosniff`; los SVG van con una CSP que no deja ejecutar scripts. Permisos por carpeta: `recursos/` cualquier sesión; `bibliografia/primaria/<grado>/` quien ve el grado; `bibliografia/secundaria/<grado>/<materia>/` quien ve la materia; las carpetas compartidas (`comun/`) quien vea algún grado o materia que cite el archivo en `libro` o `descarga`.
- **Usuarios de prueba:** `scripts/seed_usuarios.ts` → `seed/usuarios_dev.sql` (no se versiona: la sal cambia en cada corrida), cargado por `db:seed:local` y nunca en remoto.
- **Tests:** reglas por rol y por carpeta (`acceso.test.ts`), endpoint de archivos contra el R2 de Miniflare (`tests/archivos.test.ts`: sin sesión → ingreso, familia de 5.º → 403 en un PDF de 8.º, Range, 416, HEAD, 304, adjunto), Better Auth sobre D1 en memoria (`tests/auth.test.ts`: ingreso, errores, cuenta deshabilitada, deshabilitar cierra sesiones abiertas, solo admin da de baja, reseteo por mail, destino seguro) y hash.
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

## Despliegue (fase 7) y plan gratuito de Workers

- **Workflow** [.github/workflows/desplegar-app.yml](../.github/workflows/desplegar-app.yml) («Desplegar app»): **solo a mano** (`workflow_dispatch`) y solo desde `master`. Dentro de `app/`: `npm ci`, `npm audit`, copia `.dev.vars.example` a `.dev.vars` (lo necesitan los tipos y los tests; no tiene secretos reales), `check`, `lint`, `test`, `build`, migraciones de D1 en remoto (casilla «migrar») y `wrangler deploy`. Usa el environment `produccion` (aprobación manual) con el secret `CLOUDFLARE_API_TOKEN` de ese environment (pisa al del repositorio, que es el de Pages) y `CLOUDFLARE_ACCOUNT_ID`. La casilla «copia» solo baja una copia de la base como artefacto.
- **Plan gratuito de Workers (10 ms de CPU por pedido).** Lo que se ajustó para entrar:
  - **Contraseñas:** PBKDF2 con 20 000 iteraciones (≈4 ms) en vez de 100 000 (≈19 ms). `verificar` acepta hasta 100 000, así que si se pasa al plan pago se puede subir `ITERACIONES` en [hash.ts](src/lib/server/auth/hash.ts) sin migrar nada.
  - **HTML del contenido:** se sanitiza **al generar los seed** ([scripts/lib/sql.ts](scripts/lib/sql.ts), `COLUMNAS_HTML`), no en cada pedido (eran 14–17 ms por materia de 8.º). Las páginas solo reescriben los enlaces internos ([mapear-html.ts](src/lib/server/mapear-html.ts)); `sanitize-html` no entra al Worker. Un test ([contenido_saneado.test.ts](tests/contenido_saneado.test.ts)) falla si algún HTML del seed no está limpio.
  - **Importar familias:** desde el panel, hasta 2 cuentas por vez. Para listas grandes, desde la PC: `npm run importar:familias -- --csv familias.csv --remoto` ([importar_familias.ts](scripts/importar_familias.ts); `--previa` solo muestra qué haría). Calcula los hashes en la PC, ejecuta el SQL con wrangler y deja las contraseñas en `familias-claves.csv` al lado del CSV (fuera del repositorio: borrarlo después de entregarlas).
  - Si algo igual se pasa de 10 ms (error 1102 en `wrangler tail`), la salida sin tocar código es Workers Paid (USD 5/mes).
- **Mails (Resend) para más adelante.** Mientras `MAILER` sea `consola`, `mailsActivos()` es falso: el registro dice «te avisamos» (sin «por mail»), `/olvide` explica que hay que pedirle una contraseña nueva a quien administra, al aprobar el panel dice «avisale vos» y la ficha no ofrece «mandar enlace por mail». Para activarlos: verificar el dominio en Resend (registros DNS en Cloudflare), `npx wrangler secret put RESEND_API_KEY`, `"MAILER": "resend"` en `vars` de `wrangler.jsonc` y desplegar.
- **Archivos a R2** ([scripts/subir_archivos_r2.sh](scripts/subir_archivos_r2.sh)): recorre `planificaciones/bibliografia` y `planificaciones/recursos` con las mismas reglas que `r2:seed:local` (≈1,6 GB) y sube cada uno con `wrangler r2 object put educacionhogar-privado/<ruta> --remote`. Sin `--subir` solo lista; acepta `--solo <prefijo>`.
- **Primer admin** ([scripts/crear_admin.ts](scripts/crear_admin.ts)): `npm run crear:admin -- --email … --nombre "…" --apellido "…" [--celular "…"] [--remoto]`; la contraseña se muestra una sola vez.

### Pase a producción

Desde `app/`, con `npx wrangler login` hecho en la cuenta de Cloudflare donde está Pages.

1. **Recursos:** `npx wrangler d1 create educacionhogar --location enam`, `npx wrangler r2 bucket create educacionhogar-privado --location enam` (privado: sin dominio público ni r2.dev) y `npx wrangler queues create educacionhogar-correccion` (si el plan no lo permite, quitar el binding `COLA_CORRECCION`, que todavía no se usa).
2. **`database_id`** en `wrangler.jsonc`, commit en `master`.
3. **Secrets:** `BETTER_AUTH_SECRET` (32+ bytes aleatorios, generados sin mostrarlos: `node -e "process.stdout.write(require('crypto').randomBytes(32).toString('base64url'))" | npx wrangler secret put BETTER_AUTH_SECRET`) y `BETTER_AUTH_URL` (primero la URL de workers.dev).
4. **Primer despliegue:** `npm run build`, `npx wrangler d1 migrations apply DB --remote`, `npx wrangler deploy` (el plan gratuito admite hasta 3 MB comprimidos de Worker).
5. **Contenido:** `npm run db:seed:local -- --remoto` (los usuarios de prueba nunca van a remoto).
6. **Archivos:** `bash scripts/subir_archivos_r2.sh` (revisar) y `--subir`, por partes con `--solo`.
7. **Primer admin:** `npm run crear:admin -- … --remoto`; entrar, cambiar la contraseña en `/cuenta` y activar la verificación en dos pasos.
8. **Cuentas:** familias con `npm run importar:familias -- --csv … --remoto`; docentes desde «Nueva cuenta».
9. **Probar en workers.dev:** acceso por materia (403 en otra), PDF con `#page=N`, video de la portada, páginas por semana y «Marcar la semana como hecha», `/admin` solo admin, «En línea», dispositivo de confianza, límite de intentos. **CPU:** `npx wrangler tail --format json` (campo `cpuTime`) en ingreso, índice y semana de 8.º matemática e historia, y panel: debajo de 10 ms y sin errores 1102.
10. **Dominio:** en el panel, proyecto Pages `educacionhogar` → Custom domains → quitar `www.educacionhogar.com.ar` (y el dominio sin `www` si está). Después, `routes` con `custom_domain: true` en `wrangler.jsonc`, `npx wrangler deploy`, y `BETTER_AUTH_URL` = `https://www.educacionhogar.com.ar`. Las URL viejas (`*.html`, `/bibliografia/…`) las redirige el Worker. Activar «Always Use HTTPS» y HSTS.
11. **Después del corte:** `gh workflow disable "Publicar el sitio"` (el archivo queda, por si hay que volver). Conservar 30 días el proyecto Pages y el bucket `educacionhogar-archivos` con `archivos.educacionhogar.com.ar`.
12. **Despliegues por Actions:** token de Cloudflare con permisos mínimos (Workers Scripts Edit, D1 Edit, Workers R2 Storage Edit, Queues Edit, Account Settings Read), environment `produccion` en GitHub con aprobación manual y limitado a `master`, y `gh secret set CLOUDFLARE_API_TOKEN --env produccion`.

**Seguridad del pase:** `BETTER_AUTH_SECRET` aleatorio (con el de ejemplo o uno corto la app no arranca en producción); pocos admins, con contraseña propia y verificación en dos pasos, y los códigos de respaldo en papel; revisar `/admin/auditoria` cada tanto.

**Vuelta atrás:** sacar `routes` de `wrangler.jsonc` y redesplegar (o quitar el custom domain en el panel), volver a asignar `www` al proyecto Pages y `gh workflow enable "Publicar el sitio"`. El sitio viejo queda intacto.

### Actualizar contenido después del corte

1. Editar el generador (`herramientas/generador_primaria/`) o las páginas de 8.º y regenerar `planificaciones/`, como siempre.
2. Desde `app/`: `npm run importar:primaria` y/o `npm run importar:octavo` (y `importar:portada` si cambió la portada). Commitear `seed/`.
3. `npm run db:seed:local -- --remoto`: recarga el contenido y conserva cuentas, materias marcadas y semanas hechas (`semana_hecha` no tiene clave foránea a `semana`, a propósito).
4. PDF o fotos nuevas: `bash scripts/subir_archivos_r2.sh --subir --solo <carpeta>`.
5. Cambios de código: commit en `master` y «Desplegar app» en Actions (o `npx wrangler deploy` desde la PC).

## Seguimiento de semanas hechas y una página por semana (todos los grados)

Agregado después de la fase 7, a pedido. Empezó en 2.º grado y después se extendió a todos los grados (primaria y 8.º). En todas las materias cada semana termina con un botón «Marcar la semana como hecha» (⬜ → ✅ «¡Semana hecha!»), que se puede desmarcar.

- **Dónde se ve:** el título de la semana lleva un ✅, el número de la semana en el menú lateral pasa a un ✓ verde, el menú muestra «✅ N de 32 semanas hechas» y cada tarjeta de la página del grado tiene una barra con el avance de esa materia.
- **Dónde se guarda:** tabla `semana_hecha` (cuenta, semana, fecha; migración `0003_seguimiento`), en D1. Es **por cuenta**: la familia ve sus marcas desde la compu o el celular.
- **Sin clave foránea a `semana`, a propósito:** el seed borra y vuelve a insertar las semanas de cada grado (con los mismos ids, `segundo/lengua/s3`), y una cascada borraría el progreso de todas las familias en cada recarga del contenido. Hay un test que lo comprueba.
- **Una página por semana (primaria y 8.º):** `/<nivel>/<grado>/<materia>` es el índice (introducción, mapa del año en primaria, una tarjeta por semana con ✅ si está hecha, anexo, evaluación final y claves) y cada semana está en `/<nivel>/<grado>/<materia>/semana-N`, con su evaluación, el botón «Marcar la semana como hecha» al final y enlaces a la anterior y la siguiente. Las dos rutas comparten la carga en [paginas-materia.ts](src/lib/server/paginas-materia.ts).
- **Enlaces internos del contenido:** el HTML de 8.º enlaza anclas de la antigua página única (`#s5`, `#teoria-s3`, `#para-leer-s1`, `#p1`). [enlaces.ts](src/lib/server/enlaces.ts) las reescribe al cargar: un ancla de otra semana va a su página, un ancla del índice vista desde una semana va al índice. Las pruebas de cada unidad quedan en la página de la semana después de la cual van; la evaluación final y las claves, en el índice.
- **Enlaces viejos guardados** (`materia#s3`, `materia#p1`, `materia#teoria-s2`): cada tarjeta del índice lista en `data-anclas` las anclas que quedaron en su semana y [plataforma.js](static/js/plataforma.js) redirige a esa página.
- **Cómo funciona:** es un formulario común (acción `?/hecha` de la página de la semana): sin JS graba y vuelve a la misma semana. Con [static/js/seguimiento.js](static/js/seguimiento.js) se marca sin recargar. El servidor valida el acceso a la materia y que la semana sea de esa materia.
- **Qué grados lo tienen:** los de `GRADOS_CON_SEGUIMIENTO` en [seguimiento.ts](src/lib/server/seguimiento.ts), hoy todos (2.º a 8.º). La página de cada grado muestra la barra de avance por materia.

## Datos personales y usuario conectado

Agregado a pedido, después del seguimiento de semanas.

- **Datos de cada cuenta:** nombre (columna `name` de Better Auth: el nombre de pila), `apellido` y `celular` (migración `0004_datos_personales`), además del email. Better Auth los devuelve en la sesión (`additionalFields`).
- **Celular** ([src/lib/personas.ts](src/lib/personas.ts)): se acepta como lo escribe la gente («11 5864-1170», «(011) 4444-5555», «+54 9 351 412-3456», números de otros países con «+») y se guarda normalizado para WhatsApp: `549` + código de área + número (13 dígitos). Se rechaza el «15» porque no se puede saber dónde termina el código de área. En el panel se muestra como «+54 9 1158641170», con enlace a `wa.me`. No se separa el código de área: tiene de 2 a 4 dígitos según la ciudad.
- **Dónde se cargan:**
  - alta y ficha de `/admin` (la ficha también cambia el email, verificando que no sea de otra cuenta);
  - **Mi cuenta** (`/cuenta`): cada uno edita su nombre, apellido y celular. El email no, porque es el usuario para entrar: lo cambia el admin;
  - CSV de familias: columnas opcionales `familia_apellido`, `familia_celular` y `alumno_apellido` (los CSV con el formato anterior siguen sirviendo).
- **Listado del admin:** columnas Apellido, Nombre, Email y Celular, ordenado por apellido. La búsqueda encuentra por nombre, apellido, email o celular (con cualquier formato).
- **Usuario conectado:** arriba a la derecha de todas las páginas con sesión aparece «👤 Nombre Apellido · Salir» ([UsuarioConectado.svelte](src/lib/componentes/UsuarioConectado.svelte)). El nombre lleva a «Mi cuenta».
  - En el celular se muestra solo el nombre de pila.
  - En las materias del celular va dentro de la barra oscura fija de arriba.
  - En la portada va dentro de su menú, en el lugar del botón «Entrar» (con sesión ese botón sobra: solo llevaba a Niveles). En la compu el nombre se achica y se corta con «…» para no superponerse con los otros botones del menú; en el celular queda pegado a la derecha y el menú se desplaza por debajo.
  - En `/admin` lo muestra la barra del panel.

## En línea (actividad de las cuentas)

Agregado a pedido: el admin ve quién está usando el sitio.

- **Qué se guarda:** tabla `actividad` (migración `0009_actividad`), **una fila por cuenta** con la hora y la ruta de la última página abierta. No hay historial de navegación. Se borra con la cuenta (`ON DELETE CASCADE`).
- **Cuándo se anota:** en [hooks.server.ts](src/hooks.server.ts), en cada página que se abre con sesión (GET; no cuentan `/archivos`, `/api`, los recursos de la app ni `/salir`). Para no escribir en D1 en cada clic, se anota como mucho cada 2 minutos por cuenta: un mapa en memoria del isolate evita la consulta y la condición del UPSERT lo garantiza aunque haya varios isolates ([actividad.ts](src/lib/server/actividad.ts)).
- **«En línea»** = alguna página abierta en los últimos 5 minutos. Es en vivo con unos minutos de margen y se ve al recargar.
- **Dónde se ve:**
  - **Panel → En línea** (`/admin/en-linea`; el menú muestra cuántos hay ahora): quién está conectado ahora y quién entró en las últimas 24 horas, con su rol y la página («Historia 1 · 8.º grado · Semana 4»).
  - **Listado de usuarios:** columna «Última vez» («🟢 en línea», «hace 3 días»).
  - **Ficha de cada cuenta:** «Actividad y sesiones», con la última actividad y las sesiones abiertas (dispositivo, fecha de ingreso, vencimiento e IP) y el botón **Cerrar todas sus sesiones** (no para la cuenta propia: para eso está «Salir»). Queda en la auditoría.

## Registro individual con aprobación

Agregado a pedido, después de los datos personales.

- **Pedir una cuenta** (`/registrarse`, enlace «¿No tenés cuenta? Pedila acá» en `/ingresar`): nombre, apellido, celular, email, contraseña (dos veces), un mensaje opcional para el admin (hasta 500 letras: quiénes son, qué grados) y la casilla de uso de datos. La cuenta se crea con rol `familia` y `estado = 'pendiente'` (migración `0005_registro`, que también agrega `mensaje_registro`). Un campo oculto (`sitio_web`) descarta envíos de robots sin avisarles. Si el email ya existe (sea cuenta o solicitud): con mails, la página responde como a cualquier pedido y el aviso va por mail a esa casilla (no revela quién tiene cuenta); sin mails (`MAILER` distinto de `resend`), la página lo dice y ofrece ingresar o escribir por WhatsApp.
- **Mientras está pendiente no entra:** un `databaseHooks.session.create.before` de Better Auth corta el ingreso con el mensaje «Tu cuenta todavía no fue aprobada…» (código `CUENTA_PENDIENTE`). Es el mismo mecanismo que usa el plugin `admin` para las cuentas deshabilitadas, y `hooks.server.ts` además ignora cualquier sesión de una cuenta pendiente.
- **Avisos por mail** (interfaz `Mailer`; en local van a la terminal): a cada admin habilitado cuando llega una solicitud, y a la persona cuando se aprueba, con el enlace a `/ingresar`. Si el mail falla, la solicitud o la aprobación igual se graban (el panel lo dice).
- **Panel del admin** ([src/lib/server/registro.ts](src/lib/server/registro.ts)):
  - **Solicitudes** (`/admin/solicitudes`, primera sección del panel, con la cantidad pendiente en rojo): datos, celular con enlace a WhatsApp, mensaje y fecha. **Aprobar** con el rol elegido (familia por defecto) o **Rechazar**, que borra la solicitud (puede volver a pedirla). Rechazar nunca borra una cuenta ya aprobada.
  - En la **ficha** de una cuenta pendiente aparecen los mismos botones; después de aprobar se vinculan hijos, grados o materias como siempre.
  - **Habilitar / Deshabilitar** reemplaza a «dar de alta / de baja» (mismo `banUser`/`unbanUser`). El listado filtra por Activos, Pendientes, Deshabilitados o Todos.
  - Al lado del nombre del admin conectado aparece «⚙️ Panel», con la cantidad de solicitudes pendientes si hay.

## Seguridad

Revisión hecha a pedido, después del registro. Se probó atacando el ambiente Docker con una cuenta de familia.

- **Panel de administración (era una falla crítica).** El chequeo de rol estaba solo en el `load` de `admin/+layout.server.ts`, y SvelteKit **no** ejecuta los `load` antes de una form action: con un formulario armado a mano, cualquier cuenta con sesión podía crear un admin, cambiar el email de otra cuenta (y robarla con «Olvidé mi contraseña»), aprobar o borrar solicitudes, importar cuentas y subir fotos. Ahora hay dos barreras ([guardia.ts](src/lib/server/admin/guardia.ts)):
  - `hooks.server.ts` corta todo `/admin` (cualquier método) para quien no es admin: 403, o al ingreso si no hay sesión;
  - cada archivo de acciones del panel exporta `actions = soloAdmin({...})`, que repite el chequeo. `tests/seguridad.test.ts` falla si alguna acción del panel no usa `soloAdmin` o si aparece un `+server.ts` dentro de `/admin`.
- **Límite de intentos** ([limites.ts](src/lib/server/limites.ts), bindings `ratelimits` de Workers en `wrangler.jsonc`, que no hay que crear): ingreso, 5 por minuto por IP y email; registro y «olvidé», 3 por minuto por IP (mandan mails); y 20 por minuto por IP sumando todos los formularios de ingreso y cuenta. Al pasarse, una página 429 «Probaste muchas veces». Los contadores son aproximados (por ubicación de Cloudflare): frenan ataques automáticos.
- **API de Better Auth cerrada:** de `/api/auth/*` solo responde el enlace del mail de reseteo (`GET /api/auth/reset-password/<token>`); el resto (ingreso, `update-user`, endpoints del plugin admin) da 404. La app usa Better Auth desde el servidor, con formularios ([api_publica.ts](src/lib/server/auth/api_publica.ts)).
- **Cabeceras:** CSP con nonce (`csp` en [vite.config.ts](vite.config.ts): scripts propios y GoatCounter, imágenes de YouTube y Wikimedia, nada de iframes de otros sitios sobre la app, formularios solo a la app), más `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy` y `Permissions-Policy` en `hooks.server.ts`. Revisado con Edge: ninguna página da errores de CSP. GoatCounter se carga por `https://` (antes `//gc.zgo.at`).
- **Registro sin revelar cuentas:** pedir una cuenta con un email que ya existe responde lo mismo que una solicitud nueva y le manda a ese email un aviso («Ya tenés una cuenta…»). «Olvidé mi contraseña» ya respondía igual.
- **Secreto:** [secreto.ts](src/lib/server/auth/secreto.ts) frena la app en producción si `BETTER_AUTH_SECRET` falta, es el de ejemplo o tiene menos de 32 caracteres (en desarrollo, solo avisa en el log).
- **Cambio de rol:** cierra las sesiones abiertas de esa cuenta, para que el rol nuevo rija enseguida.
- **Verificación en dos pasos, obligatoria para los admins** (plugin `twoFactor` de Better Auth; migración `0007_dos_factores`, tabla `two_factor` y columna `user.two_factor_enabled`):
  - Se activa en **Mi cuenta** (`/cuenta`): con la contraseña, la página muestra un QR para la app de autenticación (Google Authenticator, Microsoft Authenticator, Authy…; el QR se dibuja en el servidor con `uqr`), la clave para cargarla a mano y 10 **códigos de respaldo**. Queda activa recién cuando se escribe el primer código de la app. Desde ahí se pueden generar códigos de respaldo nuevos o desactivarla (con la contraseña).
  - Al ingresar, después de la contraseña se pide el código de 6 números en `/ingresar/codigo` (o un código de respaldo, que sirve una sola vez). El primer paso deja una cookie de 10 minutos; Better Auth corta a los 5 códigos equivocados y bloquea la cuenta un rato si se repite, además del límite por IP.
  - **Dispositivo de confianza (15 días):** la página del código trae marcada la casilla «Confiar en este dispositivo». Con ella, ese navegador no vuelve a pedir el código durante 15 días contados desde el último código escrito; después lo pide de nuevo aunque se haya entrado seguido. Se destilda en una compu compartida. Better Auth (`trustDevice`, `trustDeviceMaxAge`) renueva su cookie `trust_device` en cada ingreso, así que el plazo fijo lo pone [confianza.ts](src/lib/server/auth/confianza.ts): al escribir el código se guarda la cookie firmada `dos_pasos_hasta` con la fecha límite, y si venció (o falta, o fue alterada) `/ingresar` le pasa el pedido a Better Auth sin `trust_device`. Cambiar `BETTER_AUTH_SECRET` invalida todos los dispositivos de confianza.
  - Un admin sin la verificación activada no entra al panel: `hooks.server.ts` lo manda a `/cuenta` para activarla, y `soloAdmin`/`exigirAdmin` también la exigen. Para los demás roles es opcional (la sección aparece solo si sos admin o ya la tenés activa).
  - El secreto y los códigos se guardan cifrados con `BETTER_AUTH_SECRET`: **si se cambia ese secreto, hay que volver a activar la verificación** (las apps de autenticación quedan con un secreto que ya no se puede leer).
  - **Si un admin pierde el celular y los códigos:** otro admin se la quita desde su ficha («Verificación en dos pasos» → Quitarla; cierra sus sesiones). Si es el único admin: `npm run admin:quitar-dos-pasos -- --email <email> --remoto` (queda en la auditoría). Al volver a entrar, el panel le pide activarla otra vez.
- **CSV de contraseñas:** las celdas que empiezan con `= + - @` llevan `'` adelante (Excel no las toma como fórmula).
- **Auditoría** (tabla `auditoria`, migración `0006_auditoria`; página `/admin/auditoria`): `hooks.server.ts` anota cada formulario del panel con quién, acción, cuenta, campos de una lista blanca (nunca contraseñas ni archivos) y resultado. Sin claves foráneas: sobrevive al borrado de la cuenta.
- **Docker:** el puerto se publica solo en `127.0.0.1` (las contraseñas de prueba son públicas).
- **Workflow:** `npm audit --omit=dev --audit-level=high` antes de desplegar, environment `produccion` (para exigir aprobación) y una corrida «Solo bajar una copia de la base» que guarda `wrangler d1 export` como artefacto privado por 30 días.
- **Ya estaba bien:** consultas con parámetros (Drizzle), formularios de otro origen rechazados por SvelteKit y cookie `SameSite=Lax`, PBKDF2, registro de Better Auth desactivado y campos `role`/`estado` no editables desde su API, archivos privados con permiso por grado y materia, `volver` solo interno, HTML sanitizado, fotos solo JPG/PNG/WebP de hasta 3 MB, sin secretos en git.

### Copias y recuperación

- D1 guarda 30 días de historial (_Time Travel_). Para volver la base a un momento: `npx wrangler d1 time-travel info DB` (ver el estado) y `npx wrangler d1 time-travel restore DB --timestamp=2027-03-01T10:00:00-03:00` (reemplaza la base entera: antes, bajar una copia).
- Copia manual: Actions → «Desplegar app» → marcar «Solo bajar una copia de la base».
- R2: el Worker nunca borra archivos; los PDF siguen además en `planificaciones/` y en git.
- Si se sospecha que alguien entró: revisar `/admin/auditoria` y el listado filtrado por rol admin, cambiar `BETTER_AUTH_SECRET` (cierra **todas** las sesiones; después cada admin tiene que volver a activar la verificación en dos pasos) y las contraseñas de los admins.

## Decisiones

- **Textos que arma `generar.py`.** Lo que depende solo de los datos del grado (rutina por defecto, «Para escribir en la carpeta/el cuaderno», texto de descargas por defecto, resumen y versículo de cada unidad, números de la portada) se calcula al exportar y se guarda; lo que depende del render (enlaces a los libros con su desfase, cuadro de la semana, mapa del año, tabla de los anteojos) se arma en los componentes con la misma lógica.
- **Modo de página de los libros `TR` y `BC`.** `generar.py` cita «pág. N del PDF» para esas dos claves aunque no tengan modo; al exportar se les asigna `modo = 'pdf'`, que da el mismo texto y la misma página.
- **Ids de catálogo legibles** (`quinto/sociales/s3`): ver «Modelo de datos».
- **Bindings desde `cloudflare:workers`.** Con `@sveltejs/adapter-cloudflare` 8 el worker ya no pasa `platform.env`: D1, R2 y la cola se leen con `import { env } from 'cloudflare:workers'` ([db/index.ts](src/lib/server/db/index.ts)). En `vite dev` el adapter emula ese módulo con wrangler y la D1/R2 locales de `.wrangler/state`.
- **`@sveltejs/kit` fuera del pre-empaquetado del entorno `ssr`** ([vite.config.ts](vite.config.ts)): si no, en `vite dev` hay dos copias de Kit y los `redirect()`/`error()` salen como 500.
- **Imports `#lib/…` con extensión** (`#lib/html.ts`, `#lib/server/db/index.ts`): SvelteKit 3 reemplazó `$lib` por los _subpath imports_ de Node (`package.json` → `imports`), que no completan extensiones.
- **GoatCounter** sigue en la portada, igual que hoy (cuenta visitas sin cookies).

## Pendientes y dudas

- **Después del corte (11 de diciembre de 2026).** Quedó sin hacer:
  - **Despliegue por GitHub Actions (fase 7).** Crear en Cloudflare un token con permisos mínimos (Workers Scripts Edit, D1 Edit, Workers R2 Storage Edit, Queues Edit, Account Settings Read), el environment `produccion` en GitHub (aprobación manual, solo `master`) y `gh secret set CLOUDFLARE_API_TOKEN --env produccion`; probar «Desplegar app» y la opción «copia». Hasta entonces se despliega desde la PC con `npx wrangler deploy`.
  - **Mails reales (Resend).** Verificar el dominio en Resend, `npx wrangler secret put RESEND_API_KEY` y `MAILER = "resend"` en `wrangler.jsonc`. Mientras tanto no sale ningún mail: registro, aprobación y `/olvide` lo dicen en pantalla.
  - **Vigilar la CPU (plan gratuito, 10 ms).** Medido en producción con el caché caliente: semanas de 8.º 6–8 ms; portada, índice del grado e ingreso 10–12 ms (las primeras visitas, 20–37 ms). Sin errores 1102 hasta el corte. Si aparecen en Workers → educacionhogar → Observability: activar la caché de sesión de Better Auth en la cookie (`session.cookieCache`, unos 2 minutos: una baja o «cerrar sesiones» tardaría eso en hacer efecto) o pasar a Workers Paid (USD 5/mes).
  - **Minimum TLS Version** en 1.2 (SSL/TLS → Edge Certificates; hoy 1.0).
  - **Limpieza a los 30 días**, si no hizo falta volver atrás: el proyecto Pages `educacionhogar` (ya sin dominios), el bucket R2 `educacionhogar-archivos` con su dominio `archivos.educacionhogar.com.ar`, y el workflow `publicar-sitio.yml` (desactivado con `gh workflow disable`).
  - **`pages-build-deployment`** sigue activo en Actions (es de GitHub Pages, no de Cloudflare): desactivarlo si no se usa GitHub Pages.

- **Datos personales de menores.** Hay cuentas de alumnos (menores) con nombre, apellido y, si se carga, celular. Rige la Ley 25.326 de protección de datos personales: conviene sumar a la página de ingreso o a «Mi cuenta» una nota breve sobre para qué se usan los datos y a quién escribir para pedir que se borren. Hoy no hay forma de exportar ni de borrar una cuenta desde el panel (solo darla de baja). La nota también debería mencionar que se guarda la hora y la página de la última visita de cada cuenta (para «En línea» del panel) y la IP y el navegador de las sesiones abiertas.

- **Seguimiento por cuenta, no por alumno.** Una familia con dos hijos en el mismo grado comparte las mismas marcas. Si pasa, habría que guardar el alumno en `semana_hecha` y elegirlo en la página.

- **Alumnos sin email.** Better Auth exige un email único. Para alumnos sin correo se genera `<nombre>.<4 caracteres>@alumnos.educacionhogar.invalid` (el dominio `.invalid` no existe, así que nunca se manda un mail ahí; la ficha no ofrece el reseteo por mail para esas cuentas). El alumno ingresa con ese «email», que es largo de tipear. Alternativa: el plugin `username` de Better Auth (ingreso con usuario) y una migración que lo agregue.

- **Verificación en dos pasos para docentes.** Hoy es obligatoria solo para admins (la sección de «Mi cuenta» se les muestra solo a ellos). Si las docentes llegan a editar planificaciones, conviene exigírsela también.
- **Turnstile** (captcha de Cloudflare, sin costo) en `/registrarse` y `/olvide`, si el límite de intentos no alcanza contra el spam. Requiere crear el widget en el panel de Cloudflare (clave pública y secreta) y permitir `challenges.cloudflare.com` en la CSP.
- **Auditoría de ingresos.** Hoy se anotan las acciones del panel, no los ingresos (fallidos o no) de las cuentas admin. Se puede sumar desde la acción de `/ingresar`.
- **`/salir` por GET.** Otro sitio puede cerrarle la sesión a alguien con un enlace o una imagen (molesto, no dañino). Para evitarlo, pasar los «Cerrar sesión» a un formulario POST.
- **Registro sin verificación de email.** Quien pide una cuenta no confirma que el email sea suyo; lo revisa el admin al aprobar (puede escribirle por WhatsApp). Si llegan solicitudes falsas, sumar Cloudflare Turnstile al formulario de `/registrarse` y/o verificación por mail (Better Auth la trae: `emailVerification`).
- **Rol de quien se registra.** Toda solicitud entra como `familia`; el admin elige otro rol al aprobar. Si conviene, el formulario podría preguntar «soy familia / docente».
- **Número de WhatsApp de la página de ingreso** (`5491158641170`): quedó fijo en [contacto.ts](src/lib/contacto.ts), como en `login.html`. Si cambia seguido, pasarlo a la tabla `ajuste`.

- **Mirada bíblica de Historia.** En 14 de las 16 semanas el recuadro no termina con «Para conversar» (en las demás materias, sí). Se muestra igual que hoy; solo queda vacío el campo `biblia_pregunta` de esas semanas.
- **Contenido de 8.º como HTML.** Las subsecciones de 8.º se guardan como HTML (sanitizado al mostrar), no en campos tipados como primaria: las nueve plataformas usan títulos y estructuras distintas. Cuando se haga la edición desde formularios, habrá que decidir si se pasan a campos o se editan como texto enriquecido.

- **Inglés de 5.º: `vocab` y `ejercicios`.** Las semanas de `quinto/ingles.py` tienen esas dos claves, que `generar.py` no muestra (las usa `libros_ingles.py` para armar los PDF). No se importan. Si se quiere mostrarlas en la web, hay que sumar campos.
