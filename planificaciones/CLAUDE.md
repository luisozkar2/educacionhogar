# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Qué es esta carpeta

Sitio estático «Educación Libre» (antes «Educación en el Hogar»; www.educacionhogar.com.ar) con planificaciones anuales para familias que educan en casa, con mirada cristiana. Hoy tiene **2.º, 4.º, 5.º, 6.º y 7.º grado de primaria** y **8.º grado (1.º año de la NES, CABA)**. Es la carpeta `planificaciones/` del repositorio `educacionhogar` (ver el `CLAUDE.md` de la raíz) y se publica en Cloudflare Pages.

No hay paso de compilación, gestor de paquetes, linter ni tests. Para ver una página, abrí el `.html` en el navegador. Para revisar un cambio visual, se puede sacar una captura con Edge sin ventana: `msedge.exe --headless=new --screenshot=... --window-size=1280,900 file:///...`. A veces el primer intento con un perfil nuevo no genera la imagen; repetirlo con el mismo `--user-data-dir` suele funcionar.

Todo el contenido está en español rioplatense con voseo («fijate», «armá», «tocá»). Mantené ese tono al editar.

## Estructura

```
index.html  login.html  404.html  acceso.js  robots.txt  CLAUDE.md  .gitignore
primaria/
  segundo/  index.html lengua.html matematica.html conocimiento.html ingles.html
  quinto/  index.html (inicio del grado) lengua.html matematica.html sociales.html naturales.html ingles.html
  cuarto/  sexto/  septimo/   (igual)                         ← GENERADAS: no se editan a mano
secundaria/
  octavo/  index.html (inicio de 8.º) historia.html geografia.html fec.html lengua.html matematica.html
           biologia.html musica.html arte.html ingles.html tutoras.html   ← se editan a mano
bibliografia/
  comun/                        HM y VS (los usan varios grados)
  primaria/comun/               NAP primer y segundo ciclo, I Love Learning/Teaching 6 (6.º)
  primaria/segundo/  primaria/cuarto/  primaria/quinto/  primaria/sexto/  primaria/septimo/
  secundaria/octavo/<materia>/  historia, geografia, fec, lengua, matematica, biologia, musica, arte, ingles
recursos/
  tutoras/web/                  fotos recortadas de las tutoras
  video/                        video tutorial de 8.º y su portada
```

- **Rutas relativas:** las páginas de `primaria/<grado>/` y `secundaria/octavo/` están dos niveles abajo: cargan `../../acceso.js` y enlazan `../../index.html`, `../../login.html` y `../../bibliografia/…`. Usá siempre rutas relativas con `index.html` explícito, para que funcionen en Cloudflare Pages, con el dominio propio y abriendo el archivo local.
- **Nombres:** carpetas y archivos en minúscula, sin tildes ni espacios. Los grados por su nombre (`segundo`, `cuarto`, `quinto`, `sexto`, `septimo`, `octavo`); las materias por su nombre corto (`lengua`, `sociales`…).

## Publicación (git)

- El repositorio es `C:\wks_homeschool\educacionhogar\` (`origin` = `github.com/luisozkar2/educacionhogar`, privado). Esta carpeta no tiene `.git` propio: los commits se hacen desde la raíz del repo.
- Cada push a `master` que toca `planificaciones/` dispara la Action `.github/workflows/publicar-sitio.yml`, que publica solo esta carpeta en Cloudflare Pages. Cloudflare Pages no acepta archivos de más de 25 MiB: la Action sube esos PDF al bucket R2 `educacionhogar-archivos` (servido en `archivos.educacionhogar.com.ar`) y genera un `_redirects` que manda la URL vieja ahí, conservando el `#page=N`. En un push sube solo los PDF grandes que cambiaron; corrida a mano (Run workflow) los sube todos. Necesita los secrets `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID`. No hace falta un `_redirects` en el repo: lo arma la Action. Cloudflare Pages redirige `pagina.html` a `pagina` (308); `acceso.js` y `404.html` funcionan igual. El usuario pide los commits y el push a `master`; hacé commit o push **solo cuando lo pida explícitamente** para ese cambio.
- Para mover o renombrar archivos usá `git mv`: así se conserva el historial y los PDF no se vuelven a subir.
- `.gitignore` excluye `recursos/tutoras/*.jpeg` y `recursos/tutoras/nuevas fotos/`, las fotos originales de las tutoras. No hay que subirlas: algunas son capturas del celular con la interfaz de WhatsApp.
- Las advertencias de git sobre LF/CRLF son normales y no requieren acción. El aviso «Large files detected» de GitHub también: es solo una advertencia mientras cada archivo pese menos de 100 MB.
- GitHub no acepta archivos de más de 100 MB. Si un PDF los pasa, se comprime con PyMuPDF (`doc.rewrite_images(dpi_threshold=160, dpi_target=150, quality=70)` y `save(garbage=3, deflate=True)`), como se hizo con los libros de Polimanual de 6.º (de 68 a 16 MB, sin perder legibilidad).

