# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Qué hay en esta carpeta

Carpeta de trabajo del proyecto «Educación Libre» (antes «Educación en el Hogar»; www.educacionhogar.com.ar): planificaciones anuales para familias que educan en casa, con mirada cristiana. Todo el contenido está en español rioplatense con voseo («fijate», «armá»); mantené ese tono.

Es **un solo repositorio**: `C:\wks_homeschool\educacionhogar\` → `github.com/luisozkar2/educacionhogar` (privado), rama `master`.

- `planificaciones/` es **una carpeta común** con el sitio, no un repositorio aparte (no tiene `.git` propio). Su historial anterior, del repo `planificaciones-8vo`, se incorporó con `git subtree`.
- **Publicación:** la Action [.github/workflows/publicar-sitio.yml](.github/workflows/publicar-sitio.yml) publica en **Cloudflare Pages** (proyecto `educacionhogar`) **solo** `planificaciones/` cada vez que hay un push a `master` que la toca. Cloudflare Pages no acepta archivos de más de 25 MiB: la Action sube esos PDF al bucket R2 `educacionhogar-archivos` (servido en `archivos.educacionhogar.com.ar`) y genera un `_redirects` que manda la URL vieja ahí, conservando el `#page=N`. En un push sube solo los PDF grandes que cambiaron; corrida a mano (Run workflow) los sube todos. Necesita los secrets `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID`. El repo sigue en GitHub; los DNS están en Cloudflare. `herramientas/`, `material_original/` y `documentos/` no se publican.
- `.gitignore` excluye el perfil de Edge del video tutorial (`capturar.mjs` lo vuelve a crear) y `__pycache__/`; `planificaciones/.gitignore` excluye las fotos originales de las tutoras.
- GitHub rechaza archivos de más de 100 MB: los PDF más pesados se comprimen con PyMuPDF (ver `planificaciones/CLAUDE.md`).
- La carpeta vieja `C:\wks_planificacion\` es un backup: no se modifica. El repo `planificaciones-8vo` quedó en desuso.

**Para cualquier cambio en el sitio, leé primero [planificaciones/CLAUDE.md](planificaciones/CLAUDE.md)**: tiene la estructura, las convenciones de rutas, el login, las plantillas de 8.º, el formato de primaria, los desfases de página de cada libro y el contenido excluido. Ese archivo se publica junto con el sitio.

Hacé commit o push solo cuando el usuario lo pida explícitamente para ese cambio.

## Comandos

No hay compilación, gestor de paquetes, linter ni tests. Las páginas se ven abriendo el `.html` en el navegador (o con captura de Edge headless, ver `planificaciones/CLAUDE.md`).

Generador de primaria (desde `herramientas/generador_primaria/`; `<grado>` = `segundo`, `cuarto`, `quinto`, `sexto` o `septimo`; 2.º tiene `lengua matematica conocimiento ingles`):

```
python -I verificar.py <grado> <materia>     # comprueba imágenes de Commons y videos (oEmbed), llena videos_cache.json
python -I generar.py <grado> lengua matematica sociales naturales ingles
```

Se puede generar una sola materia (`python -I generar.py sexto sociales`); siempre se regenera también el `index.html` del grado.

## Arquitectura del generador de primaria

- `generar.py` escribe directamente en `../../planificaciones/primaria/<grado>/` (ruta fija `REPO`). Las páginas de primaria son **salida generada**: se edita el `.py` y se regenera, nunca el HTML.
- **Toma la plantilla del sitio en vivo:** lee `planificaciones/secundaria/octavo/historia.html` y copia de ahí la cabecera (con `acceso.js`), el CSS, el JS y el botón «arriba», y le suma el bloque `CSS_PRIMARIA`. Por eso un cambio de diseño en las plataformas de 8.º llega a primaria al regenerar, y un `historia.html` roto rompe todo lo generado.
- Cada grado es una carpeta con `grado.py` (constantes en mayúscula: `GRADO`, `CARPETA`, `PAGINA`, `BIB`, `LIBROS`, `DESCARGAS`, `NOTAS_DEF`, `MATERIAS`, que `generar.py` vuelca a sus globales) y un módulo por materia (`MATERIA`, `SEMANAS`, `EVALUACIONES`). Todos los grados usan el nombre de módulo `grado`, así que cada ejecución procesa un solo grado.
- Los títulos y canales de los videos salen de `videos_cache.json`: corré `verificar.py` antes de generar si agregaste videos. `buscar_videos.py` y `buscar_imagenes.py` ayudan a encontrar candidatos (las carpetas `busquedas*/` son resultados guardados).
- Las rutas de libros que empiezan con `https://` se enlazan como externas (caso *Way to Go! 2* de 7.º, que no se aloja por su tamaño).
- `grado.py` puede definir `FUENTES` (la línea «Contenidos elaborados a partir de…» que aparece en la portada del grado y de cada materia, salvo Inglés).
- `grado.py` puede definir `CUADERNO` (`"carpeta"` por defecto, `"cuaderno"` en 2.º) para el texto «Para escribir en…». En `LIBROS`, un 4.º elemento fija el modo: `"fichas"` (página PDF = base + (ficha+1)//2, para el fichero de *Súper Árbol*) o `"pdf"` (se cita la página del PDF). Si la URL externa contiene `/download/`, el enlace avisa que el PDF se descarga y hay que buscar la página.

## Otras herramientas

- `herramientas/generador_primaria/quinto/libros_ingles.py`: arma los PDF de Inglés de 5.º (manual teórico y cuadernillo) desde `quinto/ingles.py`. Se corre con `python -E quinto/libros_ingles.py` (PyMuPDF está en el site del usuario).
- `herramientas/octavo_historicos/`: scripts que armaron 8.º una sola vez. **No volver a correrlos**: pisan los cambios hechos a mano y escriben con rutas anteriores a la reorganización de noviembre de 2026. Sirven solo de referencia (textos de `mirada_biblica/`, lectura de PDF y Word).
- `herramientas/video_tutorial/generador/`: video tutorial de la portada (escenas → capturas con Edge → narración `edge-tts` → ffmpeg). Pasos en su `LEEME.txt` y en `planificaciones/CLAUDE.md`.
- `material_original/`: los PDF tal como llegaron; no se modifican. Lo que se publica se copia a `planificaciones/bibliografia/` con nombres sin espacios ni tildes y de menos de 100 MB.
- `documentos/Plan_escalar_plataforma.pdf`: plan para sumar todos los grados.