## Enlaces viejos (`404.html`)

En noviembre de 2026 el sitio se reorganizó: antes todas las páginas estaban en la raíz (`Historia1_Plataforma.html`, `Quinto_Lengua.html`, `octavo.html`, `bibliografia/historia/…`). El hosting muestra `404.html` cuando una dirección no existe, y ese archivo redirige las direcciones viejas a las nuevas, conservando el `#ancla`. Usa dos tablas: `PAGINAS` (página vieja → nueva) y `CARPETAS` (prefijo viejo → nuevo, para los PDF, las fotos y el video). **Si movés o renombrás una página o una carpeta, agregá la equivalencia ahí.**

## Marca y logo

- Nombre: **«Educación Libre»** (el dominio sigue siendo `www.educacionhogar.com.ar`). Logo: un libro abierto azul (`#2f6fd6`) del que levanta vuelo una paloma dorada (`#f2b632`).
- Archivos en `recursos/marca/`: `logo.svg` (para fondos claros; también es el favicon) y `logo-blanco.svg` (libro claro, para fondos oscuros: menú, barras laterales y portadas).
- **Toda página nueva** lleva en el `<head>` `<link rel="icon" type="image/svg+xml" href="<ruta>/recursos/marca/logo.svg">` y la marca enlazada a la portada: en las plataformas, `<a class="marca">` arriba del `.logo` de la barra lateral `#side`; en las portadas de grado y en `tutoras.html`, `<a class="marca">` arriba de la portada (`.hero`). El generador de primaria ya lo incluye (lo toma de `secundaria/octavo/historia.html` y de su plantilla de grado).
- `404.html` lleva el logo dentro del HTML (SVG en línea), porque se muestra en cualquier ruta.

## Ingreso al sitio (usuario y contraseña)

- Todas las páginas cargan [acceso.js](acceso.js) en el `<head>` (con la ruta relativa que corresponda), junto con `<meta name="robots" content="noindex">`. Si el visitante no ingresó, el script lo manda a [login.html](login.html)`?volver=<ruta>` y después de ingresar vuelve ahí.
  - `acceso.js` calcula la raíz del sitio a partir de su propio `src` (`RAIZ`), así que funciona desde cualquier carpeta.
  - `volver` es la ruta relativa a la raíz (por ejemplo, `primaria/quinto/lengua.html#s3`).
  - `login.html` solo acepta rutas internas `.html`, sin `..` ni otros dominios.
- Es **una sola cuenta compartida** por todas las familias. `acceso.js` guarda solo el SHA-256 de `usuario-en-minúsculas:contraseña:planificacion-8vo`, **nunca la contraseña** (que tampoco va en este archivo ni en los commits).
  - Para cambiarla, se reemplaza `HASH` en `acceso.js` (el comentario del archivo explica cómo calcularlo con Node).
  - Al cambiar el hash, todas las sesiones guardadas dejan de valer.
- La sesión dura mientras el navegador está abierto (`sessionStorage`) o 30 días si se marca «Recordarme» (`localStorage`). «🔒 Cerrar sesión» llama a `cerrarSesion()`, que vuelve al `login.html` de la raíz.
- **Es solo una barrera visual:** los PDF, las fotos y el HTML siguen accesibles con el enlace directo (el repositorio es privado, pero lo publicado en Pages no). Para seguridad real hay que mudar el sitio a un hosting con control en el servidor (por ejemplo, Cloudflare Pages con una función que pida las credenciales).
- `robots.txt` pide a los buscadores no indexar el sitio. `login.html` carga `acceso.js` con `window.ACCESO_LOGIN = true` para que no redirija; `404.html` no lo carga.
- **Toda página nueva tiene que incluir** el `<script src=".../acceso.js">`. Las plataformas generadas lo heredan, porque el generador copia la cabecera de `secundaria/octavo/historia.html`.

## Portada (`index.html`)

Portada «Educación Libre»: menú fijo, nosotros (misión y visión), en `#niveles`, dos botones (Primaria y Secundaria) que despliegan cada uno su panel (`#panel-primaria`, `#panel-secundaria`, ocultos al cargar; un script al final del `<body>` los abre, también con `#primaria` o `#secundaria` en la URL) con las tarjetas de grado (grilla de dos columnas: enlazan a `primaria/segundo/index.html`, `primaria/cuarto/index.html`, `primaria/quinto/index.html`, `primaria/sexto/index.html`, `primaria/septimo/index.html` y `secundaria/octavo/index.html`), cómo es una semana, mirada bíblica, acompañamiento (enlaza a `secundaria/octavo/tutoras.html`) y preguntas frecuentes. Si se suma un grado o una materia, actualizá su tarjeta, el subtítulo del botón de su nivel y el contador de materias de la franja de números.

**Contador de visitas:** al final del `<body>`, la portada carga GoatCounter (sin cookies; panel privado en `https://educacionhogar.goatcounter.com`). Solo se cuenta la portada, y solo de quien ya ingresó (`acceso.js` redirige antes). No cuenta las visitas desde `localhost` ni desde archivos locales. Para contar otra página, copiale el mismo `<script data-goatcounter=…>`.

## Primaria (`primaria/`): páginas generadas

- **Público:** familias que educan en casa (homeschool). Sin ejemplos escolares ni referencias a ESI; cristocéntrico, con citas de la Reina-Valera 1960.
- **Guía:** los NAP y el Diseño Curricular de cada grado.
- **Libros:**
  - 2.º: *Yo amo aprender 2* (Lengua, Matemática y Conocimiento del Mundo), con *Súper Árbol verde limón 2* (Kapelusz; no trae Matemática) y su fichero, e *Iniciando la vida cristiana* (Cuaderno N.º 1) como guía para la familia. Las materias son cuatro: Lengua, Matemática, Conocimiento del Mundo (`conocimiento.html`) e Inglés. En `grado.py`, `CUADERNO = "cuaderno"` cambia «carpeta» por «cuaderno» en las páginas.
  - `FUENTES` (opcional, en `grado.py`): la línea «📚 Contenidos elaborados a partir del Diseño Curricular… + …» de la portada del grado y de cada materia (no se muestra en Inglés). Hoy la tienen 2.º, 4.º, 5.º y 6.º.
  - 4.º: *Polimanual Miniaturas 4* (libro de estudio y carpeta de actividades de Lengua, Matemática, Ciencias Sociales y Ciencias Naturales) como libros principales, con *Yo amo aprender 4* y *Yo amo enseñar 4* como complemento, igual que 6.º (`descargas_area()` en `cuarto/grado.py`). Lengua sigue los 8 capítulos de Polimanual en 4 semanas cada uno (lectura · género y taller · sobre el lenguaje · ortografía), y cada evaluación mensual suma la «Evaluación» del capítulo en la carpeta. Su circuito de lectura alterna tres novelas de Narnia, cuatro biografías de misioneros (Hudson Taylor, Amy Carmichael, Gladys Aylward, David Livingstone) y *Cuentos de la selva* de Quiroga (Wikisource). En Sociales no se usa el proyecto «PAIDEIA» de la carpeta (conversar con programas de inteligencia artificial).
  - 5.º: *Polimanual Miniaturas 5* (libro de estudio y carpeta de actividades de Lengua, Matemática, Ciencias Sociales y Ciencias Naturales) como libros principales, con *Yo amo aprender 5* y *Yo amo enseñar 5* como complemento. Lengua sigue los 8 capítulos de Polimanual en 4 semanas cada uno y tiene circuito de lectura (Narnia y biografías de misioneros). Naturales suma la Luna (semanas 16-18, con *Yo amo aprender 5*), tema del Diseño Curricular que Polimanual no trae. En Sociales no se usa el proyecto «PAIDEIA» de la carpeta. Siempre Aprendo 5 y Triárea 5 ya no se usan (los originales siguen en `material_original/`).
  - 6.º: *Polimanual Miniaturas 6* (libro de estudio y carpeta de actividades de Lengua, Matemática, Ciencias Sociales y Ciencias Naturales) como libros principales, con *Yo amo aprender 6* y *Yo amo enseñar 6* como complemento. Las actividades de cada semana remiten a la carpeta, y las evaluaciones suman sus evaluaciones por capítulo o bimestrales y sus «Repasando, ando…». Cada materia descarga solo su libro y su carpeta (`descargas_area()` en `sexto/grado.py`).
  - 7.º: *Yo amo aprender 7* y *Yo amo enseñar 7*, con *Ronda de palabras 7* (Lengua), *Matetubers 7* (Matemática) y *Biciencias 7* (Sociales y Naturales).
- **Se generan** con `python -I generar.py <grado> lengua matematica sociales naturales ingles`, en `C:\wks_homeschool\educacionhogar\herramientas\generador_primaria\` (`<grado>` es `segundo`, `cuarto`, `quinto`, `sexto` o `septimo`; 2.º usa `lengua matematica conocimiento ingles`). El generador crea la carpeta del grado si no existe.
  - Cada grado es una carpeta con `grado.py` (`GRADO`, `CARPETA`, `PAGINA`, `BIB`, `LIBROS`, `DESCARGAS`, `NOTAS_DEF`, `MATERIAS`) y un módulo por materia (`MATERIA`, `SEMANAS` y `EVALUACIONES`).
  - Se edita el `.py` y se regenera, **no** el HTML.
  - Antes de generar, `python -I verificar.py <grado> <materia>` comprueba las imágenes de Commons y los videos (oEmbed) y llena `videos_cache.json`. `buscar_videos.py` y `buscar_imagenes.py` ayudan a buscar.
- **Formato:** usan la plantilla de Historia (de 8.º) más un bloque CSS «variante primaria» (colores alegres, letra más grande).
  - **Cada semana:** cuadro, 📖 Para leer (imagen con epígrafe, recuadro 💡 Para recordar y enlaces al libro con `#page=N`), ✏️ Actividades, 📝 Para escribir en la carpeta, 🎬 Videos, 🎧 Para escuchar (solo Inglés) y 🕊️ Mirada bíblica.
  - **Evaluaciones:** una mensual cada 4 semanas (`#p1…#p8`). Las de las semanas 12 y 24 son integradoras trimestrales y la de la 32, la integradora anual. Las claves están en `#claves`.
- **Claves opcionales:**
  - de `MATERIA`: `rutina`, `notas`, `descargas`, `descargas_texto` y `anexo` (sección extra antes de las claves; Lengua la usa para el circuito de lectura, `#lectura`);
  - de cada semana: `imagen`, `recordar`, `audios`.
- **Desfase de páginas** (página del PDF respecto de la impresa):
  - *Yo amo aprender*: + 3.
  - *Súper Árbol verde limón 2*: + 2. Su **fichero** se cita por número de ficha (modo `"fichas"` en `LIBROS`: dos fichas por página, PDF = base + (ficha + 1) // 2; bases: Lengua 34, Matemática 74, Naturales 114, Sociales 126). *Iniciando la vida cristiana*: − 2.
  - *Polimanual 5*: Lengua (libro y carpeta), la misma página; los demás libros y carpetas, + 2.
  - *Polimanual 4*: todos los libros y carpetas, + 2.
  - *Polimanual 6*: Lengua y carpeta de Matemática, la misma página; libros de Matemática, Sociales y Naturales y carpetas de Lengua, Sociales y Naturales, + 2. El índice de la carpeta de Matemática no coincide con sus páginas: se citan las páginas reales.
  - *Ronda de palabras 7*: − 4. *Matetubers 7*: + 2.
  - *Biciencias 7*: el escaneo tiene las páginas desordenadas, así que se cita directamente la página del PDF (la etiqueta dice «pág. N del PDF»).
  - *Way to Go! 2*: la página impresa coincide con la del PDF.
  - *I Love Learning 6* y *Leer y escuchar en Inglés*: + 3.
  - *English is fun 1* (Chubut): + 2.
- **Inglés:** la Ciudad no publicó libro de Inglés de 2.º ni de 5.º.
  - 2.º usa *Bunny Bonita* (guía del docente, con cada lección explicada en español: el «libro de teoría») y *Animales locos* del My ABC English Kit (juegos y actividades), material oficial y gratuito de Colombia Aprende (Ministerio de Educación de Colombia y British Council). **No se aloja**: sus derechos de reproducción están reservados. Se cita la página del PDF (modo `"pdf"`). La guía se enlaza por su ruta `wp-content/…`, que abre en el navegador; *Animales locos* y las flashcards solo tienen la ruta `download/…`, que descarga el archivo, y `generar.py` lo avisa en el enlace («se descarga el PDF: buscá esa página»). La explicación de cada semana está en español, con la pronunciación aproximada; las consignas, en inglés con la traducción al lado (función `h()` de `segundo/ingles.py`). Las cápsulas 4 a 6 (en el aula) se adaptan a la casa.
  - 4.º usa *English is fun 1* (4th grade Student's booklet, Ministerio de Educación del Chubut, 2026) como manual de actividades (semanas 1-20) y *Leer y escuchar en Inglés 4.º* (en `bibliografia/primaria/quinto/`) con sus audios (semanas 21-28); la teoría está explicada en castellano en cada semana. *English is fun 1* **no se aloja** (su reproducción está prohibida): `LIBROS` usa la URL oficial de chubut.edu.ar.
  - 5.º usa material propio (nivel A1+, 4 unidades de 8 semanas): *Inglés 5 · Manual teórico* (`IT`) e *Inglés 5 · Cuadernillo de actividades* (`IA`, con claves al final), en `bibliografia/primaria/quinto/`. Los arma `quinto/libros_ingles.py` a partir de `leer`, `recordar`, `vocab`, `ejercicios` y `biblia` de `quinto/ingles.py` (correr `python -E quinto/libros_ingles.py`, con PyMuPDF; `-E` y no `-I`). Lesson n y Worksheet n = página n + 1 del PDF. Volvé a armar los PDF si cambiás esos campos. Se eligió material propio para no repetir el de 4.º ni el de 6.º.
  - 6.º sigue *I Love Learning 6* completo, con *Leer y escuchar en Inglés 7.º*.
  - 7.º usa *Way to Go! 2* (Student's Book y Workbook), la serie oficial y gratuita de 7.º grado del Ministerio de Educación de Colombia. **No se aloja**: los PDF pesan entre 58 y 260 MB, así que `LIBROS` y `descargas` usan la URL oficial de Colombia Aprende (`generar.py` reconoce las rutas que empiezan con `https://` y las enlaza en una pestaña nueva). El módulo 2 (bullying escolar) se adaptó a la familia, el barrio, el club y la iglesia.
  - Los audios son los enlaces bit.ly oficiales. Los versículos van en inglés (King James, dominio público) y en español (RVR1960).
- **Circuito de lectura (Lengua):** solo se enlazan textos de dominio público en Wikisource (en 2.º, Esopo y Andersen; en 4.º, *Cuentos de la selva* de Quiroga). Narnia y las biografías de misioneros tienen derechos vigentes: se recomiendan, sin PDF.
- **Contenido excluido por pedido de las familias:** los capítulos de reproducción y sexualidad (ESI; en 6.º, el capítulo 4 de *Polimanual · Naturales*, su experiencia 4 y las consignas 4 a 7 de su evaluación del segundo bimestre; en 7.º, los capítulos 7 a 9 de *Biciencias*) y los relatos de terror: «La pata de mono» (*Yo amo aprender 6*), el capítulo 6 de *Yo amo aprender 7* («De monstruos y sombras»), la Ronda 2 de *Ronda de palabras 7* y «La procesión de los cien fantasmas» (Ronda 1). En 2.º: las historias que transcurren en la escuela (*Yo amo aprender 2 · Lengua*, págs. 36-39 y 59-61; fichas 19, 25-26 y 53-54 del fichero), la cápsula 11 de *Bunny Bonita* (Halloween) y la actividad 47 de *Animales locos* (la manzana envenenada); las leyendas con dioses (el mate, el Rey Mono) se leen como relatos de otra cultura, con una nota cristiana. *El fantasma de Canterville* sí se usa: es una parodia humorística con un final de compasión y oración.
- Las páginas de primaria no tienen tutoras ni WhatsApp.

### Sumar un grado

Así se sumó 7.º (`septimo`):

1. Copiar el material original a `C:\wks_homeschool\educacionhogar\material_original\primaria\<grado>\`.
2. Copiar los PDF que se publican a `bibliografia/primaria/<grado>/`, con nombres sin espacios (menos de 100 MB cada uno).
3. En el generador, crear la carpeta `<grado>/` con su `grado.py` (tomando `septimo/grado.py` de modelo): `GRADO`, `CARPETA = "primaria/<grado>"`, `BIB`, `LIBROS` (archivo, nombre y desfase de página), `DESCARGAS`, `NOTAS_DEF` y `MATERIAS`.
4. Escribir los cinco módulos de materia, verificar y generar.
5. Sumar la tarjeta del grado en `index.html` (portada) y actualizar este archivo.

## Secundaria · 8.º grado (`secundaria/octavo/`): páginas editadas a mano

### Inicio de 8.º (`secundaria/octavo/index.html`)

- **Tarjetas de materias:** se generan desde la lista `MATERIAS`, al principio de su `<script>`.
  - `archivo` es el nombre del `.html` en la misma carpeta (`historia.html`…). Con `archivo: ""`, la tarjeta aparece como «Próximamente», sin enlace ni botón de tutor.
  - Si cambian el título, el color o las estadísticas de una plataforma, actualizá también su tarjeta.
- **Botones de cada tarjeta:** «Entrar →» (un `a.ir`, cuyo `:after` cubre toda la tarjeta) y un botón verde de WhatsApp (`a.wa`, por encima, con `z-index`) por cada tutora de la materia, con su nombre corto. Las tarjetas son `div`, no `a`, porque no se pueden anidar enlaces.
- **Tutoras y números:** están en la constante `TUTORAS` (clave → nombre corto y teléfono).
  - Cada materia dice en `tutoras` qué claves la atienden, y en `materia` cómo se nombra en el mensaje: «Hola, necesito ayuda para la materia: {materia}, me podes ayudar?» (texto pedido así, sin tilde en «podes»).
  - Los números van solo con dígitos: 54 + 9 + característica sin 0 + número sin el 15.
  - Si dos tutoras con el mismo nombre corto atienden la misma materia, hay que distinguirlas.
- **Video y enlaces:** el botón «▶ ¿Primera vez? Mirá cómo se usa» del encabezado lleva al video tutorial de la portada (`../../index.html#como-usar`). Al final está el enlace `.staff-link` a `tutoras.html`, y «← Elegir otro grado» vuelve a la portada.

### Staff de tutoras (`secundaria/octavo/tutoras.html`)

- Las tarjetas se generan desde la lista `TUTORAS` (nombre, rol con emoji, foto, color del área). La constante `WHATSAPP_TUTOR` es para el botón general «¿Necesitás ayuda?».
- Las fotos son recortes verticales de 600×750, centrados en la cara, en `recursos/tutoras/web/<nombre-apellido>.jpg`. Se hacen con ffmpeg a partir de los originales: `crop=W:H:X:Y,scale=600:750`.

### Plataformas de cada materia

Las nueve plataformas de 8.º comparten la misma plantilla.

- **CSS y JS:** el CSS (en `<style>`) y el JS (el único `<script>`, al final) son **idénticos byte a byte**, salvo la paleta de las unidades (`--u1`…`--u5` y sus variantes suaves `--uNs` en `:root`).
  - Un cambio de diseño, de estilos o de comportamiento hay que aplicarlo en todas. Se puede verificar con `diff` sobre los bloques `<style>` y `<script>`.
  - Las de primaria copian esta plantilla al regenerarse.
- **Marcado:** el cuerpo usa marcado estilo Pandoc (`section.level1/2/3`, `<colgroup>`, `tr.odd/even`). Se edita el HTML directamente y se respeta ese estilo.

Partes de cada página:

- **`nav#side`:** el menú lateral.
  - Empieza con «📚 Todas las materias» (`index.html`), «⬆️ Portada» (`#top`), la bienvenida (`#intro`) y «📥 Descargar bibliografía» (`#descargas`).
  - Siguen las unidades `#u1…`, las semanas `#s1…#sN` (numeradas a lo largo de todo el curso), las pruebas `#p1…`, `#final`, `#pf` y `#claves`.
  - **Si agregás, quitás o renombrás una semana o una unidad, actualizá:**
    - el menú lateral;
    - los números de `.stats`;
    - el mapa de la introducción;
    - la tarjeta en `index.html`.
- **`section#intro.level2`:** bienvenida, «los cuatro anteojos de la cosmovisión bíblica», cómo se organiza cada semana, el mapa, «Notas bibliográficas» (definen las abreviaturas: `VS`, `HM`, `CN`, `NES`…) y `#descargas`.
- **`section.level1.unidad[data-color=uN]`:** una unidad, con `<h1>`, `<blockquote>` (resumen, programa NES y versículo) y las semanas.
- **Cada semana es `section.level2#sN`:**
  1. Una primera `<table>` con los datos de la semana. El CSS apunta a `section.level2>table:first-of-type` y oculta su `thead` y su `colgroup`.
  2. Subsecciones `level3`, en este orden: 📖 Para leer, 📚 Fuente bibliográfica y páginas, ✏️ Actividad, 🎬 Video recomendado y ❓ Preguntas.
- **Pruebas y claves:** las pruebas son `section.level2.prueba#pN`. Las claves están en `section.level2.claves#claves`, que el JS pliega detrás de un botón.
- **Ids:** los de las subsecciones semanales se repiten entre unidades. Solo los id `u/s/p` son destinos de enlaces.

Diferencias por materia:

- **Lengua 1:**
  - Es anual: 32 semanas en tres unidades (Literatura 1-15; Estudio y ciudadanía 16-25; Ortografía y proyecto «Mi antología» 26-31). La semana 32 está en `#final`.
  - La tabla de cada semana tiene las filas Lectura y teoría / Gramática u Ortografía / Proyecto / Cierre / Videos. Las subsecciones tienen ids con sufijo `-sN`.
  - Las «pruebas» son 6 diagnósticos (`#p1…#p6`) con enlaces a sus PDF.
  - Los enlaces a PDF dentro de las semanas usan `ul.descargas` **sin** `download`, para que «Descargar todo» baje solo la lista de `#descargas`.
- **Matemática 1:**
  - 8 unidades de 4 semanas; las unidades 5 a 8 repiten los colores `u1`…`u4`. `#final` contiene solo `#claves` (el solucionario). No hay `pN`.
  - Cada semana: tabla, `clases-sN`, `teoria-sN` (PDF de la semana en `bibliografia/secundaria/octavo/matematica/semanas/U#_S#.pdf`), `videos-sN` y `hoja-sN` (cada hoja se enlaza con `#page=N`).
  - En el original faltan las páginas del libro de las semanas 8, 12, 20 y 28. El libro está escaneado.
- **Biología, Música y Arte:** no tienen `#final` ni `#claves`; unidades `#u1`…`#u3`.
  - Biología: 30 semanas; el libro, de Santillana, está escaneado.
  - Música: 12 semanas, con la teoría en la página; tres «videos» son búsquedas de YouTube.
  - Arte: 12 semanas; las imágenes de ejemplo están en `bibliografia/secundaria/octavo/arte/img/`.
- **Inglés 1:**
  - 30 semanas: 5 unidades del programa (*On the Pulse Starter*) y `#u6`, repaso con el Workbook de *iSucceed in English 2*.
  - Los 7 diagnósticos solo describen qué evalúan.

### Mirada bíblica en 8.º

Historia, Geografía y FEC la traían. En Lengua, Matemática, Biología, Música, Arte e Inglés se agregó con `mirada_biblica/insertar.py`, hoy en `herramientas/octavo_historicos/`.

El script agregó:

- el cierre de la portada;
- los cuatro anteojos en la introducción;
- el versículo de cada unidad;
- en cada semana, una fila en el cuadro y la subsección `mirada-biblica-sN` con un `div.biblia`.

Criterios de los textos:

- Las citas textuales van entre comillas y son de la Reina-Valera 1960; si no es textual, se da solo la referencia.
- HM se cita por capítulo y página.
- En Biología, cuando la teoría de la evolución y Génesis responden distinto, se dice con claridad y se invita a comparar las fuentes.
- **No se nombra al autor de la guía temática de grado 8** en ningún texto (tampoco en este archivo, que también se publica).

### Componentes y comportamiento compartidos (8.º y primaria)

- **Recuadro bíblico:** `<div class="biblia">…</div>`, que termina con «Para conversar».
- **Foto:** `figure.foto > div.foto-marco > img`.
  - La imagen se enlaza desde `commons.wikimedia.org/wiki/Special:FilePath/<archivo>?width=900`.
  - Lleva `onerror` y un enlace `a.foto-fallback` a Google Imágenes por si no carga.
- **Video:** `a.video` con `span.vthumb` (miniatura de YouTube) y `span.vtxt` con `data-url`.
- **JS:**
  - copia el `data-color` de cada unidad a sus tarjetas;
  - pliega `section.claves`;
  - mueve la barra de progreso y resalta el enlace activo del menú (solo destinos de `#side a[href^="#"]`);
  - `#btn-descargas` hace clic en cada `ul.descargas a[download]`, con 900 ms de pausa.
- **Impresión:** hay un bloque `@media print` completo para A4. Cada unidad y semana empieza en página nueva, se oculta el menú, las claves aparecen desplegadas y se imprimen las URL de los videos.

## Bibliografía (`bibliografia/`)

- Nombres sin espacios ni tildes. En 8.º, con el prefijo de su abreviatura (`VS_`, `HM_`, `NES_`).
- **`comun/`:** VS y los 4 capítulos de HM. Cada archivo está una sola vez.
- **`primaria/comun/`:** los NAP del primer y del segundo ciclo y los libros de Inglés *I Love Learning/Teaching 6*. En los `grado.py` se citan como `../comun/…`.
- **`primaria/segundo/`, `primaria/cuarto/`, `primaria/quinto/`, `primaria/sexto/` y `primaria/septimo/`:** libros, diseño curricular, NAP y cuadernillos de Inglés de cada grado.
- **`secundaria/octavo/<materia>/`:**
  - Historia, Geografía y FEC: programa NES y libros complementarios.
  - Lengua: planificación, 16 capítulos del libro, 32 fichas, 6 diagnósticos y sus claves.
  - Matemática: programa, planificación, libro, hojas, solucionario, anexo y 32 PDF semanales.
  - Biología: libro y planificación.
  - Música: plan de estudio (.docx).
  - Arte: PDF del trimestre, apunte e imágenes.
  - Inglés: planificación y libros.
- **Si agregás o quitás un PDF,** actualizá en la plataforma la lista `ul.descargas`, el tamaño de cada archivo y el texto del botón «Descargar todo (N archivos · X MB)». En primaria, se cambian `DESCARGAS` del `grado.py` y se regenera.

## El resto del repositorio (no se publica)

`C:\wks_homeschool\educacionhogar\` es el repositorio completo, con su propio `CLAUDE.md` sobre las herramientas y el generador. Solo `planificaciones\` se publica.

```
C:\wks_homeschool\educacionhogar\
  CLAUDE.md                     guía del repositorio y del generador de primaria
  .github\workflows\            publicar-sitio.yml: publica planificaciones\ en Cloudflare Pages (PDF > 25 MiB en R2)
  planificaciones\              esta carpeta (el sitio)
  herramientas\
    generador_primaria\         generar.py, verificar.py, buscar_*.py, segundo\, cuarto\, quinto\, sexto\, septimo\, videos_cache.json
    video_tutorial\             generador del video tutorial (ver su LEEME.txt) y el .mp4 armado
    octavo_historicos\          generadores que armaron 8.º una sola vez: NO volver a correrlos (ver su LEEME.txt)
  material_original\
    primaria\segundo, cuarto, quinto, sexto, septimo  PDF tal como llegaron (libros, NAP, diseño curricular, HM)
    secundaria\octavo\historia, geografia, fec, ingles
  documentos\                   Plan_escalar_plataforma.pdf (plan para sumar todos los grados)
```

Otros originales de 8.º (Lengua, Matemática, Biología, Música, Arte) están en `Escritorio\PLANIFICACION 8tvo\`.

## Video tutorial (portada)

- **Archivos:** `recursos/video/Como_usar_la_plataforma.mp4` (2:44, 1920×1080, unos 10 MB) y `recursos/video/portada_video.jpg` (la escena del título, a 1280×720).
- **Dónde está:** en la portada, dentro de «Cómo trabajamos» (`div.tutorial#como-usar`), con un botón en el encabezado. El inicio de 8.º enlaza ahí.
- **Qué muestra:** es general. Recorre la portada, el inicio de 5.º y la plataforma de Ciencias Sociales de 5.º, y termina con los botones de WhatsApp de las tutoras de 8.º. Si cambia el recorrido de las semanas o los selectores de esas páginas, conviene regenerarlo.

Se genera con `C:\wks_homeschool\educacionhogar\herramientas\video_tutorial\generador\` (ver su `LEEME.txt`):

1. **`escenas.json`:** una entrada por escena, con `texto`, `voz`, `url` (ruta relativa al repo, por ejemplo `primaria/quinto/sociales.html`) y opciones de resaltado. Las escenas de título (`"tipo":"titulo"`) llevan `chip`, `titulo`, `sub`, `etiquetas` y `deco`.
2. **`node capturar.mjs C:/wks_homeschool/educacionhogar/planificaciones frames`:** saca una captura por escena con Edge (CDP). Inicia la sesión sola: carga en `sessionStorage` el `HASH` de `acceso.js`, así que no hace falta la contraseña. Antes de correrlo, borrá `frames/*.png`, `audio/*.wav` y `seg/*`: `armar.sh` usa todas las capturas que encuentre.
3. **`python narrar_neural.py [voz] [velocidad]`:** narración con `edge-tts`. La voz es `es-AR-TomasNeural` a `-4%`.
4. **`bash armar.sh <salida.mp4>`:** une imágenes y audio con ffmpeg (instalado con winget en `%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg_*`, no está en el PATH).

Después de armarlo:

- copialo a `recursos/video/` y regenerá `portada_video.jpg` desde `frames/escena_01.png`;
- actualizá la duración y el tamaño en `index.html` (el botón del encabezado y el bloque `#como-usar`) y la duración en el botón de `secundaria/octavo/index.html`;
- en la narración, escribí las palabras como se pronuncian («uatsap»).
